# -*- coding: utf-8 -*-
"""EnLey PRO — FastAPI shell around AnythingLLM + report DOCX generation.

API layout and AnythingLLM flows mirror the Cuadrao / accounting hub (urllib + Bearer,
workspaces, threaded uploads, workspace recreate), packaged for law-firm practice.
"""

from __future__ import annotations

import hashlib
import hmac
import time
import uuid
from pathlib import Path

from typing import Literal, Optional

from fastapi import Depends, FastAPI, File, Header, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, Response
from fastapi.routing import APIRouter
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from starlette.middleware.sessions import SessionMiddleware

from enley_pro.anythingllm import (
    ensure_workspace,
    fetch_workspace,
    list_workspaces,
    recreate_workspace,
    upload_and_embed,
    workspace_chat,
)
from enley_pro.catalog import DOCUMENT_CATALOG
from enley_pro.prompts import ALL_REPORT_PROMPTS
from enley_pro.report_core import build_docx_and_filename, fetch_report_text_from_llm
from enley_pro.report_jobs import consume_report_download, new_report_job, report_job_for_api, spawn_report_job
from enley_pro.settings import Settings, effective_allm_api_key, get_settings
from enley_pro.upload_jobs import get_upload_job, new_upload_job, spawn_upload_and_embed

WEB_DIR = Path(__file__).resolve().parent.parent / "web"

_SESSION_COOKIE = "enley_session"


def _sha256_digest(text: str) -> bytes:
    return hashlib.sha256(text.encode("utf-8")).digest()


def _const_eq_str(a: str, b: str) -> bool:
    """Timing-safe compare for secrets of arbitrary length."""
    return hmac.compare_digest(_sha256_digest(a), _sha256_digest(b))


def web_login_enabled(settings: Settings) -> bool:
    return bool(settings.enley_web_user.strip() and settings.enley_web_pass)


def session_signing_key(settings: Settings) -> str:
    if not web_login_enabled(settings):
        return "enley-dev-only-session-signing-key-do-not-use-in-prod"
    key = (settings.enley_session_secret or "").strip()
    if len(key) < 16:
        raise RuntimeError(
            "Con ENLEY_WEB_USER y ENLEY_WEB_PASS definidos, debe configurarse "
            "ENLEY_SESSION_SECRET (≥16 caracteres) para firmar la cookie de sesión."
        )
    return key


def _check_secret(settings: Settings, x_enley_secret: Optional[str]) -> None:
    expected = (settings.enley_api_secret or "").strip()
    if not expected:
        return
    if (x_enley_secret or "").strip() != expected:
        raise HTTPException(status_code=401, detail="X-Enley-Secret inválido o ausente")


def _require_allm(settings: Settings) -> str:
    key = effective_allm_api_key(settings)
    if not key.strip():
        raise HTTPException(
            status_code=503,
            detail=(
                "Servicio documental no configurado. "
                "Defina la clave de API en la configuración del servidor (variables de entorno o archivo de configuración indicado en la documentación de despliegue)."
            ),
        )
    return key


async def require_web_session(request: Request) -> None:
    settings = get_settings()
    if not web_login_enabled(settings):
        return
    if request.session.get("enley_web_user"):
        return
    raise HTTPException(status_code=401, detail="Sesión requerida o expirada")


_settings_for_session = get_settings()
app = FastAPI(title="EnLey PRO", version="0.2.0")
app.add_middleware(
    SessionMiddleware,
    secret_key=session_signing_key(_settings_for_session),
    session_cookie=_SESSION_COOKIE,
    same_site="lax",
    https_only=False,
    max_age=14 * 24 * 60 * 60,
)

public_api = APIRouter(prefix="/api", tags=["public"])
secured_api = APIRouter(prefix="/api", tags=["api"], dependencies=[Depends(require_web_session)])


@public_api.get("/health")
def health(settings: Settings = Depends(get_settings)):
    key_ok = bool(effective_allm_api_key(settings).strip())
    return {"ok": True, "anythingllm_configured": key_ok, "allm_url": settings.allm_url.rstrip("/")}


@public_api.get("/auth/me")
def auth_me(request: Request, settings: Settings = Depends(get_settings)):
    if not web_login_enabled(settings):
        return {"auth_required": False, "authenticated": True, "user": None}
    user = request.session.get("enley_web_user")
    display = request.session.get("enley_web_display") or user
    return {
        "auth_required": True,
        "authenticated": bool(user),
        "user": {"username": user, "display_name": display} if user else None,
    }


class LoginBody(BaseModel):
    username: str = Field(..., min_length=1, max_length=200)
    password: str = Field(..., min_length=1, max_length=500)


@public_api.post("/auth/login")
def auth_login(request: Request, body: LoginBody, settings: Settings = Depends(get_settings)):
    if not web_login_enabled(settings):
        return {"ok": True, "skipped": True}
    want_user = settings.enley_web_user.strip().lower()
    got_user = body.username.strip().lower()
    if not _const_eq_str(got_user, want_user) or not _const_eq_str(body.password, settings.enley_web_pass):
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos.")
    display = (settings.enley_web_display_name or "").strip() or settings.enley_web_user.strip()
    request.session["enley_web_user"] = got_user
    request.session["enley_web_display"] = display
    return {"ok": True}


@public_api.post("/auth/logout")
def auth_logout(request: Request):
    request.session.clear()
    return {"ok": True}


@secured_api.get("/catalog")
def catalog():
    return {"reports": DOCUMENT_CATALOG}


class EnsureWorkspaceBody(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)


@secured_api.post("/workspaces/ensure")
def api_ensure_workspace(
    body: EnsureWorkspaceBody,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    _check_secret(settings, x_enley_secret)
    key = _require_allm(settings)
    slug = ensure_workspace(settings.allm_url, key, body.name.strip())
    return {"slug": slug, "name": body.name.strip()}


@secured_api.get("/workspaces")
def api_list_workspaces(
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    _check_secret(settings, x_enley_secret)
    key = _require_allm(settings)
    rows = list_workspaces(settings.allm_url, key)
    out = [{"slug": w.get("slug"), "name": w.get("name"), "id": w.get("id")} for w in rows]
    return {"workspaces": out}


@secured_api.get("/workspace/{slug}")
def api_workspace_detail(
    slug: str,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    """Proxy AnythingLLM workspace payload (documents list, threads metadata)."""
    _check_secret(settings, x_enley_secret)
    key = _require_allm(settings)
    try:
        return fetch_workspace(settings.allm_url, key, slug)
    except RuntimeError as e:
        raise HTTPException(502, detail=str(e)) from e


class RecreateWorkspaceBody(BaseModel):
    confirm: str = ""


@secured_api.post("/workspace/{slug}/recreate")
def api_workspace_recreate(
    slug: str,
    body: RecreateWorkspaceBody,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    """Delete workspace vectors and recreate same display name (fixes embedding dimension mismatches)."""
    _check_secret(settings, x_enley_secret)
    key = _require_allm(settings)
    if (body.confirm or "").strip() != "RESET":
        raise HTTPException(400, detail='Confirmación inválida. Envía JSON {"confirm": "RESET"}.')
    try:
        out = recreate_workspace(settings.allm_url, key, slug)
        return {"ok": True, **out}
    except RuntimeError as e:
        raise HTTPException(502, detail=str(e)) from e


@secured_api.post("/workspace/{slug}/upload")
async def api_upload(
    slug: str,
    files: list[UploadFile] = File(...),
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    _check_secret(settings, x_enley_secret)
    key = _require_allm(settings)
    if not files:
        raise HTTPException(400, detail="No hay archivos")
    results = []
    for uf in files:
        raw = await uf.read()
        if not raw:
            continue
        fname = uf.filename or "documento.bin"
        results.append(upload_and_embed(settings.allm_url, key, slug, fname, raw))
    return {"uploads": results}


@secured_api.post("/workspace/{slug}/upload-async")
async def api_upload_async(
    slug: str,
    files: list[UploadFile] = File(...),
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    """Queue uploads in background threads (same idea as hub /api/dify/upload). Poll GET /api/upload-jobs/{id}."""
    _check_secret(settings, x_enley_secret)
    key = _require_allm(settings)
    if not files:
        raise HTTPException(400, detail="No hay archivos")
    job_ids: list[str] = []
    for uf in files:
        raw = await uf.read()
        if not raw:
            continue
        fname = uf.filename or "documento.bin"
        jid = new_upload_job(fname, slug, len(raw))
        spawn_upload_and_embed(jid, settings.allm_url, key, slug, fname, raw)
        job_ids.append(jid)
    return {"ok": True, "job_ids": job_ids}


@secured_api.get("/upload-jobs/{job_id}")
def api_upload_job_status(
    job_id: str,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    _check_secret(settings, x_enley_secret)
    _require_allm(settings)
    row = get_upload_job(job_id)
    if not row:
        raise HTTPException(404, detail="Job no encontrado")
    return row


class ChatBody(BaseModel):
    message: str = Field(..., min_length=1, max_length=32000)
    session_id: Optional[str] = None
    mode: Optional[Literal["query", "chat", "automatic"]] = Field(
        default=None,
        description=(
            "Modo de conversación: query = solo documentos; chat = documentos + conocimiento general; "
            "omitir = prioriza consulta sobre documentos con respaldo conversacional."
        ),
    )


@secured_api.post("/workspace/{slug}/chat")
def api_chat(
    slug: str,
    body: ChatBody,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    _check_secret(settings, x_enley_secret)
    key = _require_allm(settings)
    sid = (body.session_id or "").strip() or f"enley-{int(time.time())}-{uuid.uuid4().hex[:8]}"
    text, err, sources = workspace_chat(
        settings.allm_url, key, slug, body.message, sid, mode=body.mode
    )
    if err:
        raise HTTPException(502, detail=err)
    return {"reply": text, "session_id": sid, "sources": sources}


class ReportBody(BaseModel):
    empresa: str = Field(..., min_length=1, max_length=300)
    report_type: str = Field(..., min_length=1, max_length=80)
    period: str = ""


@secured_api.post("/workspace/{slug}/report")
def api_report(
    slug: str,
    body: ReportBody,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    _check_secret(settings, x_enley_secret)
    key = _require_allm(settings)
    rt = body.report_type.strip()
    if rt not in ALL_REPORT_PROMPTS:
        raise HTTPException(400, detail=f"Tipo de reporte no soportado: {rt}")

    try:
        text = fetch_report_text_from_llm(
            settings.allm_url,
            key,
            slug,
            body.empresa.strip(),
            body.period,
            rt,
        )
    except ValueError as e:
        raise HTTPException(400, detail=str(e)) from e
    except RuntimeError as e:
        raise HTTPException(502, detail=str(e)) from e

    try:
        docx_bytes, fname = build_docx_and_filename(body.empresa.strip(), rt, body.period, text)
    except Exception as e:
        raise HTTPException(500, detail=str(e)) from e

    return Response(
        content=docx_bytes,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        headers={"Content-Disposition": f'attachment; filename="{fname}"'},
    )


@secured_api.post("/workspace/{slug}/report-async")
def api_report_async(
    slug: str,
    body: ReportBody,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    """Encola la generación del informe; consulte GET ``/api/report-jobs/{job_id}`` y luego el download."""
    _check_secret(settings, x_enley_secret)
    _require_allm(settings)
    rt = body.report_type.strip()
    if rt not in ALL_REPORT_PROMPTS:
        raise HTTPException(400, detail=f"Tipo de reporte no soportado: {rt}")
    empresa = body.empresa.strip()
    period = body.period.strip()
    jid = new_report_job(slug, empresa, period, rt)
    spawn_report_job(jid, settings, slug, empresa, period, rt)
    return {"ok": True, "job_id": jid}


@secured_api.get("/report-jobs/{job_id}")
def api_report_job_status(
    job_id: str,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    _check_secret(settings, x_enley_secret)
    row = report_job_for_api(job_id)
    if not row:
        raise HTTPException(status_code=404, detail="Job no encontrado")
    return row


@secured_api.get("/report-jobs/{job_id}/download")
def api_report_job_download(
    job_id: str,
    settings: Settings = Depends(get_settings),
    x_enley_secret: Optional[str] = Header(default=None, alias="X-Enley-Secret"),
):
    _check_secret(settings, x_enley_secret)
    tup = consume_report_download(job_id)
    if not tup:
        raise HTTPException(status_code=404, detail="Informe no listo o ya descargado")
    docx_bytes, fname = tup
    return Response(
        content=docx_bytes,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        headers={"Content-Disposition": f'attachment; filename="{fname}"'},
    )


app.include_router(public_api)
app.include_router(secured_api)


@app.get("/")
def spa_index():
    index = WEB_DIR / "index.html"
    if not index.exists():
        raise HTTPException(404, detail="UI no encontrada")
    return FileResponse(index)


@app.get("/styles.css")
def styles():
    p = WEB_DIR / "styles.css"
    if not p.exists():
        raise HTTPException(404)
    return FileResponse(p, media_type="text/css")


@app.get("/app.js")
def app_js():
    p = WEB_DIR / "app.js"
    if not p.exists():
        raise HTTPException(404)
    return FileResponse(p, media_type="application/javascript")


_assets_dir = WEB_DIR / "assets"
if _assets_dir.is_dir():
    app.mount("/assets", StaticFiles(directory=str(_assets_dir)), name="assets")

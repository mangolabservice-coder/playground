# -*- coding: utf-8 -*-
"""AnythingLLM Developer API client — workspaces, document upload + embed, chat.

Structured like the unified hub’s AnythingLLM helpers (urllib + Bearer), without coupling
to QuickBooks, Sage, or n8n.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, FrozenSet, Optional

from enley_pro.allm_errors import parse_allm_http_error_body

# AnythingLLM POST /v1/workspace/:slug/chat — ver swagger en el servidor.
_VALID_CHAT_MODES: FrozenSet[str] = frozenset({"query", "chat", "automatic"})


def normalize_doc_location(loc: str) -> str:
    """Strip prefixes so AnythingLLM's ``fileData`` resolves under ``documents/`` (leading ``/`` breaks resolve)."""
    s = (loc or "").strip().replace("\\", "/")
    while s.startswith("/"):
        s = s[1:]
    for prefix in ("documents/", "storage/documents/"):
        low = s.lower()
        if low.startswith(prefix):
            s = s[len(prefix) :]
            break
    return s.strip()


def _slug_url_segment(slug: str) -> str:
    return urllib.parse.quote((slug or "").strip(), safe="")


def _req_json(
    url: str,
    api_key: str,
    data: Optional[bytes] = None,
    method: str = "GET",
    headers: Optional[dict] = None,
    *,
    timeout: int = 120,
) -> dict[str, Any]:
    h = {"Authorization": f"Bearer {api_key}"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    if data and b"update-embeddings" in url.encode():
        timeout = max(timeout, 420)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read().decode("utf-8", errors="replace")
            return json.loads(body) if body.strip() else {}
    except urllib.error.HTTPError as e:
        detail = parse_allm_http_error_body(e)
        raise RuntimeError(f"Servicio documental (HTTP {e.code}): {detail}") from e


def _safe_upload_filename(name: str) -> str:
    n = (name or "documento.bin").replace("\r", "").replace("\n", "").replace('"', "'")
    return n[:255] if len(n) > 255 else n


def extract_document_location(upload_resp: dict) -> str:
    if not isinstance(upload_resp, dict):
        return ""
    loc_top = (upload_resp.get("location") or "").strip()
    if loc_top:
        return loc_top
    docs = upload_resp.get("documents")
    if docs is None:
        docs = upload_resp.get("data") or []
    if isinstance(docs, dict):
        docs = [docs]
    if not isinstance(docs, list):
        return ""
    for d in docs:
        if isinstance(d, str) and d.strip():
            return d.strip()
        if not isinstance(d, dict):
            continue
        loc = (d.get("location") or d.get("docpath") or d.get("path") or "").strip()
        if loc:
            return loc
        nested = d.get("document")
        if isinstance(nested, dict):
            loc = (nested.get("location") or nested.get("docpath") or "").strip()
            if loc:
                return loc
    return ""


def extract_chat_sources(resp_obj: dict[str, Any]) -> list[dict[str, str]]:
    """Normaliza ``sources`` devueltos por AnythingLLM para depuración / UI."""
    if not isinstance(resp_obj, dict):
        return []
    raw = resp_obj.get("sources")
    if not isinstance(raw, list):
        return []
    out: list[dict[str, str]] = []
    for s in raw[:20]:
        if isinstance(s, dict):
            title = str(
                s.get("title") or s.get("name") or s.get("chunkSource") or s.get("url") or ""
            ).strip()
            text_val = s.get("chunk")
            if text_val is None:
                text_val = s.get("text") or s.get("pageContent") or ""
            snippet = str(text_val).strip().replace("\r\n", "\n")
            if len(snippet) > 1400:
                snippet = snippet[:1400] + "…"
            if title or snippet:
                out.append({"title": title or "Extracto", "snippet": snippet})
        elif isinstance(s, str) and s.strip():
            st = s.strip()
            out.append({"title": "Extracto", "snippet": st[:1400] + ("…" if len(st) > 1400 else "")})
    return out


def extract_chat_response(resp_obj: dict) -> tuple[str, str]:
    """Parse ``/workspace/.../chat`` JSON → (assistant_text, user_facing_error)."""
    if not isinstance(resp_obj, dict):
        return "", "Respuesta inválida del servicio documental."
    err_raw = resp_obj.get("error")
    if err_raw is not None and str(err_raw).strip() and str(err_raw).lower() not in ("null", "none", "false"):
        return "", str(err_raw).strip()
    if resp_obj.get("type") == "abort":
        return "", str(err_raw or "La conversación fue abortada por el servicio documental.").strip()
    text = resp_obj.get("textResponse")
    if text is None:
        text = resp_obj.get("text") or resp_obj.get("response") or ""
    text_s = str(text).strip() if text else ""
    return text_s, ""


def list_workspaces(base_url: str, api_key: str) -> list[dict[str, Any]]:
    url = base_url.rstrip("/") + "/api/v1/workspaces"
    data = _req_json(url, api_key, timeout=30)
    return list(data.get("workspaces") or [])


def resolve_workspace_slug(base_url: str, api_key: str, slug_or_name: str) -> str:
    """Return the workspace ``slug`` exactly as AnythingLLM stores it (GET list).

    AnythingLLM's ``uploadToWorkspace`` lowercases slugs from ``addToWorkspaces``; Prisma
    lookups can miss if the UI slug and DB casing diverge. Paths like ``update-embeddings``
    must use the real slug from the API.
    """
    raw = (slug_or_name or "").strip()
    if not raw:
        return ""
    rows = list_workspaces(base_url, api_key)
    raw_low = raw.lower()
    for w in rows:
        s = str(w.get("slug") or "").strip()
        if s == raw:
            return s
    for w in rows:
        s = str(w.get("slug") or "").strip()
        if s.lower() == raw_low:
            return s
    for w in rows:
        name = str(w.get("name") or "").strip()
        if name.lower() == raw_low:
            return str(w.get("slug") or "").strip()
    return raw


def _workspace_root(ws_payload: dict) -> dict[str, Any]:
    raw = ws_payload.get("workspace")
    if isinstance(raw, list):
        return raw[0] if raw else {}
    return raw if isinstance(raw, dict) else {}


def workspace_includes_docpath(ws_payload: dict, loc_norm: str) -> bool:
    """True if workspace payload lists ``loc_norm`` (or same trailing filename) under documents."""
    loc_norm = normalize_doc_location(loc_norm)
    if not loc_norm:
        return False
    leaf = loc_norm.split("/")[-1]
    for d in _workspace_root(ws_payload).get("documents") or []:
        if not isinstance(d, dict):
            continue
        dp = normalize_doc_location(str(d.get("docpath") or d.get("path") or d.get("location") or ""))
        if not dp:
            continue
        if dp == loc_norm or dp.endswith("/" + leaf) or dp == leaf:
            return True
    return False


def _add_to_workspaces_field(canonical_slug: str) -> str:
    """Comma variants so ``Workspace.where({ slug: { in } })`` matches regardless of casing quirks."""
    s = canonical_slug.strip()
    low = s.lower()
    return f"{s},{low}" if s != low else s


def fetch_workspace(base_url: str, api_key: str, slug: str) -> dict[str, Any]:
    slug = resolve_workspace_slug(base_url, api_key, slug)
    return fetch_workspace_direct(base_url, api_key, slug)


def fetch_workspace_direct(base_url: str, api_key: str, canonical_slug: str) -> dict[str, Any]:
    """GET workspace without resolving slug (use after ``resolve_workspace_slug``)."""
    seg = _slug_url_segment(canonical_slug.strip())
    url = base_url.rstrip("/") + f"/api/v1/workspace/{seg}"
    return _req_json(url, api_key, timeout=45)


def delete_workspace(base_url: str, api_key: str, slug: str) -> None:
    slug = resolve_workspace_slug(base_url, api_key, slug)
    qslug = _slug_url_segment(slug)
    url = base_url.rstrip("/") + f"/api/v1/workspace/{qslug}"
    req = urllib.request.Request(url, method="DELETE")
    req.add_header("Authorization", f"Bearer {api_key}")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            r.read()
    except urllib.error.HTTPError as e:
        if e.code in (400, 404):
            return
        detail = parse_allm_http_error_body(e)
        raise RuntimeError(f"Servicio documental (HTTP {e.code}): {detail}") from e


def recreate_workspace(base_url: str, api_key: str, slug: str) -> dict[str, Any]:
    """DELETE workspace by slug and create a new one with the same display name (clears vectors)."""
    data = fetch_workspace(base_url, api_key, slug)
    ws_raw = data.get("workspace", {})
    if isinstance(ws_raw, list):
        ws_raw = ws_raw[0] if ws_raw else {}
    ws_name = (ws_raw.get("name") or slug).strip()
    if not ws_name:
        raise RuntimeError("El servicio no devolvió el nombre de la biblioteca.")
    delete_workspace(base_url, api_key, slug)
    url = base_url.rstrip("/") + "/api/v1/workspace/new"
    payload = json.dumps({"name": ws_name}).encode()
    resp = _req_json(url, api_key, data=payload, method="POST", headers={"Content-Type": "application/json"}, timeout=45)
    nws = resp.get("workspace", {})
    new_slug = (nws.get("slug") or "").strip()
    if not new_slug:
        raise RuntimeError("El servicio no devolvió el identificador de la nueva biblioteca.")
    return {"old_slug": slug, "slug": new_slug, "name": nws.get("name", ws_name)}


def ensure_workspace(base_url: str, api_key: str, name: str) -> str:
    name = (name or "").strip()
    if not name:
        raise ValueError("Nombre de workspace vacío")
    slug_guess = name.lower().replace(" ", "-").replace("_", "-")
    for w in list_workspaces(base_url, api_key):
        if (w.get("name") or "").strip().lower() == name.lower() or w.get("slug") == slug_guess:
            return str(w["slug"])
    url = base_url.rstrip("/") + "/api/v1/workspace/new"
    payload = json.dumps({"name": name}).encode()
    resp = _req_json(url, api_key, data=payload, method="POST", headers={"Content-Type": "application/json"}, timeout=45)
    ws = resp.get("workspace") or {}
    return str(ws.get("slug") or slug_guess)


def upload_bytes(
    base_url: str,
    api_key: str,
    filename: str,
    raw: bytes,
    *,
    add_to_workspaces: Optional[str] = None,
) -> dict[str, Any]:
    """POST /api/v1/document/upload with optional ``addToWorkspaces`` (comma-separated slugs).

    ``addToWorkspaces`` is placed before the file so Multer / Express expose the field reliably.
    """
    safe_name = _safe_upload_filename(filename)
    bnd = "EnleyBound" + str(abs(hash((safe_name, len(raw)))))[:10]
    parts: list[bytes] = []
    ws = (add_to_workspaces or "").strip()
    if ws:
        parts.append(
            f"--{bnd}\r\n".encode()
            + b'Content-Disposition: form-data; name="addToWorkspaces"\r\n\r\n'
            + ws.encode("utf-8")
            + b"\r\n"
        )
    parts.append(
        f"--{bnd}\r\n".encode()
        + f'Content-Disposition: form-data; name="file"; filename="{safe_name}"\r\n'.encode()
        + b"Content-Type: application/octet-stream\r\n\r\n"
        + raw
        + b"\r\n"
    )
    mbod = b"".join(parts) + f"--{bnd}--\r\n".encode()
    url = base_url.rstrip("/") + "/api/v1/document/upload"
    req = urllib.request.Request(url, data=mbod, method="POST")
    req.add_header("Authorization", f"Bearer {api_key}")
    req.add_header("Content-Type", f"multipart/form-data; boundary={bnd}")
    req.add_header("Content-Length", str(len(mbod)))
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.loads(r.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        detail = parse_allm_http_error_body(e)
        raise RuntimeError(f"Servicio documental (HTTP {e.code}): {detail}") from e


def attach_to_workspace(base_url: str, api_key: str, workspace_slug: str, doc_location: str) -> dict[str, Any]:
    slug = resolve_workspace_slug(base_url, api_key, workspace_slug)
    seg = _slug_url_segment(slug)
    url = base_url.rstrip("/") + f"/api/v1/workspace/{seg}/update-embeddings"
    payload = json.dumps({"adds": [doc_location], "deletes": []}).encode()
    return _req_json(url, api_key, data=payload, method="POST", headers={"Content-Type": "application/json"})


_QUERY_MSG_PREFIX = (
    "Instrucciones para esta respuesta: use únicamente el contexto de documentos que el sistema "
    "inyecte en este turno. Si ese contexto incluye transacciones, montos o fechas, respóndalo "
    "con datos concretos (lista o tabla breve). No diga que no puede abrir ni leer archivos PDF.\n\n"
)


def post_workspace_chat(
    base_url: str,
    api_key: str,
    workspace_slug: str,
    message: str,
    session_id: str,
    *,
    mode: str = "query",
    augment_query: bool = True,
) -> dict[str, Any]:
    slug = resolve_workspace_slug(base_url, api_key, workspace_slug)
    seg = _slug_url_segment(slug)
    url = base_url.rstrip("/") + f"/api/v1/workspace/{seg}/chat"
    m = (mode or "query").strip().lower()
    if m not in _VALID_CHAT_MODES:
        m = "query"
    msg_out = (message or "").strip()
    if augment_query and m == "query" and msg_out:
        msg_out = _QUERY_MSG_PREFIX + msg_out
    payload = json.dumps({
        "message": msg_out,
        "mode": m,
        "sessionId": session_id,
    }).encode()
    return _req_json(
        url,
        api_key,
        data=payload,
        method="POST",
        headers={"Content-Type": "application/json"},
        timeout=600,
    )


def workspace_chat(
    base_url: str,
    api_key: str,
    workspace_slug: str,
    message: str,
    session_id: str,
    *,
    mode: Optional[str] = None,
) -> tuple[str, str, list[dict[str, str]]]:
    """Return (assistant_text, error_message, sources_preview).

    Por defecto usa primero ``query`` (solo fragmentos del vector store; AnythingLLM no mezcla tanto
    conocimiento general). Si ``query`` falla o devuelve error de API, reintenta con ``chat``.
    Si ``mode`` es ``query`` | ``chat`` | ``automatic``, solo se usa ese modo.
    """
    explicit = (mode or "").strip().lower()
    if explicit in _VALID_CHAT_MODES:
        try:
            resp = post_workspace_chat(
                base_url,
                api_key,
                workspace_slug,
                message,
                session_id,
                mode=explicit,
                augment_query=(explicit == "query"),
            )
            text, err = extract_chat_response(resp)
            return text, err, extract_chat_sources(resp)
        except Exception as e:
            return "", str(e), []

    last_err = ""
    last_sources: list[dict[str, str]] = []
    try:
        resp = post_workspace_chat(
            base_url,
            api_key,
            workspace_slug,
            message,
            session_id,
            mode="query",
            augment_query=True,
        )
        text, err = extract_chat_response(resp)
        src = extract_chat_sources(resp)
        if not err:
            return text, "", src
        last_err = err
        last_sources = src
    except Exception as e:
        last_err = str(e)

    try:
        resp = post_workspace_chat(
            base_url,
            api_key,
            workspace_slug,
            message,
            session_id,
            mode="chat",
            augment_query=False,
        )
        text, err = extract_chat_response(resp)
        return text, err, extract_chat_sources(resp)
    except Exception as e2:
        return "", f"{last_err}; chat: {e2}", last_sources


def upload_and_embed(base_url: str, api_key: str, workspace_slug: str, filename: str, raw: bytes) -> dict[str, Any]:
    slug_in = (workspace_slug or "").strip()
    if not slug_in:
        return {"ok": False, "phase": "workspace", "detail": "slug vacío"}

    slug = resolve_workspace_slug(base_url, api_key, slug_in)
    add_ws = _add_to_workspaces_field(slug)

    up = upload_bytes(base_url, api_key, filename, raw, add_to_workspaces=add_ws)
    loc_raw = extract_document_location(up)
    loc = normalize_doc_location(loc_raw)
    explicit_fail = up.get("success") is False
    err_raw = up.get("error")
    err_bad = err_raw is not None and str(err_raw).strip() not in ("", "null", "None")
    if explicit_fail or err_bad:
        return {"ok": False, "phase": "upload", "detail": up, "location": loc}
    docs_ok = bool(up.get("documents"))
    upload_ok = up.get("success") is True or docs_ok or bool(loc)
    if not upload_ok:
        return {"ok": False, "phase": "upload", "detail": up, "location": loc}

    out: dict[str, Any] = {
        "ok": True,
        "location": loc or loc_raw,
        "upload": up,
        "workspace_slug_resolved": slug,
    }
    if slug != slug_in:
        out["workspace_slug_requested"] = slug_in

    if not loc:
        return out

    # ``addToWorkspaces`` can silently no-op; ``update-embeddings`` must use the canonical slug in the URL.
    embed_err: Optional[str] = None
    embed_resp: Optional[dict[str, Any]] = None
    for attempt in range(6):
        try:
            embed_resp = attach_to_workspace(base_url, api_key, slug, loc)
            embed_err = None
            break
        except RuntimeError as e:
            embed_err = str(e)
            if attempt < 5:
                time.sleep(2.0)
    out["embed"] = embed_resp
    if embed_err:
        out["embed_error"] = embed_err

    verified = False
    for _ in range(12):
        try:
            ws = fetch_workspace_direct(base_url, api_key, slug)
            if workspace_includes_docpath(ws, loc):
                verified = True
                break
        except Exception:
            pass
        time.sleep(2.5)
    out["workspace_embed_verified"] = verified
    if not verified:
        out["embed_hint"] = (
            "El servicio aún no muestra este archivo en la biblioteca del cliente tras la subida. "
            "Compruebe con quien administra el sistema que el procesamiento documental está activo, "
            "que el cliente seleccionado es el correcto y revise los registros del servidor. "
            "Si cambió la configuración del motor de búsqueda, puede ser necesario recrear la biblioteca y volver a subir los archivos."
        )
    return out

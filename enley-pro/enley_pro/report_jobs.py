# -*- coding: utf-8 -*-
"""Jobs en segundo plano para informes DOCX (pasos LLM → Word)."""

from __future__ import annotations

import threading
import time
import uuid
from typing import Any, Optional

from enley_pro.report_core import build_docx_and_filename, fetch_report_text_from_llm
from enley_pro.settings import Settings, effective_allm_api_key

REPORT_JOBS: dict[str, dict[str, Any]] = {}
REPORT_JOBS_LOCK = threading.Lock()
REPORT_JOBS_MAX = 48


def _trim_jobs() -> None:
    if len(REPORT_JOBS) <= REPORT_JOBS_MAX:
        return
    drop = len(REPORT_JOBS) - REPORT_JOBS_MAX
    for old_id, _ in sorted(REPORT_JOBS.items(), key=lambda x: x[1]["created"])[:drop]:
        REPORT_JOBS.pop(old_id, None)


def new_report_job(workspace_slug: str, empresa: str, period: str, report_type: str) -> str:
    jid = uuid.uuid4().hex[:12]
    now = time.time()
    with REPORT_JOBS_LOCK:
        REPORT_JOBS[jid] = {
            "id": jid,
            "workspace_slug": workspace_slug,
            "empresa": empresa,
            "period": period,
            "report_type": report_type,
            "status": "queued",
            "step": 0,
            "progress_pct": 5,
            "message": "En cola para generar el informe…",
            "detail": "",
            "filename": None,
            "docx_bytes": None,
            "created": now,
            "updated": now,
        }
        _trim_jobs()
    return jid


def update_report_job(job_id: str, **kwargs: Any) -> None:
    with REPORT_JOBS_LOCK:
        row = REPORT_JOBS.get(job_id)
        if not row:
            return
        row.update(kwargs)
        row["updated"] = time.time()


def get_report_job(job_id: str) -> Optional[dict[str, Any]]:
    with REPORT_JOBS_LOCK:
        row = REPORT_JOBS.get(job_id)
        return dict(row) if row else None


def report_job_for_api(job_id: str) -> Optional[dict[str, Any]]:
    """Copia serializable para polling (sin bytes del DOCX)."""
    row = get_report_job(job_id)
    if not row:
        return None
    out = {k: v for k, v in row.items() if k != "docx_bytes"}
    out["ready_for_download"] = row.get("status") == "done" and bool(row.get("docx_bytes"))
    return out


def consume_report_download(job_id: str) -> Optional[tuple[bytes, str]]:
    """Entrega el archivo una sola vez y marca el job como descargado."""
    with REPORT_JOBS_LOCK:
        row = REPORT_JOBS.get(job_id)
        if not row or row.get("status") != "done":
            return None
        b = row.get("docx_bytes")
        fn = row.get("filename") or "Enley_report.docx"
        if not b:
            return None
        row["docx_bytes"] = None
        row["status"] = "downloaded"
        row["progress_pct"] = 100
        row["message"] = "Archivo entregado"
        row["updated"] = time.time()
        return bytes(b), str(fn)


def spawn_report_job(job_id: str, settings: Settings, slug: str, empresa: str, period: str, report_type: str) -> None:
    def _run() -> None:
        update_report_job(
            job_id,
            status="llm",
            step=1,
            progress_pct=15,
            message="Consultando modelo y biblioteca del cliente. Suele ser el paso más largo.",
        )
        try:
            key = effective_allm_api_key(settings)
            text = fetch_report_text_from_llm(settings.allm_url, key, slug, empresa, period, report_type)
        except ValueError as e:
            update_report_job(
                job_id,
                status="error",
                step=1,
                progress_pct=0,
                message=str(e) or "Solicitud inválida",
                detail="",
            )
            return
        except RuntimeError as e:
            update_report_job(
                job_id,
                status="error",
                step=1,
                progress_pct=0,
                message=str(e) or "Falló la consulta al modelo",
                detail="",
            )
            return
        except Exception as e:
            update_report_job(
                job_id,
                status="error",
                step=1,
                progress_pct=0,
                message=str(e) or "Error desconocido",
                detail="",
            )
            return

        update_report_job(
            job_id,
            status="docx",
            step=2,
            progress_pct=75,
            message="Respuesta recibida. Generando documento Word…",
        )
        try:
            docx_bytes, fname = build_docx_and_filename(empresa, report_type, period, text)
        except Exception as e:
            update_report_job(
                job_id,
                status="error",
                step=2,
                progress_pct=0,
                message="No se pudo crear el DOCX",
                detail=str(e)[:1200],
            )
            return

        update_report_job(
            job_id,
            status="done",
            step=3,
            progress_pct=100,
            message="Informe listo. Descarga en curso…",
            filename=fname,
            docx_bytes=docx_bytes,
            detail="",
        )

    threading.Thread(target=_run, daemon=True).start()

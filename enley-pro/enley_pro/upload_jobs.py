# -*- coding: utf-8 -*-
"""Background upload + embedding jobs (same pattern as the unified hub daemon threads)."""

from __future__ import annotations

import json
import threading
import time
import uuid
from typing import Any, Optional

UPLOAD_JOBS: dict[str, dict[str, Any]] = {}
UPLOAD_JOBS_LOCK = threading.Lock()
UPLOAD_JOBS_MAX = 80


def new_upload_job(file_name: str, workspace_slug: str, size_bytes: int) -> str:
    jid = uuid.uuid4().hex[:12]
    now = time.time()
    with UPLOAD_JOBS_LOCK:
        UPLOAD_JOBS[jid] = {
            "id": jid,
            "file_name": file_name,
            "workspace_slug": workspace_slug,
            "size_bytes": size_bytes,
            "status": "queued",
            "step": 0,
            "message": "En cola para procesar…",
            "detail": "",
            "last_result": None,
            "created": now,
            "updated": now,
        }
        if len(UPLOAD_JOBS) > UPLOAD_JOBS_MAX:
            drop = len(UPLOAD_JOBS) - UPLOAD_JOBS_MAX
            for old_id, _ in sorted(UPLOAD_JOBS.items(), key=lambda x: x[1]["created"])[:drop]:
                del UPLOAD_JOBS[old_id]
    return jid


def update_upload_job(job_id: str, **kwargs: Any) -> None:
    with UPLOAD_JOBS_LOCK:
        row = UPLOAD_JOBS.get(job_id)
        if not row:
            return
        row.update(kwargs)
        row["updated"] = time.time()


def get_upload_job(job_id: str) -> Optional[dict[str, Any]]:
    with UPLOAD_JOBS_LOCK:
        row = UPLOAD_JOBS.get(job_id)
        return dict(row) if row else None


def spawn_upload_and_embed(
    job_id: str,
    base_url: str,
    api_key: str,
    workspace_slug: str,
    filename: str,
    raw: bytes,
) -> None:
    """Run ``upload_and_embed`` in a daemon thread and record progress on ``job_id``."""

    def _run() -> None:
        from enley_pro.anythingllm import upload_and_embed

        update_upload_job(
            job_id,
            status="uploading",
            step=1,
            message="Enviando archivo al motor documental (el procesamiento puede tardar varios minutos)…",
        )
        try:
            result = upload_and_embed(base_url, api_key, workspace_slug, filename, raw)
            if result.get("ok"):
                warn = result.get("embed_error")
                detail = json.dumps(result, ensure_ascii=False)[:1200]
                if warn:
                    update_upload_job(
                        job_id,
                        status="done",
                        step=3,
                        message="Subida recibida pero el enlazado a la biblioteca falló tras reintentos — revise el cliente y los logs del servidor",
                        detail=detail + "\nembed_error: " + str(warn)[:500],
                        last_result=result,
                    )
                else:
                    update_upload_job(
                        job_id,
                        status="done",
                        step=3,
                        message="Indexación completada",
                        detail=detail,
                        last_result=result,
                    )
            else:
                detail = json.dumps(result.get("detail", result), ensure_ascii=False)[:1200]
                update_upload_job(
                    job_id,
                    status="error",
                    step=2,
                    message="Falló la subida o el enlace a la biblioteca del cliente",
                    detail=detail,
                    last_result=result,
                )
        except Exception as e:
            update_upload_job(
                job_id,
                status="error",
                step=2,
                message=str(e) or "Error desconocido",
                detail="",
                last_result=None,
            )

    threading.Thread(target=_run, daemon=True).start()

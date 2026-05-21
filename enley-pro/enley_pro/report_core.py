# -*- coding: utf-8 -*-
"""Generación de informes DOCX vía AnythingLLM — texto del modelo + montaje Word."""

from __future__ import annotations

import re
import time
import uuid

from enley_pro.anythingllm import extract_chat_response, post_workspace_chat
from enley_pro.docx_report import build_report_docx
from enley_pro.prompts import ALL_REPORT_PROMPTS


def fetch_report_text_from_llm(
    allm_url: str,
    api_key: str,
    slug: str,
    empresa: str,
    period: str,
    report_type: str,
) -> str:
    """Llama al chat del workspace y devuelve el texto del informe (markdown)."""
    rt = report_type.strip()
    if rt not in ALL_REPORT_PROMPTS:
        raise ValueError(f"Tipo de reporte no soportado: {rt}")
    base_prompt = ALL_REPORT_PROMPTS[rt]
    period_prefix = f"El reporte es para el período: {period.strip()}.\n\n" if period.strip() else ""
    company_prefix = f"La entidad o referencia del informe es: {empresa.strip()}.\n\n"
    full_prompt = company_prefix + period_prefix + base_prompt

    resp = post_workspace_chat(
        allm_url,
        api_key,
        slug,
        full_prompt,
        f"report-{int(time.time())}-{uuid.uuid4().hex[:6]}",
        mode="chat",
        augment_query=False,
    )

    text, err = extract_chat_response(resp)
    if err:
        raise RuntimeError(err)
    if not text.strip():
        raise RuntimeError("El modelo no devolvió contenido para el reporte")
    return text


def build_docx_and_filename(empresa: str, report_type: str, period: str, text: str) -> tuple[bytes, str]:
    """Arma el DOCX y el nombre de archivo sugerido."""
    rt = report_type.strip()
    emp_stripped = empresa.strip()
    docx_bytes = build_report_docx(emp_stripped, rt, period.strip(), text)
    safe_emp = re.sub(r"[^\w\-]+", "_", emp_stripped)[:60]
    safe_per = re.sub(r"[^\w\-]+", "_", period.strip())[:40] if period.strip() else time.strftime("%Y-%m-%d")
    fname = f"Enley_{rt}_{safe_emp}_{safe_per}.docx"
    return docx_bytes, fname

# -*- coding: utf-8 -*-
"""DOCX report renderer: Markdown-style bodies + Hacienda appendix styling."""

from __future__ import annotations

import io
import re
from datetime import datetime

from docx import Document as DocxDocument
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement as _DocxOxmlElement
from docx.oxml.ns import qn as _docx_qn
from docx.shared import Cm, Inches, Pt, RGBColor

from enley_pro.branding import DOCX_BRAND_LINE, DOCX_FOOTER_NOTE

from .prompts import REPORT_TITLES


def _apply_inline_bold(paragraph, text: str, color, size_pt: int = 11):
    """Split text on **markers** and add bold/normal runs to a paragraph."""
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        run = paragraph.add_run(part)
        run.bold = (i % 2 == 1)
        run.font.color.rgb = color
        run.font.size = Pt(size_pt)


def _is_md_table_separator(line: str) -> bool:
    """Return True for markdown separator rows like |---|:---:|---|"""
    inner = line.strip().strip("|")
    parts = [p.strip() for p in inner.split("|")]
    if not parts:
        return False
    return all(re.match(r"^:?-+:?$", p) for p in parts if p)


def _parse_md_table_row(line: str) -> list:
    """Parse '| A | B | C |' into ['A', 'B', 'C']."""
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _shade_cell(cell, hex_color: str):
    """Apply a solid background fill to a python-docx table cell."""
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = _DocxOxmlElement("w:shd")
    shd.set(_docx_qn("w:val"),   "clear")
    shd.set(_docx_qn("w:color"), "auto")
    shd.set(_docx_qn("w:fill"),  hex_color)
    tcPr.append(shd)


def _render_md_table(doc, rows_data: list, navy, blue, muted):
    """Render a list of parsed rows as a styled Word table."""
    if not rows_data:
        return
    n_cols = max(len(r) for r in rows_data)
    if n_cols == 0:
        return

    # Pad short rows
    rows_data = [r + [""] * (n_cols - len(r)) for r in rows_data]

    tbl = doc.add_table(rows=len(rows_data), cols=n_cols)
    tbl.style = "Table Grid"

    # Distribute columns evenly across the usable page width (~15.5 cm with 1.25 cm margins)
    usable_cm = 15.5
    col_w = Cm(usable_cm / n_cols)
    for col in tbl.columns:
        for cell in col.cells:
            cell.width = col_w

    for r_idx, row in enumerate(rows_data):
        is_header = (r_idx == 0)
        for c_idx, cell_text in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after  = Pt(2)
            run = p.add_run(cell_text)
            run.font.size = Pt(9)
            if is_header:
                run.bold = True
                run.font.color.rgb = RGBColor(0xff, 0xff, 0xff)
                _shade_cell(cell, "1A2B4A")   # navy header
            else:
                run.font.color.rgb = navy
                if r_idx % 2 == 0:
                    _shade_cell(cell, "EEF2F8")  # light blue stripe

    doc.add_paragraph()   # spacing after table


def _render_form_disclaimer(doc, form_number: str, form_name: str, suri_url: str, muted, gold):
    """Render a styled disclaimer box below the form appendix header."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(8)
    r = p.add_run(
        f"⚠  NOTA IMPORTANTE: Este apéndice es una hoja de trabajo preparatoria para el "
        f"Formulario {form_number} — {form_name}. "
        f"La radicación oficial debe realizarse ELECTRÓNICAMENTE a través del "
        f"Sistema Unificado de Rentas Internas (SURI): {suri_url}  "
        f"Las cifras deben ser verificadas y firmadas por un CPA licenciado en Puerto Rico "
        f"antes de someter. Este documento no constituye una planilla radicada."
    )
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = muted
    # light amber border via XML shading on the paragraph
    from docx.oxml import OxmlElement as _OE
    from docx.oxml.ns import qn as _qn
    pPr = p._p.get_or_add_pPr()
    shd = _OE("w:shd")
    shd.set(_qn("w:val"),   "clear")
    shd.set(_qn("w:color"), "auto")
    shd.set(_qn("w:fill"),  "FFF8DC")   # cornsilk
    pPr.append(shd)


# Mapping: report_type → (form_number, form_name, SURI URL)
_PR_FORM_META = {
    "pr_480_20":              ("480.20",  "Corporación — Contribución sobre Ingresos",
                               "https://suri.hacienda.pr.gov"),
    "pr_estimado_trimestral": ("480.E",   "Declaración de Contribución Estimada",
                               "https://suri.hacienda.pr.gov"),
    "pr_ivu_mensual":         ("SC 2915", "Planilla Mensual de IVU",
                               "https://suri.hacienda.pr.gov"),
    "pr_informativas_480":    ("480.5 / 480.6A / 480.6B / 480.6SP",
                               "Declaraciones Informativas",
                               "https://suri.hacienda.pr.gov"),
    "pr_patente_municipal":   ("Patente Municipal", "Licencia Municipal de Negocios — CRIM",
                               "https://www.crimpr.net"),
    "pr_estados_financieros": ("Anejo Financiero 480.20",
                               "Estados Financieros (Balance / Operaciones / Flujo)",
                               "https://suri.hacienda.pr.gov"),
}


def build_report_docx(empresa: str, report_type: str, period: str, ai_content: str) -> bytes:
    """Convert AI report text (with Markdown tables) into a formatted DOCX."""
    import io
    doc = DocxDocument()

    # ── Page margins ──────────────────────────────────────────────────────────
    for section in doc.sections:
        section.top_margin    = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin   = Inches(1.25)
        section.right_margin  = Inches(1.25)

    NAVY  = RGBColor(0x1a, 0x2b, 0x4a)
    BLUE  = RGBColor(0x3d, 0x6f, 0xa8)
    MUTED = RGBColor(0x88, 0x99, 0xaa)
    GOLD  = RGBColor(0xb8, 0x86, 0x00)   # dark gold for form appendix headers

    # ── Cover header ──────────────────────────────────────────────────────────
    brand = doc.add_paragraph()
    brand.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = brand.add_run(DOCX_BRAND_LINE)
    r.bold = True; r.font.size = Pt(11); r.font.color.rgb = BLUE

    tp = doc.add_paragraph()
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = tp.add_run(REPORT_TITLES.get(report_type, "Reporte Financiero"))
    tr.bold = True; tr.font.size = Pt(18); tr.font.color.rgb = NAVY

    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cr = cp.add_run(empresa)
    cr.font.size = Pt(13); cr.font.color.rgb = NAVY

    if period:
        pp = doc.add_paragraph()
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pr = pp.add_run(f"Período: {period}")
        pr.italic = True; pr.font.size = Pt(11); pr.font.color.rgb = MUTED

    dp = doc.add_paragraph()
    dp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    dr = dp.add_run(f"Fecha de generación: {datetime.today().strftime('%d de %B de %Y')}")
    dr.font.size = Pt(10); dr.font.color.rgb = MUTED

    div = doc.add_paragraph("─" * 72)
    div.alignment = WD_ALIGN_PARAGRAPH.CENTER
    div.runs[0].font.color.rgb = MUTED; div.runs[0].font.size = Pt(10)
    doc.add_paragraph()

    # ── Body — line-by-line with table-block detection ─────────────────────
    lines = ai_content.splitlines()
    i = 0
    in_form_appendix = False   # True once we hit a ## FORMULARIO heading
    form_meta        = _PR_FORM_META.get(report_type)

    while i < len(lines):
        stripped = lines[i].rstrip()

        # ── Markdown table block ───────────────────────────────────────────
        if stripped.startswith("|"):
            table_rows = []
            while i < len(lines) and lines[i].rstrip().startswith("|"):
                tl = lines[i].rstrip()
                if not _is_md_table_separator(tl):
                    table_rows.append(_parse_md_table_row(tl))
                i += 1
            # form-appendix tables get a gold header instead of navy
            if in_form_appendix:
                _render_md_table(doc, table_rows, GOLD, RGBColor(0xd4, 0x9b, 0x00), MUTED)
            else:
                _render_md_table(doc, table_rows, NAVY, BLUE, MUTED)
            continue

        i += 1

        if not stripped:
            doc.add_paragraph()
            continue

        # ── FORMULARIO section — page break + styled appendix header ──────
        if stripped.startswith("## FORMULARIO"):
            in_form_appendix = True
            doc.add_page_break()

            # "APÉNDICE OFICIAL" banner
            banner = doc.add_paragraph()
            banner.alignment = WD_ALIGN_PARAGRAPH.CENTER
            br = banner.add_run("APÉNDICE OFICIAL — HOJA DE TRABAJO")
            br.bold = True; br.font.size = Pt(9)
            br.font.color.rgb = GOLD
            br.font.all_caps = True

            # Form title as h2
            form_title = stripped[3:].strip()   # "FORMULARIO — 480.20 …"
            h = doc.add_heading(form_title, level=2)
            for run in h.runs:
                run.font.color.rgb = GOLD

            # Hacienda logo line
            logo_p = doc.add_paragraph()
            logo_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            lr = logo_p.add_run("Departamento de Hacienda — Puerto Rico")
            lr.bold = True; lr.font.size = Pt(10); lr.font.color.rgb = GOLD

            # Disclaimer box
            if form_meta:
                fn, fname, url = form_meta
                _render_form_disclaimer(doc, fn, fname, url, MUTED, GOLD)
            continue

        if stripped.startswith("## "):
            h = doc.add_heading(stripped[3:].strip(), level=2)
            for run in h.runs:
                run.font.color.rgb = GOLD if in_form_appendix else NAVY
            continue

        if stripped.startswith("# "):
            h = doc.add_heading(stripped[2:].strip(), level=1)
            for run in h.runs:
                run.font.color.rgb = GOLD if in_form_appendix else NAVY
            continue

        if stripped.startswith("### "):
            h = doc.add_heading(stripped[4:].strip(), level=3)
            for run in h.runs:
                run.font.color.rgb = GOLD if in_form_appendix else BLUE
            continue

        # Bullet list
        if stripped[:2] in ("- ", "* ") or stripped.startswith("• "):
            bullet_text = stripped[2:].strip()
            p = doc.add_paragraph(style="List Bullet")
            _apply_inline_bold(p, bullet_text, GOLD if in_form_appendix else NAVY)
            continue

        # Numbered list
        if len(stripped) > 2 and stripped[0].isdigit() and stripped[1] in ".)" and stripped[2] == " ":
            p = doc.add_paragraph(style="List Number")
            _apply_inline_bold(p, stripped[3:].strip(), GOLD if in_form_appendix else NAVY)
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        _apply_inline_bold(p, stripped, GOLD if in_form_appendix else NAVY)

    # ── Footer ────────────────────────────────────────────────────────────────
    doc.add_paragraph()
    fdiv = doc.add_paragraph("─" * 72)
    fdiv.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fdiv.runs[0].font.color.rgb = MUTED; fdiv.runs[0].font.size = Pt(10)

    fp = doc.add_paragraph()
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run(DOCX_FOOTER_NOTE)
    fr.italic = True; fr.font.size = Pt(9); fr.font.color.rgb = MUTED

    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.read()

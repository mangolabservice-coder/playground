# -*- coding: utf-8 -*-
"""Report catalog aligned with prompts (general + Puerto Rico / Hacienda + práctica legal PR).

Each entry may include ``roles`` for optional UI filtering.
``group`` values: ``general``, ``pr`` (Hacienda), ``legal_pr`` (borradores jurídicos típicos en PR).
"""

DOCUMENT_CATALOG: list[dict] = [
    {"key": "monthly_summary", "label": "Resumen financiero mensual", "group": "general", "frequency": "Mensual", "roles": ["individual", "corporation"]},
    {"key": "expense_analysis", "label": "Análisis detallado de gastos", "group": "general", "frequency": "Mensual / bajo demanda", "roles": ["individual", "corporation"]},
    {"key": "income_vs_expense", "label": "Ingresos vs. gastos", "group": "general", "frequency": "Mensual", "roles": ["individual", "corporation"]},
    {"key": "reconciliation", "label": "Conciliación bancaria", "group": "general", "frequency": "Mensual", "roles": ["individual", "corporation"]},
    {"key": "executive", "label": "Resumen ejecutivo (cliente)", "group": "general", "frequency": "Bajo demanda", "roles": ["individual", "corporation"]},
    {"key": "pr_480_20", "label": "Planilla 480.20 (corporación)", "group": "pr", "frequency": "Anual (15 mar / ext. sep)", "roles": ["corporation"]},
    {"key": "pr_estimado_trimestral", "label": "Estimado trimestral 480.E", "group": "pr", "frequency": "Trimestral", "roles": ["corporation"]},
    {"key": "pr_ivu_mensual", "label": "IVU mensual (SC 2915)", "group": "pr", "frequency": "Mensual", "roles": ["individual", "corporation"]},
    {"key": "pr_informativas_480", "label": "Informativas 480.6A/6B/6SP", "group": "pr", "frequency": "Anual / según aplique", "roles": ["individual", "corporation"]},
    {"key": "pr_patente_municipal", "label": "Patente municipal (volumen CRIM)", "group": "pr", "frequency": "Anual municipal", "roles": ["individual", "corporation"]},
    {"key": "pr_estados_financieros", "label": "Estados financieros (480.20 / umbral)", "group": "pr", "frequency": "Anual si aplica", "roles": ["corporation"]},
    # Práctica legal — Puerto Rico (borradores; no sustituyen radicación ni firma de patrono licenciado)
    {"key": "pr_demanda_civil", "label": "Demanda inicial — reclamaciones civiles (TPI/RCPR)", "group": "legal_pr", "frequency": "Por incidente / radicación", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_contestacion_mocion_desestimar", "label": "Contestación y/o moción para desestimar", "group": "legal_pr", "frequency": "Por incidente / plazos proceso", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_memorial_apelaciones", "label": "Memorial / audiencia ante Tribunal Apelaciones o Supremo", "group": "legal_pr", "frequency": "Apelaciones / revisión certiorari", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_mocion_medidas_cautelares", "label": "Moción de medidas cautelares / gravámenes", "group": "legal_pr", "frequency": "Cautelares / ejecutivos", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_escrito_incidental_nrcp", "label": "Escrito incidental — moción y oposiciones (RCPR)", "group": "legal_pr", "frequency": "Según etapa proceso", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_contrato_arrendamiento", "label": "Contrato de arrendamiento (habitacional o comercial PR)", "group": "legal_pr", "frequency": "Transacciones inmobiliarias", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_compraventa_inmueble", "label": "Contrato compromiso — compraventa de bienes raíces", "group": "legal_pr", "frequency": "Cierre negociaciones", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_poder_notarial", "label": "Poder especial o general (antecedentes notariales)", "group": "legal_pr", "frequency": "Notaría / representación", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_carta_precatoria", "label": "Requerimiento formal / avería pre-demanda (cobranza)", "group": "legal_pr", "frequency": "Cobro / cesión contractual", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_acuerdo_confidencialidad", "label": "Acuerdo de confidencialidad (NDA) — PR", "group": "legal_pr", "frequency": "Negocios / DD", "roles": ["individual", "corporation", "other"]},
    {"key": "pr_memorando_legal_interno", "label": "Memorando de análisis legal para archivo interno", "group": "legal_pr", "frequency": "Asesoría / due diligence", "roles": ["individual", "corporation", "other"]},
]

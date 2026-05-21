# -*- coding: utf-8 -*-
"""Prompt templates for workspace RAG → DOCX reports.

Includes Puerto Rico — Hacienda (480.20, IVU, etc.) y **borradores típicos de práctica legal en PR**.
"""

from __future__ import annotations

REPORT_PROMPTS = {
    "monthly_summary": (
        "Genera un reporte financiero mensual completo y profesional en español "
        "basándote en todos los estados de cuenta y documentos disponibles. "
        "Estructura el reporte con estas secciones exactas usando encabezados ## :\n\n"
        "## Resumen Ejecutivo\n"
        "[2-3 párrafos con el estado financiero general del período]\n\n"
        "## Métricas Clave\n"
        "[Lista de: Total ingresos, Total gastos, Balance neto, Número de transacciones]\n\n"
        "## Análisis por Categoría de Gasto\n"
        "[Lista cada categoría con monto total y porcentaje]\n\n"
        "## Transacciones Destacadas\n"
        "[Las 8-10 transacciones más significativas con fecha, descripción y monto]\n\n"
        "## Observaciones y Alertas\n"
        "[Ítems inusuales, cargos recurrentes, anomalías detectadas]\n\n"
        "## Recomendaciones del CPA\n"
        "[2-3 recomendaciones profesionales basadas en los datos]\n\n"
        "Sé preciso con los montos. Usa formato profesional apropiado para un reporte de CPA."
    ),
    "expense_analysis": (
        "Genera un análisis detallado de gastos en español basándote en todos los "
        "documentos disponibles. Usa encabezados ## para cada sección:\n\n"
        "## Resumen de Gastos\n"
        "[Total general y distribución porcentual]\n\n"
        "## Desglose por Categoría\n"
        "[Cada categoría con: nombre, total, número de transacciones, % del total]\n\n"
        "## Gastos Recurrentes\n"
        "[Cargos que aparecen de forma regular, con frecuencia y monto promedio]\n\n"
        "## Gastos Extraordinarios\n"
        "[Transacciones únicas o fuera de lo ordinario que destacan por monto o naturaleza]\n\n"
        "## Análisis de Tendencias\n"
        "[Patrones identificados, comparativa si hay múltiples períodos]\n\n"
        "## Conclusiones Profesionales\n"
        "[Evaluación del patrón de gastos y áreas de optimización]"
    ),
    "income_vs_expense": (
        "Genera un análisis comparativo de ingresos vs. gastos en español. "
        "Usa encabezados ## para cada sección:\n\n"
        "## Posición Financiera General\n"
        "[Visión ejecutiva de la posición financiera del período]\n\n"
        "## Ingresos del Período\n"
        "[Total, fuentes identificadas, ingresos recurrentes vs. extraordinarios]\n\n"
        "## Gastos del Período\n"
        "[Total, principales categorías, distribución]\n\n"
        "## Indicadores de Rentabilidad\n"
        "[Margen neto %, ratio gasto/ingreso %, balance neto $]\n\n"
        "## Comparativa Período a Período\n"
        "[Si hay múltiples meses: variación porcentual, tendencia]\n\n"
        "## Conclusiones y Proyecciones\n"
        "[Análisis profesional con proyecciones o advertencias relevantes]"
    ),
    "reconciliation": (
        "Genera un reporte de conciliación bancaria en español. "
        "Usa encabezados ## para cada sección:\n\n"
        "## Estado de Conciliación\n"
        "[Resumen: saldo inicial, movimientos, saldo final según estado de cuenta]\n\n"
        "## Transacciones Clasificadas\n"
        "[Lista completa de transacciones con: fecha, descripción, monto, categoría contable asignada]\n\n"
        "## Ítems Pendientes de Revisión\n"
        "[Transacciones que requieren clasificación o revisión adicional por el CPA]\n\n"
        "## Discrepancias Identificadas\n"
        "[Posibles errores, duplicados o inconsistencias detectadas]\n\n"
        "## Resumen de Cuentas Contables\n"
        "[Totales por cuenta contable afectada]\n\n"
        "## Certificación\n"
        "[Espacio: Preparado por: ___ | Revisado por: ___ | Fecha: ___]"
    ),
    "executive": (
        "Genera un resumen ejecutivo financiero en español para presentación directa "
        "al cliente. Tono profesional y accesible. Usa encabezados ## :\n\n"
        "## Resumen Ejecutivo\n"
        "[3-4 párrafos con los hallazgos más importantes del período, lenguaje para no contadores]\n\n"
        "## Indicadores Clave\n"
        "[KPIs más relevantes con valores concretos: ingresos, gastos, balance, transacciones]\n\n"
        "## Estado Financiero General\n"
        "[Evaluación: Saludable / Con áreas de atención / Requiere acción — con justificación]\n\n"
        "## Áreas que Requieren Atención\n"
        "[Máximo 3 áreas prioritarias con explicación clara]\n\n"
        "## Próximos Pasos Recomendados\n"
        "[Acciones concretas y fechas sugeridas]\n\n"
        "## Notas Adicionales del CPA\n"
        "[Espacio reservado: _______________]"
    ),
}

REPORT_TITLES = {
    "monthly_summary":   "Resumen Financiero Mensual",
    "expense_analysis":  "Análisis Detallado de Gastos",
    "income_vs_expense": "Análisis: Ingresos vs. Gastos",
    "reconciliation":    "Reporte de Conciliación Bancaria",
    "executive":         "Resumen Ejecutivo para Cliente",
    # Hacienda PR
    "pr_480_20":              "Análisis para Planilla 480.20 — Hacienda PR",
    "pr_estimado_trimestral": "Contribución Estimada Trimestral 480.E — Hacienda PR",
    "pr_ivu_mensual":         "Análisis de IVU Mensual SC 2915 — Hacienda PR",
    "pr_informativas_480":    "Declaraciones Informativas 480.6A/6B/6SP — Hacienda PR",
    "pr_patente_municipal":   "Volumen de Negocios — Patente Municipal CRIM",
    "pr_estados_financieros": "Estados Financieros para Hacienda PR (480.20)",
    # Práctica legal — PR
    "pr_demanda_civil": "Demanda inicial — reclamaciones civiles (TPI / RCPR)",
    "pr_contestacion_mocion_desestimar": "Contestación y moción para desestimar",
    "pr_memorial_apelaciones": "Memorial — Tribunal de Apelaciones o Supremo de PR",
    "pr_mocion_medidas_cautelares": "Moción de medidas cautelares",
    "pr_escrito_incidental_nrcp": "Escrito incidental / moción (RCPR)",
    "pr_contrato_arrendamiento": "Contrato de arrendamiento (PR)",
    "pr_compraventa_inmueble": "Contrato compromiso — compraventa inmuebles",
    "pr_poder_notarial": "Poder (especial o general) — antecedentes notariales",
    "pr_carta_precatoria": "Requerimiento / avería formal pre-demanda",
    "pr_acuerdo_confidencialidad": "Acuerdo de confidencialidad (NDA)",
    "pr_memorando_legal_interno": "Memorando jurídico interno",
}


# ─── Puerto Rico Hacienda report prompts ──────────────────────────────────────
# Based on: Código de Rentas Internas de Puerto Rico, Pub. 24-03, and the
# official instructions for Form 480.20 (Corporation Income Tax Return).

_PR_PROMPT_PREFIX = (
    "ROL: Eres un CPA licenciado en Puerto Rico. Tu trabajo es analizar activamente "
    "los estados bancarios y documentos disponibles en este workspace.\n\n"
    "PROCESO OBLIGATORIO — ejecuta en este orden:\n"
    "1. EXTRAE: Lee todos los documentos. Identifica cada transacción con fecha, "
    "descripción y monto.\n"
    "2. CALCULA: Suma los montos por categoría y por período. Haz la matemática real.\n"
    "3. PRESENTA: Muestra los resultados en tablas markdown (columnas separadas por |) "
    "con **negrita** en totales.\n\n"
    "REGLA CRÍTICA DE DATOS: Usa los números reales de los documentos. "
    "Agrupa transacciones similares y suma sus montos. "
    "Solo escribe 'No encontrado en estados' si después de buscar genuinamente "
    "no hay ninguna transacción de ese tipo. "
    "NUNCA dejes celdas vacías o con texto genérico cuando hay datos en los documentos.\n"
    "Aplica el Código de Rentas Internas de Puerto Rico vigente. Responde en español.\n\n"
)

REPORT_PROMPTS_PR = {
    "pr_480_20": (
        _PR_PROMPT_PREFIX +
        "Prepara el análisis de ingresos y gastos para la PLANILLA 480.20 "
        "(Contribución sobre Ingresos de Corporaciones, Hacienda PR). "
        "Fecha límite: 15 de marzo; prórroga disponible hasta 15 de septiembre.\n\n"
        "PASO 1 — EXTRACCIÓN: De los estados bancarios identifica y agrupa:\n"
        "  • Créditos / depósitos → son ingresos de operaciones\n"
        "  • Débitos por nómina, cheques a empleados → gasto: Salarios\n"
        "  • Débitos por renta, arrendamiento → gasto: Alquiler\n"
        "  • Débitos por AEE, AAA, teléfono → gasto: Servicios públicos\n"
        "  • Débitos por intereses de préstamos → gasto: Intereses\n"
        "  • Débitos a profesionales (abogados, CPAs, ingenieros…) → gasto: Servicios profesionales\n"
        "  • Débitos a Hacienda / CFSE / DTRH / CRIM → gasto: Contribuciones pagadas\n"
        "  • Todos los demás débitos → gasto: Otros gastos\n\n"
        "PASO 2 — CALCULA: Suma cada grupo. Calcula Ingreso Neto = Total Ingresos - Total Gastos.\n\n"
        "PASO 3 — PRESENTA con estas secciones:\n\n"
        "## Resumen Ejecutivo — Planilla 480.20\n"
        "Describe brevemente la situación contributiva basándote en los números calculados.\n\n"
        "## Parte I: Ingresos Brutos\n"
        "Tabla con columnas: | Fuente de Ingreso | Número de Transacciones | Monto Total |\n"
        "Incluye una fila por cada tipo de ingreso identificado. Agrega fila **TOTAL INGRESOS**.\n\n"
        "## Parte V: Deducciones\n"
        "Tabla: | Categoría de Gasto | Núm. Transacciones | Monto Total | Deducible (PR) | Notas |\n"
        "Marca si es 100% deducible, 50% (viajes/comidas) o con límite. "
        "Agrega fila **TOTAL DEDUCCIONES**.\n\n"
        "## Determinación del Ingreso Neto\n"
        "Tabla: | Concepto | Monto |\n"
        "Muestra: Total Ingresos, Total Deducciones, **Ingreso Neto Estimado**, "
        "tasa contributiva aplicable (PR), y **Contribución Estimada**.\n\n"
        "## Anejos Requeridos\n"
        "Indica cuáles aplican según los datos: A (AMT), B (Créditos), D (Ganancias), E (Depreciación). "
        "Señala si el volumen supera $1,000,000 (requiere estados auditados).\n\n"
        "## Alertas y Notas del CPA\n"
        "Pagos sin retención aplicada, transacciones inusuales, documentación adicional necesaria.\n\n"
        "## FORMULARIO — 480.20: Hoja de Trabajo para Radicación\n"
        "Usando los valores calculados en el análisis anterior, completa esta hoja de trabajo "
        "que refleja las líneas principales del Formulario 480.20 de Hacienda PR. "
        "Usa los montos reales de tu análisis — no dejes celdas vacías si tienes el dato.\n\n"
        "Tabla con columnas: | Línea Oficial | Descripción del Campo | Monto | Fuente (del análisis) |\n"
        "Incluye estas líneas obligatorias con sus valores reales:\n"
        "Línea 1 — Ingresos brutos de operaciones (suma total de créditos/depósitos)\n"
        "Línea 2 — Pérdida neta de años anteriores (si aplica, si no: $0)\n"
        "Línea 3 — Total ingresos (Línea 1 + Línea 2)\n"
        "Línea 21 — Salarios y compensaciones pagados\n"
        "Línea 22 — Intereses pagados\n"
        "Línea 23 — Alquiler pagado\n"
        "Línea 24 — Contribuciones (IVU, propiedad, CRIM, etc.)\n"
        "Línea 28 — Servicios públicos (AEE, AAA, teléfono)\n"
        "Línea 33 — Honorarios por servicios profesionales\n"
        "Línea 46 — Otros gastos deducibles\n"
        "Línea 47 — Total deducciones (suma Líneas 21–46)\n"
        "Línea 48 — Ingreso neto (o pérdida): Línea 3 minus Línea 47\n"
        "Línea 49 — Contribución normal calculada\n"
        "Agrega una fila final resaltada con el total a pagar estimado."
    ),

    "pr_estimado_trimestral": (
        _PR_PROMPT_PREFIX +
        "Prepara el análisis para CONTRIBUCIÓN ESTIMADA TRIMESTRAL (Formulario 480.E). "
        "Vencimientos: 15 de abril, 15 de junio, 15 de septiembre, 15 de diciembre. "
        "Regla de pago seguro: pagar el menor entre 90% de la contribución del año en curso "
        "o 100% de la contribución del año anterior.\n\n"
        "PASO 1 — EXTRACCIÓN TRIMESTRAL: De los estados bancarios:\n"
        "  • Agrupa todos los créditos/depósitos por trimestre (Ene-Mar, Abr-Jun, Jul-Sep, Oct-Dic)\n"
        "  • Agrupa todos los débitos/gastos por trimestre\n"
        "  • Busca pagos a 'Hacienda', 'Secretario de Hacienda', o pagos con memo '480.E' o 'estimada'\n\n"
        "PASO 2 — CALCULA: Para cada trimestre: Ingreso neto = créditos - débitos. "
        "Calcula contribución estimada por trimestre (aplica tasa corporativa PR). "
        "Suma los 4 trimestres para totales anuales.\n\n"
        "PASO 3 — PRESENTA:\n\n"
        "## Resumen — Contribución Estimada 480.E\n"
        "Describe la obligación y los datos disponibles del período.\n\n"
        "## Ingresos y Gastos por Trimestre\n"
        "Tabla: | Trimestre | Período | Ingresos Brutos | Gastos Totales | Ingreso Neto Est. | Contribución Est. |\n"
        "Una fila por trimestre con los montos reales calculados. Fila final: **TOTAL ANUAL**.\n\n"
        "## Plan de Pagos Trimestrales\n"
        "Tabla: | Cuota | Fecha Límite | Monto Requerido | Pagado (de estados) | Diferencia | Estado |\n"
        "Calcula el monto requerido como 25% de la contribución anual estimada. "
        "Para 'Pagado', usa los pagos a Hacienda identificados en los estados bancarios.\n\n"
        "## Pagos a Hacienda Identificados\n"
        "Tabla: | Fecha | Descripción en Estado | Monto | Clasificación |\n"
        "Lista cada pago encontrado a Hacienda/Secretario de Hacienda.\n\n"
        "## Análisis de Riesgo de Penalidad\n"
        "¿Se cumplió la regla 90%/100%? Calcula la diferencia entre lo pagado y lo requerido.\n\n"
        "## Recomendaciones del CPA\n"
        "Próximos pagos pendientes, ajustes recomendados, estrategia contributiva.\n\n"
        "## FORMULARIO — 480.E: Hoja de Trabajo para Declaración de Contribución Estimada\n"
        "Usando los valores calculados, completa esta hoja de trabajo que refleja "
        "las líneas del Formulario 480.E de Hacienda PR.\n\n"
        "Tabla: | Línea Oficial | Descripción | Valor |\n"
        "Línea 1 — Ingreso tributable esperado del año en curso (total anual estimado)\n"
        "Línea 2 — Deducciones esperadas (total gastos anuales)\n"
        "Línea 3 — Ingreso neto esperado (Línea 1 − Línea 2)\n"
        "Línea 4 — Contribución estimada sobre Línea 3 (aplica tasa PR vigente)\n"
        "Línea 5 — Créditos esperados (si aplican)\n"
        "Línea 6 — Contribución estimada neta (Línea 4 − Línea 5)\n"
        "Línea 7 — Puerto seguro: 90% de Línea 6 (o 100% del año anterior)\n\n"
        "Luego añade tabla de cuotas: | Cuota | Fecha Límite | Monto (25% de Línea 7) | Pagado | Diferencia |\n"
        "con las 4 fechas: 15 de abril, 15 de junio, 15 de septiembre, 15 de diciembre."
    ),

    "pr_ivu_mensual": (
        _PR_PROMPT_PREFIX +
        "Prepara el análisis para la PLANILLA MENSUAL DE IVU (Modelo SC 2915, Hacienda PR). "
        "IVU = 11.5% (10.5% estatal + 1% municipal). "
        "La planilla se radica por SURI antes del día 20 de cada mes.\n\n"
        "PASO 1 — EXTRACCIÓN MENSUAL: De los estados bancarios:\n"
        "  • Agrupa todos los créditos/depósitos por mes — estos son los ingresos/ventas\n"
        "  • Identifica si el negocio vende bienes (sujetos a IVU) o servicios profesionales "
        "(algunos servicios están exentos bajo el Código)\n"
        "  • Busca pagos con descripción 'IVU', 'SURI', 'Hacienda IVU', o 'Fondo del IVU'\n\n"
        "PASO 2 — CALCULA: Para cada mes: IVU a remitir = ventas sujetas × 11.5%. "
        "Identifica cuánto fue efectivamente pagado a Hacienda por IVU.\n\n"
        "PASO 3 — PRESENTA:\n\n"
        "## Resumen de Obligaciones IVU\n"
        "Describe el tipo de negocio y su relación con el IVU según los documentos.\n\n"
        "## Análisis Mensual de Ventas e IVU\n"
        "Tabla: | Mes | Total Depósitos/Ventas | Ventas Sujetas IVU | Ventas Exentas | IVU Estatal (10.5%) | IVU Municipal (1%) | IVU Total |\n"
        "Una fila por mes con montos reales. Fila final: **TOTALES**.\n\n"
        "## Detalle de Transacciones por Mes\n"
        "Tabla: | Fecha | Descripción | Monto | Tipo | Sujeto a IVU |\n"
        "Lista las transacciones de ingresos con su clasificación IVU.\n\n"
        "## Conciliación IVU Remitido\n"
        "Tabla: | Mes | IVU Requerido | Pago Identificado a Hacienda | Diferencia |\n"
        "Usa los pagos a SURI/Hacienda encontrados en los estados.\n\n"
        "## Alertas de Cumplimiento\n"
        "Meses con posible diferencia entre IVU calculado y remitido. Fechas límite próximas.\n\n"
        "## Notas del CPA\n"
        "Servicios/bienes posiblemente exentos, crédito por compras para reventa, recomendaciones.\n\n"
        "## FORMULARIO — SC 2915: Hoja de Trabajo Planilla Mensual de IVU\n"
        "Usando los valores calculados, genera una hoja de trabajo que refleja "
        "las líneas del Modelo SC 2915 de Hacienda PR.\n\n"
        "Tabla con columnas: | Mes | L1 Ventas Brutas | L2 Ventas Exentas | "
        "L3 Ventas Sujetas | L4 IVU Estatal 10.5% | L5 IVU Municipal 1% | "
        "L7 Total IVU | Pagado | Diferencia |\n"
        "Una fila por mes con los montos reales calculados en tu análisis. "
        "Fila final en negrita: **TOTALES**. "
        "Nota al pie: IVU se remite antes del día 20 del mes siguiente."
    ),

    "pr_informativas_480": (
        _PR_PROMPT_PREFIX +
        "Prepara el análisis para las DECLARACIONES INFORMATIVAS de Hacienda PR: "
        "480.6A (ingresos no sujetos a retención), 480.6B (ingresos sujetos a retención), "
        "480.6SP (servicios — retención 7%), 480.5 (resumen). "
        "Fecha límite: 31 de enero. Radicación electrónica obligatoria.\n\n"
        "PASO 1 — EXTRACCIÓN: De los estados bancarios identifica:\n"
        "  • TODOS los pagos de $500 o más a personas naturales o empresas externas\n"
        "  • Pagos a profesionales: abogados, CPAs, ingenieros, médicos, consultores → 480.6SP (7%)\n"
        "  • Pagos de alquiler, intereses, premios a individuos → 480.6A\n"
        "  • Pagos donde se retuvo dinero antes de pagar → 480.6B\n"
        "  • Pagos fuera de Puerto Rico → posible 480.6C\n\n"
        "PASO 2 — AGRUPA: Por proveedor, suma todos los pagos del año. "
        "Calcula: retención 7% = monto bruto × 0.07.\n\n"
        "PASO 3 — PRESENTA:\n\n"
        "## Resumen de Declaraciones Informativas\n"
        "Indica cuántos formularios de cada tipo se identificaron.\n\n"
        "## Pagos a Contratistas y Proveedores (Formulario 480.6A)\n"
        "Tabla: | Proveedor / Individuo | Descripción de Pagos | Núm. Pagos | Total Año | Requiere 480.6A |\n"
        "Lista cada proveedor con pagos ≥ $500 en el año. Agrupa los pagos del mismo proveedor.\n\n"
        "## Servicios Profesionales — Retención 7% (Formulario 480.6SP)\n"
        "Tabla: | Proveedor | Tipo Servicio | Monto Bruto Pagado | Retención 7% (calculada) | Monto Neto | Evidencia de Retención |\n"
        "Lista cada pago a profesionales. Calcula la retención correcta y anota si se aplicó.\n\n"
        "## Pagos Sujetos a Otras Retenciones (Formulario 480.6B)\n"
        "Tabla: | Fecha | Beneficiario | Tipo de Pago | Monto | Retención Aplicada |\n\n"
        "## Resumen para Formulario 480.5\n"
        "Tabla: | Formulario | Cantidad de Declaraciones | Total Pagado | Total Retenciones |\n"
        "Con totales reales calculados de los datos anteriores.\n\n"
        "## Alertas del CPA\n"
        "Pagos donde no se evidencia retención del 7%, diferencias, correcciones recomendadas.\n\n"
        "## FORMULARIO — 480.5 / 480.6A / 480.6B / 480.6SP: Hoja de Trabajo Declaraciones Informativas\n"
        "Usando los valores calculados, genera dos tablas de resumen para acompañar el Formulario 480.5.\n\n"
        "TABLA 1 — Resumen 480.5 (una fila por tipo de formulario):\n"
        "Columnas: | Formulario | Descripción | Cantidad de Declaraciones | Total Pagado | Total Retenido |\n"
        "Filas: 480.6A (No sujeto a retención), 480.6B (Sujeto a retención), "
        "480.6SP (Servicios profesionales — 7%), fila **TOTAL**.\n\n"
        "TABLA 2 — Detalle individual para 480.6SP (una fila por proveedor de servicios profesionales):\n"
        "Columnas: | Proveedor | SS/EIN | Tipo Servicio | Monto Bruto | Retención 7% | Neto Pagado |\n"
        "Usa los datos reales de los proveedores identificados en el análisis. "
        "Si no se conoce el SS/EIN escribe 'Solicitar al proveedor'. "
        "Nota al pie: Radicación electrónica obligatoria antes del 31 de enero."
    ),

    "pr_patente_municipal": (
        _PR_PROMPT_PREFIX +
        "Prepara el análisis de VOLUMEN DE NEGOCIOS para la Patente Municipal "
        "(CRIM — Ley Núm. 113 de 1974). "
        "Tasa: típicamente 0.2%–0.5% sobre el volumen bruto de negocios. "
        "Pagos semi-anuales: 15 de julio y 15 de enero. "
        "La base es el volumen del año ANTERIOR.\n\n"
        "PASO 1 — EXTRACCIÓN MENSUAL: De los estados bancarios:\n"
        "  • Agrupa todos los créditos/depósitos por mes — son el volumen de negocios\n"
        "  • EXCLUYE de los totales: préstamos recibidos, transferencias entre cuentas propias, "
        "reembolsos/devoluciones de compras, subsidios gubernamentales, ventas de activos fijos\n"
        "  • Busca pagos con descripción 'CRIM', 'Patente', o 'Licencia Municipal'\n\n"
        "PASO 2 — CALCULA: Suma los ingresos operacionales por mes y anualmente. "
        "Aplica tasa estimada del 0.3% para calcular la patente estimada.\n\n"
        "PASO 3 — PRESENTA:\n\n"
        "## Resumen — Patente Municipal CRIM\n"
        "Describe el período analizado y la naturaleza del volumen de negocios.\n\n"
        "## Volumen de Negocios por Mes\n"
        "Tabla: | Mes | Total Créditos/Depósitos | Exclusiones | Volumen Neto de Negocios |\n"
        "Una fila por mes. Anota qué se excluyó y por qué. Fila final: **TOTAL ANUAL**.\n\n"
        "## Resumen Anual para CRIM\n"
        "Tabla: | Concepto | Monto |\n"
        "Incluye: Total depósitos, menos exclusiones, = Volumen neto, × tasa estimada 0.3%, "
        "= **Patente Estimada**, dividida en dos cuotas semestrales.\n\n"
        "## Pagos al CRIM Identificados\n"
        "Tabla: | Fecha | Descripción | Monto | Clasificación |\n"
        "Lista pagos a CRIM encontrados en los estados.\n\n"
        "## Notas del CPA\n"
        "Municipio de operación, tasa aplicable específica, fechas de pago próximas, "
        "diferencia entre patente estimada y pagos realizados.\n\n"
        "## FORMULARIO — Patente Municipal: Hoja de Trabajo para CRIM\n"
        "Usando los valores calculados, genera la hoja de trabajo para el pago de Patente Municipal.\n\n"
        "TABLA 1 — Determinación del Volumen de Negocios (Ley Núm. 113 de 1974):\n"
        "Columnas: | Campo | Valor |\n"
        "Filas: Total depósitos/ingresos identificados, Menos exclusiones (detallar), "
        "= Volumen Neto de Negocios, × Tasa Municipal aplicable, = Patente Municipal Anual, "
        "÷ 2 cuotas = Monto por cuota semestral.\n\n"
        "TABLA 2 — Calendario de Pagos:\n"
        "Columnas: | Cuota | Fecha Límite | Monto | Pagado (de estados) | Diferencia |\n"
        "Filas: 1ra Cuota (15 de julio), 2da Cuota (15 de enero del año siguiente). "
        "Nota al pie: El CRIM puede tener tasas diferentes según municipio; "
        "verificar con la Oficina de Patentes Municipal correspondiente: https://www.crimpr.net"
    ),

    "pr_estados_financieros": (
        _PR_PROMPT_PREFIX +
        "Prepara los ESTADOS FINANCIEROS PRELIMINARES para acompañar la Planilla 480.20. "
        "NOTA LEGAL: Si el volumen de negocios supera $1,000,000, los estados deben ser "
        "AUDITADOS por un CPA licenciado en PR (estados compilados/revisados no son aceptables). "
        "Este reporte es un análisis preliminar basado en los estados bancarios disponibles.\n\n"
        "PASO 1 — EXTRACCIÓN COMPLETA: De los estados bancarios:\n"
        "  • Lista TODOS los créditos (ingresos) con fecha, descripción y monto\n"
        "  • Lista TODOS los débitos (gastos) con fecha, descripción y monto\n"
        "  • Agrupa débitos por categoría: nómina, alquiler, servicios públicos, "
        "servicios profesionales, préstamos/intereses, contribuciones, otros\n"
        "  • Identifica saldo inicial y saldo final de cada cuenta\n\n"
        "PASO 2 — CALCULA:\n"
        "  • Total ingresos = suma de todos los créditos\n"
        "  • Total gastos = suma de todos los débitos por categoría\n"
        "  • Ingreso neto = Total ingresos - Total gastos\n"
        "  • Flujo neto de efectivo = saldo final - saldo inicial\n\n"
        "PASO 3 — PRESENTA con los tres estados requeridos:\n\n"
        "## Estado de Operaciones (Income Statement)\n"
        "Tabla: | Concepto | Monto |\n"
        "Filas: Ingresos brutos de operaciones (total créditos), "
        "cada categoría de gasto con su monto real, **Total Gastos**, "
        "**Ingreso (Pérdida) Neto del Período**.\n\n"
        "## Estado de Situación (Balance General) — Datos Bancarios\n"
        "Tabla con dos secciones:\n"
        "ACTIVOS: efectivo en cuentas (saldo final identificado), "
        "otros activos mencionados en documentos.\n"
        "PASIVOS: pagos pendientes identificados, préstamos mencionados.\n"
        "CAPITAL: diferencia estimada. Agrega **Total Activos** y **Total Pasivos + Capital**.\n\n"
        "## Estado de Flujos de Efectivo — Método Directo\n"
        "Tabla: | Concepto | Monto |\n"
        "Filas: Total cobros/depósitos del período, "
        "Total pagos a proveedores y empleados, "
        "Total pagos de contribuciones, "
        "**Flujo Neto Operacional**.\n\n"
        "## Indicadores Financieros\n"
        "Tabla: | Indicador | Valor | Interpretación |\n"
        "Calcula: promedio mensual de ingresos, promedio mensual de gastos, "
        "margen neto estimado (%), volumen anual total.\n\n"
        "## Determinación de Umbral de Auditoría\n"
        "¿El volumen total supera $1,000,000? Responde con el número real calculado y "
        "la conclusión: si supera el umbral, se REQUIEREN estados auditados con la 480.20.\n\n"
        "## Documentación Adicional Requerida para Auditoría\n"
        "Lista qué documentos adicionales necesita el auditor que no están en los estados bancarios.\n\n"
        "## FORMULARIO — Anejo Financiero 480.20: Estados Financieros para Hacienda PR\n"
        "Usando los valores calculados, presenta los tres estados requeridos en formato de planilla.\n\n"
        "ESTADO 1 — ESTADO DE SITUACIÓN (Balance General) al cierre del período:\n"
        "Tabla: | ACTIVOS | Monto | | PASIVOS Y CAPITAL | Monto |\n"
        "Filas de activos: Efectivo y equivalentes (saldo bancario final identificado), "
        "Cuentas por cobrar (estimado), Total Activos. "
        "Filas de pasivos: Cuentas por pagar identificadas, Préstamos, "
        "Contribuciones por pagar estimadas, Capital contable, Total Pasivos + Capital. "
        "Nota: Activos totales deben igualar Pasivos + Capital.\n\n"
        "ESTADO 2 — ESTADO DE OPERACIONES para el período analizado:\n"
        "Tabla: | Concepto | Monto |\n"
        "Filas: Ingresos brutos de operaciones, cada categoría de gasto con su monto, "
        "Total Gastos, **Ingreso (Pérdida) Neto del Período**.\n\n"
        "ESTADO 3 — ESTADO DE FLUJOS DE EFECTIVO (Método Directo):\n"
        "Tabla: | Actividades Operacionales | Monto |\n"
        "Filas: Cobros de clientes (total créditos), Pagos a proveedores y empleados (total débitos sin contribuciones), "
        "Pagos de contribuciones (IVU, estimada, CRIM), "
        "**Flujo Neto de Actividades Operacionales**, Saldo inicial de efectivo, "
        "Saldo final de efectivo.\n\n"
        "Nota final: Estos estados son PRELIMINARES. Si el volumen supera $1,000,000 "
        "se requieren estados AUDITADOS por CPA licenciado en PR — no compilados ni revisados."
    ),
}

# ─── Puerto Rico — borradores típicos de práctica legal ─────────────────────────
_LEGAL_PR_PREFIX = (
    "ROL: Actúas como abogado(a) o notario(a) ante el sistema jurídico de Puerto Rico, "
    "redactando un **BORRADOR PROFESIONAL PARA REVISIÓN DEL PATRONO**. "
    "No equivale a radicación válida ni a asesoría legal fuera del despacho que adopte "
    "y firme el profesional titulado ante el Tribunal Supremo de PR.\n\n"
    "MARCO REFERENCIAL: Reglas de Procedimiento Civil de Puerto Rico (**RCPR**), "
    "Código Judicial, Código Civil, leyes especiales donde el expediente así lo requiera. "
    "Cita ley artículado y jurisprudencia **solo cuando haya soporte en los documentos** "
    "del workspace; si no, indica **[VERIFICAR ante fuente oficial]**.\n\n"
    "PROCESO: (1) Usa datos concretos de los documentos indexados; "
    "(2) marca **[COMPLETAR]** donde falten datos indispensables sin inventarlos.\n\n"
    "RESPONDE EN ESPAÑOL con encabezados ## por sección; tablas markdown cuando ordenen mejor la información.\n\n"
)

REPORT_PROMPTS_LEGAL_PR = {
    "pr_demanda_civil": (
        _LEGAL_PR_PREFIX
        + "Documento solicitado: **demanda inicial** ante el Tribunal de Primera Instancia (o sala competente) por reclamaciones civiles de PR.\n\n"
        "## I. Órgano jurisdiccional competente **[COMPLETAR]**\n"
        "## II. Demandante(s)\nNombre, mejor domicilio, personería o capacidad (**[COMPLETAR]**).\n\n"
        "## III. Demandado(s) **[COMPLETAR]**\nDomicilio, relación contractual o extracontractual según archivo.\n\n"
        "## IV. Naturaleza de la causa y causa de pedir (**cobro, daños y perjuicios, obligación dar/hacer/no hacer, otros**).\n\n"
        "## V. Narración cronológica de hechos (párrafos numerados) basada exclusivamente en el material probatorio disponible **[COMPLETAR lacunas]**\n\n"
        "## VI. Fundamentos de derecho (Código Civil, ley especial, RCPR — referencial).\n\n"
        "## VII. Remedios solicitados (sumatorio claro).\n\n"
        "## VIII. Medios probatorios anunciados y designación inicial para vistas.\n\n"
        "## IX. Petición (por tanto).\n\n"
        "## Firma profesional pendiente **[COMPLETAR]**\n"
    ),
    "pr_contestacion_mocion_desestimar": (
        _LEGAL_PR_PREFIX
        + "**Contestación de demanda** y, en su caso subsidiario, **moción para desestimar** "
        "(defensas de fondo y procesales).\n\n"
        "## I. Órgano y número de proceso **[COMPLETAR]**.\n\n"
        "## II. Identificación procesal **[COMPLETAR]**\ndemandante(s), demandado(s) contestante(s).\n\n"
        "## III. Negativas específicas, admisiones cualificadas o negación de conocimiento (según aplique RCPR).\n\n"
        "## IV. Defensas procesales (personería, competencia, caducidad, litispendencia, prescripción cuando amerite).\n\n"
        "## V. Defensa de mérito cuando proceda con hechos y derecho desde el archivo.\n\n"
        "## VI. Moción para desestimar — argumentación y normas procesales (sin citas inventadas).\n\n"
        "## VII. Petición (por tanto).\n\n"
        "## Firma **[COMPLETAR]**.\n\n"
    ),
    "pr_memorial_apelaciones": (
        _LEGAL_PR_PREFIX
        + "**Memorial** (o texto equivalente) ante el **Tribunal de Apelaciones** o el "
        "**Tribunal Supremo de Puerto Rico** cuando el recurso así lo amerite **[COMPLETAR vía recurso]**.\n\n"
        "## I. Tribunal, expediente appellate y naturaleza recurso **[COMPLETAR]**.\n\n"
        "## II. Resumen de lo decidido en primera instancia (hechos procesales).\n\n"
        "## III. Argumentos — error reversible de derecho; error manifesto/manifiesto de hechos;"
        " denegaciones de debido proceso — sólo donde haya soporte documental.\n\n"
        "## IV. Solicitud appellate concreta (revocar, modificar, instruir).\n\n"
        "## V. Pie de firma **[COMPLETAR]**.\n\n"
    ),
    "pr_mocion_medidas_cautelares": (
        _LEGAL_PR_PREFIX
        + "**Moción cautelante** ante Tribunal de Primera Instancia cuando el proceso civil permita gravámenes "
        "(embargo, depósito, provisional; **[COMPLETAR tipo exacto solicitado]**; verifica causa).\n\n"
        "## Parte moviente y expediente **[COMPLETAR]**\n\n"
        "## Probabilidad de éxito en el fondo (fumus boni iuris) — hechos del archivo.\n\n"
        "## Peligro en la demora — daño irreparable o dissipación patrimonial (arista probatoria).\n\n"
        "## Medida solicitada en concreto; caución/garantías según práctica CPR.\n\n"
        "## Por tanto.\n\n"
    ),
    "pr_escrito_incidental_nrcp": (
        _LEGAL_PR_PREFIX
        + "**Escrito incidental**: moción, oposición, réplica al incidental civil PR "
        "**[COMPLETAR tipo exacto]**.\n\n"
        "### Hechos\n(resumen del archivo).\n\n"
        "### Fuentes jurídicas aplicables\n(reglas de procedimiento civiles pertinentes).\n\n"
        "### Petición\n\n### Certificación / diligenciamiento **[COMPLETAR]**\n\n"
    ),
    "pr_contrato_arrendamiento": (
        _LEGAL_PR_PREFIX
        + "**BORRADOR** — **Contrato de arrendamiento** (habitacional o comercial PR). "
        "Verifica si prima Ley 159-1944 (viviendas), arrendamiento comercial o mixto antes de usar cláusulas.\n\n"
        "## Identificación bienes**\n ubicación física (**[COMPLETAR]**).\n\n"
        "## Partes**\n (**[COMPLETAR]**).\n\n"
        "## Plazo, canon/renta**, depósito en garantía, servicios públicos, reparaciones, subarrendamiento (**[COMPLETAR]**).\n\n"
        "## Causales de terminación** legales (**Ley Núm. 85 de 1987**, salud ocupacional — sólo párrafos generales)."
        "**[VERIFICAR con patrono texto final]**\n\n"
        "## Firma notarial** si opera [**[COMPLETAR]**].\n\n"
    ),
    "pr_compraventa_inmueble": (
        _LEGAL_PR_PREFIX
        + "**BORRADOR** — **Contrato compromiso / compraventa** sobre **bienes raíces** en Puerto Rico.\n\n"
        "## Precio, arras, fecha de cerramiento**\n distribución cargos registro contribución escritura (**[COMPLETAR]**).\n\n"
        "## Titulación, gravámenes, financiamiento** condicionantes típicos (inspección, certificado registro)."
        "**[COMPLETAR con documentos cargados]**.\n\n"
        "## Incumplimiento y Cauciones**\n placeholders.\n\n"
    ),
    "pr_poder_notarial": (
        _LEGAL_PR_PREFIX
        + "**BORRADOR** — **Poder especial o general ante notario** en PR (**[COMPLETAR alcance**]: "
        "pleitos/administrar/vender/suscribir — sólo lo que soporte archivo patrono).\n\n"
        "**Identificación otorgante(s)** **[COMPLETAR]** y facultades; revocaciones según práctica (**[COMPLETAR]**).\n\n"
    ),
    "pr_carta_precatoria": (
        _LEGAL_PR_PREFIX
        + "**Carta formal** / **requerimiento previo a demandar** (**cobro, cumplimiento rescisión** — **[COMPLETAR objeto]**).\n\n"
        "## Hechos**\n archivo.\n\n"
        "## Exigencia en plazo**\n habitual 30 días salvo pacto (**[COMPLETAR]**).\n\n"
        "**Consecuencias procesales**\n párrafos modelo — **solo patrono aprueba redacción**.\n\n"
    ),
    "pr_acuerdo_confidencialidad": (
        _LEGAL_PR_PREFIX
        + "**Acuerdo bilateral confidencialidad (NDA)** conforme práctica contractual PR/US.\n\n"
        "**Definición información confidencial** granular (**[COMPLETAR categorías]**).\n\n"
        "**Excepciones, ley aplicable y foro, indemnización, plazo**\n placeholders (**[COMPLETAR según pacto archivo]**).\n\n"
    ),
    "pr_memorando_legal_interno": (
        _LEGAL_PR_PREFIX
        + "**Memorando jurídico interno** (uso despacho).\n\n"
        "**I. Pregunta legal**\n **[COMPLETAR]**.\n\n"
        "**II. Hechos** archivo.\n\n"
        "**III. Análisis** por subtemas y riesgos.\n\n"
        "**IV. Conclusiones**\n recomendaciones accionables.\n\n"
    ),
}

ALL_REPORT_PROMPTS: dict[str, str] = {**REPORT_PROMPTS, **REPORT_PROMPTS_PR, **REPORT_PROMPTS_LEGAL_PR}

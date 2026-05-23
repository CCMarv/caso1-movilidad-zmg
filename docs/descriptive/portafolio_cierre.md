# Portafolio de Cierre — Caso 1 ZMG

**Fecha de cierre:** 2026-05-22 · **Gate 7 firmado**
**Gran Idea:** C3 — cluster congestivo + cartera SIGA (5 paquetes).
**Eje PIMUS:** Eficiente + Resiliente. **Audiencia:** IMEPLAN/SETRAN.

## 1. Entregable principal

| # | Artefacto | Ubicación | Tamaño | Estado |
|---|---|---|---|---|
| 1 | Reporte técnico-narrativo (8 capítulos, Knaflic 3 actos) | [`docs/descriptive/reporte_final/`](reporte_final/) | 8 .md | ✅ |
| 2 | Dashboard Power BI (3 páginas) | [`powerbi/Caso1.pbip`](../powerbi/) + `.pbix` (construcción manual del usuario sobre los 3 `.md` de página) | 3 páginas | 🔧 construcción manual del `.pbix` en curso |
| 2-bis | Dashboard HTML standalone (alternativa, mismas 3 páginas) | [`dashboard/dashboard_movilidad_zmg.html`](dashboard/) (regenerado por `scripts/export_dashboard_data.py`) | 1 archivo | ✅ datos conectados a parquet |
| 3 | README operativo | [`README.md`](../README.md) | 1 archivo | ✅ |
| 4 | Codebook (Munzner, post-F4) | [`docs/descriptive/codebook.md`](codebook.md) | 1 archivo | ✅ |
| 5 | Datasheet (Gebru et al., §1-§13) | [`docs/descriptive/datasheet.md`](datasheet.md) | 1 archivo | ✅ |

## 2. Evidencia analítica reproducible

| Artefacto | Ubicación |
|---|---|
| EDA con lente PIMUS (3 candidatos, C3 elegido en Gate 2) | [`outputs/eda_hallazgos_pimus.md`](../outputs/eda_hallazgos_pimus.md) |
| Notebook regenerable | [`notebooks/03_eda_pimus.ipynb`](../notebooks/03_eda_pimus.ipynb) (rebuild: `python scripts/_build_eda_notebook.py`) |
| 7 figuras EDA | [`outputs/figuras_eda/`](../outputs/figuras_eda/) |
| 8 tablas KPI + `eda_pimus_stats.json` | [`outputs/tablas_kpi/`](../outputs/tablas_kpi/) |
| Validación DAX ↔ Python (30/30 PASS) | [`outputs/tablas_kpi/validacion_dax_vs_python.md`](../outputs/tablas_kpi/validacion_dax_vs_python.md) |
| Reporte de patches geoespaciales (F2.5) | [`outputs/geo_patch_report.md`](../outputs/geo_patch_report.md) |
| Auditoría de anomalías | [`docs/anomaly_report.md`](anomaly_report.md) |
| Verificación de reproducibilidad (22/22 MATCH) | [`outputs/reproducibility_check.md`](../outputs/reproducibility_check.md) |

## 3. Trazabilidad metodológica y de fuentes externas

| Artefacto | Ubicación |
|---|---|
| Bitácora consolidada de fases F1-F7 (gates, decisiones) | [`docs/planeacion/STATE.md`](planeacion/STATE.md) |
| Fichas de fase F1-F7 + Gate 2 | [`docs/planeacion/fases/`](planeacion/fases/) |
| Tabla de revalidación de artefactos | [`docs/planeacion/revalidacion_artefactos.md`](planeacion/revalidacion_artefactos.md) |
| Auditoría metodológica integradora | [`docs/planeacion/Audit_Plan.md`](planeacion/Audit_Plan.md) |
| Guía pedagógica (Knaflic, Munzner, Tufte) | [`docs/planeacion/Guia_Pedagogica.md`](planeacion/Guia_Pedagogica.md) |
| Log de extractos NotebookLM (PIMUS/PACmetro/AMIM) | [`docs/planeacion/notebooklm_log.md`](planeacion/notebooklm_log.md) |
| Codebook DAX activo (7 medidas) | [`powerbi/dax_codebook.md`](../powerbi/dax_codebook.md) |
| Medidas DAX archivadas (16 medidas, justificación) | [`powerbi/dax_archivadas.md`](../powerbi/dax_archivadas.md) |
| Diseño Página 1 — Setup | [`powerbi/pagina_1_diagnostico_zmg.md`](../powerbi/pagina_1_diagnostico_zmg.md) |
| Diseño Página 2 — Conflict | [`powerbi/pagina_2_patrones_operativos.md`](../powerbi/pagina_2_patrones_operativos.md) |
| Diseño Página 3 — Resolution | [`powerbi/pagina_3_recomendacion.md`](../powerbi/pagina_3_recomendacion.md) |
| Paleta funcional + foco preatencional | [`powerbi/anotaciones_preatencionales.md`](../powerbi/anotaciones_preatencionales.md) |
| Checklist Data-Ink / Lie Factor (Gate 6) | [`powerbi/checklist_data_ink_lie_factor.md`](../powerbi/checklist_data_ink_lie_factor.md) |

## 4. Datos y pipeline

| Artefacto | Ubicación |
|---|---|
| Dataset crudo (inmutable) | [`data/raw/dataset_vialidad_guadalajara 26A.xlsx`](../data/raw/) |
| Parquets curados | [`data/curated/`](../data/curated/) — `fct_incidentes`, `dim_tiempo`, `dim_zona` |
| Cache OSM (red vial + hidrografía) | [`data/geo/`](../data/geo/) |
| Patches manuales de coordenadas | [`data/patches/coord_patches.csv`](../data/patches/) |
| Pipeline de wrangling | [`src/clean.py`](../src/clean.py) + [`scripts/run_wrangling.py`](../scripts/run_wrangling.py) |
| Módulo geo-patch F2.5 | [`src/geo_patch.py`](../src/geo_patch.py) |
| Generador de figuras EDA | [`scripts/run_eda_pimus.py`](../scripts/run_eda_pimus.py) |
| Export Power BI inputs | [`scripts/export_powerbi_inputs.py`](../scripts/export_powerbi_inputs.py) |
| Verificador de reproducibilidad | [`scripts/_reproducibility_check.py`](../scripts/_reproducibility_check.py) |

## 5. Archivo histórico (no entregable)

[`docs/_archivo_pre_c3/`](_archivo_pre_c3/) — reportes y artefactos previos al Gate 2 que sostenían la Gran Idea monolítica de sincronización semafórica. Preservados para trazabilidad del camino refutado. **No citables como entregable activo.**

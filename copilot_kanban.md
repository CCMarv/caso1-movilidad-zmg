# Guía estricta de ejecución para Copilot

Este documento convierte el plan del proyecto en un tablero operativo estricto. Cada tarjeta tiene identificador, tipo de tarea, dependencias, entregable y criterio de salida. El objetivo es habilitar coordinación colaborativa desde el inicio, sin ambigüedad sobre qué puede ejecutarse en paralelo y qué está bloqueado.

## Tabla de control de estado

Estado real actual de cada tarjeta según los artefactos presentes en el repositorio al momento de esta revisión.

| Fase | ID | Estado actual | Evidencia real |
|---|---|---|---|
| 1 | F1-01 | Completada | `docs/f1-01_tabla_atributos_munzner.md` existe y contiene la tabla validada. |
| 1 | F1-02 | Completada | `plan.md` ya documenta las acciones de consulta Identify / Compare / Summarize. |
| 1 | F1-03 | Completada | `plan.md` ya incluye la Big Idea y la audiencia primaria. |
| 2 | F2-01 | Completada | La estructura base del proyecto existe: `data/`, `notebooks/`, `src/`, `docs/`, `outputs/`, `powerbi/`, `scripts/`. |
| 2 | F2-02 | Completada | `data/curated/` ya contiene `fct_incidentes.parquet`, `dim_tiempo.parquet` y `dim_zona.parquet` materializados desde `src/clean.py`. |
| 2 | F2-03 | Completada | `src/kpi.py` ya implementa helpers de KPI (`kpi_por_zona`, `kpi_hora_clima`, `kpi_zona_tipo`). |
| 2 | F2-04 | Completada | `scripts/run_wrangling.py` ejecuta la materialización y `notebooks/01_wrangling.ipynb` ya contiene celdas de wrangling y verificación de salidas. |
| 2 | F2-05 | Completada | `docs/codebook.md` documenta variables canónicas, dominios y reglas de validación del dataset curado. |
| 2 | F2-06 | Completada | `docs/datasheet.md` ya contextualiza motivación, preprocesamiento, sesgos y limitaciones del dataset. |
| 3 | F3-01 | Completada | `notebooks/02_eda.ipynb` ya existe con pipeline EDA y evidencia de outputs en celdas. |
| 3 | F3-02 | Completada | `outputs/figuras_eda/` ya contiene `01_hist_hora.png`, `02_kde_severidad.png`, `03_clima_falla.png` y `04_heatmap_zona_hora.png`. |
| 3 | F3-03 | Completada | `outputs/tablas_kpi/` ya contiene `puntos_criticos_semaforos.csv` y `asociacion_clima.csv` exportados desde EDA. |
| 3 | F3-04 | Completada | `docs/anomaly_report.md` ya registra reglas, hallazgos y trazabilidad de limpieza para la corrida EDA. |
| 4 | F4-01 | Pendiente | `powerbi/README_PBIP.md` documenta el flujo oficial Save As Project; pendiente que el ejecutor materialice `Caso1.pbip` desde Power BI Desktop con los CSV de `powerbi/inputs/`. Esqueleto previo (commits c98d587/51a2823/6dad468) fue removido por violar el esquema PBIP de Microsoft. |
| 4 | F4-02 | Completada | `powerbi/relaciones_modelo.md` define relaciones 1:N, dirección de filtro y validaciones. |
| 4 | F4-03 | Completada | `powerbi/dax_medidas.html` ya incluye medidas DAX del bloque 1 y 2 (recuadros con botón Copiar). |
| 4 | F4-04 | Completada | `powerbi/dax_medidas.html` ya incluye medidas DAX del bloque 3, 4 y 5 (recuadros con botón Copiar). |
| 4 | F4-05 | Completada | `powerbi/dax_medidas.html` ya incluye medidas DAX del bloque 6 y 7 (recuadros con botón Copiar). |
| 4 | F4-06 | En progreso | `powerbi/pagina_1_diagnostico_zmg.md` define el diseño; pendiente implementación visual en `.pbix`. |
| 4 | F4-07 | En progreso | `powerbi/pagina_2_patrones_operativos.md` define el diseño; pendiente implementación visual en `.pbix`. |
| 4 | F4-08 | En progreso | `powerbi/pagina_3_recomendacion.md` define el diseño; pendiente implementación visual en `.pbix`. |
| 4 | F4-09 | Completada | `powerbi/checklist_data_ink_lie_factor.md` registra checklist de auditoría visual y de sesgo. |
| 5 | F5-01 | Completada | `data/geo/zmg_municipios.geojson` fue generado y versionado como capa geográfica para la ZMG del caso. |
| 5 | F5-02 | Completada | `scripts/run_geo.py` exporta `outputs/figuras_eda/05_mapa_zmg.png` con capa geográfica y puntos de incidentes. |
| 5 | F5-03 | En progreso | `powerbi/visual_geo_interactivo.md` define integración coropleta + puntos; pendiente implementación en `.pbix`. |
| 6 | F6-01 | Completada | `docs/reporte_final/` ya contiene la estructura `00` a `07` del reporte técnico-narrativo. |
| 6 | F6-02 | En progreso | `powerbi/anotaciones_preatencionales.md` ya define las anotaciones; pendiente aplicarlas en el `.pbix`. |
| 6 | F6-03 | Completada | `docs/checklist_cierre_12_criterios.md` audita 12 criterios y documenta explícitamente pendientes manuales. |
| 6 | F6-04 | Completada | `requirements.txt` existe y fija las dependencias principales del flujo. |

## Convención estricta

### Tipos de tarea

- **ANÁLISIS**: definición conceptual, redacción, validación teórica, decisión de diseño.
- **PROGRAMACIÓN**: creación o modificación de archivos, notebooks, scripts, modelos o visuales.
- **VALIDACIÓN**: ejecución, comprobación de salidas, auditoría de consistencia, control de calidad.
- **COORDINACIÓN**: preparación del mapa de dependencias, orden de arranque, revisión de bloqueos.

### Formato de tarjeta

Cada tarjeta se documenta así:

- **ID**: `F1-01`, `F2-03`, etc.
- **Tipo**: una de las cuatro categorías anteriores.
- **Depende de**: lista corta de IDs previos.
- **Entregable**: archivo, notebook, figura, tabla o documento esperado.
- **Criterio de salida**: condición mínima para considerar cerrada la tarjeta.

### Regla operativa

1. Primero se fija el mapa de dependencias.
2. Luego se abren las tarjetas sin bloqueo.
3. Las tarjetas de validación cierran cada bloque antes de pasar a la siguiente cadena.
4. Ninguna tarjeta de programación debe empezar sin depender de una decisión o insumo definido.

## Mapa global de cadenas

### Cadena A: conceptualización y narrativa

`F1-01` → `F1-02` → `F1-03` → `F2-05` → `F2-06` → `F6-01`

### Cadena B: datos y KPIs

`F2-01` → `F2-02` → `F2-03` → `F2-04` → `F3-03`

### Cadena C: exploración y evidencia

`F2-04` → `F3-01` → `F3-02` → `F3-03` → `F3-04`

### Cadena D: dashboard Power BI

`F2-04` → `F4-01` → `F4-02` → `F4-03` → `F4-04` → `F4-05` → `F4-06` → `F4-07` → `F4-08` → `F4-09`

### Cadena E: geografía

`F5-01` → `F5-02` → `F5-03` → `F4-06` → `F4-07`

### Cadena F: cierre reproducible

`F6-01` → `F6-02` → `F6-03` → `F6-04`

## 🔵 FASE 1 — Conceptualización

### F1-01 · Revisar y validar la abstracción de atributos (tabla Munzner)
- **Tipo**: ANÁLISIS
- **Depende de**: ninguna
- **Entregable**: tabla de atributos validada
- **Criterio de salida**: cada atributo queda clasificado una sola vez y sin contradicciones.

### F1-02 · Documentar las acciones de consulta (Identify / Compare / Summarize)
- **Tipo**: ANÁLISIS
- **Depende de**: F1-01
- **Entregable**: mapeo pregunta-acción-evidencia
- **Criterio de salida**: cada acción de consulta tiene un propósito claro y un uso visual asociado.

### F1-03 · Redactar la Gran Idea (Big Idea) y definir audiencia primaria
- **Tipo**: ANÁLISIS
- **Depende de**: F1-01, F1-02
- **Entregable**: Big Idea final y audiencia primaria definida
- **Criterio de salida**: el proyecto tiene una sola tesis operativa y una audiencia principal sin ambigüedad.

## 🟡 FASE 2 — Preparación de datos

### F2-01 · Crear estructura de carpetas del proyecto
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F1-03
- **Entregable**: árbol de carpetas `caso1_movilidad_zmg/`
- **Criterio de salida**: existen rutas separadas para crudo, curado, notebooks, src, docs, outputs y Power BI.
- **Estado**: COMPLETADO

### F2-02 · Implementar `src/clean.py` — pipeline de wrangling
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F2-01
- **Entregable**: script de limpieza y materialización curada
- **Criterio de salida**: se genera la tabla de hechos y el esquema estrella curado.
- **Estado**: COMPLETADO

### F2-03 · Implementar `src/kpi.py` — cálculo de KPIs
- **Tipo**: VALIDACIÓN
### F2-05 · Redactar `docs/codebook.md`
- **Tipo**: ANÁLISIS
- **Depende de**: F2-02
- **Entregable**: codebook completo
- **Criterio de salida**: cada variable del dataset curado está documentada con dominio y validación.

### F2-06 · Redactar `docs/datasheet.md`
- **Tipo**: ANÁLISIS
- **Depende de**: F1-03, F2-02
- **Entregable**: datasheet con sesgos y limitaciones
- **Criterio de salida**: el dataset queda contextualizado y sus límites quedan explícitos.

## 🟠 FASE 3 — EDA

### F3-01 · Ejecutar notebook `02_eda.ipynb` — distribuciones y heatmaps
- **Tipo**: VALIDACIÓN
- **Depende de**: F2-04
- **Entregable**: notebook de EDA ejecutado
- **Criterio de salida**: el análisis exploratorio produce hallazgos consistentes y útiles.

### F3-02 · Generar los 4 gráficos EDA
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F3-01
- **Entregable**: `hist_hora`, `kde_severidad`, `clima_falla`, `heatmap`
- **Criterio de salida**: las figuras están exportadas y listas para evidencia interna.

### F3-03 · Exportar tablas KPI a CSV
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F2-03, F3-01
- **Entregable**: CSV de `puntos_criticos` y `asociacion_clima`
- **Criterio de salida**: las tablas derivadas quedan listas para geografía y narrativa.

### F3-04 · Redactar `docs/anomaly_report.md`
- **Tipo**: ANÁLISIS
- **Depende de**: F3-01
- **Entregable**: reporte de anomalías
- **Criterio de salida**: toda exclusión o corrección queda justificada con trazabilidad.

## 🔴 FASE 4 — Dashboard Power BI

### F4-01 · Importar parquet curados a Power BI y construir modelo estrella
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F2-04, F2-05
- **Entregable**: modelo importado
- **Criterio de salida**: Power BI consume solo datos curados.

### F4-02 · Crear todas las relaciones 1:N en el modelo de datos
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F4-01
- **Entregable**: relaciones configuradas
- **Criterio de salida**: las dimensiones filtran correctamente a la tabla de hechos.

### F4-03 · Implementar medidas DAX — Bloque 1 y 2
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F4-02
- **Entregable**: medidas base de conteos y retraso
- **Criterio de salida**: los KPIs fundamentales coinciden con los datos curados.

### F4-04 · Implementar medidas DAX — Bloque 3, 4 y 5
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F4-03
- **Entregable**: medidas comparativas y tasas
- **Criterio de salida**: las medidas de comparación y normalización son estables.

### F4-05 · Implementar medidas DAX — Bloque 6 y 7
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F4-04
- **Entregable**: índices y banderas
- **Criterio de salida**: los índices ayudan a priorizar sin distorsionar la lectura.

### F4-06 · Diseñar Página 1: Diagnóstico ZMG
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F4-03, F4-05
- **Entregable**: página 1 del dashboard
- **Criterio de salida**: la página comunica el diagnóstico principal en pocos segundos.

### F4-07 · Diseñar Página 2: Patrones operativos
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F4-04, F4-05
- **Entregable**: página 2 del dashboard
- **Criterio de salida**: la página explica patrones por hora, clima y severidad.

### F4-08 · Diseñar Página 3: Recomendación
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F4-05, F5-03
- **Entregable**: página 3 del dashboard
- **Criterio de salida**: la página traduce el análisis en una acción priorizada.

### F4-09 · Aplicar checklist de Data-Ink Ratio y Lie Factor
- **Tipo**: VALIDACIÓN
- **Depende de**: F4-06, F4-07, F4-08
- **Entregable**: dashboard depurado y auditado
- **Criterio de salida**: no hay truncamientos, exceso de ornamento ni sesgo visual.

## 🟣 FASE 5 — Visualización geográfica

### F5-01 · Obtener y filtrar shapefile ZMG (INEGI MGN)
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F2-01
- **Entregable**: capa geográfica filtrada
- **Criterio de salida**: solo quedan los municipios relevantes de la ZMG.

### F5-02 · Implementar mapa estático Python (`geopandas + contextily`)
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F5-01, F3-03
- **Entregable**: mapa estático reproducible
- **Criterio de salida**: existe una figura geográfica utilizable para reporte o respaldo.

### F5-03 · Integrar coropleta y capa de puntos en Power BI
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F5-01, F5-02, F4-01
- **Entregable**: visual geográfico interactivo
- **Criterio de salida**: el mapa dentro de Power BI combina coropleta y puntos sin pérdida de legibilidad.

## ⚫ FASE 6 — Narrativa y Reporte

### F6-01 · Redactar estructura completa del reporte (`00` al `07`)
- **Tipo**: ANÁLISIS
- **Depende de**: F1-03, F3-01, F4-06, F4-07, F4-08
- **Entregable**: índice narrativo completo
- **Criterio de salida**: el reporte queda estructurado y alineado con el dashboard.

### F6-02 · Integrar anotaciones preatencionales en dashboard
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F4-06, F4-07, F4-08
- **Entregable**: visuales anotados
- **Criterio de salida**: cada anotación refuerza una sola idea central por visual.

### F6-03 · Verificar checklist de cierre (12 criterios)
- **Tipo**: VALIDACIÓN
- **Depende de**: F4-09, F5-03, F6-02
- **Entregable**: checklist final auditado
- **Criterio de salida**: todos los criterios de cierre están verificados o documentados como pendientes.

### F6-04 · Armar `requirements.txt` final y verificar reproducibilidad
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F2-02, F3-02, F5-02
- **Entregable**: archivo final de dependencias
- **Criterio de salida**: el flujo completo puede reproducirse con dependencias fijadas.
- **Estado**: COMPLETADO

## Mapa de arranque para trabajo colaborativo

Para arrancar en paralelo, el tablero se divide en tres frentes iniciales:

- **Frente conceptual**: F1-01, F1-02, F1-03.
- **Frente de datos**: F2-01, F2-02, F2-03.
- **Frente documental**: F2-05, F2-06 puede iniciarse una vez fijada F1-03.

Después del primer cierre de datos curados, se abren en paralelo:

- **EDA**: F3-01, F3-02, F3-03, F3-04.
- **Power BI**: F4-01, F4-02, F4-03.
- **Geografía**: F5-01.

## Regla de cierre

Copilot no debe avanzar por intuición. Cada tarjeta solo puede moverse si su dependencia anterior ya produjo su entregable mínimo. La secuencia operativa correcta es: **definir → construir → validar → publicar → narrar → cerrar**.

# Guía estricta de ejecución para Copilot

Este documento convierte el plan del proyecto en un tablero operativo estricto. Cada tarjeta tiene identificador, tipo de tarea, dependencias, entregable y criterio de salida. El objetivo es habilitar coordinación colaborativa desde el inicio, sin ambigüedad sobre qué puede ejecutarse en paralelo y qué está bloqueado.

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
- **Tipo**: PROGRAMACIÓN
- **Depende de**: F2-02
- **Entregable**: funciones de KPI reutilizables
- **Criterio de salida**: los agregados clave pueden reproducirse desde la tabla curada.
- **Estado**: COMPLETADO

### F2-04 · Ejecutar notebook `01_wrangling.ipynb` y validar salidas parquet
- **Tipo**: VALIDACIÓN
- **Depende de**: F2-02, F2-03
- **Entregable**: parquet curados validados
- **Criterio de salida**: los archivos curados abren sin error y coinciden con el pipeline.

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

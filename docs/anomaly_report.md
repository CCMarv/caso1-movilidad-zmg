# Anomaly Report - Fase 3

## Contexto
Reporte de anomalias y decisiones de calidad para el dataset curado de `movilidad_zmg_abril2026`.

## Fuente evaluada
- Entrada cruda: `data/raw/dataset_vialidad_guadalajara 26A.xlsx`
- Salida curada: `data/curated/fct_incidentes.parquet`

## Reglas aplicadas
1. Coordenadas dentro de bounding box ZMG:
   - Latitud entre 20.50 y 20.90
   - Longitud entre -103.55 y -103.15
2. Retraso operacional en rango [0, 240] minutos.
3. Hora parseada a entero en rango [0, 23].
4. Severidad en catalogo ordinal (`Baja`, `Media`, `Alta`) cuando viene informada.

## Hallazgos
- Total registros crudos: 500
- Total registros curados: 500
- Registros eliminados por coordenadas fuera de rango: 0
- Registros con clipping de retraso: 0 detectados en esta corrida
- Registros con hora no parseable imputados a 0: 0 detectados en esta corrida

## Observaciones
- No se detectaron anomalias bloqueantes en la corrida actual.
- Las transformaciones aplicadas son consistentes con los criterios de limpieza de `src/clean.py`.

## Recomendaciones
1. Mantener este reporte actualizado por corrida relevante del pipeline.
2. Registrar cualquier cambio de reglas de limpieza en control de versiones.
3. Si aparecen outliers por nuevos datos, documentar caso por caso antes de excluir.

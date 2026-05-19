# Codebook - Caso 1 Movilidad ZMG

## Alcance
Este codebook documenta variables del dataset curado generado por `src/clean.py`, con foco en `data/curated/fct_incidentes.parquet` y dimensiones asociadas.

## Tabla de variables (hechos)

| Nombre canónico | Nombre original | Tipo Munzner | Dominio observado / esperado | Regla de validación | Tratamiento de faltantes | Origen / Fuente |
|---|---|---|---|---|---|---|
| `id_reporte` | `ID_Reporte` | Categórico nominal | Entero positivo, único por incidente | `notna() and nunique()==n_rows` | Excluir filas con id nulo o duplicado en validación de calidad | Archivo crudo Excel |
| `fecha` | `Fecha` | Ordenado temporal | Fechas de abril 2026 | `to_datetime(..., errors='coerce').notna()` | Coerción a `NaT`; registrar anomalías si aparecen | Archivo crudo Excel |
| `hora` | `Hora` | Ordenado temporal cíclico | Entero de 0 a 23 | `between(0, 23)` | Imputar 0 cuando no sea parseable | Derivado de `Hora` |
| `zona` | `Zona` | Categórico nominal | `Centro`, `Tonalá`, `Tlaquepaque`, `Zapopan` | `isin(catalogo_zonas)` | Marcar como `Desconocida` en capas analíticas si aplica | Archivo crudo Excel |
| `tipo_incidente` | `Tipo_Incidente` | Categórico nominal | Taxonomía operacional de incidentes | `notna()` | Conservar como faltante y reportar en auditoría | Archivo crudo Excel |
| `severidad` | `Severidad` | Ordenado ordinal | `Baja` < `Media` < `Alta` | `isin(['Baja','Media','Alta'])` | Convertir a categórica ordenada; faltantes se conservan | Archivo crudo Excel |
| `retraso_min` | `Tiempo_Retraso_Min` | Cuantitativo continuo (ratio) | Minutos entre 0 y 240 | `between(0, 240)` | Coerción numérica; faltantes a 0; clipping a [0,240] | Archivo crudo Excel |
| `latitud` | `Latitud` | Cuantitativo espacial | Rango ZMG [20.50, 20.90] | `between(20.50, 20.90)` | Filtrado de filas fuera de bounding box | Archivo crudo Excel |
| `longitud` | `Longitud` | Cuantitativo espacial | Rango ZMG [-103.55, -103.15] | `between(-103.55, -103.15)` | Filtrado de filas fuera de bounding box | Archivo crudo Excel |
| `clima` | `Clima` | Categórico nominal | `Lluvia`, `Soleado`, `Nublado` | `isin(catalogo_clima)` | Conservar faltantes para revisión de calidad | Archivo crudo Excel |
| `estado` | `Estado` | Categórico nominal | `Atendido`, `En proceso`, `Pendiente` | `isin(catalogo_estado)` | Conservar faltantes y documentar | Archivo crudo Excel |
| `fuente` | `Fuente` | Categórico nominal | Fuente de reporte operativo/ciudadano | `notna()` | Conservar faltantes y documentar | Archivo crudo Excel |

## Dimensiones curadas

| Tabla | Campo | Descripción |
|---|---|---|
| `dim_tiempo.parquet` | `fecha`, `anio`, `mes`, `dia` | Calendario derivado del rango observado en `fecha` de hechos; clave de join con `Fct_Incidentes[fecha]`. |
| `dim_zona.parquet` | `zona`, `id_zona`, `poblacion` | Catálogo de zonas observadas con población INEGI 2020 (proxy de exposición para tasas normalizadas); clave de join con `Fct_Incidentes[zona]`. |

## Reglas de calidad mínimas

1. `fct_incidentes.parquet` debe existir y contener al menos las 12 columnas canónicas documentadas.
2. No deben existir coordenadas fuera del bounding box de ZMG.
3. `retraso_min` debe permanecer dentro del rango [0, 240].
4. `hora` debe estar en [0, 23].
5. Cualquier desviación debe registrarse en `docs/anomaly_report.md` (F3-04).

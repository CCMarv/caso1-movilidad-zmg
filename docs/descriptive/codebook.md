# Codebook - Caso 1 Movilidad ZMG

## Alcance
Este codebook documenta variables del dataset curado generado por `src/clean.py`, con foco en `data/curated/fct_incidentes.parquet` y dimensiones asociadas.

## Tabla de variables (hechos)

| Nombre canónico | Nombre original | Tipo Munzner | Dominio observado / esperado | Regla de validación | Tratamiento de faltantes | Origen / Fuente | Nulos pre / post |
|---|---|---|---|---|---|---|---|
| `id_reporte` | `ID_Reporte` | Categórico nominal | Entero positivo, único por incidente | `notna() and nunique()==n_rows` | Excluir filas con id nulo o duplicado | Archivo crudo Excel | 0% / 0% |
| `fecha` | `Fecha` | Ordenado temporal | Fechas de abril 2026 (2026-04-01 a 2026-04-30) | `to_datetime(..., errors='coerce').notna()` | Coerción a `NaT`; registrar anomalías si aparecen | Archivo crudo Excel | 0% / 0% |
| `hora` | `Hora` | Ordenado temporal cíclico | Entero de 0 a 23 (observado: 6-22) | `between(0, 23)` | Parseo de string "HH:MM" → int (split por ":" + cast); imputar 0 si no parseable, clip a [0,23] | Derivado de `Hora` (string) | 0% / 0% |
| `zona` | `Zona` | Categórico nominal | `Centro`, `Tonala`, `Tlaquepaque`, `Zapopan` (4 observadas) | `isin(catalogo_zonas)` | Sin normalización str.strip().upper() — vienen limpias del crudo | Archivo crudo Excel | 0% / 0% |
| `tipo_incidente` | `Tipo_Incidente` | Categórico nominal | 10 categorías operacionales (Accidente, Bache, Inundacion, Manifestacion, Obra en vialidad, Semaforo descompuesto, Señaletica erronea, Transporte publico detenido, Vehiculo descompuesto, Congestion por evento) | `notna()` | Sin normalización categórica activa; valor "Señaletica" llega con encoding alterado (ver anomaly_report) | Archivo crudo Excel | 0% / 0% |
| `severidad` | `Severidad` | Ordenado ordinal | `Baja` < `Media` < `Alta` | `isin(['Baja','Media','Alta'])` | Convertir a `pd.Categorical` ordenada | Archivo crudo Excel | 0% / 0% |
| `retraso_min` | `Tiempo_Retraso_Min` | Cuantitativo continuo (ratio) | Minutos entre 0 y 240 (observado: 5-120) | `between(0, 240)` | Coerción numérica; **imputación con 0** (no mediana condicional); clipping a [0,240] | Archivo crudo Excel | 0% / 0% |
| `latitud` | `Latitud` | Cuantitativo espacial | Rango ZMG [20.50, 20.90] (observado: 20.60-20.75) | `between(20.50, 20.90)` | Filtrado perimetral por bbox; geofencing fino (snap a polígono municipal) se difiere a F2.5 | Archivo crudo Excel | 0% / 0% |
| `longitud` | `Longitud` | Cuantitativo espacial | Rango ZMG [-103.55, -103.15] (observado: -103.40 a -103.25) | `between(-103.55, -103.15)` | Filtrado perimetral por bbox; geofencing fino se difiere a F2.5 | Archivo crudo Excel | 0% / 0% |
| `clima` | `Clima` | Categórico nominal | `Lluvia`, `Soleado`, `Nublado` | `isin(catalogo_clima)` | Sin normalización str.strip().upper() — vienen limpias del crudo | Archivo crudo Excel | 0% / 0% |
| `estado` | `Estado` | Categórico nominal | `Resuelto`, `En proceso`, `No resuelto` (atención operativa, no afectación vial) | `isin(catalogo_estado)` | Sin normalización str.strip().upper() — vienen limpias del crudo | Archivo crudo Excel | 0% / 0% |
| `fuente` | `Fuente` | Categórico nominal | `Reporte ciudadano`, `CFE`, `Policia`, `Gobierno`, `Proteccion civil`, `App movilidad` | `notna()` | Sin normalización str.strip().upper() — vienen limpias del crudo | Archivo crudo Excel | 0% / 0% |

## Variables derivadas (F2.5 + F4)

Columnas añadidas a `fct_incidentes.parquet` por el pipeline en fases posteriores a F2. Origen y propósito documentados aquí; reglas de generación viven en `src/geo_patch.py` (F2.5) y en `src/clean.py` (F4 — `cluster_dinpas`).

| Nombre | Tipo Munzner | Dominio | Origen | Uso |
|---|---|---|---|---|
| `cluster_dinpas` | Categórico nominal binario | `Dinamico` \| `Pasivo` | F4 — denormalización: Dinamico = {Semaforo descompuesto, Congestion por evento, Accidente, Vehiculo descompuesto, Manifestacion}; Pasivo = {Inundacion, Bache, Obra en vialidad, Señaletica erronea, Transporte publico detenido} | Eje del headline de la Gran Idea C3 (brecha 9.5 min entre clusters). Codificación visual binaria en P2 (rojo de foco / gris). |
| `patch_method` | Categórico nominal | `NaN` (sin patch) \| `snap_to_road` \| `manual_patch` \| `nullify_water` \| `nullify_outside_bbox` | F2.5 — `src/geo_patch.py::apply_rule_patches` + `apply_manual_patches` | Trazabilidad de qué patch se aplicó a cada fila. En total: 15 snap-to-road, 1 manual (ID 281), resto NaN. |
| `dist_to_road_m` | Cuantitativo continuo (ratio) | Float ≥ 0 (metros a la red vial OSM más cercana) | F2.5 — proyección al grafo `data/geo/zmg_red_vial.graphml` | Insumo para flag `is_outside_road_network` (no se almacena explícitamente como columna; se calcula a la vista del consumidor con umbral 50 m urbano / 150 m periferia). |

## Mapa de cluster_dinpas (F4)

| Cluster | Tipos | Característica narrativa |
|---|---|---|
| **Dinamico (5 tipos)** | Semaforo descompuesto, Congestion por evento, Accidente, Vehiculo descompuesto, Manifestacion | Eventos que se desencadenan en tiempo real; gestión requiere despacho, sensorización o coordinación SETRAN. Retraso medio 65.9 min. |
| **Pasivo (5 tipos)** | Inundacion, Bache, Obra en vialidad, Señalética erronea, Transporte publico detenido | Condiciones estructurales o programadas; gestión requiere obra civil o mantenimiento. Retraso medio 56.4 min. |

## Dimensiones curadas

| Tabla | Campo | Descripción |
|---|---|---|
| `dim_tiempo.parquet` | `fecha`, `anio`, `mes`, `dia` | Calendario derivado del rango observado en `fecha` de hechos; clave de join con `Fct_Incidentes[fecha]`. |
| `dim_zona.parquet` | `zona`, `id_zona`, `poblacion` | Catálogo de zonas observadas con población INEGI 2020 (proxy de exposición para tasas normalizadas); clave de join con `Fct_Incidentes[zona]`. |

## Reglas de calidad mínimas

1. `fct_incidentes.parquet` debe existir y contener las 12 columnas canónicas documentadas.
2. No deben existir coordenadas fuera del bounding box de ZMG (geofencing perimetral; el fino vive en F2.5).
3. `retraso_min` debe permanecer dentro del rango [0, 240].
4. `hora` debe estar en [0, 23] (parseada desde string "HH:MM").
5. Cualquier desviación debe registrarse en `docs/anomaly_report.md`.

## Notas de F2 — divergencias entre código y ficha original

- **Imputación de `retraso_min`:** la ficha F1 original mencionaba "mediana condicional"; el código usa `fillna(0)` + `clip([0,240])`. En el dataset abril 2026 hay 0% de nulos pre/post, así que la divergencia es inocua para esta corrida pero queda registrada para no sobre-prometer.
- **Normalización categórica:** la ficha mencionaba `str.strip().str.upper()`; el código no la aplica. En este crudo las categóricas vienen consistentes (verificado en F2), por lo que el pipeline pasa Tidy sin normalización adicional.
- **Encoding de `Tipo_Incidente`:** el valor "Señaletica erronea" llega como "Se�aletica erronea" desde `pd.read_excel`. Detalle registrado en `docs/anomaly_report.md` — no bloquea F3 pero requiere normalización antes de visualizar.
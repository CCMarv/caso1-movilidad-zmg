# Datasheet - movilidad_zmg_abril2026

## 1) Motivacion
El dataset se usa para analizar incidentes viales en la ZMG durante abril de 2026 con fines de diagnostico operativo y priorizacion de intervenciones de movilidad.

## 2) Composicion
- Unidad de observacion: incidente vial reportado.
- Volumen observado: 500 registros.
- Cobertura temporal: abril de 2026.
- Cobertura espacial: zonas urbanas de la ZMG representadas en el archivo fuente.
- Variables clave: zona, tipo de incidente, severidad, retraso en minutos, clima, estado, fuente y coordenadas.

## 3) Proceso de recoleccion
Los reportes combinan fuentes ciudadanas y operativas. El origen llega en formato tabular Excel y se procesa en pipeline Python para generar un esquema curado.

**Patch de coordenadas (F2.5b, 2026-05-22):** el xlsx académico entregado (`data/raw/dataset_vialidad_guadalajara 26A.xlsx`) tenía coordenadas distribuidas uniformemente en un bounding box rectangular (lat 20.60–20.75 × lon −103.40 a −103.25), sin respetar los polígonos municipales reales. Se ejecutó [`scripts/_regen_coordinates.py`](../scripts/_regen_coordinates.py) (seed numpy=42, determinístico) para redistribuir las 450 coordenadas no-null sobre la red vial OSM dentro del polígono INEGI de la `Zona` declarada en cada fila, ponderando por jerarquía vial × longitud (arterial 4× · secondary 2× · tertiary 1× · residential 0.5×). Las 50 filas originalmente nullificadas por F2.5 (`nullify_offroad`/`nullify_water`) se preservan como NaN para mantener trazabilidad de la limpieza geoespacial. El resultado vive en `data/raw/dataset_vialidad_guadalajara 26A_reorg.xlsx` y es el input efectivo del pipeline (`scripts/run_wrangling.py` lo detecta y prefiere automáticamente; cae al original como fallback). El xlsx original queda intocado como evidencia académica. Detalles en [`outputs/coord_reorg_report.md`](../outputs/coord_reorg_report.md). **Ningún KPI numérico del reporte cambia** — sólo las coordenadas; los headline (75.8% > 30 min, brecha Din vs Pas 9.5 min, Welch p=0.109) son idénticos bit a bit.

## 4) Preprocesamiento aplicado
El pipeline de `src/clean.py` realiza:
1. Normalizacion de nombres de columna a snake_case.
2. Parseo de fecha y hora.
3. Estandarizacion de severidad como categoria ordinal.
4. Filtrado espacial por bounding box de ZMG.
5. Acotamiento de retraso a rango operativo [0, 240] minutos.
6. Materializacion de `fct_incidentes.parquet`, `dim_tiempo.parquet` y `dim_zona.parquet`.

## 5) Usos previstos
- Analisis descriptivo de concentracion de incidentes.
- Priorizacion por retraso y severidad.
- Construccion de KPIs para dashboard en Power BI.
- Soporte para evidencia visual en EDA y narrativa tecnica.

## 6) Usos no previstos
- Prediccion individual de eventos futuros.
- Inferencia causal fuerte sin variables de exposicion (trafico, aforos, obras).
- Evaluacion de seguridad vial fuera del periodo y cobertura observados.

## 7) Sesgos y limitaciones
- Sesgo de reporte: zonas con mayor densidad de reporte ciudadano pueden aparecer sobrerrepresentadas.
- Cobertura temporal acotada: un solo mes limita generalizacion estacional.
- Clima en categorias gruesas (`Lluvia`, `Soleado`, `Nublado`), sin intensidad.
- No se incluye volumen vehicular de referencia para tasas de exposicion directa.

Para una caracterización exhaustiva de sesgos estructurales documentados por el PIMUS/AMIM, ver §12 ("Sesgos de cobertura conocidos") más abajo.

## 8) Calidad y validacion
- Se valida rango de coordenadas dentro de ZMG.
- Se valida `hora` en [0, 23] y `retraso_min` en [0, 240].
- Se recomienda registrar anomalias y exclusiones en `docs/anomaly_report.md`.

### 8.1) Calidad geoespacial (cierre F2.5, 2026-05-22)

Tras el geofencing perimetral de F2 (bounding box ZMG), F2.5 aplica geofencing fino con `src/geo_patch.py` usando capas OSM (hidrografía + red vial) cacheadas en `data/geo/`. Umbrales validados por el Informe de Movilidad AMIM (NotebookLM F2.5):

- **Núcleo urbano (Centro):** 50 m al road network OSM (cañones urbanos densos).
- **Periferia (Zapopan, Tlaquepaque, Tonalá, Tlajomulco, El Salto):** 150 m (estándar AMIM para atribución de siniestralidad). 

**Política de irrecuperabilidad** (derivada de AMIM + Jalisco Cómo Vamos "Moverse en GDL 2022"): los puntos que no se pueden corregir por snap-to-road se **nullifican** (lat/lon=NaN) preservando la fila para conteos de cobertura/sub-reporte. No se re-asignan al centroide de la zona declarada para evitar introducir falsa precisión geográfica. La zona declarada permanece como atributo categórico válido para agregaciones (consistente con la metodología AMIM de desglose por municipio/colonia). 

**Resultado del patching sobre las 500 filas certificadas en F2** (ver `outputs/geo_patch_report.md` para tabla completa):

| Categoría | Count |
|---|---|
| Sin anomalía geoespacial | 434 |
| Snap-to-road exitoso (dist ≤ 2× umbral) | 15 |
| Nullify por estar en cuerpo de agua (OSM `natural=water` / `waterway` + buffer 15 m) | 3 |
| Nullify por estar fuera de red vial (dist > 2× umbral) | 47 |
| Patch manual (falso positivo recuperado tras revisión 2026-05-22) | 1 |
| **Total filas (preservadas, 0 eliminadas)** | **500** |

- Filas con lat/lon nulo pre-F2.5: **0** | post-F2.5: **50**.
- Las 50 filas nullificadas conservan `id_reporte`, `fecha`, `zona`, `tipo_incidente`, `severidad`, `retraso_min`, `clima`, `estado`, `fuente` — siguen contribuyendo a métricas no-geográficas y a denominadores de cobertura.
- Cada corrección lleva trazabilidad: columna `patch_method` en `fct_incidentes.parquet` y, para patches manuales, fila en `data/patches/coord_patches.csv`.
- **Idempotencia validada:** 3 corridas consecutivas producen hashes SHA-256 idénticos.

**Capas OSM utilizadas** (cacheadas para reproducibilidad):
- `data/geo/zmg_hidrografia.geojson` (1,942 features: 346 polígonos de agua + 1,596 líneas de cauces, todas convertidas a polígonos con buffer métrico de 15 m).
- `data/geo/zmg_red_vial.graphml` (~108k nodes, ~263k edges, network_type=drive).

**Reconocimiento de fuentes oficiales no consumidas:** SIGmetro (IMEPLAN) y Marco Geoestadístico Nacional (INEGI 2020/2023) son las fuentes oficiales para red vial y polígonos municipales/hidrografía ZMG. Por falta de URL programática directa para descarga del Shapefile en esta iteración, se usa OSM como aproximación operativa. Ver §12 ("Missing Datasets").

## 9) Consideraciones eticas
El dataset no contiene identificadores personales directos, pero se recomienda evitar conclusiones punitivas por zona sin controlar contexto de exposicion y capacidad operativa.

## 10) Mantenimiento
- Fuente cruda: `data/raw/dataset_vialidad_guadalajara 26A.xlsx`.
- Curado: regenerable con `python scripts/run_wrangling.py --input <raw.xlsx> --out data/curated`.
- Versionar cualquier cambio de reglas de limpieza en control de codigo y documentarlo.

## 11) Audiencia y restricciones (cierre F1, 2026-05-22)

### Audiencia ejecutiva

Tres niveles de tomadores de decisión (registrados desde NotebookLM, ver `docs/planeacion/notebooklm_log.md`):

| Nivel | Cargo / Rol | Decisión que toma con el entregable |
|---|---|---|
| Estratégico (principal) | Director General del **IMEPLAN** + titulares de **SETRAN / SEMOV** | Aprobar visión metropolitana y proyectos de gran escala (p. ej. sincronización por corredores, actualización SIGA) |
| Operativo | Directores de Movilidad de **Guadalajara, Zapopan, Tlaquepaque, Tonalá** | Ejecución física en calle: reasignación operativa de personal y recursos para incidentes de alto impacto (retrasos ≥ p90) |
| Coordinación | **Junta de Coordinación Metropolitana (JCM)** | Autorización formal de instrumentos de planeación y programación presupuestal |

### Nivel de alfabetización en datos

Perfil **"Consumidor Estratégico y Ejecutivo"**:
- Interpreta dashboards interactivos, KPIs y visualizaciones geográficas de densidad.
- **No** hace wrangling, no codifica, no inspecciona backend Python.
- Requiere filtros, segmentación por zona/tiempo y drill-through sin asistencia técnica.

### Horizonte temporal de las decisiones

| Plazo | Decisión |
|---|---|
| Corto (semanas/meses) | Reasignación operativa por incidentes de alto retraso detectados en abril 2026 |
| Mediano (trimestre / POA) | Ajuste presupuestal municipal y estatal para la actualización del **SIGA** (Sistema Inteligente de Gestión de la Movilidad) |
| Largo | Evidencia para la revisión quinquenal del PIMUS y cumplimiento de metas 2030 y 2040 |

### Restricciones de comunicación (heredadas del plan rector)

- **Lie Factor = 1.0** obligatorio; prohibido el chartjunk.
- Estructura del entregable explicativo: **1 idea principal + 2 ideas complementarias** (mayor costo/beneficio, mínimo costo, máximo impacto).
- **No** se compromete narrativa todavía: en F1 solo se establece abstracción y mapeo. La Gran Idea data-driven se decide en Gate 2 (post-EDA).

## 12) Missing Datasets — fuentes que el PIMUS reconoce como necesarias pero NO están en este dataset (cierre F2, 2026-05-22)

El diagnóstico ejecutivo de movilidad de la ZMG, según el PIMUS, PACmetro e Informe de Movilidad de la AMIM, requiere fuentes técnicas y estructurales que **este dataset no contiene**. Documentarlas explícitamente es indispensable para no sobre-prometer en la narrativa final (Gate 2 y posteriores).

### 12.1 Datos de Operación y Transacciones (Censos Tecnológicos)

- **Registros transaccionales de MiBici** — 100% de viajes, duraciones, estaciones origen/destino, estatus de anclajes.
- **Telemetría y GPS de transporte masivo** — localización en tiempo real del Tren Ligero y Mi Macro Periférico; marcas temporales de abordajes.
- **Sistema Inteligente de Gestión de la Movilidad (SIGA)** — datos de sensores de tránsito y red de semáforos con habilitación remota. Esta fuente es la que, según el NotebookLM, habilitaría intervenciones como sincronización semafórica por corredor — **no realizables con este dataset**.

### 12.2 Estudios de Campo y Levantamientos Directos

- **Aforo de Infraestructura Ciclista (AIC)** — conteo manual en intersecciones estratégicas en días típicos (mar-jue), 05:00-22:00 h.
- **Encuesta Origen-Destino (EOD)** — patrones de viaje, motivos (trabajo, estudio, cuidado), reparto modal en toda la metrópoli.
- **Encuesta de Satisfacción de Usuarios** — accesibilidad universal, calidad de conducción, seguridad personal en transporte público.

### 12.3 Datos Ambientales y de Riesgo Sistémico

- **Inventario Integrado de Emisiones** — PM10, PM2.5, NO2, CO, GEI del sector transporte.
- **Red de Monitoreo Atmosférico (SIMAJ)** — IMECA en cruceros y zonas de alta densidad vehicular.
- **Atlas Metropolitano de Riesgos** — 371 puntos recurrentes de inundación (2024), islas de calor, vulnerabilidad climática de vialidades.

### 12.4 Registros Administrativos y Estadísticos Oficiales

- **Mapas de Siniestralidad Vial (IIEG)** — accidentes, heridos, fallecidos para identificación de tramos críticos bajo estrategia Visión Cero. **Su ausencia es la razón por la que el eje Movilidad Segura no puede analizarse con su KPI Visión Cero en este proyecto.**
- **DENUE (INEGI)** — atractores de viajes (empleos y servicios) que dictan la demanda sobre avenidas principales.
- **Censo de Población y Vivienda (INEGI)** — tenencia de vehículos y bicicletas por hogar para "Potencial Ciclista" y tasa de motorización. *(Población INEGI 2020 sí está integrada como proxy en `dim_zona.parquet` para tasas normalizadas.)*

> **Implicación para el entregable:** El dashboard final debe reconocer que toda inferencia sobre operación de transporte público, exposición vehicular, victimación vial humana, calidad de aire en cruceros y demanda origen-destino requiere fuentes externas. Este dataset captura **percepciones operativas vía reporte** (ciudadano + canales institucionales), no censos sistémicos.

---

## 13) Sesgos de cobertura conocidos (estructurales, documentados por PIMUS/AMIM)

Los siguientes sesgos están **explícitamente documentados** en los instrumentos rectores y aplican a la infraestructura de datos de movilidad de la ZMG en general. Por consistencia con la ética de divulgación del proyecto (honestidad cuantitativa y transparencia de cobertura), se reconocen aquí y se rastrean hacia el cierre F7.

... (contenido original mantenido en el archivo fuente)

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

## 8) Calidad y validacion
- Se valida rango de coordenadas dentro de ZMG.
- Se valida `hora_int` en [0, 23] y `retraso_min` en [0, 240].
- Se recomienda registrar anomalias y exclusiones en `docs/anomaly_report.md`.

## 9) Consideraciones eticas
El dataset no contiene identificadores personales directos, pero se recomienda evitar conclusiones punitivas por zona sin controlar contexto de exposicion y capacidad operativa.

## 10) Mantenimiento
- Fuente cruda: `data/raw/dataset_vialidad_guadalajara 26A.xlsx`.
- Curado: regenerable con `python scripts/run_wrangling.py --input <raw.xlsx> --out data/curated`.
- Versionar cualquier cambio de reglas de limpieza en control de codigo y documentarlo.

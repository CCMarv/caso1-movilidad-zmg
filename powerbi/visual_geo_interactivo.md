# Integracion Geografica en Power BI (F5-03)

## Objetivo
Configurar visual geografico interactivo combinando coropleta por zona y puntos de incidentes.

## Insumos
- Capa geografica: `data/geo/zmg_municipios.geojson`
- Hechos: `data/curated/fct_incidentes.parquet`
- Tabla de puntos criticos: `outputs/tablas_kpi/puntos_criticos_semaforos.csv`

## Pasos sugeridos (Power BI Desktop)
1. Cargar tabla de hechos y capa geojson en el modelo.
2. Crear visual Shape Map (o Azure Maps) para coropleta por `zona`.
3. Superponer capa de puntos con `latitud`/`longitud` y tamano por `retraso_min`.
4. Aplicar paleta secuencial para coropleta y color de foco para puntos criticos.
5. Validar legibilidad y filtros cruzados por zona, clima y severidad.

## Criterio de salida
El mapa permite explorar zonas con mayor carga y detectar nodos criticos sin perder legibilidad.

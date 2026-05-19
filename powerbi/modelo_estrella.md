# Modelo Estrella - Caso 1 Movilidad ZMG

## Tablas de entrada
- `Fct_Incidentes` desde `data/curated/fct_incidentes.parquet`
- `Dim_Tiempo` desde `data/curated/dim_tiempo.parquet`
- `Dim_Zona` desde `data/curated/dim_zona.parquet`

## Claves y reglas
- PK hechos: `id_reporte`
- Relacion principal: `Dim_Zona[zona] (1) -> (N) Fct_Incidentes[zona]`
- Relacion temporal recomendada: `Dim_Tiempo[fecha] (1) -> (N) Fct_Incidentes[fecha]`
- Direccion de filtro: `Single` (dimension a hechos)

## Columnas por tabla
- `Fct_Incidentes`: `id_reporte`, `fecha`, `hora`, `zona`, `tipo_incidente`, `severidad`, `retraso_min`, `latitud`, `longitud`, `clima`, `estado`, `fuente`.
- `Dim_Tiempo`: `fecha`, `anio`, `mes`, `dia`.
- `Dim_Zona`: `zona`, `id_zona`, `poblacion` (INEGI 2020, soporta `Tasa Incidentes x 1000 Hab`).

## Politicas
1. Power BI consume solo datos curados.
2. No crear dimensiones calculadas en DAX si ya existen en pipeline Python.
3. Mantener consistencia de tipos y formato de fecha antes de crear relaciones.

## Estado
Artefacto de modelo documentado para implementacion en Power BI Desktop.

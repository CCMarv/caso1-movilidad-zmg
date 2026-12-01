# Caso 1 — Movilidad en la Zona Metropolitana de Guadalajara

Proyecto de análisis de incidentes viales de la Zona Metropolitana de Guadalajara (ZMG) para abril de 2026. Integra un pipeline de preparación de datos en Python, análisis exploratorio, productos geográficos, documentación metodológica y un proyecto de Power BI para diagnóstico y priorización operativa.

El conjunto de datos documentado contiene 500 reportes. La unidad de análisis es el incidente vial; entre sus variables están la fecha y hora, zona, tipo y severidad del incidente, retraso, coordenadas y clima. Consulta la [ficha del conjunto de datos](docs/datasheet.md), el [diccionario de variables](docs/codebook.md) y el [informe técnico](docs/informe_narrativo_tecnico.md) para conocer definiciones, criterios y limitaciones.

## Contenido del repositorio

```text
.
├── data/
│   ├── raw/                 # Libro Excel de origen
│   ├── curated/             # Hechos y dimensiones en Parquet
│   └── geo/                 # Capa GeoJSON derivada de los incidentes
├── docs/                    # Informes, metodología, resultados y guías
│   ├── descriptive/         # Documentación narrativa/descriptiva
│   └── reporte_final/       # Informe final dividido por capítulos
├── notebooks/
│   ├── 01_wrangling.ipynb   # Ejecución y revisión de la limpieza
│   └── 02_eda.ipynb         # Análisis exploratorio y exportación de resultados
├── outputs/
│   ├── figuras_eda/         # Gráficas estáticas del análisis
│   └── tablas_kpi/          # Tablas de apoyo y KPI en CSV
├── powerbi/
│   ├── Caso1.pbip           # Punto de entrada del proyecto Power BI
│   ├── Caso1.Report/        # Definición del informe y sus páginas
│   ├── Caso1.SemanticModel/ # Tablas, relaciones y medidas DAX
│   └── inputs/              # CSV de entrada para el modelo
├── scripts/                 # Comandos de ejecución del pipeline
├── src/                     # Funciones reutilizables de limpieza y KPI
├── INDEX.md                 # Índice de documentación
├── plan.md                  # Plan del proyecto
├── copilot_kanban.md        # Seguimiento de tareas
└── requirements.txt         # Dependencias de Python
```

### Datos y código

- **`data/raw/`** contiene `dataset_vialidad_guadalajara 26A.xlsx`, la fuente de entrada. El directorio también conserva un `.gitkeep` para mantenerlo en Git si el archivo fuente se sustituye o retira.
- **`data/curated/`** contiene las salidas procesadas: `fct_incidentes.parquet` (hechos a nivel de reporte), `dim_tiempo.parquet` (calendario diario del periodo) y `dim_zona.parquet` (zonas e indicador de población usado para tasas normalizadas).
- **`data/geo/`** contiene `zmg_municipios.geojson`. El script actual construye polígonos como envolventes convexas (*convex hulls*) de los puntos observados por zona; son una representación derivada para visualización, no límites municipales oficiales.
- **`src/clean.py`** carga el Excel, normaliza nombres de columnas, convierte tipos, prepara la tabla de hechos y materializa las dimensiones. También aplica límites al retraso (0–240 minutos) y filtra coordenadas fuera del cuadro geográfico configurado en el módulo.
- **`src/kpi.py`** ofrece agregaciones reutilizables por zona, hora/clima y zona/tipo de incidente.
- **`scripts/`** contiene los ejecutables para repetir la limpieza, generar la capa y mapa geográficos, y exportar las tablas curadas para Power BI.
- **`notebooks/`** documenta la ejecución interactiva del wrangling y el análisis exploratorio. El notebook EDA produce distribuciones temporales y por severidad, análisis de clima e infraestructura, una matriz zona-hora, tablas KPI y sus archivos de salida.

### Análisis, documentación y Power BI

- **`outputs/figuras_eda/`** reúne las figuras exploratorias, incluido el mapa estático; **`outputs/tablas_kpi/`** conserva `puntos_criticos_semaforos.csv` y `asociacion_clima.csv`. Son resultados generados a partir de las tablas curadas.
- **`powerbi/Caso1.pbip`** abre el proyecto en Power BI Desktop. El informe y el modelo semántico están separados en `Caso1.Report/` y `Caso1.SemanticModel/`; el modelo define las tablas de incidentes, tiempo y zona, sus relaciones y medidas DAX.
- **`powerbi/inputs/`** contiene las versiones CSV de las tres tablas curadas. `import_manifest.md` explica el orden de importación; `README_PBIP.md` describe el flujo de trabajo de Power BI.
- **`powerbi/*.md` y `powerbi/dax_medidas.html`** documentan el modelo estrella, relaciones, medidas, diseño de páginas, decisiones visuales y auditoría del dashboard.
- **`docs/`** concentra la ficha y el diccionario de datos, reportes, resultados del EDA, criterios de calidad, recomendaciones y documentación metodológica. El informe final también está organizado por capítulos en `docs/reporte_final/`; `docs/descriptive/` contiene materiales en formato descriptivo.
- **`INDEX.md`** facilita la navegación por documentos. `plan.md` y `copilot_kanban.md` registran el plan y el seguimiento del trabajo.

## Flujo de trabajo

El flujo reproducible principal transforma la fuente una vez y reutiliza sus tablas curadas en los análisis y en Power BI:

```text
data/raw/*.xlsx
      │
      ▼
scripts/run_wrangling.py ──► data/curated/*.parquet
      ├── scripts/run_geo.py ──► data/geo/*.geojson + outputs/figuras_eda/05_mapa_zmg.png
      ├── notebooks/02_eda.ipynb ──► outputs/figuras_eda/ + outputs/tablas_kpi/
      └── scripts/export_powerbi_inputs.py ──► powerbi/inputs/*.csv
```

1. **Preparar el entorno.** Se requiere Python y las dependencias de `requirements.txt`. Desde la raíz:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   En Windows, activa el entorno con `.venv\Scripts\activate`.

2. **Procesar los datos.** Ejecuta el pipeline con la ruta del Excel de origen:

   ```bash
   python scripts/run_wrangling.py \
     --input "data/raw/dataset_vialidad_guadalajara 26A.xlsx" \
     --out data/curated
   ```

   La limpieza estandariza nombres de columnas, trata fechas y valores numéricos, limita retrasos al rango configurado y conserva únicamente los registros con coordenadas dentro de la extensión espacial establecida. Después materializa la tabla de hechos y las dimensiones de tiempo y zona en Parquet.

3. **Generar los productos geográficos (opcional).** Con las tablas curadas disponibles:

   ```bash
   python scripts/run_geo.py
   ```

   Se actualizan `data/geo/zmg_municipios.geojson` y `outputs/figuras_eda/05_mapa_zmg.png`. La geometría es aproximada y se deriva de los incidentes observados; no debe interpretarse como cartografía oficial.

4. **Repetir el análisis exploratorio (opcional).** Abre y ejecuta `notebooks/02_eda.ipynb` desde Jupyter. El notebook lee `data/curated/` y guarda figuras en `outputs/figuras_eda/` y tablas KPI en `outputs/tablas_kpi/`. Para volver a crear las tablas curadas interactivamente, `notebooks/01_wrangling.ipynb` ejecuta la misma lógica del módulo `src.clean`.

5. **Actualizar los datos para Power BI.** Después del wrangling, ejecuta:

   ```bash
   python scripts/export_powerbi_inputs.py
   ```

   El comando vuelve a generar los CSV en `powerbi/inputs/` y el manifiesto de importación. Los CSV son una exportación de las tablas Parquet, no una fuente independiente.

6. **Abrir el dashboard.** Abre `powerbi/Caso1.pbip` en Power BI Desktop. Para reconstruir o modificar el informe, consulta `powerbi/README_PBIP.md` y las especificaciones de páginas y modelo dentro de `powerbi/`.

## Dependencias

`requirements.txt` declara pandas, NumPy, PyArrow, Matplotlib, Seaborn, GeoPandas, Jupyter y otras bibliotecas de soporte para lectura, análisis y procesamiento geográfico. Las dependencias opcionales comentadas (`fiona` y `rasterio`) se reservan para tareas geoespaciales o de IO avanzadas.

## Guías y referencias del proyecto

- [Índice de documentos](INDEX.md)
- [Ficha del conjunto de datos](docs/datasheet.md) y [diccionario de variables](docs/codebook.md)
- [Informe narrativo-técnico](docs/informe_narrativo_tecnico.md) y [reporte final](docs/REPORTE_FINAL_v2.md)
- [Resultados del análisis exploratorio](docs/reporte_final/03_resultados_eda.md)
- [Guía del proyecto Power BI](powerbi/README_PBIP.md), [modelo estrella](powerbi/modelo_estrella.md) y [relaciones](powerbi/relaciones_modelo.md)

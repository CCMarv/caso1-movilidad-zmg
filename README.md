# Caso 1 — Movilidad en la Zona Metropolitana de Guadalajara

Proyecto de análisis de incidentes viales de la Zona Metropolitana de Guadalajara (ZMG) para abril de 2026. Integra un pipeline de preparación de datos en Python, análisis exploratorio, productos geográficos, documentación metodológica y un dashboard navegable en HTML. La implementación visual en Power BI está diferida: el repositorio conserva sus especificaciones y artefactos de trabajo, pero no un informe Power BI terminado.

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
│   ├── reporte_final/       # Informe final dividido por capítulos
│   └── dashboard_mockup.html # Dashboard navegable de esta iteración
├── notebooks/
│   ├── 01_wrangling.ipynb   # Ejecución y revisión de la limpieza
│   └── 02_eda.ipynb         # Análisis exploratorio y exportación de resultados
├── outputs/
│   ├── figuras_eda/         # Gráficas estáticas del análisis
│   └── tablas_kpi/          # Tablas de apoyo y KPI en CSV
├── powerbi/
│   ├── Caso1.pbip           # Artefacto de trabajo; informe visual pendiente
│   ├── Caso1.Report/        # Actualmente contiene una página sin visuales
│   ├── Caso1.SemanticModel/ # Definiciones de tablas, relaciones y medidas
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

### Dashboard, análisis y documentación

- **`outputs/figuras_eda/`** reúne las figuras exploratorias, incluido el mapa estático; **`outputs/tablas_kpi/`** conserva `puntos_criticos_semaforos.csv` y `asociacion_clima.csv`. Son resultados generados a partir de las tablas curadas.
- **`docs/dashboard_mockup.html`** es el dashboard que se puede recorrer en esta iteración: presenta tres vistas (diagnóstico, patrones operativos y recomendación) con navegación por pestañas y gráficas. Sus valores y datos están incrustados en el propio HTML; no se conectan automáticamente con los Parquet, CSV ni con una base de datos. Para verlo, abre el archivo en un navegador; no requiere ejecutar el pipeline ni Power BI. Chart.js se carga desde jsDelivr, por lo que las gráficas necesitan conexión a Internet.
- **`powerbi/Caso1.pbip` y `powerbi/Caso1.SemanticModel/`** son artefactos de trabajo, no el dashboard terminado de esta iteración. Aunque hay definiciones de tablas, relaciones y medidas DAX, la implementación visual en Power BI sigue pendiente: el informe actual solo contiene una página vacía y el seguimiento del proyecto marca la materialización y las páginas como pendientes/en progreso. Las consultas de las tablas también deberán adaptarse al entorno donde se abra el proyecto.
- **`powerbi/inputs/`** contiene exportaciones CSV que preparan una posible carga futura en Power BI. `import_manifest.md` explica el orden de importación; `README_PBIP.md` documenta el flujo previsto para completar el proyecto en Power BI Desktop.
- **`powerbi/*.md` y `powerbi/dax_medidas.html`** documentan el modelo estrella, relaciones, medidas, diseño de páginas, decisiones visuales y auditoría del dashboard.
- **`docs/`** concentra la ficha y el diccionario de datos, reportes, resultados del EDA, criterios de calidad, recomendaciones y documentación metodológica. El informe final también está organizado por capítulos en `docs/reporte_final/`; `docs/descriptive/` contiene materiales en formato descriptivo.
- **`INDEX.md`** facilita la navegación por documentos. `plan.md` y `copilot_kanban.md` registran el plan y el seguimiento del trabajo.

## Flujo de trabajo

El pipeline de datos produce tablas curadas para análisis y exportación. El dashboard HTML actual es una pieza separada: muestra datos incrustados y no se actualiza al volver a ejecutar el pipeline.

```text
data/raw/*.xlsx
      │
      ▼
scripts/run_wrangling.py ──► data/curated/*.parquet
      ├── scripts/run_geo.py ──► data/geo/*.geojson + outputs/figuras_eda/05_mapa_zmg.png
      ├── notebooks/02_eda.ipynb ──► outputs/figuras_eda/ + outputs/tablas_kpi/
      └── scripts/export_powerbi_inputs.py ──► powerbi/inputs/*.csv (insumos para Power BI futuro)

docs/dashboard_mockup.html ──► dashboard navegable con datos incrustados (no conectado al pipeline)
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

5. **Consultar el dashboard de esta iteración.** Abre `docs/dashboard_mockup.html` directamente en un navegador. Las pestañas permiten cambiar entre diagnóstico, patrones operativos y recomendación. El dashboard usa datos codificados en el HTML y no refleja cambios en las tablas curadas; para actualizar sus cifras hay que modificar/regenerar el archivo. Las gráficas dependen de Chart.js cargado desde jsDelivr, así que requieren conexión a Internet.

6. **Preparar datos para el trabajo futuro en Power BI (opcional).** Después del wrangling, ejecuta:

   ```bash
   python scripts/export_powerbi_inputs.py
   ```

   El comando vuelve a generar los CSV en `powerbi/inputs/` y el manifiesto de importación. Los CSV son una exportación de las tablas Parquet, no una fuente independiente; no son necesarios para abrir el dashboard HTML. La construcción del informe Power BI sigue pendiente y está documentada en `powerbi/README_PBIP.md` y las especificaciones del directorio `powerbi/`.

## Dependencias

`requirements.txt` declara pandas, NumPy, PyArrow, Matplotlib, Seaborn, GeoPandas, Jupyter y otras bibliotecas de soporte para lectura, análisis y procesamiento geográfico. Las dependencias opcionales comentadas (`fiona` y `rasterio`) se reservan para tareas geoespaciales o de IO avanzadas.

## Guías y referencias del proyecto

- [Índice de documentos](INDEX.md)
- [Ficha del conjunto de datos](docs/datasheet.md) y [diccionario de variables](docs/codebook.md)
- [Informe narrativo-técnico](docs/informe_narrativo_tecnico.md) y [reporte final](docs/REPORTE_FINAL_v2.md)
- [Resultados del análisis exploratorio](docs/reporte_final/03_resultados_eda.md)
- [Guía del proyecto Power BI](powerbi/README_PBIP.md), [modelo estrella](powerbi/modelo_estrella.md) y [relaciones](powerbi/relaciones_modelo.md)

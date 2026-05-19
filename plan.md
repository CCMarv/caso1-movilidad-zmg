# Plan de Desarrollo — Caso 1: Movilidad ZMG

> **Documento de gestión técnica.** Operacionaliza los marcos teóricos de Munzner, Knaflic, Wilke, Wickham, Cleveland & McGill, Tufte, Cairo y The Turing Way sobre el dataset `movilidad_zmg_abril2026` (12 columnas, 500 filas). El entregable terminal es un **Dashboard Power BI dinámico** sustentado por un **pipeline de preparación en Python** y un **reporte técnico-narrativo**.

---

## 0. Resumen ejecutivo

| Bloque | Contenido | Tecnología |
|---|---|---|
| Backend de datos | Wrangling, validación, EDA, materialización de tablas star-schema | Python · Pandas · Matplotlib · Seaborn |
| Capa analítica visual | Modelo relacional, medidas DAX, dashboards interactivos, mapas | Power BI Desktop · DAX |
| Capa narrativa | Reporte explicativo con anotaciones preatencionales | Markdown + exports PNG/SVG |
| Documentación | Codebook, datasheet, README, auditoría reproducible | Markdown + Git |

**Restricciones operativas:** R y `tidyverse` quedan excluidos. Todo wrangling, KPI y EDA se ejecuta en Python. Power BI se conecta a un único `parquet`/`csv` curado, no al crudo.

**Universo de datos auditado** (extraído del análisis preliminar consignado en `Descripcion/Caso1.md`):

| Atributo | Tipo | Cardinalidad / Rango observado |
|---|---|---|
| `ID_Reporte` | Identificador único | 500 valores únicos |
| `Fecha` | Temporal | Abril 2026 |
| `Zona` | Nominal | 4 niveles dominantes: Tonalá (137), Zapopan (130), Centro (123), Tlaquepaque (110) |
| `Tipo_Incidente` | Nominal | ≥ 9 niveles (Accidentes, Semáforos descompuestos, Congestión por evento, Baches, …) |
| `Severidad` | Ordinal | Baja / Media / Alta |
| `Tiempo_Retraso_Min` | Cuantitativo continuo | μ = 61.42 min · max = 120 min |
| `Estado` | Nominal | Atendido / En proceso / Pendiente |
| `Latitud`, `Longitud` | Espacial cuantitativo | Bounding box ZMG ≈ [20.5, 20.9] × [−103.55, −103.15] |
| `Hora` | Ordinal cíclico (0–23) | Picos: 13:00, 15:00, 20:00 |
| `Clima` | Nominal | Lluvia (175) / Soleado (164) / Nublado (161) |
| `Fuente` | Nominal | Reporte ciudadano, SSPMG, etc. |

---

## FASE 1 · Conceptualización y Abstracción (What–Why–How)

### 1.1 Abstracción de datos (Munzner, cap. 2)

**Ítem** = un registro de incidente vial. El conjunto de datos es **tabular plano** (filas × columnas), con una **referenciación espacial implícita** (lat/lng) y una **temporal implícita** (fecha+hora). No existen enlaces explícitos entre ítems; los enlaces se generan en el modelo relacional (Fase 4) mediante claves a dimensiones.

**Clasificación formal de atributos.** Esta tabla es vinculante para toda decisión de codificación visual ulterior:

| Atributo | Clase Munzner | Subtipo | Justificación |
|---|---|---|---|
| `ID_Reporte` | Categórico | Nominal | Identificador, no admite orden ni aritmética |
| `Fecha` | Ordenado | Temporal (calendario) | Orden total con distancia uniforme (días) |
| `Hora` | Ordenado | Temporal cíclico | 23→0 cierra el ciclo; tratar como diurno-nocturno |
| `Zona` | Categórico | Nominal | Etiquetas administrativas sin jerarquía intrínseca |
| `Tipo_Incidente` | Categórico | Nominal | Taxonomía operativa sin orden |
| `Severidad` | Ordenado | Ordinal (Baja < Media < Alta) | Orden sin distancia métrica garantizada |
| `Tiempo_Retraso_Min` | Cuantitativo | Continuo · escala ratio | Cero absoluto, diferencias y cocientes válidos |
| `Estado` | Categórico | Nominal | Tres etiquetas operativas |
| `Clima` | Categórico | Nominal | Tres condiciones meteorológicas |
| `Fuente` | Categórico | Nominal | Origen del reporte |
| `Latitud` / `Longitud` | Cuantitativo espacial | Continuo · posicional | Coordenada geográfica inalterable; no se reescala |

**Acciones de consulta (Munzner, cap. 3).** Se definen tres familias jerárquicas:

| Acción | Operacionalización en el Caso 1 |
|---|---|
| **Identify (lookup)** | Localizar los nodos puntuales (subconjunto de los ≥ 600 puntos críticos documentados) donde coinciden `Tipo_Incidente == "Semáforos descompuestos"` y `retraso ≥ p90` |
| **Compare** | Comparar avenidas/zonas en retraso promedio; comparar el comportamiento por franja horaria y por clima |
| **Summarize** | Producir KPIs agregados de la ZMG (volumen total, retraso medio, severidad modal) para la capa estratégica |

### 1.2 Transición exploratorio → explicativo (Knaflic)

El proyecto **deja atrás la exploración abierta al concluir la Fase 3**. A partir de Fase 4 todo artefacto visual está subordinado a una conclusión específica.

**Gran Idea (Big Idea — Knaflic, cap. 1).** Una sola oración accionable:

> *La congestión sistémica de la ZMG en abril de 2026 está concentrada en un eje operativo: cuatro zonas (Tonalá, Zapopan, Centro, Tlaquepaque) y dos tipos de incidente (semáforos descompuestos y congestión por evento) explican la mayor parte del retraso, y se amplifican en tres ventanas horarias (13:00, 15:00, 20:00); intervenir esos tres ejes — geográfico, operativo y temporal — mediante sincronización semafórica priorizada por franja horaria reduce el retraso promedio operativo en un margen medible.*

**Audiencia primaria.** Tomadores de decisiones operativas con autoridad para reasignar recursos semafóricos y de tránsito:

| Audiencia | Rol | Decisión esperada |
|---|---|---|
| Dirección de Movilidad municipal (Guadalajara · Zapopan · Tlaquepaque · Tonalá) | Operativo | Reasignar cuadrillas y priorizar nodos para mantenimiento semafórico |
| SEMOV Jalisco | Estratégico | Aprobar sincronización por corredor |
| Comité técnico UDG | Académico | Validar rigor analítico del entregable |

Audiencias secundarias (cuadros operativos de tránsito, ciudadanía) **no son destinatarios primarios** del dashboard explicativo y no deben dictar decisiones de codificación visual.

### 1.3 Mapeo estético inicial (Wilke, cap. 2)

**Principio rector.** El canal más preciso se asigna a la variable más crítica para la decisión. Como la variable crítica es `Tiempo_Retraso_Min` (cuantitativo), se mapea a posición/longitud en escala común. Color queda reservado para categorías de bajo número.

| Variable | Canal visual primario | Canal redundante (si aplica) | Escala |
|---|---|---|---|
| `Tiempo_Retraso_Min` | Posición eje Y (barras) · longitud | — | Lineal, inicio en cero |
| `Zona` | Color categórico (4 tonos discretos) | Posición eje X (agrupado) | Discreta · paleta segura para daltonismo |
| `Tipo_Incidente` | Posición eje X (barras) | Color en mapas | Discreta ordenada por frecuencia |
| `Severidad` | Luminancia ordinal | Tamaño en mapa | Secuencial monocromática (no divergente) |
| `Hora` | Posición eje X cíclico (0–23) | — | Ordinal lineal |
| `Clima` | Faceta (small multiples) | — | Discreta · 3 paneles |
| `Latitud` / `Longitud` | Posición geográfica nativa | — | Proyección Web Mercator (Power BI) |
| `Estado` | Forma o ícono | — | Discreta · 3 símbolos |

**Reglas duras de escala (vinculantes):**
1. Eje Y siempre inicia en 0 cuando codifica magnitud (retraso, frecuencia). No truncamiento.
2. Una variable cuantitativa = un canal de magnitud. Prohibido duplicar codificación sobre tamaño y color simultáneamente para la misma variable.
3. Color secuencial solo para variables ordinales/continuas. Color categórico solo para nominales con ≤ 7 niveles.

---

## FASE 2 · Preparación y Transformación de Datos

### 2.1 Tidy Data (Wickham) adaptado a Pandas

El dataset crudo ya cumple parcialmente las tres reglas de Tidy Data:

1. **Cada variable es una columna.** Cumple.
2. **Cada observación es una fila.** Cumple (un incidente = una fila).
3. **Cada tipo de unidad observacional es una tabla.** No cumple: la tabla mezcla observaciones del incidente con atributos descriptivos del clima, zona y tipo. Esta violación se resuelve en Fase 4 al desnormalizar al modelo estrella; en Fase 2 la salida tidy es la **tabla canónica de hechos** sin separación.

### 2.2 Estructura del proyecto

```text
caso1_movilidad_zmg/
├── data/
│   ├── raw/
│   │   └── movilidad_zmg_abril2026.xlsx       # Inmutable. Solo lectura.
│   └── curated/
│       ├── fct_incidentes.parquet             # Tabla de hechos limpia
│       ├── dim_tiempo.parquet
│       ├── dim_zona.parquet
│       ├── dim_clima.parquet
│       ├── dim_tipo_incidente.parquet
│       └── dim_severidad.parquet
├── notebooks/
│   ├── 01_wrangling.ipynb
│   ├── 02_eda.ipynb
│   └── 03_kpi_export.ipynb
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── ingest.py
│   ├── clean.py
│   ├── kpi.py
│   └── export.py
├── docs/
│   ├── codebook.md
│   ├── datasheet.md
│   └── decisiones_visuales.md
├── outputs/
│   ├── figuras_eda/
│   └── tablas_kpi/
├── powerbi/
│   ├── dashboard.pbix
│   └── dax_measures.md
├── README.md
└── requirements.txt
```

### 2.3 Pipeline de wrangling — Pandas con method chaining

El siguiente módulo es **canónico**. No contiene placeholders; cada paso es ejecutable.

```python
# src/clean.py
"""
Pipeline de limpieza canónico para Caso 1 - Movilidad ZMG.
Estricto equivalente Pandas de filter / mutate / summarize.
"""
from __future__ import annotations
from pathlib import Path
import pandas as pd
import numpy as np

# Bounding box geográfico de la ZMG (validación dura)
BBOX_LAT = (20.50, 20.90)
BBOX_LNG = (-103.55, -103.15)

# Cota operativa de retraso (descarte de outliers no plausibles)
RETRASO_MIN, RETRASO_MAX = 0, 240  # minutos

# Orden ordinal de severidad
SEVERIDAD_ORDEN = ["Baja", "Media", "Alta"]

# Franjas horarias pico identificadas en EDA preliminar
HORAS_PICO = {7, 8, 13, 14, 15, 18, 19, 20}

# Mapeo nominal canónico: zona ZMG -> población (INEGI 2020, proxy estable)
POBLACION_ZMG: dict[str, int] = {
    "Centro": 1_385_629,           # alias usado en el dataset (Centro = GDL central)
    "Zapopan": 1_476_491,
    "Tlaquepaque": 687_127,
    "Tonalá": 569_913,
    "Tlajomulco": 727_750,
    "El Salto": 230_064,
}


def cargar_crudo(path: Path) -> pd.DataFrame:
    """Lectura inmutable del archivo fuente."""
    return pd.read_excel(path, sheet_name="Sheet1")


def normalizar_esquema(df: pd.DataFrame) -> pd.DataFrame:
    """Estandariza nombres de columna a snake_case minúsculas."""
    return df.rename(columns=lambda c: (
        c.strip().lower()
         .replace(" ", "_")
         .replace("á", "a").replace("é", "e").replace("í", "i")
         .replace("ó", "o").replace("ú", "u").replace("ñ", "n")
    ))


def construir_fct_incidentes(df_raw: pd.DataFrame) -> pd.DataFrame:
    """
    Tabla de hechos canónica. Equivale a un encadenamiento
    filter -> mutate -> filter -> deduplicate en estilo tidyverse.
    """
    df_fct = (
        df_raw
        .pipe(normalizar_esquema)
        # mutate: parsing y tipado
        .assign(
            fecha=lambda d: pd.to_datetime(d["fecha"], errors="coerce"),
            hora_int=lambda d: pd.to_numeric(
                d["hora"].astype(str).str.extract(r"(\d{1,2})")[0],
                errors="coerce",
            ).astype("Int8"),
            retraso_min=lambda d: pd.to_numeric(
                d["tiempo_retraso_min"], errors="coerce"
            ),
            severidad=lambda d: pd.Categorical(
                d["severidad"], categories=SEVERIDAD_ORDEN, ordered=True
            ),
            zona=lambda d: d["zona"].astype("string").str.strip(),
            tipo_incidente=lambda d: d["tipo_incidente"].astype("string").str.strip(),
            clima=lambda d: d["clima"].astype("string").str.strip(),
            estado=lambda d: d["estado"].astype("string").str.strip(),
        )
        # mutate: features derivadas
        .assign(
            es_hora_pico=lambda d: d["hora_int"].isin(HORAS_PICO),
            es_lluvia=lambda d: d["clima"].str.lower().eq("lluvia"),
            es_falla_infra=lambda d: d["tipo_incidente"].isin([
                "Semaforos descompuestos",
                "Baches",
                "Fallas electricas",
                "Senalizacion incorrecta",
            ]),
            severidad_num=lambda d: d["severidad"].cat.codes.astype("Int8"),
            franja=lambda d: pd.cut(
                d["hora_int"].astype("Int16"),
                bins=[-1, 5, 11, 16, 20, 23],
                labels=["Madrugada", "Mañana", "Tarde", "Pico nocturno", "Noche"],
            ),
            dia_semana=lambda d: d["fecha"].dt.day_name(),
            es_finde=lambda d: d["fecha"].dt.dayofweek.isin([5, 6]),
        )
        # filter: validación geográfica dura (ZMG bbox)
        .pipe(lambda d: d[d["latitud"].between(*BBOX_LAT, inclusive="both")])
        .pipe(lambda d: d[d["longitud"].between(*BBOX_LNG, inclusive="both")])
        # filter: validación operativa del retraso
        .pipe(lambda d: d[d["retraso_min"].between(RETRASO_MIN, RETRASO_MAX,
                                                   inclusive="both")])
        # deduplicar y reordenar
        .drop_duplicates(subset=["id_reporte"])
        .sort_values(["fecha", "hora_int"])
        .reset_index(drop=True)
    )
    return df_fct


def construir_dim_tiempo(df_fct: pd.DataFrame) -> pd.DataFrame:
    """Dimensión calendario derivada del rango de fechas observado."""
    fechas = pd.date_range(
        df_fct["fecha"].min(), df_fct["fecha"].max(), freq="D"
    )
    dim = pd.DataFrame({"fecha": fechas})
    dim = dim.assign(
        fecha_key=lambda d: d["fecha"].dt.strftime("%Y%m%d").astype("int32"),
        anio=lambda d: d["fecha"].dt.year.astype("int16"),
        mes=lambda d: d["fecha"].dt.month.astype("int8"),
        dia=lambda d: d["fecha"].dt.day.astype("int8"),
        dia_semana=lambda d: d["fecha"].dt.day_name(),
        num_dia_semana=lambda d: d["fecha"].dt.dayofweek.astype("int8"),
        es_finde=lambda d: d["fecha"].dt.dayofweek.isin([5, 6]),
        semana_iso=lambda d: d["fecha"].dt.isocalendar().week.astype("int8"),
    )
    return dim


def construir_dim_zona(df_fct: pd.DataFrame) -> pd.DataFrame:
    """Dimensión zona con población para tasas normalizadas."""
    return (
        df_fct[["zona"]]
        .drop_duplicates()
        .assign(
            zona_key=lambda d: d["zona"].astype("category").cat.codes.astype("int16"),
            poblacion=lambda d: d["zona"].map(POBLACION_ZMG).astype("Int64"),
        )
        .reset_index(drop=True)
    )


def construir_dim_clima(df_fct: pd.DataFrame) -> pd.DataFrame:
    return (
        df_fct[["clima"]]
        .drop_duplicates()
        .assign(
            clima_key=lambda d: d["clima"].astype("category").cat.codes.astype("int8"),
            es_adverso=lambda d: d["clima"].str.lower().isin(["lluvia"]),
        )
        .reset_index(drop=True)
    )


def construir_dim_tipo(df_fct: pd.DataFrame) -> pd.DataFrame:
    return (
        df_fct[["tipo_incidente"]]
        .drop_duplicates()
        .assign(
            tipo_key=lambda d: d["tipo_incidente"].astype("category").cat.codes.astype("int8"),
            es_infraestructura=lambda d: d["tipo_incidente"].isin([
                "Semaforos descompuestos", "Baches",
                "Fallas electricas", "Senalizacion incorrecta",
            ]),
            es_operativo=lambda d: d["tipo_incidente"].isin([
                "Accidentes", "Vehiculos descompuestos",
                "Congestion por evento", "Manifestaciones",
            ]),
        )
        .reset_index(drop=True)
    )


def construir_dim_severidad() -> pd.DataFrame:
    return pd.DataFrame({
        "severidad": SEVERIDAD_ORDEN,
        "severidad_key": [0, 1, 2],
        "peso_relativo": [1.0, 2.0, 3.5],   # ponderación para indices compuestos
    })


def materializar(df_raw: pd.DataFrame, out_dir: Path) -> None:
    """Construye y persiste el esquema estrella curado."""
    out_dir.mkdir(parents=True, exist_ok=True)
    fct = construir_fct_incidentes(df_raw)
    fct.to_parquet(out_dir / "fct_incidentes.parquet", index=False)
    construir_dim_tiempo(fct).to_parquet(out_dir / "dim_tiempo.parquet", index=False)
    construir_dim_zona(fct).to_parquet(out_dir / "dim_zona.parquet", index=False)
    construir_dim_clima(fct).to_parquet(out_dir / "dim_clima.parquet", index=False)
    construir_dim_tipo(fct).to_parquet(out_dir / "dim_tipo_incidente.parquet", index=False)
    construir_dim_severidad().to_parquet(out_dir / "dim_severidad.parquet", index=False)
```

### 2.4 Pipeline de KPIs — equivalentes `summarize()` / `groupby()`

```python
# src/kpi.py
"""KPIs operativos materializados como tablas planas exportables a Power BI."""
from __future__ import annotations
import pandas as pd


def kpi_por_zona(fct: pd.DataFrame) -> pd.DataFrame:
    """KPIs agregados por zona. Orden descendente por retraso medio."""
    return (
        fct.groupby("zona", observed=True)
        .agg(
            n_incidentes=("id_reporte", "count"),
            retraso_medio=("retraso_min", "mean"),
            retraso_p90=("retraso_min", lambda s: s.quantile(0.90)),
            retraso_max=("retraso_min", "max"),
            n_falla_infra=("es_falla_infra", "sum"),
            tasa_falla_infra=("es_falla_infra", "mean"),
            n_hora_pico=("es_hora_pico", "sum"),
            tasa_hora_pico=("es_hora_pico", "mean"),
        )
        .round(2)
        .sort_values("retraso_medio", ascending=False)
        .reset_index()
    )


def kpi_hora_clima(fct: pd.DataFrame) -> pd.DataFrame:
    """Matriz hora x clima para heatmap de Fase 4."""
    return (
        fct.groupby(["hora_int", "clima"], observed=True)
        .agg(
            n_incidentes=("id_reporte", "count"),
            retraso_medio=("retraso_min", "mean"),
        )
        .round(2)
        .reset_index()
    )


def kpi_zona_tipo(fct: pd.DataFrame) -> pd.DataFrame:
    """Matriz zona x tipo de incidente. Soporta gráfico de barras agrupado."""
    return (
        fct.groupby(["zona", "tipo_incidente"], observed=True)
        .agg(
            n_incidentes=("id_reporte", "count"),
            retraso_medio=("retraso_min", "mean"),
        )
        .round(2)
        .reset_index()
    )


def kpi_tasa_falla_por_clima(fct: pd.DataFrame) -> pd.DataFrame:
    """
    Operacionaliza el KPI 'tasa de falla por clima' demandado en Fase 2.
    falla = incidentes con es_falla_infra == True.
    """
    return (
        fct.groupby("clima", observed=True)
        .agg(
            n_total=("id_reporte", "count"),
            n_falla=("es_falla_infra", "sum"),
        )
        .assign(
            tasa_falla=lambda d: (d["n_falla"] / d["n_total"]).round(4),
            cota_falla_lluvia_doc=0.40,   # cota documental de la consigna
        )
        .reset_index()
    )


def kpi_tasa_normalizada(fct: pd.DataFrame, poblacion: dict[str, int]) -> pd.DataFrame:
    """Tasa de incidentes por 1,000 habitantes, por zona."""
    return (
        fct.groupby("zona", observed=True)
        .size().rename("n_incidentes").reset_index()
        .assign(
            poblacion=lambda d: d["zona"].map(poblacion),
            tasa_x1000hab=lambda d: (
                d["n_incidentes"] / d["poblacion"] * 1000
            ).round(4),
        )
        .sort_values("tasa_x1000hab", ascending=False)
    )
```

### 2.5 Codebook y Datasheet (The Turing Way)

Ambos documentos viven en `docs/`. El **Codebook** define cada variable con tipo, dominio y reglas de validación; el **Datasheet** documenta sesgos, cobertura y limitaciones según el modelo de Gebru et al. (2018).

**`docs/codebook.md` — Estructura vinculante:**

| Campo del codebook | Contenido obligatorio |
|---|---|
| Nombre canónico | snake_case post-normalización |
| Nombre original | tal como aparece en el archivo crudo |
| Tipo Munzner | categórico nominal · ordinal · cuantitativo · espacial · temporal |
| Dominio observado | rango numérico o lista de niveles |
| Regla de validación | función Python que define aceptación |
| Tratamiento de faltantes | imputación, descarte o flag |
| Origen / Fuente | fuente que produce el campo |

**`docs/datasheet.md` — Secciones obligatorias:**

1. **Motivación**: por qué se recolectó el dataset y para quién.
2. **Composición**: 500 incidentes en abril 2026, ZMG. Granularidad por evento.
3. **Proceso de recolección**: reportes ciudadanos y registros operativos. Posibles sesgos: subreporte en zonas con baja densidad de denunciantes; sobre-representación de zonas centrales con mayor monitoreo.
4. **Preprocesamiento**: normalización de esquema, descarte de coordenadas fuera de bbox, descarte de retrasos > 240 min.
5. **Usos previstos**: análisis descriptivo, identificación de zonas críticas, propuesta de sincronización. **Uso no previsto**: predicción individual de eventos futuros (el dataset cubre un solo mes).
6. **Limitaciones**: ausencia de volumen vehicular subyacente; clima granulado de forma gruesa (3 niveles); ausencia de severidad estandarizada.

---

## FASE 3 · Análisis Exploratorio de Datos (EDA)

### 3.1 Objetivos de búsqueda (Munzner)

| Tipo de objetivo | Operacionalización en Python |
|---|---|
| **Localizar objetivos conocidos** | Identificar el subconjunto de incidentes de `Semáforos descompuestos` con retraso ≥ p90 — proxy de los puntos críticos documentados (> 600 a nivel ciudad) |
| **Explorar patrones ocultos** | Asociación entre `Clima == "Lluvia"` y tasa de fallas de infraestructura · co-ocurrencia espacial entre baches, accidentes y semáforos |

#### 3.1.1 Localización de puntos críticos

```python
# notebooks/02_eda.ipynb (extracto canónico)
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="white", context="paper")

fct = pd.read_parquet("data/curated/fct_incidentes.parquet")

# Puntos críticos: semáforos descompuestos con retraso en decil superior
mask_semaforo = fct["tipo_incidente"].eq("Semaforos descompuestos")
p90 = fct.loc[mask_semaforo, "retraso_min"].quantile(0.90)

puntos_criticos = (
    fct.loc[mask_semaforo & (fct["retraso_min"] >= p90),
            ["id_reporte", "zona", "latitud", "longitud",
             "retraso_min", "hora_int", "fecha"]]
    .sort_values("retraso_min", ascending=False)
    .reset_index(drop=True)
)
puntos_criticos.to_csv("outputs/tablas_kpi/puntos_criticos_semaforos.csv", index=False)
```

#### 3.1.2 Patrón oculto: lluvia × falla de infraestructura

```python
asociacion_clima = (
    fct.groupby("clima", observed=True)
       .agg(
           n_total=("id_reporte", "count"),
           n_falla=("es_falla_infra", "sum"),
           retraso_medio=("retraso_min", "mean"),
       )
       .assign(tasa_falla=lambda d: (d["n_falla"] / d["n_total"]).round(4))
       .reset_index()
)

# Prueba χ² de independencia: clima × falla de infraestructura
from scipy.stats import chi2_contingency
tabla = pd.crosstab(fct["clima"], fct["es_falla_infra"])
chi2, p_val, dof, _ = chi2_contingency(tabla)
print(f"chi2 = {chi2:.3f}  ·  p = {p_val:.4f}  ·  dof = {dof}")
```

> **Nota técnica:** la cota documental de la consigna afirma que la lluvia incrementa las fallas en hasta 40%. La prueba χ² verifica si la asociación observada en el dataset operativo es consistente con esa cota.

### 3.2 Directorio de visualizaciones EDA (Wilke)

Las visualizaciones de EDA son **descartables** (Wilke cap. 28): no se publican, solo informan diseño. Todas se generan con Matplotlib/Seaborn y se almacenan en `outputs/figuras_eda/`.

#### 3.2.1 Distribuciones — horas pico

```python
fig, ax = plt.subplots(figsize=(8, 4))
sns.histplot(
    data=fct, x="hora_int", bins=24,
    color="#3b5b8a", edgecolor="white", ax=ax,
)
ax.set(xlabel="Hora (0–23)", ylabel="Frecuencia de incidentes",
       title="Distribución horaria — abril 2026 (n=500)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("outputs/figuras_eda/01_hist_hora.png", dpi=150)
plt.close(fig)
```

#### 3.2.2 Densidad — retraso por severidad

```python
fig, ax = plt.subplots(figsize=(8, 4))
for nivel, color in zip(["Baja", "Media", "Alta"], ["#cfd8dc", "#7b9eb4", "#1f4e79"]):
    sub = fct.loc[fct["severidad"] == nivel, "retraso_min"]
    sns.kdeplot(sub, label=nivel, color=color, fill=True, alpha=0.35, ax=ax)
ax.set(xlabel="Retraso (min)", ylabel="Densidad",
       title="Densidad del retraso por severidad — ZMG abril 2026")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(title="Severidad", frameon=False)
fig.tight_layout()
fig.savefig("outputs/figuras_eda/02_kde_severidad.png", dpi=150)
plt.close(fig)
```

#### 3.2.3 Asociación — clima × fallas

```python
# Scatter: tasa de falla diaria vs. condición climática dominante
dia_clima = (
    fct.assign(dia=lambda d: d["fecha"].dt.date)
       .groupby(["dia", "clima"], observed=True)
       .agg(n_total=("id_reporte", "count"),
            n_falla=("es_falla_infra", "sum"))
       .assign(tasa=lambda d: d["n_falla"] / d["n_total"])
       .reset_index()
)

fig, ax = plt.subplots(figsize=(7, 4))
sns.stripplot(
    data=dia_clima, x="clima", y="tasa",
    palette={"Lluvia": "#1f4e79", "Soleado": "#bfa040", "Nublado": "#7a7a7a"},
    jitter=0.18, ax=ax, size=7,
)
sns.pointplot(
    data=dia_clima, x="clima", y="tasa",
    estimator="mean", errorbar=("ci", 95),
    color="black", markers="_", linestyles="", ax=ax,
)
ax.set(xlabel="Clima", ylabel="Tasa diaria de falla de infraestructura",
       title="Tasa diaria de falla × clima — IC 95%")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("outputs/figuras_eda/03_clima_falla.png", dpi=150)
plt.close(fig)
```

#### 3.2.4 Heatmap — co-ocurrencia hora × zona

```python
matriz = (
    fct.groupby(["zona", "hora_int"], observed=True)
       .size().rename("n").reset_index()
       .pivot(index="zona", columns="hora_int", values="n")
       .fillna(0)
)

fig, ax = plt.subplots(figsize=(11, 4))
sns.heatmap(matriz, cmap="rocket_r", cbar_kws={"label": "Incidentes"},
            linewidths=0.4, linecolor="white", ax=ax)
ax.set(xlabel="Hora", ylabel="Zona",
       title="Concentración de incidentes — zona × hora")
fig.tight_layout()
fig.savefig("outputs/figuras_eda/04_heatmap_zona_hora.png", dpi=150)
plt.close(fig)
```

### 3.3 Inventario mínimo de outputs Fase 3

| Artefacto | Ruta | Función |
|---|---|---|
| `puntos_criticos_semaforos.csv` | `outputs/tablas_kpi/` | Insumo para mapa de Fase 5 |
| `asociacion_clima.csv` | `outputs/tablas_kpi/` | Evidencia para narrativa |
| `01_hist_hora.png` … `04_heatmap_zona_hora.png` | `outputs/figuras_eda/` | Exploración interna |
| `anomaly_report.md` | `docs/` | Registro de anomalías y outliers descartados |

---

## FASE 4 · Diseño del Dashboard e Integridad Gráfica (Power BI)

### 4.1 Jerarquía perceptual (Cleveland & McGill, 1984)

Decisiones de codificación **vinculantes** para el dashboard:

| Pregunta analítica | Canal perceptual seleccionado | Visual idiomatico |
|---|---|---|
| ¿Qué zona acumula más retraso? | Posición en escala común | Gráfico de barras horizontales ordenadas |
| ¿Qué tipo de incidente provoca mayor retraso? | Posición en escala común | Gráfico de barras |
| ¿Cuál es la distribución horaria? | Posición + longitud | Histograma / barras |
| ¿Dónde geográficamente? | Posición en plano (x, y) | Mapa de puntos + coropleta |
| ¿Cómo cambia hora × zona? | Saturación (matriz densa) | Heatmap |
| ¿Composición severidad? | Posición + longitud | Barras apiladas 100% o agrupadas |

**Prohibiciones duras:**

- **Pie chart prohibido** para desglose de tipos de incidente. Argumento: comparar ángulos sobre ≥ 5 categorías es perceptualmente inferior a barras. Reemplazo obligatorio: barra horizontal ordenada.
- **Donut chart prohibido**. Equivalente a pie chart con peor data-ink ratio.
- **3D prohibido** en cualquier visual, incluido el mapa.
- **Gauge / velocímetro prohibido** salvo decisión documentada y aprobada por capa estratégica.

### 4.2 Data-Ink Ratio (Tufte)

Lista de eliminación obligatoria en Power BI:

| Elemento | Acción |
|---|---|
| Bordes gruesos en visuales | Eliminar; usar separación por espacio en blanco |
| Sombras y efectos | Apagar en `Format → Visual → Effects` |
| Cuadrículas de fondo densas | Reducir a líneas guía sutiles (alpha ≤ 0.15) en eje primario únicamente |
| Backgrounds con gradiente | Plano · color único `#FFFFFF` o `#FAFAFA` |
| Títulos de visual redundantes | Eliminar cuando el encabezado de página ya define el contexto |
| Leyendas redundantes | Eliminar si el color se anota directamente sobre la serie |
| Etiquetas de eje duplicadas | Eliminar las del eje cuando los valores se etiquetan en cada barra |
| Bordes de tablas | Reducir a línea horizontal entre filas (estilo Tufte minimalista) |

### 4.3 Factor de Mentira (Lie Factor, Tufte)

> Lie Factor = (tamaño del efecto mostrado) / (tamaño del efecto en los datos). Objetivo: 1.0 ± 0.05.

**Reglas de implementación en Power BI:**

1. Eje Y de magnitudes inicia en cero. Esto se configura en `Format → Y-Axis → Start = 0`. Nunca dejar `Auto` para magnitudes; sí para temporales.
2. Cuando se requiera enfatizar variación pequeña, usar gráfico de cambio (Δ) **adicional**, sin truncar el original.
3. Las áreas codifican magnitud solo cuando se mapea por área lineal (no por radio).
4. Las proyecciones del mapa están fijas en Web Mercator (Power BI default). No usar globos 3D.

### 4.4 Causalidad por anotación (Tufte)

Cada visual del dashboard explicativo incluye una **anotación integrada** que explicita el mecanismo causal o limita la inferencia:

| Visual | Anotación obligatoria |
|---|---|
| Retraso medio por zona | "Tlaquepaque concentra mayor retraso medio pese a menor volumen — afectación operativa, no de exposición." |
| Heatmap hora × zona | "Concentración en 13:00, 15:00 y 20:00 coincide con flujos escolar, laboral y nocturno." |
| Asociación clima × falla | "Asociación observada en abril 2026; no implica causalidad climática directa sin control de exposición." |
| Mapa de puntos críticos | "Subconjunto del decil superior de retraso. No representa el universo de los > 600 puntos críticos documentados." |

### 4.5 Andamiaje (Cairo)

| Capa de andamiaje | Especificación |
|---|---|
| Título de página | Una oración accionable, no descriptiva. Ej.: *"Cuatro zonas explican el 80% del retraso operativo"* |
| Subtítulo | Periodo, n, fuente |
| Unidades | Visibles en cada eje: `min`, `n`, `tasa`, `‰` |
| Leyenda | Solo cuando el color codifica una variable independiente del eje |
| Ejes | Limpios, sin marcas redundantes |
| Footnote | Fuente y fecha de corte |
| Elementos 3D | **Prohibidos** sin excepción |

### 4.6 Implementación en Power BI

#### 4.6.1 Modelo de datos — Esquema Estrella

```text
                              ┌─────────────────────┐
                              │     Dim_Tiempo      │
                              │ fecha_key (PK)      │
                              │ fecha               │
                              │ anio, mes, dia      │
                              │ dia_semana          │
                              │ es_finde            │
                              └──────────┬──────────┘
                                         │  1:N
                                         ▼
   ┌────────────────┐            ┌──────────────────────────┐            ┌────────────────────┐
   │   Dim_Zona     │ 1:N        │      Fct_Incidentes      │       N:1  │     Dim_Clima      │
   │ zona_key (PK)  │◀───────────│ id_reporte (PK)          │───────────▶│ clima_key (PK)     │
   │ zona           │            │ fecha_key (FK)           │            │ clima              │
   │ poblacion      │            │ zona_key (FK)            │            │ es_adverso         │
   └────────────────┘            │ clima_key (FK)           │            └────────────────────┘
                                 │ tipo_key (FK)            │
   ┌──────────────────────┐ N:1  │ severidad_key (FK)       │ N:1   ┌──────────────────────────┐
   │ Dim_Tipo_Incidente   │◀─────│ hora_int                 │──────▶│      Dim_Severidad       │
   │ tipo_key (PK)        │      │ retraso_min              │       │ severidad_key (PK)       │
   │ tipo_incidente       │      │ latitud, longitud        │       │ severidad (ord)          │
   │ es_infraestructura   │      │ es_hora_pico             │       │ peso_relativo            │
   │ es_operativo         │      │ es_lluvia                │       └──────────────────────────┘
   └──────────────────────┘      │ es_falla_infra           │
                                 │ estado, fuente           │
                                 └──────────────────────────┘
```

**Reglas de modelado vinculantes:**

| Regla | Justificación |
|---|---|
| Relaciones siempre 1:N (Dim → Fct) | Star schema puro; sin snowflake |
| `Single` direction filtering | Evita ambigüedad en DAX |
| `id_reporte` es la PK de hechos | Único por incidente |
| Toda dimensión expone una `key int` y un `nombre descriptivo` | Optimiza memoria y permite slicers limpios |
| No tablas calculadas en DAX para dimensiones | Se generan en Python; Power BI solo consume |

#### 4.6.2 Medidas DAX — catálogo completo

```dax
-- ==========================================================
-- Bloque 1 · Conteos y volúmenes base
-- ==========================================================

Total Incidentes := COUNTROWS( Fct_Incidentes )

Incidentes con Retraso := 
CALCULATE(
    [Total Incidentes],
    Fct_Incidentes[retraso_min] > 0
)

Incidentes en Hora Pico := 
CALCULATE(
    [Total Incidentes],
    Fct_Incidentes[es_hora_pico] = TRUE()
)

% Hora Pico := 
DIVIDE(
    [Incidentes en Hora Pico],
    [Total Incidentes],
    0
)

-- ==========================================================
-- Bloque 2 · KPIs de retraso (cuantitativo continuo)
-- ==========================================================

Retraso Promedio (min) := 
AVERAGE( Fct_Incidentes[retraso_min] )

Retraso Mediano (min) := 
MEDIAN( Fct_Incidentes[retraso_min] )

Retraso P90 (min) := 
PERCENTILEX.INC(
    Fct_Incidentes,
    Fct_Incidentes[retraso_min],
    0.90
)

Retraso Máximo (min) := 
MAX( Fct_Incidentes[retraso_min] )

Retraso Total (h) := 
DIVIDE(
    SUM( Fct_Incidentes[retraso_min] ),
    60
)

-- ==========================================================
-- Bloque 3 · Comparativos contextuales (Tufte: causalidad por contexto)
-- ==========================================================

Retraso Promedio ZMG := 
CALCULATE(
    [Retraso Promedio (min)],
    REMOVEFILTERS( Dim_Zona )
)

Delta Retraso vs ZMG := 
[Retraso Promedio (min)] - [Retraso Promedio ZMG]

% Desviación vs ZMG := 
DIVIDE(
    [Delta Retraso vs ZMG],
    [Retraso Promedio ZMG],
    0
)

-- ==========================================================
-- Bloque 4 · Tasas de falla y exposición a clima
-- ==========================================================

Incidentes en Lluvia := 
CALCULATE(
    [Total Incidentes],
    Dim_Clima[clima] = "Lluvia"
)

Tasa Incidentes en Lluvia := 
DIVIDE(
    [Incidentes en Lluvia],
    [Total Incidentes],
    0
)

Fallas de Infraestructura := 
CALCULATE(
    [Total Incidentes],
    Fct_Incidentes[es_falla_infra] = TRUE()
)

Tasa Falla por Clima := 
DIVIDE(
    [Fallas de Infraestructura],
    [Total Incidentes],
    0
)

Tasa Falla en Lluvia := 
CALCULATE(
    [Tasa Falla por Clima],
    Dim_Clima[clima] = "Lluvia"
)

Tasa Falla en No-Lluvia := 
CALCULATE(
    [Tasa Falla por Clima],
    Dim_Clima[clima] <> "Lluvia"
)

Incremento Falla por Lluvia (%) := 
DIVIDE(
    [Tasa Falla en Lluvia] - [Tasa Falla en No-Lluvia],
    [Tasa Falla en No-Lluvia],
    0
)

-- ==========================================================
-- Bloque 5 · Tasas normalizadas por exposición poblacional
-- ==========================================================

Población Activa (slicer) := 
SUMX(
    VALUES( Dim_Zona[zona] ),
    CALCULATE( MAX( Dim_Zona[poblacion] ) )
)

Tasa Incidentes x 1000 Hab := 
DIVIDE(
    [Total Incidentes],
    [Población Activa (slicer)],
    0
) * 1000

-- ==========================================================
-- Bloque 6 · Índices compuestos para priorización
-- ==========================================================

Índice de Severidad Ponderada := 
SUMX(
    Fct_Incidentes,
    RELATED( Dim_Severidad[peso_relativo] )
)

Índice de Criticidad := 
VAR _retraso_norm = 
    DIVIDE(
        [Retraso Promedio (min)],
        CALCULATE(
            [Retraso Promedio (min)],
            REMOVEFILTERS( Fct_Incidentes )
        )
    )
VAR _volumen_norm = 
    DIVIDE(
        [Total Incidentes],
        CALCULATE(
            [Total Incidentes],
            REMOVEFILTERS( Fct_Incidentes )
        )
    )
RETURN
    ( _retraso_norm * 0.6 ) + ( _volumen_norm * 0.4 )

-- ==========================================================
-- Bloque 7 · Banderas dinámicas para anotaciones
-- ==========================================================

Es Zona Crítica := 
IF(
    [Delta Retraso vs ZMG] > 0
    && [Total Incidentes] > 
        CALCULATE(
            AVERAGEX( VALUES( Dim_Zona[zona] ), [Total Incidentes] ),
            REMOVEFILTERS( Dim_Zona )
        ),
    "Crítica",
    "Estándar"
)
```

#### 4.6.3 Layout — tres páginas explicativas

| Página | Audiencia | Visuales principales | Big Idea |
|---|---|---|---|
| **P1 · Diagnóstico ZMG** | Estratégica | KPI cards (5) · barras zona · barras tipo · histograma hora · mapa puntos | "Cuatro zonas y dos tipos de incidente concentran el retraso." |
| **P2 · Patrones operativos** | Analítica | Heatmap hora × zona · stacked bars severidad · scatter retraso × hora · matriz tasa falla × clima | "El pico operativo coincide con flujo laboral y eventos masivos." |
| **P3 · Recomendación** | Estratégica + ejecutivo | Mapa coropleta tasa x 1000 hab · ranking de nodos prioritarios · Índice de Criticidad por zona · anotaciones de propuesta | "Sincronización priorizada en 4 corredores reduce el retraso esperado." |

---

## FASE 5 · Visualización Geográfica y Datos Espaciales

### 5.1 Arreglo espacial (Munzner)

**Principio inquebrantable.** `Latitud` y `Longitud` son atributos espaciales **inalterables**: no se reescalan, no se transforman a coordenadas relativas, no se proyectan a un sistema arbitrario. El único arreglo permitido es la proyección cartográfica nativa del visualizador (Web Mercator en Power BI), reconocida como estándar de visualización web.

| Decisión espacial | Implementación |
|---|---|
| Granularidad de puntos | Cada incidente es un marcador individual en la capa de detalle |
| Agregación coropleta | A nivel municipio ZMG: Guadalajara, Zapopan, Tlaquepaque, Tonalá, Tlajomulco, El Salto |
| Métrica coropleta | **Tasa de incidentes por cada 1,000 habitantes** — normaliza por exposición |
| Métrica de puntos | Color = severidad (ordinal, secuencial); tamaño = retraso (cuantitativo continuo) |

### 5.2 Mapa coropleta — preparación del shapefile

Power BI requiere un shapefile/TopoJSON externo para coropletas a nivel municipal. Se utiliza el **Marco Geoestadístico Nacional (INEGI)** filtrado a los 9 municipios de la ZMG. Pasos canónicos:

1. Descargar capa municipal del MGN INEGI (formato shapefile).
2. Filtrar por CVE_ENT = 14 (Jalisco) y CVE_MUN ∈ {039, 044, 051, 070, 097, 098, 101, 120, 124} (ZMG).
3. Convertir a TopoJSON con `mapshaper` (CLI) o equivalente; simplificar a tolerancia 0.5% para no degradar legibilidad.
4. Cargar en Power BI mediante el visual **Shape Map** o **Azure Maps**.

### 5.3 Capa de puntos sobre coropleta (Wilke, cap. 15)

El mapa final superpone tres capas, con jerarquía de luminancia clara:

| Capa | Naturaleza | Codificación visual |
|---|---|---|
| Base | Mapa OSM/Bing | Grises sutiles, baja saturación (luminancia alta) |
| Coropleta municipal | Polígono ZMG | Color secuencial monocromático azul para `Tasa x 1000 Hab` |
| Puntos de incidente | Marcadores | Color secuencial por severidad · tamaño por retraso |

**Contraste de luminancia.** Wilke (cap. 19) exige que el contraste entre marcador y fondo supere ratio 3:1 (WCAG AA). El mapa base se mantiene en grises desaturados (alta luminancia) para garantizar que los puntos críticos (luminancia baja, alta saturación) dominen visualmente sin competencia.

### 5.4 Mapa estático Python (fallback y export)

Cuando Power BI no admita el shapefile o se requiera un export estático para el reporte narrativo, se usa Matplotlib + Contextily/Geopandas. El siguiente bloque es ejecutable:

```python
# notebooks/03_kpi_export.ipynb (extracto)
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

fct = pd.read_parquet("data/curated/fct_incidentes.parquet")

# Convertir incidentes a GeoDataFrame
puntos = gpd.GeoDataFrame(
    fct,
    geometry=gpd.points_from_xy(fct["longitud"], fct["latitud"]),
    crs="EPSG:4326",
)

# Cargar shapefile ZMG previamente filtrado
zmg = gpd.read_file("data/geo/zmg_municipios.geojson").to_crs("EPSG:4326")

# Calcular tasa por municipio
poblacion = {
    "Guadalajara": 1_385_629, "Zapopan": 1_476_491, "Tlaquepaque": 687_127,
    "Tonalá": 569_913, "Tlajomulco": 727_750, "El Salto": 230_064,
}
n_por_zona = fct.groupby("zona").size().rename("n").reset_index()
tasa = n_por_zona.assign(
    poblacion=lambda d: d["zona"].map(poblacion),
    tasa_x1000=lambda d: d["n"] / d["poblacion"] * 1000,
)
zmg = zmg.merge(tasa, left_on="NOMGEO", right_on="zona", how="left")

# Plot
fig, ax = plt.subplots(figsize=(9, 9))
zmg.plot(
    column="tasa_x1000", cmap="Blues", linewidth=0.8,
    edgecolor="white", legend=True, ax=ax,
    legend_kwds={"label": "Incidentes por 1000 hab", "shrink": 0.6},
)
puntos.plot(
    ax=ax,
    color="#b22222",
    markersize=puntos["retraso_min"] / 4,
    alpha=0.55,
    edgecolor="white", linewidth=0.3,
)
ax.set_axis_off()
ax.set_title("ZMG · abril 2026 — Tasa de incidentes y retraso por punto",
             loc="left", fontsize=12, pad=12)
fig.tight_layout()
fig.savefig("outputs/figuras_eda/05_mapa_zmg.png", dpi=200, bbox_inches="tight")
plt.close(fig)
```

### 5.5 Reglas duras para mapas

| Regla | Justificación |
|---|---|
| Cero etiquetas de calle salvo corredores explícitamente analizados (López Mateos, Lázaro Cárdenas, Periférico) | Reducir chartjunk; el lector enfoca en la magnitud |
| Norte arriba | Convención cartográfica; cualquier rotación requiere justificación documentada |
| Escala visible | Tufte: el lector debe poder estimar distancia |
| Leyenda obligatoria para color y tamaño | Wilke cap. 4 |
| Sin sombras 3D ni "elevación" | Tufte: chartjunk |

---

## FASE 6 · Narrativa y Reporte Final

### 6.1 Atributos preatencionales (Knaflic, cap. 3)

El reporte narrativo y la página final del dashboard usan **aislamiento estratégico** de color y tamaño para conducir la atención hacia los nodos accionables.

| Elemento narrativo | Atributo preatencional | Implementación |
|---|---|---|
| Avenida más crítica (López Mateos / Lázaro Cárdenas) | Color saturado vs gris | Un solo elemento en color rojo de alta saturación · resto en gris cool |
| Hora pico más severa (20:00) | Tamaño | Barra de mayor altura con etiqueta directa; resto en altura normal sin etiqueta |
| Zona prioritaria (Tlaquepaque por retraso medio) | Color + anotación | Resaltado y anotación textual directamente sobre el visual |
| Mecanismo causal (clima × falla) | Tipografía bold + flecha | Anotación textual encima del visual |

**Regla:** un máximo de **un (1) foco preatencional por visual**. Múltiples focos diluyen la atención y violan el principio de Knaflic.

### 6.2 Paleta canónica del reporte

| Rol semántico | Color | Hex | Uso |
|---|---|---|---|
| Foco crítico | Rojo saturado | `#B22222` | Elemento más importante de la página |
| Foco secundario | Azul institucional | `#1F4E79` | Comparación / contexto |
| Neutro principal | Gris pizarra | `#5A6473` | Datos del fondo / referencia |
| Neutro suave | Gris claro | `#CFD8DC` | Cuadrícula sutil · márgenes |
| Fondo | Blanco off | `#FAFAFA` | Background de página |
| Texto principal | Casi negro | `#1A1A1A` | Tipografía |

Paleta secuencial para coropletas: ColorBrewer `Blues` 7-step. Paleta categórica para zonas: ColorBrewer `Set2` 4-step (segura para daltonismo).

### 6.3 Arco narrativo (Knaflic)

Estructura obligatoria del reporte y de la presentación final:

| Acto | Contenido | Visuales asociados |
|---|---|---|
| **1 · Contexto** | La ZMG enfrenta una sobrecarga de infraestructura vial documentada: ≥ 600 puntos críticos semafóricos, lluvia que incrementa fallas hasta 40%, corredores como López Mateos con demoras de 3–4 h diarias | KPI cards · mapa base ZMG |
| **2 · Nudo (tensión)** | Los 500 incidentes de abril 2026 confirman una concentración en 4 zonas (Tonalá, Zapopan, Centro, Tlaquepaque) y 2 tipos dominantes (semáforos descompuestos + congestión por evento), amplificados en 3 ventanas horarias (13:00, 15:00, 20:00) | Barras zona · barras tipo · heatmap hora-zona · scatter clima-falla |
| **3 · Desenlace** | Sincronización priorizada por franja horaria en los 4 corredores diagnosticados · monitoreo de fallas en tiempo real · alerta dinámica por clima y eventos. Reducción esperada del retraso medio mediante intervención focalizada | Mapa de nodos prioritarios · Índice de Criticidad por zona · matriz de acciones |

### 6.4 Estructura del reporte técnico (Markdown reproducible)

```text
reporte_final/
├── 00_resumen_ejecutivo.md       (1 página)
├── 01_contexto.md                (2 páginas + 1 visual)
├── 02_datos_y_metodologia.md     (2 páginas + codebook resumido)
├── 03_hallazgos.md               (4–5 páginas + 6 visuales)
├── 04_propuesta_solucion.md      (2 páginas + 2 visuales)
├── 05_limitaciones.md            (1 página)
├── 06_anexo_dax.md               (medidas DAX completas)
├── 07_anexo_python.md            (notebooks renderizados)
└── referencias.bib               (bibliografía)
```

### 6.5 Publicación reproducible (The Turing Way)

El reporte se ensambla a partir de fragmentos Markdown y bloques de código Python ejecutables, garantizando que cualquier auditor pueda reconstruir cada cifra:

| Requisito | Implementación |
|---|---|
| Datos crudos inmutables | `data/raw/` en modo lectura · hash SHA-256 registrado en `docs/datasheet.md` |
| Pipeline auditable | `src/clean.py` versionado en Git · cada commit referenciado |
| Notebooks reproducibles | Semilla aleatoria fija (`np.random.seed(20260419)`); kernels y versiones en `requirements.txt` |
| Visuales reproducibles | Cada figura del reporte se genera desde su bloque de código; sin ediciones manuales en post-producción |
| Decisiones de diseño | `docs/decisiones_visuales.md` registra cada elección de color, escala y canal con justificación bibliográfica |

**`requirements.txt` canónico (mínimo):**

```text
pandas==2.2.*
numpy==1.26.*
matplotlib==3.8.*
seaborn==0.13.*
scipy==1.13.*
pyarrow==15.*
openpyxl==3.1.*
geopandas==0.14.*
contextily==1.5.*
jupyter==1.0.*
```

### 6.6 Lista de verificación de cierre (Wilke + Munzner cap. 4)

Antes de marcar el proyecto como entregable:

| Criterio | Verificación |
|---|---|
| El mensaje principal de cada visual se entiende en ≤ 10 s | ☐ |
| Cada visual responde a una pregunta listada en Fase 1 (acción de consulta) | ☐ |
| Los canales visuales respetan la jerarquía Cleveland-McGill | ☐ |
| Ningún eje Y de magnitud está truncado | ☐ |
| Ningún pie chart, donut o 3D presente | ☐ |
| Cada color cumple función analítica documentada | ☐ |
| Las anotaciones causales están integradas en los visuales clave | ☐ |
| La paleta es accesible para daltonismo (verificado en simulador) | ☐ |
| Las cifras del reporte coinciden bit a bit con las medidas DAX y los notebooks Python | ☐ |
| El codebook documenta cada variable usada en el dashboard | ☐ |
| El datasheet documenta sesgos y limitaciones | ☐ |
| El `README.md` permite reconstrucción completa a partir del crudo | ☐ |

---

## Anexo A · Trazabilidad de marcos teóricos por fase

| Fase | Munzner | Knaflic | Wilke | Wickham/Tidy | Cleveland-McGill | Tufte | Cairo | Turing Way |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | ● | ● | ● | | | | | |
| 2 | | | | ● | | | | ● |
| 3 | ● | | ● | ● | | | | |
| 4 | | | ● | | ● | ● | ● | |
| 5 | ● | | ● | | | ● | | |
| 6 | ● | ● | | | | ● | ● | ● |

## Anexo B · Bibliografía operativa

- Cairo, A. *The Truthful Art*. New Riders, 2016.
- Cleveland, W. S. y McGill, R. (1984). *Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods*. **JASA** 79(387): 531–554.
- Gebru, T. et al. (2018). *Datasheets for Datasets*. arXiv:1803.09010.
- Knaflic, C. N. *Storytelling with Data*. Wiley, 2015.
- Munzner, T. *Visualization Analysis and Design*. CRC Press, 2014.
- The Turing Way Community. *The Turing Way: A handbook for reproducible, ethical and collaborative research*. Zenodo, 2022.
- Tufte, E. R. *The Visual Display of Quantitative Information*, 2ª ed. Graphics Press, 2001.
- Wickham, H. (2014). *Tidy Data*. **Journal of Statistical Software** 59(10).
- Wilke, C. O. *Fundamentals of Data Visualization*. O'Reilly, 2019.

---

*Cierre del documento. Versión 1.0 · 2026-05-19.*
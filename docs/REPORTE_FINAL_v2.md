# Movilidad en la ZMG: análisis de concentración, decisiones y propuesta de intervención

**Materia:** Visualización de Datos
**Programa:** Licenciatura en Inteligencia Artificial y Ciencia de Datos
**Periodo del dataset:** Abril 2026 — 500 incidentes viales
**Fecha:** Mayo 2026

---

## Resumen ejecutivo

La Zona Metropolitana de Guadalajara no tiene un problema de movilidad difuso. Tiene uno concentrado. Esa es la conclusión que emerge de analizar 500 incidentes viales de abril de 2026, y también el principio que guía cada decisión del proyecto.

El análisis identifica tres ejes de concentración. El **geográfico** apunta a Tlaquepaque como foco crítico: cinco de los seis nodos con mayor retraso por semáforos descompuestos están en ese municipio. El **temporal** se condensa en tres ventanas horarias —13:00, 15:00 y 20:00— que concentran los picos de impacto en todas las zonas. El **tipológico** señala dos categorías —semáforos descompuestos y congestión por evento— como las de mayor contribución al retraso operativo. Sobre esa evidencia se construye una propuesta de tres acciones priorizadas de sincronización semafórica.

> *La congestión de la ZMG en abril de 2026 se concentra en cuatro zonas y dos tipos de incidente que se amplifican en tres ventanas horarias; sincronizar semáforos en los nodos del decil superior de retraso es la intervención con mayor impacto potencial.*

---

## 1. Contexto del problema

La ZMG enfrenta una sobrecarga estructural de su red vial: más de 600 puntos críticos semafóricos documentados a nivel ciudad, una taxonomía de incidentes que va de semáforos descompuestos hasta congestión por eventos masivos, y corredores con demoras de varias horas en horario pico. El problema es real y conocido. Lo que falta es priorización accionable.

La consigna del caso combina tres verbos analíticos —**ubicar** zonas críticas, **detectar** horarios de mayor impacto y **proponer** una intervención de sincronización semafórica— que no son equivalentes. Ubicar y detectar son tareas descriptivas que requieren análisis exploratorio y herramientas de comparación. Proponer es comunicación dirigida a una audiencia con autoridad para actuar. Un buen análisis hace las dos cosas.

La **audiencia primaria** del entregable es la Dirección de Movilidad municipal de los cuatro municipios de la ZMG y SEMOV Jalisco, en su rol de tomadores de decisión con capacidad de reasignar cuadrillas y recursos semafóricos. Esa elección tiene consecuencias directas sobre el diseño: el producto final no incluye tablas crudas de 500 filas ni visualizaciones estadísticas exploratorias. Esos artefactos existen y son parte del proceso reproducible, pero no pertenecen al dashboard que la audiencia necesita ver.

---

## 2. Datos y metodología

### 2.1 El dataset

El dataset cubre 500 incidentes viales del mes de abril de 2026, distribuidos en cuatro zonas de la ZMG. Cada registro es un incidente —una fila, una observación— con 12 variables: identificador, fecha, hora, zona, tipo de incidente, severidad, retraso en minutos, latitud, longitud, clima, estado del incidente y fuente del reporte.

### 2.2 Clasificación de variables

Antes de calcular cualquier cifra, el primer trabajo fue clasificar formalmente cada variable. La clasificación no es un trámite: condiciona qué herramientas visuales son válidas y qué operaciones matemáticas tienen sentido sobre cada columna. Aplicar una media a una variable nominal o un color no ordenado a una variable continua no es solo un error estético; es un error de razonamiento.

La siguiente tabla sintetiza la clasificación de cada atributo en el marco de Munzner (2014):

| Variable | Tipo Munzner | Justificación |
|---|---|---|
| `ID_Reporte` | Categórico nominal | Identificador; no admite orden ni aritmética |
| `Fecha` | Temporal (calendario) | Orden total con distancia uniforme en días |
| `Hora` | Temporal cíclico | 23→0 cierra el ciclo; tratar como variable diurna-nocturna |
| `Zona` | Categórico nominal | Etiquetas administrativas sin jerarquía intrínseca |
| `Tipo_Incidente` | Categórico nominal | Taxonomía operativa sin orden |
| `Severidad` | Ordinal (Baja < Media < Alta) | Hay orden; no hay distancia métrica garantizada entre niveles |
| `Tiempo_Retraso_Min` | Cuantitativo continuo (escala ratio) | Cero absoluto; diferencias y cocientes son válidos |
| `Estado` | Categórico nominal | Tres etiquetas operativas sin jerarquía |
| `Clima` | Categórico nominal | Tres condiciones sin orden natural |
| `Fuente` | Categórico nominal | Origen del reporte |
| `Latitud` / `Longitud` | Cuantitativo espacial | Coordenada geográfica inalterable; no se reescala ni normaliza |

Tres implicaciones de esta clasificación condicionan todo lo que sigue. La primera: `Zona`, `Tipo_Incidente`, `Clima` y `Fuente` son etiquetas —no tiene sentido decir que Tonalá es "mayor" que Zapopan—, de modo que su representación natural es un eje categórico o un color discreto. La segunda: `Severidad` tiene orden pero sin distancias fijas entre niveles, lo que descarta usarla como magnitud para calcular promedios directamente. La tercera: `Tiempo_Retraso_Min` es la única variable con magnitud real y cero absoluto, y por eso se usa como el indicador principal de impacto operativo en todos los visuales del dashboard.

Las coordenadas merecen una nota aparte. Su valor solo tiene sentido dentro de su sistema de referencia geográfica; modificarlas —escalarlas, normalizarlas— rompe el significado que el lector ya tiene incorporado: norte arriba, distancias relativas, forma de los municipios. La regla del proyecto es estricta: las coordenadas se usan exactamente como vienen del dataset.

### 2.3 Abstracción de tareas analíticas

Con las variables clasificadas, el siguiente paso fue definir qué tipo de tarea analítica demanda cada pregunta del caso. Munzner (2014) distingue tres familias de acciones de consulta que determinan qué gráfico tiene sentido para cada pregunta.

**Localizar objetivos conocidos** corresponde a identificar el subconjunto de incidentes de semáforos descompuestos con retraso en el percentil 90 o superior —proxy de los puntos críticos documentados a nivel ciudad. Esta tarea demanda un filtro preciso y una tabla o mapa de puntos como resultado.

**Comparar** corresponde a contrastar el retraso promedio entre zonas y el comportamiento por franja horaria y por clima. Esta tarea demanda barras horizontales (para comparar magnitudes entre categorías nominales) y un histograma o heatmap (para comparar distribuciones a lo largo del tiempo).

**Resumir** corresponde a producir KPIs agregados de la ZMG —volumen total, retraso medio, percentil 90— para la capa estratégica del dashboard. Esta tarea demanda tarjetas KPI y medidas de agregación simples.

### 2.4 Pipeline de preparación de datos

La transformación de los datos sigue el principio de **datos crudos inmutables**: el archivo original nunca se modifica; toda transformación produce tablas nuevas en una carpeta de salida curada. La estructura resultante es un esquema estrella: una tabla central de hechos con los 500 registros de incidentes, rodeada de tablas de dimensión para zona, tiempo, clima, tipo de incidente y severidad, todas con relaciones 1:N de dimensión a hecho.

Se aplicaron tres reglas de validación al correr el pipeline. Toda fila con coordenadas fuera del bounding box de la ZMG (latitud fuera de [20.50, 20.90], longitud fuera de [−103.55, −103.15]) se excluye como dato geográfico inválido. Valores de retraso fuera del rango operativo [0, 240] minutos se descartan como errores de captura. Horas no parseables se imputan a 0 y se registran. En el corte de abril de 2026, las tres reglas resultaron en cero modificaciones: el dataset llegó limpio en todos los frentes.

### 2.5 Sesgos declarados

El análisis reconoce dos limitaciones estructurales que acotan el lenguaje de todo el reporte. El primero es un **sesgo de reporte**: los incidentes provienen de reportes ciudadanos y operativos, lo que puede sobrerrepresentar las zonas con mayor penetración de aplicaciones móviles, no necesariamente las que tienen más incidentes reales. El segundo es una **cobertura temporal de un solo mes**, que impide cualquier conclusión sobre estacionalidad o tendencia interanual.

Estos sesgos no invalidan el análisis, pero sí acotan el lenguaje admisible. El reporte habla de **asociaciones observadas en abril de 2026**, no de causalidad general.

### 2.6 Decisiones de codificación visual

La selección de canales visuales está condicionada a la clasificación de variables de §2.2 y a la jerarquía de precisión de Cleveland y McGill (1984): la posición sobre escala común es el canal más preciso para comparar magnitudes, seguida por la longitud, y mucho más abajo por el ángulo y el área. La variable más crítica para la decisión —`Tiempo_Retraso_Min`— se mapea siempre a posición en eje con inicio en cero. El color queda reservado para categorías nominales con pocos niveles, con paletas seguras para daltonismo (ColorBrewer Set2 para categorías, Blues para escalas secuenciales).

Cuatro reglas son no negociables en todos los visuales del proyecto: el eje de magnitud arranca siempre desde cero; gráficos de pastel y donut están prohibidos porque comparar ángulos sobre múltiples categorías es perceptualmente inferior a comparar posiciones; el 3D está prohibido porque añade una dimensión que no codifica ningún dato; y todo elemento que no represente un dato —bordes decorativos, sombras, cuadrículas densas— está eliminado.

---

## 3. Hallazgos del análisis exploratorio

Las siguientes secciones reportan las distribuciones analizadas durante el EDA y los hallazgos que sustentan cada decisión del dashboard. Las figuras generadas en esta fase son **exploratorias**: se produjeron para entender los datos, no como producto final. Su rol aquí es documentar la evidencia con la que se construyeron las visualizaciones explicativas.

### 3.1 Concentración horaria

El histograma de la distribución horaria de incidentes muestra que el flujo no es uniforme a lo largo del día. Se identifican tres picos claros: alrededor de las **13:00**, **15:00** y **20:00**, que coinciden respectivamente con el regreso del turno matutino escolar y comercial, el inicio del turno vespertino y el retorno nocturno hacia los municipios periféricos. Esta concentración temporal tiene una implicación operativa directa: una intervención semafórica focalizada en esas tres ventanas tiene un retorno desproporcionado respecto a una intervención distribuida uniformemente durante las 24 horas.

### 3.2 Retraso por severidad

El análisis de densidad del retraso por nivel de severidad (Baja, Media, Alta) revela solapamiento alto entre los tres grupos. El retraso medio del dataset es **μ = 61.42 minutos** y el máximo registrado es de 120 minutos, pero esos valores no se distribuyen ordenadamente según la severidad reportada: hay incidentes de severidad Baja con retrasos similares a los de Alta. Esto confirma que la severidad es información útil pero no predice por sí sola la magnitud del retraso, y justifica por qué el dashboard usa `retraso_min` —cuantitativo continuo— como magnitud principal en lugar de la variable ordinal.

### 3.3 Clima y fallas de infraestructura — un hallazgo contraintuitivo

La consigna del caso afirma que la lluvia incrementa las fallas de infraestructura hasta en un 40%. Los datos de abril muestran un resultado distinto:

| Clima | Incidentes | Tasa de falla de infraestructura | Retraso promedio (min) |
|---|---:|---:|---:|
| Lluvia | 175 | 0.2057 | 60.82 |
| Nublado | 161 | 0.1863 | 60.71 |
| Soleado | 164 | 0.2317 | 62.76 |

La tasa de falla no es máxima bajo lluvia: es ligeramente más alta bajo cielo soleado (23.2%) que bajo lluvia (20.6%), y el retraso promedio en días lluviosos (60.8 min) no supera al de días soleados (62.8 min). Una prueba χ² de independencia entre clima y tipo de falla (infraestructura vs. operativa) refuerza esta lectura.

Cairo (2016) advierte que este tipo de resultado hay que respetarlo aunque contradiga la intuición de la consigna. Hay dos lecturas honestas: el sesgo de reporte puede estar enmascarando el efecto real —si la lluvia desincentiva el reporte ciudadano, los días lluviosos quedan subrepresentados aunque el fenómeno exista en la calle—; o bien un solo mes puede no contener suficiente lluvia intensa para replicar un patrón anual. En cualquier caso, el reporte se restringe a lo que los datos sí muestran: **en abril de 2026, la asociación entre clima y tasa de falla es débil y no replica la cota documental del 40%**.

### 3.4 Distribución por zona y normalización por exposición

El conteo crudo de incidentes por zona muestra una distribución relativamente equilibrada en volumen:

| Zona | Incidentes | Participación |
|---|---:|---:|
| Tonalá | 137 | 27.4% |
| Zapopan | 130 | 26.0% |
| Centro | 123 | 24.6% |
| Tlaquepaque | 110 | 22.0% |
| **Total** | **500** | **100%** |

A primera vista Tonalá luce como la zona más problemática. Pero esa lectura es engañosa, porque los municipios tienen poblaciones muy distintas: Zapopan supera 1.4 millones de habitantes, mientras Tonalá ronda 570 mil. Normalizar por población (tasa de incidentes por 1,000 habitantes) cambia el orden relativo de las zonas y evita que el volumen bruto de una zona más grande eclipse una tasa de incidentes real más alta en una zona pequeña.

### 3.5 Puntos críticos de semáforos descompuestos

Aplicando un filtro doble —tipo de incidente igual a "Semáforo descompuesto" y retraso igual o superior al percentil 90— se obtienen **6 incidentes críticos** con tiempos entre 115 y 120 minutos:

| id_reporte | Fecha | Zona | Retraso (min) | Latitud | Longitud |
|---:|---|---|---:|---:|---:|
| 97 | 2026-04-16 | Tlaquepaque | 119 | 20.677977 | −103.281724 |
| 206 | 2026-04-09 | Tlaquepaque | 120 | 20.710690 | −103.314414 |
| 228 | 2026-04-26 | Tlaquepaque | 118 | 20.626064 | −103.296575 |
| 338 | 2026-04-21 | Centro | 120 | 20.675151 | −103.282426 |
| 475 | 2026-04-26 | Tlaquepaque | 115 | 20.655893 | −103.344936 |
| 499 | 2026-04-09 | Tlaquepaque | 119 | 20.686145 | −103.379285 |

**Cinco de los seis nodos críticos están en Tlaquepaque.** Ese municipio no es el de mayor volumen de incidentes, pero sí el que concentra los retrasos más extremos cuando el semáforo falla. Esa distinción es el sustrato empírico de la propuesta operativa.

---

## 4. Dashboard para la toma de decisiones

El dashboard es la capa explicativa del proyecto. Sus visuales no fueron elegidos por preferencia estética, sino porque cada uno responde a una tarea analítica específica identificada en §2.3.

### 4.1 Modelo de datos

El modelo replica la arquitectura estrella del pipeline: una tabla central de hechos conectada a dimensiones de zona y tiempo mediante relaciones 1:N en dirección única. Sobre ese modelo se implementaron **23 medidas DAX** en siete bloques: conteos base, KPIs de retraso, comparativos contra el promedio metropolitano, tasas por clima e infraestructura, normalización poblacional, índices compuestos y banderas dinámicas para anotaciones.

El **Índice de Criticidad** merece atención. Combina retraso (peso 0.6) y volumen (peso 0.4), ambos normalizados respecto al total ZMG. Es el criterio único de priorización en la página de recomendación, lo que evita que la propuesta final descanse en ningún juicio subjetivo.

### 4.2 Estructura narrativa: tres páginas, tres actos

La estructura del dashboard replica el arco narrativo de tres actos de Knaflic (2015): contexto → tensión → resolución. Cada página tiene una audiencia y un objetivo bien definidos, y los atributos preatencionales —color saturado, tamaño, intensidad— se reservan para guiar el ojo hacia un único foco por página. Tres rojos compiten; ninguno gana.

**Página 1 — Diagnóstico ZMG (contexto).** Dirigida al mando estratégico. Comunica el estado general en pocos segundos mediante cinco tarjetas KPI en fila superior (`Total Incidentes`, `Retraso Promedio`, `Retraso P90`, `% Hora Pico`, `Retraso Total en horas`), seguidas de barras horizontales del retraso promedio por zona ordenadas descendentemente, un gráfico combinado de columnas y línea por tipo de incidente que separa "cuántos" de "cuánto duele cada uno", y un mapa de puntos con tamaño proporcional al retraso. La anotación central de la página: *"Cuatro zonas y dos tipos de incidente concentran la mayor carga de retraso en abril 2026."*

**Página 2 — Patrones operativos (tensión).** Dirigida al mando analítico. Revela la concentración temporal mediante una dispersión de hora versus retraso —con cada uno de los 500 incidentes como un punto, coloreados por severidad— y barras apiladas por severidad y zona. La anotación central: *"Los picos de 13:00, 15:00 y 20:00 concentran la mayor carga de retraso en toda la ZMG."*

**Página 3 — Recomendación (resolución).** Dirigida al mando estratégico y ejecutivo. Una tabla de ranking por Índice de Criticidad, con las dos zonas en la cima resaltadas en rojo saturado mediante formato condicional, un mapa coroplético de la ZMG codificado por ese mismo índice, y una tarjeta dinámica que clasifica cada zona como "CRÍTICA" o "Estable". La propuesta operativa aparece como cuadro de texto en la parte inferior.

---

## 5. Representación geográfica de los incidentes

El mapa estático de la ZMG fue generado con `geopandas` y `matplotlib`, consumiendo una capa vectorial local con los polígonos de los cuatro municipios y la tabla de hechos curada con coordenadas validadas. Cada punto representa un incidente individual; el tamaño se mapea al retraso en minutos. Este mapa cumple una función importante: es la referencia de respaldo estática que garantiza que la dimensión geográfica del análisis no dependa exclusivamente del dashboard interactivo.

La integración en Power BI está proyectada como un **Mapa de formas (Shape Map)** en la tercera página del dashboard, cargando el GeoJSON local con los cuatro polígonos y codificando la coropleta por Índice de Criticidad con paleta secuencial de azul claro a rojo saturado. Hay una limitación técnica admitida explícitamente: este visual no puede superponer puntos individuales sobre la coropleta, de modo que la distribución de incidentes específicos vive en el mapa de puntos de la primera página, mientras que la tercera página se restringe a la magnitud agregada por zona.

En ambos mapas, el fondo usa tonos de alta luminancia para que los marcadores de datos —en colores oscuros o saturados— destaquen sin esfuerzo, siguiendo la recomendación de Wilke (2019) sobre contraste en mapas coropléticos.

---

## 6. Una historia en tres actos

El **primer acto** establece el contexto: la ZMG enfrenta más de seiscientos puntos críticos semafóricos documentados, corredores con demoras de varias horas en horario pico y una taxonomía de incidentes que va de semáforos descompuestos hasta eventos masivos. El problema es real y conocido.

El **segundo acto** introduce la tensión: los 500 incidentes de abril no se distribuyen de manera uniforme. El retraso está concentrado en tres ejes simultáneos: geográficamente (cinco de seis nodos críticos en Tlaquepaque), tipológicamente (dos categorías dominan el retraso operativo) y temporalmente (tres ventanas horarias acumulan los picos). Adicionalmente, los datos del mes no replican la cota documental del 40% de incremento de fallas por lluvia, divergencia que se interpreta con cautela pero no se oculta.

El **tercer acto** propone la resolución: la intervención debe seguir la concentración. Distribuir recursos uniformemente cuando los datos muestran que el retorno se concentra en pocos nodos, pocas horas y pocos corredores es, simplemente, ineficiente.

---

## 7. Propuesta: sincronización semafórica priorizada

La propuesta no es genérica. Está condicionada al patrón de concentración descrito en §3 y al hecho de que cinco de los seis nodos críticos de semáforos descompuestos están en un solo municipio.

**Acción 1 — Sincronización por corredor en los nodos del decil superior.** Las coordenadas de los seis puntos críticos (§3.5) definen un conjunto pequeño de intersecciones donde la falla semafórica produjo retrasos de entre 115 y 120 minutos durante abril. La secuencia concreta es: auditar el estado físico de cada intersección, sincronizar los semáforos del corredor en que se ubican y establecer un protocolo de respuesta rápida ante falla recurrente. La justificación de la priorización en Tlaquepaque es directa: cuando cinco de seis nodos críticos están en una sola zona, el retorno marginal por intervención es máximo ahí.

**Acción 2 — Ajuste de ventanas operativas en las tres franjas pico.** El patrón de 13:00, 15:00 y 20:00 es robusto a través de todas las zonas, lo que significa que la red entra en estrés simultáneo a horas predecibles. La acción consiste en reasignar dotaciones de cuadrillas y agentes viales a esas tres franjas de forma sistemática, no episódica. Esta acción no requiere intervención física; es operación pura.

**Acción 3 — Monitoreo continuo del delta por zona.** La medida `Delta Retraso vs ZMG` calcula cuánto se aparta cada zona del promedio metropolitano. La acción consiste en establecer revisión semanal de esa métrica; cualquier zona cuyo delta crezca sostenidamente durante cuatro semanas detona una revisión técnica. El monitoreo cierra el ciclo: no solo se interviene una vez, sino que se verifica que la intervención produzca el efecto esperado.

Tres elementos hacen defendible esta propuesta. Cada acción tiene evidencia trazable en una sección específica de este reporte. Cada acción está acotada en alcance con un criterio de éxito medible. Y cada acción reconoce sus límites: el monitoreo continuo existe precisamente porque un mes de datos no permite afirmar que la concentración observada se mantendrá.

---

## 8. Limitaciones

El reporte describe **abril de 2026 y nada más**. Cualquier afirmación sobre estacionalidad, tendencia interanual o efectos cíclicos —lluvias, regreso a clases, vacaciones— está fuera de alcance. El sesgo de reporte ciudadano mitiga pero no se elimina con la normalización por habitante. El dataset no incluye aforos vehiculares, lo que impide calcular tasas de incidentes por vehículo-kilómetro —la normalización más informativa para comparar riesgo real. La granularidad climática de tres categorías sin intensidad ni duración limita el análisis de asociación de §3.3. Y la ausencia de diseño experimental impide atribuir causalidad a ninguna de las asociaciones reportadas: todas son correlacionales.

---

## 9. Reproducibilidad

El principio que guía el pipeline es que cualquier cifra de este reporte pueda reconstruirse a partir de los datos crudos y el código, sin intervención manual. Los datos originales son inmutables; todo cálculo está en código versionado; ningún número del reporte fue escrito a mano. La estructura del repositorio separa claramente los datos crudos (solo lectura), los datos curados (salida del pipeline), los notebooks de exploración y los scripts de producción, siguiendo las recomendaciones de The Turing Way Community (2022).

---

## 10. Proyección futura

Con datos de meses adicionales, el análisis podría extenderse en dos direcciones de alto valor. La primera es construir un **mapa de calor zona × hora** con suficiente historia como para separar efectos estructurales de eventos puntuales. Este visual —que en el corte de un mes confirma que las cuatro zonas tienen perfiles horarios distintos y que los tres picos son robustos, aunque con intensidades variables— gana interpretabilidad con series más largas. La segunda es incorporar **aforos vehiculares** que permitan calcular tasas de incidentes por exposición real, convirtiendo el análisis descriptivo actual en uno que pueda comparar riesgo entre zonas con poblaciones y volúmenes de tráfico muy distintos.

La arquitectura del pipeline —datos crudos inmutables, transformación reproducible, esquema estrella con dimensiones extensibles— está diseñada para admitir esas ampliaciones sin reescribir el trabajo existente.

---

## Referencias

Cairo, A. (2016). *The truthful art: Data, charts, and maps for communication*. New Riders.

Cleveland, W. S., & McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *Journal of the American Statistical Association, 79*(387), 531–554. https://doi.org/10.2307/2288400

Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé, H., III, & Crawford, K. (2018). *Datasheets for datasets*. arXiv. https://arxiv.org/abs/1803.09010

Knaflic, C. N. (2015). *Storytelling with data: A data visualization guide for business professionals*. Wiley.

Munzner, T. (2014). *Visualization analysis and design*. CRC Press.

The Turing Way Community. (2022). *The Turing Way: A handbook for reproducible, ethical and collaborative research*. Zenodo. https://the-turing-way.netlify.app

Tufte, E. R. (2001). *The visual display of quantitative information* (2nd ed.). Graphics Press.

Wickham, H. (2014). Tidy data. *Journal of Statistical Software, 59*(10). https://doi.org/10.18637/jss.v059.i10

Wilke, C. O. (2019). *Fundamentals of data visualization: A primer on making informative and compelling figures*. O'Reilly Media. https://clauswilke.com/dataviz

---

*Reporte Final — Caso 1: Movilidad ZMG · Licenciatura en Inteligencia Artificial y Ciencia de Datos · Mayo 2026*

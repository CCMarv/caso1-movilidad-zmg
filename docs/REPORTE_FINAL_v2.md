# Informe narrativo-técnico — Movilidad ZMG (Caso 1)

**Materia:** Visualización de Datos  
**Programa:** Licenciatura en Inteligencia Artificial y Ciencia de Datos  
**Periodo del dataset:** Abril 2026 (500 incidentes)  
**Fecha:** Mayo 2026  

---

## 1. Portada

**Institución:** Universidad de Guadalajara  
**Proyecto:** Caso 1 — Movilidad ZMG  
**Producto asociado:** Dashboard final de toma de decisión (Gate 7 cerrado)  
**Audiencia objetivo:** IMEPLAN y SETRAN (perfil de decisión con baja data literacy)  
**Ejes PIMUS aplicados:** Eficiente + Resiliente  

---

## 2. Resumen ejecutivo

Este reporte resume un análisis descriptivo de 500 incidentes viales de abril de 2026 para una audiencia de decisión pública (IMEPLAN y SETRAN) con baja data literacy.

**Datos observados.** El 75.8 % de los registros supera 30 minutos de retraso [⚠ CORRECCIÓN PENDIENTE: declarar fuente del umbral de 30 min en §7]; el cluster Dinámico presenta 9.5 minutos más de retraso medio que el cluster Pasivo; y 263 incidentes (52.6 %) se clasifican como dinámicos.

**Interpretación.** En el periodo analizado, la carga operativa parece concentrarse en incidentes dinámicos y no distribuida de forma homogénea entre tipos.

**Decisión de diseño.** El dashboard organiza la evidencia en tres páginas (diagnóstico, patrones y recomendación) y traduce la priorización en una cartera de cinco paquetes para los 235 km del Sistema Inteligente de Gestión de la Movilidad (SIGA).

**Utilidad para la audiencia.** El producto facilita priorizar recursos operativos con una ruta trazable entre evidencia, lectura analítica y acción propuesta.

**Límites generales del dato.** El corte temporal corresponde solo a abril de 2026; el umbral de 30 minutos funciona como referencia operativa del caso, no como estándar universal.

---

## 3. Introducción

Este documento presenta el reporte narrativo-técnico del Caso 1 de movilidad en la ZMG y su relación con el dashboard final de apoyo a la decisión.

Su propósito es dejar trazabilidad entre cuatro componentes: dato observado en el EDA, interpretación analítica, decisión de diseño y límites metodológicos.

El alcance temporal se limita a abril de 2026 y al marco de trabajo PIMUS (Eficiente + Resiliente). En consecuencia, el análisis se reporta como descriptivo y no como inferencia causal generalizable.

---

## 4. Planteamiento del problema

El problema se formula como una necesidad de decisión operativa: priorizar, con evidencia mensual verificable, dónde intervenir primero, en qué franjas horarias y sobre qué tipo de incidente vial.

Para responder esa necesidad, el caso se aborda como priorización de cartera y no como solución única, dado que la audiencia debe asignar recursos limitados (cuadrillas, coordinación y sincronización) entre varias zonas y tipos de incidencia.

---

## 5. Objetivos

**Objetivo general**  
Presentar una síntesis narrativa-técnica trazable del análisis de movilidad ZMG para apoyar decisiones públicas.

**Objetivos específicos**

1. Describir el dataset, su cobertura y sus límites en términos auditables.
2. Documentar preparación y limpieza sin alterar cifras del EDA validado.
3. Reportar hallazgos centrales del EDA: 75.8 %, 9.5 min, 52.6 %, Welch p=0.109, Cohen d=+0.227.
4. Justificar decisiones de diseño del dashboard por tarea analítica y audiencia.
5. Declarar trazabilidad de métricas técnicas, limitaciones y estado de reproducibilidad (22/22 MATCH).

---

## 6. Stakeholders

- **IMEPLAN / SETRAN (nivel estratégico):** necesitan identificar prioridades de intervención y justificar asignación de recursos. → Página 3 del dashboard (Recomendación).
- **Equipos técnicos de movilidad (nivel operativo):** necesitan seguimiento por zona y tipo de incidente para programar acciones semanales. → Página 2 del dashboard (Patrones operativos).
- **Equipo académico (evaluación):** necesita verificar coherencia metodológica y trazabilidad entre evidencia y conclusiones. → Páginas 1–3 y este reporte completo.

[⚠ CORRECCIÓN PENDIENTE: verificar que el mapeo stakeholder → página del dashboard es correcto según el producto final.]

El diseño narrativo y visual se adaptó a baja data literacy: se redujo densidad conceptual, se mantuvo terminología estable y se priorizó lectura guiada por tareas.

---

## 7. Descripción del dataset

Se trabajó con 500 registros de incidentes viales de abril de 2026. Cada fila representa un incidente con atributos de fecha/hora, zona, tipo, severidad, retraso, clima, estado, fuente y coordenadas.

La cobertura espacial se concentra en cuatro zonas de la ZMG. En términos geoespaciales, 446/500 registros quedaron georreferenciados para visualización de mapa.

**Umbral de 30 minutos.** [⚠ CORRECCIÓN PENDIENTE: declarar aquí el origen de este umbral. Opciones: (a) proviene de una norma o meta PIMUS; (b) corresponde al percentil X de la distribución observada; (c) fue definido ad hoc por el equipo del proyecto. La opción elegida debe quedar explícita.]

La documentación del dataset (datasheet y codebook) reporta criterios de calidad, usos previstos/no previstos y sesgos potenciales de reporte ciudadano y operativo.

---

## 8. Preparación y limpieza

Se aplicó pipeline reproducible con datos crudos inmutables y salida curada en esquema estrella. La limpieza incluyó estandarización de columnas, parseo temporal, validaciones de rango y trazabilidad de exclusiones.

No se alteraron las cifras protegidas del EDA en esta reescritura. Tampoco se modificó el pipeline hasheado ni artefactos verificados por `scripts/_reproducibility_check.py`.

Como marco operativo de preparación se siguió el principio de datos ordenados de Wickham (2014), y la documentación del dataset se mantuvo en formato datasheet (Gebru et al., 2018).

**22/22 MATCH** significa que los 22 chequeos de reproducibilidad definidos para el cierre devolvieron coincidencia exacta entre artefactos esperados y artefactos observados.

---

## 9. Diseño del dashboard

El diseño se estructuró en tres páginas para responder tareas distintas: diagnóstico agregado (P1), lectura de patrones operativos (P2) y priorización de acción (P3). Como decisión de diseño, se usaron visuales de comparación por posición en escala común para métricas de retraso y conteo.

Se mantuvo el lineamiento C3: cluster Dinámico/Pasivo y cartera de cinco paquetes sobre 235 km SIGA. Se decidió binarizar diez tipos en dos clusters para reducir carga cognitiva en la audiencia objetivo, sin eliminar detalle técnico en tablas de respaldo.

**Cartera de cinco paquetes SIGA.** [⚠ CORRECCIÓN PENDIENTE: listar aquí los cinco paquetes por nombre o descripción breve, de modo que el reporte sea autocontenido sin depender del dashboard. Ejemplo de estructura: Paquete 1 — …; Paquete 2 — …; etc.]

Las mejoras documentadas como ajustes previos (IC 95 %, marcadores cuadrados y panel informativo `(i)`) quedan integradas como parte del diseño final. Referencias documentales: `docs/dashboard_descripcion.md` §15.3 (línea 812) y navegación por teclado en líneas 1200–1205 de la misma documentación.

La selección de codificación sigue a Munzner (2014) para tareas y Cleveland & McGill (1984) para precisión perceptual; la estructura narrativa de páginas retoma el esquema de Knaflic (2015).

---

## 10. Interacción y accesibilidad

Se tradujeron principios de accesibilidad a decisiones concretas del producto:

- **Perceptible:** contraste calculado en tres pares texto/fondo: **4.83:1** (anotaciones), **15.9:1** (texto principal), **7.1:1** (texto secundario), con umbral WCAG AA de 4.5:1 para texto regular (W3C, 2018). Referencia: `docs/dashboard_descripcion.md` §15.3.
- **Operable:** navegación por teclado verificada con atajos 1/2/3 y flechas en el HTML (líneas 1200–1205 de la documentación de dashboard).
- **Comprensible:** anotaciones causales y panel `(i)` para explicar lectura de visuales y límites de interpretación.
- **Robusto:** no dependencia exclusiva del color en mapa P1; se combinan forma (cuadrado/círculo), posición y color.

**Lie Factor = 1.0** obtenido por inspección estructurada en cuatro visuales cuantitativos. Los cuatro criterios aplicados fueron: (1) ejes iniciando desde 0; (2) sin truncamiento de escala; (3) sin representación en 3D; (4) sin codificación de magnitud por tamaño de radio. Criterio base: Tufte (2001). Checklist completo en `powerbi/checklist_data_ink_lie_factor.md`.

[⚠ CORRECCIÓN PENDIENTE: resumir aquí los resultados del checklist para los cuatro visuales auditados, de modo que el reporte sea autocontenido. Basta una tabla de 4 filas × 4 criterios con marca de cumplimiento.]

**Latencia.** El objetivo de diseño es respuesta percibida como inmediata (datos embebidos en el mismo HTML). Este objetivo no ha sido medido instrumentalmente; se comunica como meta de diseño, no como métrica formal. [⚠ CORRECCIÓN PENDIENTE: si se desea conservar el valor <100 ms, citar el criterio de referencia de Nielsen (1993) u otro estándar de UX que justifique ese umbral.]

**Pendiente:** verificación de contraste en zoom 200 %. Criterio de cierre: los tres pares de contraste declarados deben mantenerse o superarse a ese nivel de zoom.

---

## 11. Validación

**Muestra.** Se realizó validación con n=6 usuarios.

**Tareas.** La evaluación se centró en tres tareas: lectura de diagnóstico, comparación entre grupos y priorización operativa.

**Hallazgos.** Se observaron fricciones de legibilidad y de jerarquía visual en anotaciones, junto con variación en tiempos de comprensión y acierto por tarea.

**Ajustes aplicados.** Se reforzó la jerarquía de anotaciones y se añadieron señales redundantes de codificación (forma + color).

**Limitaciones de la evaluación.** El tamaño de muestra es reducido y descriptivo; sus resultados se interpretan como insumo de mejora de diseño y no como evidencia inferencial poblacional. Una evaluación con n ≥ 30 permitiría análisis estadístico del desempeño de usuario y generalización tentativa de hallazgos.

---

## 12. Resultados e interpretación

**Dato observado.** El 75.8 % de los incidentes supera 30 minutos de retraso.  
**Interpretación.** En abril de 2026, el retraso se concentra en valores altos con recurrencia operativa.  
**Implicación para decisión.** Conviene priorizar acciones sobre nodos y franjas con mayor acumulación de retraso.

---

**Dato observado.** El cluster Dinámico supera al Pasivo por 9.5 minutos en retraso medio.  
**Interpretación.** La diferencia sugiere mayor presión operativa asociada al cluster Dinámico.  
**Implicación para decisión.** La priorización puede enfocarse primero en incidencias dinámicas.

---

**Dato observado.** Los tipos dinámicos agrupan 263 incidentes (52.6 %).  
**Decisión de diseño.** Se propone una cartera de cinco paquetes SIGA en lugar de una intervención monolítica (ver §9 para detalle de paquetes).

---

**Dato observado.** Para "Semáforo descompuesto" frente al resto, Welch p=0.109 y Cohen d=+0.227.  
**Interpretación.** La señal es compatible con una diferencia, pero el tamaño de efecto observado es pequeño.  
**Implicación para decisión.** No se recomienda sostener una política única basada solo en ese tipo de incidente.

---

**Dato observado.** La verificación de reproducibilidad reporta 22/22 MATCH.  
**Interpretación.** Las cifras de cierre son reconstruibles dentro del pipeline del proyecto.

---

**Proxy de ahorro.** El valor de 3,419 minutos se reporta como estimación de orden de magnitud, no como impacto causal realizado. [⚠ CORRECCIÓN PENDIENTE: documentar aquí el cálculo que origina ese proxy. Ejemplo esperado: "263 incidentes dinámicos × 9.5 min de diferencia media respecto al cluster Pasivo ≈ 2,499 min; ajustado por [factor X] = 3,419 min." Si el cálculo difiere, corregir la fórmula.]

---

## 13. Limitaciones

**Limitaciones del dato**

- El alcance temporal es de un mes (abril 2026); no permite inferencia estacional o interanual.
- Existe sesgo potencial de reporte por mezcla de fuentes ciudadanas y operativas.
- La cobertura geográfica se resume en cuatro zonas de decisión.
- No se incorporan cinco familias de datos para análisis causal completo: aforos vehiculares, intensidad de lluvia, tiempos semafóricos instrumentados, obra pública detallada y tiempos de respuesta en sitio.
- Puede existir rezago entre incidente real y registro reportado.

**Limitaciones del método**

- El análisis se reporta como descriptivo; no estima efectos causales.
- El umbral de 30 minutos se usa como referencia operativa del caso (ver origen en §7).
- El ahorro de 3,419 minutos se reporta como proxy de orden de magnitud (ver cálculo en §12).

**Limitaciones de visualización**

- Verificación de contraste a 200 % de zoom pendiente (ver criterio de cierre en §10).
- **Lie Factor = 1.0** obtenido por inspección estructurada en cuatro visuales (ver detalle en §10).
- La latencia <100 ms es un objetivo de diseño no medido formalmente (ver §10).

**Limitaciones de validación**

- La validación se realizó con n=6 y alcance no inferencial.
- La evaluación se centró en tareas de uso del dashboard y no en desempeño operativo posterior a la implementación.

---

## 14. Conclusiones

**Aporte principal.** El reporte integra evidencia del EDA en una narrativa trazable para decisión pública, con separación explícita entre dato observado, interpretación y decisión de diseño.

**Decisión que facilita.** Facilita priorizar una cartera de cinco paquetes en 235 km SIGA con base en el patrón Dinámico/Pasivo observado en abril de 2026.

**Estado de reproducibilidad.** Las cifras de cierre son reconstruibles (22/22 MATCH), lo que permite auditoría externa del pipeline.

**Pendientes de trabajo futuro.**

1. Medición formal de latencia con instrumento definido.
2. Verificación completa de accesibilidad en zoom 200 % (criterio de cierre: mantenimiento de ratios WCAG AA).
3. Ampliación temporal y multifuente del análisis para robustecer inferencia.
4. Validación con muestra ampliada (n ≥ 30) para evaluar desempeño de usuario con alcance estadístico.

En línea con la cautela interpretativa recomendada por Cairo (2016, cap. 2) sobre la distancia entre descripción y explicación, y con las prácticas de trazabilidad del The Turing Way Community (2022).

---

## 15. Referencias

Cairo, A. (2016). *The truthful art: Data, charts, and maps for communication*. New Riders.  
Cleveland, W. S., & McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *Journal of the American Statistical Association, 79*(387), 531–554. https://doi.org/10.2307/2288400  
Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., & Crawford, K. (2018). *Datasheets for datasets*. arXiv. https://arxiv.org/abs/1803.09010  
Knaflic, C. N. (2015). *Storytelling with data*. Wiley.  
Munzner, T. (2014). *Visualization analysis and design*. CRC Press.  
Nielsen, J. (1993). *Usability engineering*. Academic Press. [⚠ CORRECCIÓN PENDIENTE: incluir solo si se cita el umbral de latencia en §10; eliminar si se opta por no conservar ese valor.]  
The Turing Way Community. (2022). *The Turing Way*. Zenodo.  
Tufte, E. R. (2001). *The visual display of quantitative information* (2nd ed.). Graphics Press.  
W3C. (2018). *Web Content Accessibility Guidelines (WCAG) 2.1*.  
Wickham, H. (2014). Tidy data. *Journal of Statistical Software, 59*(10). https://doi.org/10.18637/jss.v059.i10

---

## 16. Apéndice: glosario y notas técnicas

### Glosario de términos del proyecto

| Término | Definición |
|---|---|
| Dato observado | Resultado empírico medido en el corte abril 2026. |
| Interpretación | Lectura analítica del equipo sobre el dato observado. |
| Decisión de diseño | Elección de comunicación/visualización para audiencia objetivo. |
| Cluster Dinámico | {Semáforo descompuesto, Congestión por evento, Accidente, Vehículo descompuesto, Manifestación}. |
| Cluster Pasivo | {Inundación, Bache, Obra en vialidad, Señalética errónea, Transporte público detenido}. |
| Lie Factor (Tufte) | Relación entre efecto visual y efecto en datos; documentado por checklist estructurado (ver §10). |
| SIGA | Sistema Inteligente de Gestión de la Movilidad. |
| PIMUS | Plan Integral de Movilidad Urbana Sustentable. |
| WCAG AA | Nivel de conformidad de accesibilidad web; umbral de contraste 4.5:1 para texto regular. |

### Notas técnicas

- **22/22 MATCH:** los 22 chequeos de reproducibilidad definidos para el cierre devolvieron coincidencia exacta entre artefactos esperados y observados. Script de verificación: `scripts/_reproducibility_check.py`.
- **Welch p=0.109, Cohen d=+0.227:** estadísticos usados como señal descriptiva de contraste entre grupos; no se interpretan como evidencia causal.
- **Proxy de 3,419 minutos:** estimación de orden de magnitud. Ver cálculo en §12 [⚠ pendiente de documentar].
- **Lie Factor = 1.0:** resultado de inspección estructurada sobre cuatro visuales. Ver detalle de criterios en §10 y checklist en `powerbi/checklist_data_ink_lie_factor.md`.

---

> **Nota de edición (eliminar antes de entrega final):**  
> Este documento es la versión fusionada (V1 + V2) con marcas de corrección pendiente señaladas como [⚠ CORRECCIÓN PENDIENTE]. Hay 6 marcas distribuidas en §2, §6, §7, §9, §10 y §12. Cada marca indica exactamente qué información falta y qué forma debe tomar. Una vez resueltas todas las marcas, eliminar esta nota y el texto entre corchetes.

---

*Informe narrativo-técnico — Caso 1 Movilidad ZMG · Gate 7 cerrado · Mayo 2026*

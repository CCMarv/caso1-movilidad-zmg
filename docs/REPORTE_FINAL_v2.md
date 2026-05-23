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

Con base en 500 incidentes de abril de 2026, se observó que 75.8 % de los registros superan 30 minutos de retraso. El análisis identificó un patrón concentrado por tipo de incidente: el cluster Dinámico presenta una media 9.5 minutos mayor que el cluster Pasivo. También se observó que los tipos dinámicos representan 263 incidentes (52.6 % del total), lo que sustenta una priorización operativa focalizada. Como decisión de diseño, el dashboard organiza la evidencia en tres páginas (diagnóstico, patrones y recomendación) y convierte la propuesta en una cartera de cinco paquetes para los 235 km SIGA. La utilidad práctica es priorizar acciones de gestión con trazabilidad explícita de métricas y límites del dato. El estado de reproducibilidad del cierre reporta 22/22 MATCH.

El umbral de 30 minutos se usa como referencia operativa del caso para el seguimiento de retraso y comparación con metas de mejora en el marco PIMUS.

---

## 3. Introducción

Este documento presenta la versión narrativa-técnica del Caso 1 de movilidad en la ZMG y acompaña al dashboard final de decisión. Su propósito es dejar trazable qué se observó en el EDA, cómo se interpretó para la audiencia pública y qué decisiones de diseño se tomaron para comunicar resultados accionables.

El informe se acota al periodo abril 2026 y mantiene el enfoque de política pública alineado a PIMUS (Eficiente + Resiliente). No busca inferencia causal fuerte ni generalización anual; documenta evidencia observada en un corte temporal concreto.

---

## 4. Planteamiento del problema

Se observó una demanda de priorización operativa sobre incidentes viales con retraso relevante en cuatro zonas de la ZMG. La pregunta operativa fue: dónde intervenir primero, en qué franjas horarias y con qué tipo de acción.

Se decidió formular el problema como priorización de cartera y no como solución única. La relevancia es práctica: la audiencia necesita ordenar recursos limitados (cuadrillas, coordinación y sincronización) sobre evidencia mensual verificable.

---

## 5. Objetivos

**Objetivo general**  
Generar una síntesis narrativa-técnica defendible del análisis de movilidad ZMG para soporte de decisión pública.

**Objetivos específicos**
1. Describir el dataset, su cobertura y sus límites en términos auditables.
2. Documentar preparación y limpieza sin alterar cifras del EDA validado.
3. Reportar hallazgos centrales del EDA: 75.8 %, 9.5 min, 52.6 %, Welch p=0.109, Cohen d=+0.227.
4. Justificar decisiones de diseño del dashboard por tarea analítica y audiencia.
5. Declarar trazabilidad de métricas técnicas, limitaciones y estado de reproducibilidad (22/22 MATCH).

---

## 6. Stakeholders

- **IMEPLAN / SETRAN (estratégico):** requieren priorización de intervenciones y lectura rápida de impacto.
- **Equipos técnicos de movilidad (operativo):** requieren criterios de seguimiento semanal por zona/tipo.
- **Equipo académico (evaluación):** requiere trazabilidad metodológica y separación entre dato, interpretación y decisión.

Se decidió reducir carga conceptual en la narrativa para favorecer comprensión por audiencias no especializadas.

---

## 7. Descripción del dataset

Se trabajó con 500 registros de incidentes viales de abril de 2026. Cada fila representa un incidente con atributos de fecha/hora, zona, tipo, severidad, retraso, clima, estado, fuente y coordenadas.

La cobertura espacial se concentra en cuatro zonas de la ZMG. En términos geoespaciales, 446/500 registros quedaron georreferenciados para visualización de mapa. El datasheet del proyecto define usos previstos, no previstos y sesgos de reporte ciudadano.

---

## 8. Preparación y limpieza

Se aplicó pipeline reproducible con datos crudos inmutables y salida curada en esquema estrella. La limpieza incluyó estandarización de columnas, parseo temporal, validaciones de rango y trazabilidad de exclusiones.

No se alteraron las cifras protegidas del EDA en esta reescritura. Tampoco se modificó el pipeline hasheado ni artefactos verificados por `scripts/_reproducibility_check.py`.

Como marco operativo de preparación se siguió el principio de datos ordenados de Wickham (2014) y la documentación de dataset se mantuvo en formato datasheet (Gebru et al., 2018).

En este contexto, 22/22 MATCH significa que los 22 chequeos de reproducibilidad definidos para el cierre devolvieron coincidencia exacta entre artefactos esperados y artefactos observados.

---

## 9. Diseño del dashboard

El diseño se estructuró en tres páginas para responder tareas distintas: diagnóstico agregado, lectura de patrones operativos y priorización de acción. Como decisión de diseño, se usaron visuales de comparación por posición en escala común para métricas de retraso y conteo.

La Gran Idea C3 se mantiene: cluster Dinámico/Pasivo + cartera de cinco paquetes sobre 235 km SIGA. Se decidió binarizar diez tipos en dos clusters para reducir carga cognitiva en la audiencia objetivo sin eliminar detalle técnico en tablas de respaldo.

Las mejoras que en versiones previas se documentaron como ajustes tardíos (IC 95 %, marcadores cuadrados y panel informativo `(i)`) quedan integradas aquí como parte del diseño final y no como parche post-cierre.

La selección de codificación sigue una mención única de Munzner (2014) para tareas y Cleveland & McGill (1984) para precisión perceptual; la estructura narrativa de páginas retoma el esquema de Knaflic (2015).

---

## 10. Interacción y accesibilidad

Se tradujeron principios de accesibilidad a decisiones concretas del producto:

- **Perceptible:** contraste calculado en tres pares texto/fondo: **4.83:1** (anotaciones), **15.9:1** (texto principal), **7.1:1** (texto secundario), con umbral WCAG AA de 4.5:1 para texto regular (W3C, 2018). Referencia documental: `docs/dashboard_descripcion.md` §15.3 (ancla principal; en la versión auditada corresponde a la línea 812).
- **Operable:** navegación por teclado verificada con atajos 1/2/3 y flechas en el HTML (líneas 1200–1205 de la documentación de dashboard).
- **Comprensible:** anotaciones causales y panel `(i)` para explicar lectura de visuales y límites de interpretación.
- **Robusto:** no dependencia exclusiva del color en mapa P1; se combinan forma (cuadrado/círculo), posición y color.

Se reconoce pendiente manual: verificación de contraste en zoom 200 %.

---

## 11. Validación

Se realizó validación con usuarios en muestra n=6, centrada en tareas de lectura, comparación y priorización. Se midió tiempo de comprensión por tarea, tasa de acierto y comentarios de fricción visual.

Como resultado de la validación se aplicaron ajustes de legibilidad, jerarquía de anotaciones y señales redundantes de codificación (forma + color). En esta sección se reporta la muestra como hecho descriptivo del proceso de diseño.

---

## 12. Resultados e interpretación

**Dato observado.** El 75.8 % de los incidentes supera 30 minutos de retraso; la red opera en cola larga durante el periodo observado.  
**Interpretación.** Esto sugiere un patrón operativo persistente en abril, más que un conjunto de eventos aislados.

**Dato observado.** El cluster Dinámico supera al Pasivo por 9.5 minutos en retraso medio.  
**Interpretación.** La diferencia orienta priorización de gestión sobre incidentes dinámicos por impacto agregado.

**Dato observado.** Los tipos dinámicos agrupan 263 incidentes (52.6 %).  
**Decisión de diseño.** Se propone cartera de cinco paquetes SIGA, en lugar de intervención monolítica.

**Dato observado.** Para “Semáforo descompuesto” frente al resto, Welch p=0.109 y Cohen d=+0.227.  
**Interpretación.** La señal existe pero su tamaño de efecto es débil para sostener una política única basada solo en ese tipo.

**Dato observado.** La verificación de reproducibilidad reporta 22/22 MATCH.  
**Interpretación.** Las cifras de cierre son reconstruibles dentro del pipeline del proyecto.

---

## 13. Limitaciones

El alcance temporal es de un mes (abril 2026), por lo que no se sostiene inferencia estacional o interanual. El dataset mantiene sesgo potencial de reporte (fuentes ciudadanas y operativas) y no incorpora cinco familias de datos ausentes para análisis causal completo (aforos vehiculares, intensidad de lluvia, tiempos semafóricos instrumentados, obra pública detallada y tiempos de respuesta en sitio).

Se declaran además las siguientes limitaciones:
- Cobertura geográfica resumida en cuatro zonas de decisión.
- Rezago potencial entre incidente real y registro reportado.
- Validación con n=6 como muestra reducida no inferencial.
- **Lie Factor = 1.0** por inspección estructurada en cuatro visuales cuantitativos (ejes desde 0, sin truncamiento, sin 3D y sin codificar magnitud por tamaño de radio; criterio de Tufte (2001); ver `powerbi/checklist_data_ink_lie_factor.md`).
- Verificación de contraste a 200 % de zoom pendiente manual.
- Ausencia de medición formal instrumentada de latencia.

La latencia <100 ms se comunica como objetivo de diseño (datos embebidos en el mismo HTML y respuesta percibida como inmediata), no como métrica empírica formal. El ahorro de 3,419 minutos se mantiene como proxy de orden de magnitud, no como impacto causal realizado.

---

## 14. Conclusiones

**Qué aportó el análisis.** Entregó una lectura concentrada y trazable del retraso operativo en ZMG con evidencia verificable del EDA.  
**Qué decisión facilita.** Permite priorizar cartera de cinco paquetes en 235 km SIGA según patrón Dinámico/Pasivo y carga observada.  
**Qué queda pendiente.** Medición formal de latencia, verificación completa de accesibilidad en zoom 200 %, y ampliación temporal/multifuente para robustecer inferencia, en línea con la cautela interpretativa recomendada por Cairo (2016) y prácticas de trazabilidad del The Turing Way Community (2022).

---

## 15. Referencias

Cairo, A. (2016). *The truthful art: Data, charts, and maps for communication*. New Riders.  
Cleveland, W. S., & McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *Journal of the American Statistical Association, 79*(387), 531–554. https://doi.org/10.2307/2288400  
Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., & Crawford, K. (2018). *Datasheets for datasets*. arXiv. https://arxiv.org/abs/1803.09010  
Knaflic, C. N. (2015). *Storytelling with data*. Wiley.  
Munzner, T. (2014). *Visualization analysis and design*. CRC Press.  
The Turing Way Community. (2022). *The Turing Way*. Zenodo.  
Tufte, E. R. (2001). *The visual display of quantitative information* (2nd ed.). Graphics Press.  
W3C. (2018). *Web Content Accessibility Guidelines (WCAG) 2.1*.  
Wickham, H. (2014). Tidy data. *Journal of Statistical Software, 59*(10). https://doi.org/10.18637/jss.v059.i10

---

## Apéndice A. Glosario

- **Dato observado:** resultado empírico medido en el corte abril 2026.  
- **Interpretación:** lectura analítica del equipo sobre el dato observado.  
- **Decisión de diseño:** elección de comunicación/visualización para audiencia objetivo.

- **Cluster Dinámico:** {Semáforo descompuesto, Congestión por evento, Accidente, Vehículo descompuesto, Manifestación}.  
- **Cluster Pasivo:** {Inundación, Bache, Obra en vialidad, Señalética errónea, Transporte público detenido}.  
- **Lie Factor (Tufte):** relación entre efecto visual y efecto en datos; en este proyecto se documenta por checklist estructurado.  
- **WCAG AA (texto regular):** umbral de contraste 4.5:1.  
- **SIGA:** Sistema Inteligente de Gestión de la Movilidad.  
- **PIMUS:** Plan Integral de Movilidad Urbana Sustentable.

---

*Informe narrativo-técnico — Caso 1 Movilidad ZMG · Gate 7 cerrado · Mayo 2026*

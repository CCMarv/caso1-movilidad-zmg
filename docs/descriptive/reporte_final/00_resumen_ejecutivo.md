# 00 — Resumen Ejecutivo

**Caso 1 · Movilidad en la Zona Metropolitana de Guadalajara · Abril 2026**
**Audiencia:** IMEPLAN/SETRAN — nivel estratégico, decisor de cartera SIGA.
**Eje PIMUS:** Eficiente + Resiliente (encuadre SIGA).

## Gran Idea (Knaflic, 2015)

> **El retraso operativo de la ZMG no es difuso ni se explica por el clima: se concentra en un cluster de cinco tipos de incidente "dinámicos" que pesan ~9.5 min más que los pasivos. Por lo tanto, los 235 km del SIGA deben rediseñarse como cartera de gestión de incidentes — cinco paquetes de inversión, no una sensorización semafórica monolítica.**

## Tres actos del análisis

**Setup — La red ZMG vive en la cola larga.** Sobre 500 incidentes de abril 2026, el **75.8 %** registra retraso > 30 min y el percentil 90 alcanza 107 min. La meta PIMUS (Plan Integral de Movilidad Urbana Sustentable) de reducir 57 % esa proporción exige bajar a ~32.6 %: la **brecha absoluta es de 43.2 puntos porcentuales**. La mediana (63 min) ya es 2.4× la línea base EOD 2023 (Encuesta Origen-Destino IIEG, 26 min). El problema no es de excepciones; es estructural.

**Conflict — Lo que el EDA refuta y lo que confirma.** Tres hallazgos guían la lectura: (a) el **clima no segmenta** el retraso (ANOVA F=0.19, p=0.83; Cohen d=−0.03), refutando la creencia PACmetro de que la lluvia colapsa la red; (b) entre los 10 tipos de incidente emerge un **cluster congestivo de cinco tipos dinámicos** —Semáforo descompuesto, Congestión por evento, Accidente, Vehículo varado, Manifestación— con retraso medio de **65.9 min** frente a **56.4 min** de los cinco pasivos (Inundación, Bache, Obra, Señalética, Transporte público detenido); (c) "Semáforo descompuesto" lidera el ranking (68.2 min, n=55) pero con margen débil (Welch p=0.109, Cohen d=+0.227): **no alcanza por sí solo para justificar inversión monolítica**.

**Resolution — Rediseñar los 235 km SIGA como cartera de gestión (cinco paquetes, no uno).** La recomendación es rediseñar la asignación de los 235 km que el PIMUS asigna al SIGA en proporción al peso empírico de cada tipo dinámico (263 incidentes, 52.6 % del total mensual). Bajo el escenario PACmetro (Programa de Aceleración de la Calidad metropolitana) Indicador 18A de 13 min/incidente de co-beneficio, el portafolio rinde **≈ 3,419 min de ahorro potencial** sobre la bitácora de abril 2026. Los cinco paquetes propuestos son: sensorización + sincronía adaptativa (semáforo), centro de gestión de eventos urbanos (evento), despacho de grúa + carril de emergencia (accidente), protocolo de retiro rápido + asistencia vial (vehículo varado) y coordinación SETRAN con ruteo alternativo en vivo (manifestación).

## Lo que este reporte NO concluye

El dataset cubre cuatro zonas (Centro, Zapopan, Tlaquepaque, Tonalá) y excluye la **periferia invisibilizada** que PACmetro reconoce explícitamente (El Salto, Tlajomulco, Juanacatlán, Ixtlahuacán, Zapotlanejo). Por construcción, esta evidencia habla del núcleo consolidado y del anillo de crecimiento parcial; no del problema metropolitano completo. La sección "Gobernanza ética y limitaciones de cobertura" (cap. 7) detalla los seis sesgos estructurales documentados.

## Entregables

| Artefacto | Ubicación |
|---|---|
| Dashboard explicativo Power BI (3 páginas Knaflic) | `powerbi/Caso1.pbip` |
| Dashboard explicativo HTML standalone (alternativa autocontenida) | `dashboard/dashboard_movilidad_zmg.html` |
| Reporte técnico-narrativo (este documento) | `docs/descriptive/reporte_final/00..07_*.md` |
| Datasheet, Codebook, README | `docs/descriptive/datasheet.md`, `docs/descriptive/codebook.md`, `README.md` |
| Evidencia EDA reproducible | `outputs/eda_hallazgos_pimus.md`, `outputs/figuras_eda/`, `outputs/tablas_kpi/` |
| Bitácora de fuentes externas | `docs/planeacion/notebooklm_log.md` |

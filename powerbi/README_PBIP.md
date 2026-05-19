# Materialización del PBIP (F4-01)

Este documento es la guía operativa para producir `powerbi/Caso1.pbip` y completar la tarjeta **F4-01** del [copilot_kanban.md](../copilot_kanban.md).

## Por qué este README

Un esqueleto PBIP versionado en los commits `c98d587`, `51a2823` y `6dad468` resultó **inválido según el esquema oficial de Microsoft** y fue removido. El error reproducible al abrirlo en Power BI Desktop era:

```
Cannot read 'powerbi/Caso1.pbip':
Property 'semanticModel' has not been defined and the schema does not allow additional properties.
Path 'artifacts[1].semanticModel', line 11, position 22.
Required properties are missing from object: report. Path 'artifacts[1]', line 10, position 5.
```

Causa raíz: el esquema PBIP (`pbipProperties/1.0.0`) solo permite la propiedad `report` por entrada en `artifacts[]`. El SemanticModel se descubre automáticamente vía `datasetReference.byPath` dentro de `Caso1.Report/definition.pbir`, no como artifact separado. Adicionalmente, los stubs declaraban `"version": "4.0"` que activa los formatos **PBIR** y **TMDL** que requerirían subcarpetas `definition/` con archivos `report.json`, `pages/`, `model.tmdl`, etc. — ninguno existía.

Conclusión técnica: construir un PBIP correcto desde texto plano (sin Power BI Desktop) es de alto riesgo. La ruta canónica de Microsoft es generar el PBIP **desde Power BI Desktop** mediante `Save As > Power BI project`. Power BI Desktop produce la estructura completa de archivos correctamente.

Referencias oficiales:
- https://learn.microsoft.com/es-es/power-bi/developer/projects/projects-overview
- https://learn.microsoft.com/es-es/power-bi/developer/projects/projects-report
- https://learn.microsoft.com/es-es/power-bi/developer/projects/projects-dataset

## Prerequisitos

1. **Power BI Desktop** instalado (versión May 2026 o superior).
2. Habilitar características en vista previa: `File > Options and settings > Options > Preview features` → marcar:
   - **Power BI Project (.pbip) save option** (obligatorio).
   - **Store reports using enhanced metadata format (PBIR)** (opcional, recomendado para diffs Git legibles).
   - **Save semantic model using TMDL format** (opcional, recomendado).
3. Reiniciar Power BI Desktop después de habilitar las preview features.

## Flujo paso a paso

### 1. Importar los datos curados

Los CSV listos para importar están en [inputs/](inputs/). Cárgalos en este orden desde `Home > Get data > Text/CSV`:

1. `dim_zona.csv`
2. `dim_tiempo.csv`
3. `fct_incidentes.csv`

Ver [inputs/import_manifest.md](inputs/import_manifest.md) para el manifiesto resumido.

### 2. Crear el modelo estrella

En `Model view`, crear relaciones 1:N según las claves y direcciones de filtro definidas en [relaciones_modelo.md](relaciones_modelo.md). Validar el diseño general contra [modelo_estrella.md](modelo_estrella.md).

### 3. Capturar las medidas DAX

En `Report view > Modeling > New measure`, capturar todas las medidas de [dax_measures.md](dax_measures.md), organizadas en bloques 1 a 7:

- Bloques 1 y 2: [dax_bloque_1_2.md](dax_bloque_1_2.md)
- Bloques 3 a 5: [dax_bloque_3_5.md](dax_bloque_3_5.md)
- Bloques 6 y 7: [dax_bloque_6_7.md](dax_bloque_6_7.md)

### 4. Construir las 3 páginas del dashboard

Seguir los layouts documentados:

- Página 1 — Diagnóstico ZMG: [pagina_1_diagnostico_zmg.md](pagina_1_diagnostico_zmg.md) (cierra F4-06)
- Página 2 — Patrones operativos: [pagina_2_patrones_operativos.md](pagina_2_patrones_operativos.md) (cierra F4-07)
- Página 3 — Recomendación: [pagina_3_recomendacion.md](pagina_3_recomendacion.md) (cierra F4-08)

### 5. Integrar el visual geográfico (F5-03)

Seguir [visual_geo_interactivo.md](visual_geo_interactivo.md). Consume `data/geo/zmg_municipios.geojson` ya generado por [scripts/run_geo.py](../scripts/run_geo.py).

### 6. Anotaciones preatencionales (F6-02)

Aplicar las anotaciones descritas en [anotaciones_preatencionales.md](anotaciones_preatencionales.md) sobre los visuales clave.

### 7. Auditoría visual

Validar el dashboard contra [checklist_data_ink_lie_factor.md](checklist_data_ink_lie_factor.md) antes de guardar como proyecto.

### 8. Guardar como Power BI Project

`File > Save As > Power BI project (.pbip)` → guardar como `Caso1.pbip` directamente en `powerbi/`. Power BI Desktop generará automáticamente la estructura correcta:

```
powerbi/
├── Caso1.pbip
├── Caso1.Report/
│   ├── definition.pbir
│   ├── definition/        (si PBIR habilitado) o report.json (legacy)
│   └── .platform
└── Caso1.SemanticModel/
    ├── definition.pbism
    ├── definition/        (si TMDL habilitado) o model.bim (legacy)
    └── .platform
```

## Verificación

1. Cerrar Power BI Desktop y reabrir `Caso1.pbip`. Confirmar que abre **sin errores**.
2. Validar que las 3 páginas, el modelo estrella y todas las medidas DAX están presentes.
3. Ejecutar `git status` para listar los archivos que Power BI Desktop generó.
4. Verificar que `.pbi/localSettings.json` y `.pbi/cache.abf` están excluidos por Git (ya cubiertos por `.gitignore`).
5. Commit con un mensaje del estilo: `F4-01: materializar Caso1.pbip desde Power BI Desktop`.

## Cierre de tarjetas dependientes

Al completar este flujo, marcar como **Completadas** en [copilot_kanban.md](../copilot_kanban.md): **F4-01**, **F4-06**, **F4-07**, **F4-08**, **F5-03**, **F6-02**. Luego ejecutar la validación final **F6-03** (checklist de 12 criterios) sobre el dashboard real.

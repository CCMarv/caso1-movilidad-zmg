# F1-01 · Tabla validada de abstracción de atributos (Munzner)

## Resultado de validación

Se validó que cada atributo del dataset `movilidad_zmg_abril2026` quede clasificado una sola vez, sin contradicciones entre tipo y uso analítico.

| Atributo | Clase Munzner | Subtipo | Regla de uso |
|---|---|---|---|
| `ID_Reporte` | Categórico | Nominal | Identificador único; no se agrega como magnitud |
| `Fecha` | Ordenado | Temporal (calendario) | Agregación diaria/semanal con orden natural |
| `Hora` | Ordenado | Temporal cíclico | Análisis por franja y hora pico (0–23) |
| `Zona` | Categórico | Nominal | Segmentación territorial de incidentes |
| `Tipo_Incidente` | Categórico | Nominal | Clasificación operativa de evento |
| `Severidad` | Ordenado | Ordinal | Orden estricta: Baja < Media < Alta |
| `Tiempo_Retraso_Min` | Cuantitativo | Continuo (ratio) | KPI principal de magnitud operativa |
| `Estado` | Categórico | Nominal | Estado de atención (operación) |
| `Clima` | Categórico | Nominal | Contexto meteorológico de ocurrencia |
| `Fuente` | Categórico | Nominal | Origen del reporte |
| `Latitud` | Cuantitativo espacial | Continuo | Posición geográfica en mapa |
| `Longitud` | Cuantitativo espacial | Continuo | Posición geográfica en mapa |

## Criterio de salida

- [x] Cada atributo aparece una sola vez.
- [x] No hay superposición de clase (nominal/ordinal/cuanti/espacial/temporal).
- [x] La clasificación es consistente con el plan base (`plan.md`).

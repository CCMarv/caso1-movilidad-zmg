# Relaciones 1:N del Modelo de Datos

## Relaciones obligatorias
| Desde (Dimension) | Hacia (Hechos) | Cardinalidad | Direccion |
|---|---|---|---|
| `Dim_Zona[zona]` | `Fct_Incidentes[zona]` | 1:N | Single |
| `Dim_Tiempo[fecha]` | `Fct_Incidentes[fecha]` | 1:N | Single |

## Validaciones
1. No debe existir ambiguedad de rutas de filtro.
2. Todas las relaciones deben estar activas.
3. No usar bidireccional salvo caso excepcional documentado.

## Verificacion sugerida
- Crear tabla visual por zona y validar que un slicer de zona filtra correctamente `Total Incidentes`.
- Crear tabla visual por fecha y validar variacion diaria consistente.

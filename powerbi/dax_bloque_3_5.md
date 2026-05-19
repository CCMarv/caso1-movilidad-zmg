# DAX Bloque 3, 4 y 5 (F4-04)

```dax
Retraso Promedio ZMG :=
CALCULATE([Retraso Promedio (min)], REMOVEFILTERS(Dim_Zona))

Delta Retraso vs ZMG := [Retraso Promedio (min)] - [Retraso Promedio ZMG]

% Desviacion vs ZMG := DIVIDE([Delta Retraso vs ZMG], [Retraso Promedio ZMG], 0)

Incidentes en Lluvia := CALCULATE([Total Incidentes], Fct_Incidentes[clima] = "Lluvia")
Tasa Incidentes en Lluvia := DIVIDE([Incidentes en Lluvia], [Total Incidentes], 0)

Fallas de Infraestructura :=
CALCULATE(
    [Total Incidentes],
    CONTAINSSTRING(Fct_Incidentes[tipo_incidente], "Semaforo") || CONTAINSSTRING(Fct_Incidentes[tipo_incidente], "Bache")
)

Tasa Falla por Clima := DIVIDE([Fallas de Infraestructura], [Total Incidentes], 0)
Tasa Falla en Lluvia := CALCULATE([Tasa Falla por Clima], Fct_Incidentes[clima] = "Lluvia")
Tasa Falla en No-Lluvia := CALCULATE([Tasa Falla por Clima], Fct_Incidentes[clima] <> "Lluvia")
Incremento Falla por Lluvia (%) := DIVIDE([Tasa Falla en Lluvia] - [Tasa Falla en No-Lluvia], [Tasa Falla en No-Lluvia], 0)

Tasa Incidentes x 1000 Hab := DIVIDE([Total Incidentes], SUM(Dim_Zona[poblacion]), 0) * 1000
```

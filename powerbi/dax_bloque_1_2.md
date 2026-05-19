# DAX Bloque 1 y 2 (F4-03)

```dax
Total Incidentes := COUNTROWS(Fct_Incidentes)

Incidentes con Retraso :=
CALCULATE([Total Incidentes], Fct_Incidentes[retraso_min] > 0)

Incidentes en Hora Pico :=
CALCULATE([Total Incidentes], Fct_Incidentes[hora_int] IN {7,8,13,14,15,18,19,20})

% Hora Pico := DIVIDE([Incidentes en Hora Pico], [Total Incidentes], 0)

Retraso Promedio (min) := AVERAGE(Fct_Incidentes[retraso_min])
Retraso Mediano (min) := MEDIAN(Fct_Incidentes[retraso_min])
Retraso P90 (min) := PERCENTILEX.INC(Fct_Incidentes, Fct_Incidentes[retraso_min], 0.90)
Retraso Maximo (min) := MAX(Fct_Incidentes[retraso_min])
Retraso Total (h) := DIVIDE(SUM(Fct_Incidentes[retraso_min]), 60)
```

# DAX Bloque 6 y 7 (F4-05)

```dax
Indice de Severidad Ponderada :=
SUMX(
    Fct_Incidentes,
    SWITCH(Fct_Incidentes[severidad], "Baja", 1, "Media", 2, "Alta", 3, 0)
)

Indice de Criticidad :=
VAR _retraso_norm = DIVIDE([Retraso Promedio (min)], CALCULATE(MAX([Retraso Promedio (min)]), ALL(Dim_Zona)), 0)
VAR _volumen_norm = DIVIDE([Total Incidentes], CALCULATE(MAX([Total Incidentes]), ALL(Dim_Zona)), 0)
RETURN (_retraso_norm * 0.6) + (_volumen_norm * 0.4)

Es Zona Critica :=
IF([Delta Retraso vs ZMG] > 0 && [Total Incidentes] > AVERAGEX(ALL(Dim_Zona), [Total Incidentes]), "Critica", "Estandar")
```

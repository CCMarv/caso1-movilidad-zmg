# Medidas DAX - Caso 1 Movilidad ZMG

## Bloque 1 y 2 (F4-03)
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

## Bloque 3, 4 y 5 (F4-04)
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

Incremento Falla por Lluvia (%) :=
DIVIDE([Tasa Falla en Lluvia] - [Tasa Falla en No-Lluvia], [Tasa Falla en No-Lluvia], 0)

Tasa Incidentes x 1000 Hab :=
DIVIDE([Total Incidentes], SUM(Dim_Zona[poblacion]), 0) * 1000
```

## Bloque 6 y 7 (F4-05)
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

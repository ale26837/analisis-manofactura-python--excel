# Análisis Exploratorio de Operación en Manufactura (`manufacturing_6G_dataset`)

## Objetivo
Explorar un dataset de manufactura con **100.000 registros** para analizar el comportamiento de las máquinas (`Machine_ID`) según variables de proceso y modo operativo (`Operation_Mode`), combinando análisis de datos con criterio industrial y de mantenimiento[cite: 1, 4, 6, 11].

## Herramientas utilizadas
- **Excel:** importación de CSV, corrección de separadores decimales, tablas dinámicas, filtros por `Operation_Mode` y gráficos dinámicos[cite: 1, 2, 3, 7, 8, 9].
- **Python (`pandas`, `matplotlib`):** carga del dataset, verificación de dimensiones y valores nulos, conteo de modos de operación y generación de gráficos por máquina[cite: 11, 12].

## Hallazgos principales
- **Calidad de datos:** El dataset cuenta con 100.000 registros sin valores nulos en las columnas revisadas e incluye distintos modos operativos (`Active`, `Idle`, `Maintenance`)[cite: 4, 11, 12].
- **Temperatura promedio general:** Al comparar el promedio de `Temperature_C` por `Machine_ID` en todos los modos, los valores se mantienen relativamente estables entre equipos (alrededor de 59,4 °C a 60,6 °C en la mayoría)[cite: 7, 12].
- **Vibración en modo `Active`:** Al filtrar `Operation_Mode == "Active"` y revisar `Vibration_Hz`, la mayoría de las máquinas se ubican en un rango acotado, pero sobresalen picos puntuales (como alrededor de la máquina 35), lo que ofrece una referencia práctica para priorizar revisiones mecánicas[cite: 8, 9].

## Archivos del proyecto
- `analisis.py`: script en Python con el análisis exploratorio y los gráficos[cite: 11, 12].
- `temp_por_maquina.png`: promedio de temperatura (°C) por máquina (todos los modos)[cite: 11, 12].
- `vibracion_active.png`: promedio de vibración (Hz) por máquina en modo `Active`[cite: 8, 9, 11, 12].
- Libro de Excel con las vistas y gráficos dinámicos trabajados[cite: 7, 8, 9].
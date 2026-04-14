import pandas as pd
import matplotlib.pyplot as plt
# (copia aqui el DataFrame del Bloque 1)
# Diccionario de Python: clave = nombre de columna, lista = datos
datos = {
'reactor': ['R1','R1','R1','R2','R2','R2','R3','R3'],
'turno': ['manana','tarde','noche','manana','tarde','noche','manana','tarde'],
'temperatura': [85, 92, 78, 95, 88, 91, 76, 83],
'eficiencia': [91.2, 87.5, 94.1, 83.3, 89.7, 85.0, 96.4, 92.8],
'incidentes': [0, 1, 0, 2, 0, 1, 0, 0]
}
# pd.DataFrame() convierte el diccionario en tabla
df = pd.DataFrame(datos)
print(df)
print('--- Filas y columnas ---')
print(df.shape)
print('--- Tipo de dato de cada columna ---')
print(df.dtypes)
print('--- Estadisticas basicas ---')
print(df.describe())
# Quiero las filas donde temperatura supera 88.
# df['temperatura'] > 88 produce True/False para cada fila.
# df[ ... ] conserva solo las filas donde el resultado es True.
calientes = df[df['temperatura'] > 88 ]
print('Mediciones con temperatura mayor a 88:')
print(calientes)
# Filtro 1: filas donde el turno es exactamente 'manana'
# Para comparar texto usa == (doble igual)
manana = df[df['turno'] == 'manana']
print('Turno manana:')
print(manana)
# Filtro 2: filas donde no hubo ningun incidente (incidentes == 0)
sin_incidentes = df[df['incidentes'] == 0]
print('Sin incidentes:')
print(sin_incidentes)
# Temperatura promedio de cada reactor:
promedio_temp = df.groupby('reactor')['temperatura'].mean()
print('Temperatura promedio por reactor:')
print(promedio_temp)
# 1. Eficiencia PROMEDIO por turno (manana, tarde, noche):
# groupby 'turno', columna 'eficiencia', funcion .mean()
ef_turno = df.groupby('turno')['eficiencia'].mean()
print('Eficiencia promedio por turno:')
print(ef_turno)
# 2. Total de incidentes por reactor:
# groupby 'reactor', columna 'incidentes', funcion .sum()
inc_reactor = df.groupby('reactor')['incidentes'].sum()
print('Total incidentes por reactor:')
print(inc_reactor)
# Paso 1: calcular los datos a graficar con groupby
promedio_temp = df.groupby('reactor')['temperatura'].mean()
# Paso 2: crear el lienzo (7 pulgadas ancho, 4 alto)
plt.figure(figsize=(7, 4))
# Paso 3: dibujar barras
# .index son los nombres del eje X: R1, R2, R3
# .values son las alturas de las barras: los promedios
plt.bar(promedio_temp.index, promedio_temp.values, color='steelblue')
# Paso 4: etiquetas
plt.title('Temperatura promedio por reactor')
plt.xlabel('Reactor')
plt.ylabel('Temperatura (C)')
plt.tight_layout()
plt.show()
plt.figure(figsize=(7, 4))
# plt.scatter(valores_eje_X, valores_eje_Y)
# ESCRIBE TU CODIGO — usa df['temperatura'] y df['eficiencia']:
plt.scatter(df['temperatura'], df['eficiencia'], color='coral', s=80)
plt.title('Temperatura vs Eficiencia')
plt.xlabel('Temperatura (C)')
plt.ylabel('Eficiencia (%)')
plt.tight_layout()
plt.show()
plt.figure(figsize=(8, 4))
# ESCRIBE TU CODIGO — usa plt.plot()
plt.title('Eficiencia por medicion')
plt.xlabel('Numero de medicion')
plt.ylabel('Eficiencia (%)')
plt.tight_layout()
plt.show()
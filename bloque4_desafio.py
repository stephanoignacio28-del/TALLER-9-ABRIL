import pandas as pd
import matplotlib.pyplot as plt

# --- 1. DATAFRAME (Creación de la tabla de datos) ---
datos = {
    'reactor': ['R1', 'R1', 'R1', 'R2', 'R2', 'R2', 'R3', 'R3'],
    'turno': ['manana', 'tarde', 'noche', 'manana', 'tarde', 'noche', 'manana', 'tarde'],
    'temperatura': [85, 92, 78, 95, 88, 91, 76, 83],
    'eficiencia': [91.2, 87.5, 94.1, 83.3, 89.7, 85.0, 96.4, 92.8],
    'incidentes': [0, 1, 0, 2, 0, 1, 0, 0]
}

df = pd.DataFrame(datos)

# --- 2. PROCESAR DATOS (Nueva columna de estado) ---
# Si la temperatura es mayor a 90, el estado es 'critico', sino es 'normal'
df['estado'] = df['temperatura'].apply(lambda t: 'critico' if t > 90 else 'normal')

# Imprimir el conteo solicitado en el desafío
print("--- Conteo de estados ---")
print(df['estado'].value_counts())
print("\n--- DataFrame Resultante ---")
print(df)

# --- 3. GRÁFICOS (Eficiencia promedio por reactor) ---
# Primero calculamos el promedio usando groupby
ef_promedio = df.groupby('reactor')['eficiencia'].mean()

# Creamos el lienzo
plt.figure(figsize=(7, 4))

# Dibujamos las barras con los colores específicos solicitados
# R1: green, R2: blue, R3: orange
colores = ['green', 'blue', 'orange']
plt.bar(ef_promedio.index, ef_promedio.values, color=colores)

# Personalización del gráfico
plt.title('Eficiencia promedio por reactor')
plt.xlabel('Reactor')
plt.ylabel('Eficiencia (%)')
plt.tight_layout()

# Mostrar el gráfico
plt.show()
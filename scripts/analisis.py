
import pandas as pd
import matplotlib.pyplot as plt

# Leer dataset
df = pd.read_csv("datos/dataset.csv")

# Mostrar primeras filas
print(df.head())

# Ejemplo de análisis
print("Cantidad de registros:")
print(len(df))

# Estadísticas básicas
print("Resumen estadístico:")
print(df.describe())

# Crear gráfico simple
df.hist(figsize=(10,6))

# Guardar gráfico
plt.savefig("resultados/grafico.png")

print("Análisis finalizado correctamente")

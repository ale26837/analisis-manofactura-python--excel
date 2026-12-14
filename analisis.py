import matplotlib.pyplot as plt
import pandas as pd

# 1. Cargar el CSV desde tu carpeta
ruta = r"D:\Kiosco\ALE S21\DATASET\manufacturing_6G_dataset.csv"
df = pd.read_csv(ruta)

# 2. Revisar tamaño y valores vacíos
print("Filas y columnas:", df.shape)
print("Modos de operación:\n", df["Operation_Mode"].value_counts())
print("Valores vacíos:\n", df.isnull().sum())

# 3. Gráfico 1: Temperatura promedio por máquina (todos los modos)
temp_por_maquina = df.groupby("Machine_ID")["Temperature_C"].mean()

plt.figure(figsize=(12, 4))
temp_por_maquina.plot(kind="bar")
plt.title("Promedio de temperatura (°C) por máquina - Todos los modos")
plt.xlabel("Machine_ID")
plt.ylabel("Temperatura promedio (°C)")
plt.tight_layout()
plt.savefig(r"D:\Kiosco\ALE S21\DATASET\temp_por_maquina.png")
plt.show()

# 4. Gráfico 2: Vibración promedio por máquina en modo 'Active'
df_active = df[df["Operation_Mode"] == "Active"]
vib_active = df_active.groupby("Machine_ID")["Vibration_Hz"].mean()

plt.figure(figsize=(12, 4))
vib_active.plot(kind="bar")
plt.title("Promedio de vibración (Hz) por máquina - Modo Active")
plt.xlabel("Machine_ID")
plt.ylabel("Vibración promedio (Hz)")
plt.tight_layout()
plt.savefig(r"D:\Kiosco\ALE S21\DATASET\vibracion_active.png")
plt.show()
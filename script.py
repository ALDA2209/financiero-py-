#  DE ALDAHIR SILVA VILLAR
import pandas as pd

# 1) Generar el DataFrame desde el CSV (ignorar línea de comentario inicial)
ruta = "cotizacion.csv"
df = pd.read_csv(ruta, comment="#", encoding="utf-8")

# Convertir columnas numéricas por seguridad
for col in ["Final", "Máximo", "Mínimo", "Efectivo", "volumen"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# 2) Mostrar info del DataFrame
print("Dimensiones (filas, columnas):", df.shape)
print("Número total de datos (celdas):", df.size)
print("Nombres de columnas:", list(df.columns))
print("Índice (filas):", df.index.tolist())
print("Tipos de datos:\n", df.dtypes)
print("Primeras 5 filas:\n", df.head(), "\n")

# 3) Mostrar datos de la empresa ENCE
print("Datos de ENCE:\n", df[df["nombre"] == "ENCE"], "\n")

# 4) Eliminar del DataFrame la empresa MERLIN
df = df[df["nombre"] != "MERLIN"]

# 5) Mostrar en pantalla el efectivo máximo y mínimo (después de eliminar MERLIN)
print("Efectivo máximo:", df["Efectivo"].max())
print("Efectivo mínimo:", df["Efectivo"].min())

# 6) Mostrar en pantalla la suma total de efectivo
print("Suma total de Efectivo:", df["Efectivo"].sum())


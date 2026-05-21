# ============================================================
# KT Python - Módulo 6: Pandas para Análisis de Datos
# ============================================================
# Pandas es LA librería para trabajar con datos tabulares.
# Instalar: pip install pandas openpyxl
#
# Conceptos clave:
#   - Series: como una columna (1D)
#   - DataFrame: como una tabla de Excel (2D)
# ============================================================

import pandas as pd
import os

os.makedirs("data", exist_ok=True)

# ============================================================
# CREAR UN DATAFRAME
# ============================================================
print("=== Crear DataFrame ===")

# Desde una lista de diccionarios (la forma más común)
ventas_data = [
    {"fecha": "2026-01-10", "vendedor": "Ana",   "region": "Norte", "producto": "Laptop",  "monto": 25000, "unidades": 2},
    {"fecha": "2026-01-15", "vendedor": "Bob",   "region": "Sur",   "producto": "Mouse",   "monto":  1500, "unidades": 10},
    {"fecha": "2026-01-20", "vendedor": "Ana",   "region": "Norte", "producto": "Monitor", "monto": 12000, "unidades": 3},
    {"fecha": "2026-02-05", "vendedor": "Clara", "region": "Centro","producto": "Laptop",  "monto": 30000, "unidades": 3},
    {"fecha": "2026-02-10", "vendedor": "Bob",   "region": "Sur",   "producto": "Teclado", "monto":  2200, "unidades": 8},
    {"fecha": "2026-02-18", "vendedor": "Ana",   "region": "Norte", "producto": "Laptop",  "monto": 27500, "unidades": 2},
    {"fecha": "2026-03-01", "vendedor": "Clara", "region": "Centro","producto": "Monitor", "monto": 14000, "unidades": 4},
    {"fecha": "2026-03-12", "vendedor": "Diego", "region": "Sur",   "producto": "Mouse",   "monto":  3000, "unidades": 20},
    {"fecha": "2026-03-20", "vendedor": "Bob",   "region": "Sur",   "producto": "Laptop",  "monto": 22000, "unidades": 2},
    {"fecha": "2026-03-25", "vendedor": "Diego", "region": "Sur",   "producto": "Teclado", "monto":  1800, "unidades": 6},
]

df = pd.DataFrame(ventas_data)

# Convertir la columna fecha a tipo datetime
df["fecha"] = pd.to_datetime(df["fecha"])

print(df)
print(f"\nDimensiones: {df.shape}")   # (filas, columnas)
print(f"\nColumnas: {list(df.columns)}")

# ============================================================
# EXPLORAR EL DATAFRAME
# ============================================================
print("\n=== Explorar ===")

print(df.head(3))       # primeras 3 filas
print(df.tail(2))       # últimas 2 filas
print(df.info())        # tipos de datos y nulos
print(df.describe())    # estadísticas de columnas numéricas

# ============================================================
# SELECCIONAR DATOS
# ============================================================
print("\n=== Seleccionar ===")

# Una columna -> Series
montos = df["monto"]
print(montos)

# Varias columnas -> DataFrame
resumen = df[["vendedor", "producto", "monto"]]
print(resumen)

# Fila por índice (posición)
print(df.iloc[0])       # primera fila
print(df.iloc[0:3])     # primeras 3 filas

# ============================================================
# FILTRAR FILAS (como WHERE en SQL)
# ============================================================
print("\n=== Filtrar ===")

# Ventas de Ana
ventas_ana = df[df["vendedor"] == "Ana"]
print(f"Ventas de Ana:\n{ventas_ana}\n")

# Ventas mayores a $10,000
ventas_grandes = df[df["monto"] > 10000]
print(f"Ventas > $10k:\n{ventas_grandes}\n")

# Múltiples condiciones: & (and), | (or)
ventas_ana_norte = df[(df["vendedor"] == "Ana") & (df["region"] == "Norte")]
print(f"Ana en Norte:\n{ventas_ana_norte}\n")

# .isin() para múltiples valores
vendedores_top = df[df["vendedor"].isin(["Ana", "Clara"])]
print(f"Ana y Clara:\n{vendedores_top}\n")

# ============================================================
# CREAR Y MODIFICAR COLUMNAS
# ============================================================
print("\n=== Columnas nuevas ===")

# Columna calculada
df["precio_unitario"] = df["monto"] / df["unidades"]

# Columna con condición
df["categoria"] = df["monto"].apply(lambda m: "Premium" if m > 10000 else "Estándar")

# Extraer partes de una fecha
df["mes"] = df["fecha"].dt.month
df["mes_nombre"] = df["fecha"].dt.strftime("%b")

print(df[["vendedor", "monto", "precio_unitario", "categoria", "mes_nombre"]])

# ============================================================
# AGRUPAR Y AGREGAR (como GROUP BY en SQL)
# ============================================================
print("\n=== Agrupar ===")

# Total de ventas por vendedor
por_vendedor = df.groupby("vendedor")["monto"].sum().reset_index()
por_vendedor.columns = ["vendedor", "total_ventas"]
por_vendedor = por_vendedor.sort_values("total_ventas", ascending=False)
print(f"Por vendedor:\n{por_vendedor}\n")

# Múltiples métricas por región
por_region = df.groupby("region").agg(
    total_monto=("monto", "sum"),
    num_ventas=("monto", "count"),
    ticket_promedio=("monto", "mean"),
    unidades_total=("unidades", "sum")
).reset_index()
print(f"Por región:\n{por_region}\n")

# Ventas por mes
por_mes = df.groupby("mes_nombre")["monto"].sum()
print(f"Por mes:\n{por_mes}\n")

# ============================================================
# ORDENAR
# ============================================================
print("\n=== Ordenar ===")

df_ordenado = df.sort_values("monto", ascending=False)
print(df_ordenado[["vendedor", "producto", "monto"]].head(5))

# ============================================================
# VALORES NULOS
# ============================================================
print("\n=== Valores nulos ===")

# Revisar nulos
print(df.isnull().sum())

# Crear ejemplo con nulos
df_con_nulos = df.copy()
df_con_nulos.loc[2, "monto"] = None
df_con_nulos.loc[5, "vendedor"] = None

print(f"\nNulos por columna:\n{df_con_nulos.isnull().sum()}")

# Opciones para manejar nulos:
df_sin_nulos = df_con_nulos.dropna()                    # eliminar filas con nulos
df_rellenado = df_con_nulos.fillna({"vendedor": "Desconocido", "monto": 0})

print(f"\nFilas originales: {len(df_con_nulos)}")
print(f"Filas sin nulos:  {len(df_sin_nulos)}")

# ============================================================
# LEER Y GUARDAR ARCHIVOS
# ============================================================
print("\n=== Archivos ===")

# Guardar a CSV
df.to_csv("data/ventas.csv", index=False, encoding="utf-8-sig")
print("Guardado: data/ventas.csv")

# Leer CSV
df_leido = pd.read_csv("data/ventas.csv")
print(f"Leído desde CSV: {df_leido.shape}")

# Guardar a Excel (requiere openpyxl: pip install openpyxl)
try:
    df.to_excel("data/ventas.xlsx", index=False, sheet_name="Ventas")
    print("Guardado: data/ventas.xlsx")
except ImportError:
    print("Para Excel instala: pip install openpyxl")

# Leer Excel
# df_excel = pd.read_excel("data/ventas.xlsx", sheet_name="Ventas")

# ============================================================
# PIVOT TABLE (tabla dinámica)
# ============================================================
print("\n=== Pivot Table ===")

pivot = df.pivot_table(
    values="monto",
    index="vendedor",
    columns="mes_nombre",
    aggfunc="sum",
    fill_value=0
)
print(pivot)

print("\n✓ Módulo 6 completado. Ahora sabes lo esencial de pandas.")


# ============================================================
# TAREAS
# ============================================================
# Usa el DataFrame `df` que se creó en este módulo.
#
# 1. Filtra las ventas del mes de marzo (mes == 3) e imprime
#    cuántas hubo y el total vendido en ese mes.
#
# 2. Agrega una columna "bono" que sea el 5% del monto
#    si el producto es "Laptop", y 0 en caso contrario.
#    Tip: usa .apply() con una función lambda.
#
# 3. ¿Cuál región tuvo el mayor número de unidades vendidas?
#    Muéstralo con un groupby.
#
# 4. Crea un nuevo CSV llamado "data/output/laptops.csv"
#    que contenga solo las ventas de Laptops, ordenadas
#    de mayor a menor monto.
#
# 5. RETO: ¿Qué vendedor tiene el ticket promedio más alto
#    (monto / unidades por venta)? Calcula precio_unitario
#    y agrupa por vendedor para encontrarlo.
# ============================================================

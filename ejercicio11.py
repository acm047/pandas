import pandas as pd

clientes = pd.read_csv("clientes.csv").drop_duplicates()
compras = pd.read_csv("compras.csv").drop_duplicates().dropna(subset=["total"])
productos = pd.read_csv("productos.csv").drop_duplicates()
regiones = pd.read_json("regiones.json").drop_duplicates()

df = pd.merge(clientes, compras, on="id_cliente", how="left")

print("Ticket promedio por cliente:\n", df.groupby("id_cliente")["total"].mean())
print("\nProductos cargados:\n", productos.head())
print("\nRegiones cargadas:\n", regiones.head())
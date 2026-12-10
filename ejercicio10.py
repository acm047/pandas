import pandas as pd

ventas = pd.read_csv("ventas_categoria.csv")
vendedores = pd.read_excel("ventas_vendedores.xlsx")
regiones = pd.read_json("regiones.json")

print("Ventas:\n", ventas.head())
print("\nVendedores:\n", vendedores.head())
print("\nRegiones:\n", regiones.head())
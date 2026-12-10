import pandas as pd

clientes = pd.read_csv("clientes.csv")
compras = pd.read_csv("compras.csv")

consolidado = pd.merge(clientes, compras, on="id_cliente", how="left")
print(consolidado)
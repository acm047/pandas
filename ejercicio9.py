import pandas as pd

df1 = pd.read_csv("clientes.csv")
df2 = pd.read_csv("productos.csv")

consolidada = pd.concat([df1, df2], axis=1)
print(consolidada)
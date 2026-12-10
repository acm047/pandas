import pandas as pd

df1 = pd.read_csv("ventas_categoria.csv")
df2 = pd.read_csv("ventas_fechas.csv")

trimestral = pd.concat([df1, df2], axis=0, ignore_index=True)
print(trimestral)
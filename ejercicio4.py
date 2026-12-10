import pandas as pd

df = pd.read_csv("ventas_categoria.csv")
print(df.groupby("categoria")["total"].agg(["sum", "mean"]))
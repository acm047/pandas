import pandas as pd

df = pd.read_csv("ventas_categoria.csv")
res = (
    df.groupby("categoria")["total"]
    .agg(total_vendido="sum", promedio="mean", maximo="max", minimo="min")
    .sort_values(by="total_vendido", ascending=False)
)
print(res)

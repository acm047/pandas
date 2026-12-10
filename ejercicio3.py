import pandas as pd

df = pd.read_excel("ventas_vendedores.xlsx")
res = df.groupby("zona")["total"].agg(
    total_vendido="sum", promedio="mean", conteo_ventas="count"
)
print(res)
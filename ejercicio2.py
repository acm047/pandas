import pandas as pd

df = pd.read_csv("ventas_fechas.csv")
df["fecha"] = pd.to_datetime(df["fecha"])
df["anio"] = df["fecha"].dt.year
df["mes"] = df["fecha"].dt.month

total_mensual = df.groupby(["anio", "mes"])["total"].sum()
print(total_mensual)
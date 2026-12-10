import pandas as pd

productos = pd.read_csv("productos.csv")
inventario = pd.read_csv("inventario.csv")

unido = pd.merge(
    productos,
    inventario,
    left_on="id_producto",
    right_on="cod_producto",
    how="left",
)
print(unido.info())
print(unido)
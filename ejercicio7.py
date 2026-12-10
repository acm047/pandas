import pandas as pd

clientes = pd.read_csv("clientes.csv").set_index("id_cliente")
compras = pd.read_csv("compras.csv").set_index("id_cliente")

resultado = clientes.join(compras, how="left")
print(resultado)
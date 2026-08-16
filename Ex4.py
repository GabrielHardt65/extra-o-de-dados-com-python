import pandas as pd

df = pd.read_json("ecommerce.json")

df["valor_final"] = (df["quantidade"] * df["preco_unitario"] * (1 - df["desconto_pct"] / 100))

receita_cat = (df.groupby("categoria")["valor_final"].sum().sort_values(ascending=False))

print("\nReceita por categoria:")
print(receita_cat)

print("\nAvaliação média por método de pagamento:")
print(df.groupby("metodo_pagamento")["avaliacao"].mean())

print("\nPedidos por estado:")
print(df.groupby("estado")["id"].count())

print("\nMédia de idade por categoria:")
print(df.groupby("categoria")["idade"].mean())

print("\nTicket médio por categoria:")
print(df.groupby("categoria")["valor_final"].mean().sort_values(ascending=False))
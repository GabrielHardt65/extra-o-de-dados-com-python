import pandas as pd

df = pd.read_json("ecommerce.json")

df["valor_final"] = (df["quantidade"] * df["preco_unitario"] * (1 - df["desconto_pct"] / 100))

df["data"] = pd.to_datetime(df["data"])
df["mes"] = df["data"].dt.month

print("\nTotal de vendas por mês:")
print(df.groupby("mes")["valor_final"].sum())

print("\nTicket medio por mês:")
print(df.groupby("mes")["valor_final"].mean())

print("\nNumero de pedidos por mês:")
print(df.groupby("mes")["id"].count())
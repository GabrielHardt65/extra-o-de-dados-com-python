import pandas as pd

df = pd.read_json("ecommerce.json")

df["valor_final"] = (df["quantidade"] * df["preco_unitario"] * (1 - df["desconto_pct"] / 100)).round(2)

cols_interesse = [
    "produto",
    "quantidade",
    "preco_unitario",
    "desconto_pct",
    "valor_final",
]
print(df[cols_interesse].head())

maior_desconto = df.loc[df["desconto_pct"].idxmax()]
print( f"\nPedido com maior desconto ({maior_desconto['desconto_pct']}%): {maior_desconto['produto']}, valor final: R$ {maior_desconto['valor_final']}")
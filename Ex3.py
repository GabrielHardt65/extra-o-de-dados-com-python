import pandas as pd

df = pd.read_json("ecommerce.json")

df["valor_final"] = (df["quantidade"] * df["preco_unitario"] * (1 - df["desconto_pct"] / 100))

devolvidos = df[df["devolvido"] == True][["cliente", "produto", "valor_final"]]
print("\nPedidos Devolvidos:")
print(devolvidos)

eletronicos_5 = df[(df["categoria"] == "Eletrônicos") & (df["avaliacao"] == 5)]
desconto_alto = df[(df["desconto_pct"] > 15) & (df["valor_final"] > 300)]

maior_valor = df.loc[df["valor_final"].idxmax()]
print(f"\nMaior valor final do dataset: {maior_valor['cliente']} - R$ {maior_valor['valor_final']}")

pedidos_sp = (df["estado"] == "SP").sum()
print(f"Total de pedidos em SP: {pedidos_sp}")

total_devolvidos = df["devolvido"].sum()
pct_devolvidos = (total_devolvidos / len(df)) * 100
print(f"Total devolvidos: {total_devolvidos} ({pct_devolvidos:.1f}% do total de pedidos)")
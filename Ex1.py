import pandas as pd

df = pd.read_json("ecommerce.json")

print("\nPrimeiras 5 linhas: ")
print(df.head())

print("\nTipos de dados: ")
print(df.dtypes)

print("\nResumo estatistico: ")
print(df.describe())

print("\nValores nulos: ")
print(df.isnull().sum())


print(f"\nMedia de avaliação: {df['avaliacao'].mean():.2f}")
import pandas as pd

print("\n --- CSI: Operação Aurora ---")

df = pd.read_csv("caso_aurora.csv", encoding="utf-8")

print("\n Exibindo os 10 primeiros registros, a quantidade de registros e os nomes das colunas:")
print()
print(df.head(10))
print(f"Registros: {len(df)}")
print(f"Nomes das Colunas: {list(df.columns)}")

print("\n Quantas pessoas diferentes aparecem nos registros?")
quantidade_pessoas = (df.groupby("pessoa"))
print(f"Pessoas: {len(quantidade_pessoas)}")

print("\n Quantos locais diferentes foram monitorados?")
quantidade_locais = (df.groupby("local"))
print(f"Locais: {len(quantidade_locais)}")

print("\n Quantidade de valores ausentes em cada coluna:")
print(df.isna().sum())
print()
print("\n Exibindo os registros que possuem informações ausentes na coluna terminal")
print(df[df["terminal"].isna()])

print("\n Substituindo valores ausentes pelo texto Não identificado.")
df["terminal"] = df["terminal"].fillna("Não identificado")
print(df.isna().sum())

print("\n Exportando os dados tratados:")

df.to_csv("registros_tratados.csv", index=False, encoding="utf-8-sig")

print("\n Qual funcionário possui a maior quantidade de registros?")
maior_quantidade_registros = (df.groupby("pessoa")["registro_id"].sum().sort_values(ascending=False))
print(maior_quantidade_registros.head(1))

print("\n Quantos eventos estão associados a cada funcionário?")
quantidade_eventos_funcionario = (df.groupby("pessoa")["evento"].count().sort_values(ascending=False))
print(quantidade_eventos_funcionario)
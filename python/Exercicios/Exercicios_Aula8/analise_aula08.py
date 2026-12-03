import pandas as pd

print("\n --- Preenchendo a categoria ausente e criando coluna ---")

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")
print()

print(df)
print()

# Linhas com categoria ausente
print(df[df["categoria"].isna()])
print()

# Vamos preencher a categoria com um rótulo:
df["categoria"] = df["categoria"].fillna("Não informada")

# Criando Coluna Valor Total
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

print(df)

print("\n --- Exercício 1 — Explorando a Tabela ---")
print()
print("Exibindo as três primeiras linhas da tabela, a quantidade de registros e os nomes das colunas:")
print(df.head(3))
print(f"Registros: {len(df)}")
print(f"Nomes: {list(df.columns)}")

print("\n --- Exercício 2 — Selecionando Informações ---")
print()
print("Exibindo apenas as colunas produto e valor_total:")
print()
print(df[["produto", "valor_total"]])

print("\n --- Exercício 3 — Filtrando Vendas ---")
print()
print("Exibindo somente registro com valor total superior a R$ 20,00:")
print()
print(df[(df["valor_total"] > 20)])
print()
print("Filtrando apenas os registros de caneta:")
print()
print(df[df["produto"] == "Caneta"])

print("\n --- Exercício 4 — Quantidade por Produto ---")
print()
print("Calculando o total de unidades por produto e ordenando do maior para o menor.")
print()
unidades_por_produto = (df.groupby("produto")["quantidade"].sum().sort_values(ascending=False))
print(unidades_por_produto)
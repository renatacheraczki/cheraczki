import pandas as pd

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")
print()
# df = dataframe = tabela
# pd.read_csv faz a leitura do csv
# encoding lê caracteres especiais
# por padrão a separação é por vírgula, se ponto e vírgula utilizar sep=";"

print(df) #exibe a leitura do df
print()

print("\n 5 primeiras linhas:\n")

print(df.head()) # exibe a leitura das primeiras 5 linhas do df
# a contagem de linhas começa a partir do cabelho
# head() por padrão le as primeiras 5 linhas
print()

print("\n 5 últimas linhas:\n")

print(df.tail()) #exibe a leitura das ultimas 5 linhas do df
# tail() por padrao le as ultimas 5
print()

print("\n Quantidade de linhas e colunas:\n")
print(df.shape) # Exibe a quantidade de linhas e colunas
print()

print("\n Nome das colunas:\n")
print(df.columns) # Exibe os nomes das colunas
print()

print("\n Tipos de dados e quantidade de valores preenchidos:\n")
df.info() # nao precisa chamar o print porque a funcao info já faz o print

print("\n Resumo estatístico das colunas numéricas: \n")
print(df.describe())

print("\n Filtra a coluna e exibe a quantidade de conteudos diferentes")
print(df["produto"]) # Exibe o conteúdo da coluna filtrada
print(df["produto"].nunique()) # Exibe a quantidade de produtos distintos

print("\n Filtrando uma ou mais colunas:\n")
print(df[["produto", "quantidade"]]) 
# Para filtrar mais de uma coluna, doi colchetes [] devem ser adicionados.

print("\n Filtrando por quantidade:\n")
vendas_maiores = df[df["quantidade"] >= 5]
# [df["quantidade"] >= 5] = primeiro ele filtra a coluna quantidade, valor que é maior ou igual a 5
# após filtrar a coluna, o df exibe o restante das colunas resultantes do filtro na coluna quantidade.
print(vendas_maiores)

print("\n 6 - Filtrando coluna quantidade e preco unitario")
print(df[(df["quantidade"] >= 5) & (df["preco_unitario"] >= 2.5)])

# Quantidade de valores ausentes em cada coluna
print(df.isna().sum())

# Linhas com categoria ausente
print(df[df["categoria"].isna()])

df["categoria"] = df["categoria"].fillna("Não informada")
print(df.isna().sum())

df["valor_total"] = df["quantidade"] * df["preco_unitario"]
print(df[["produto", "quantidade", "preco_unitario", "valor_total"]])

faturamento = df["valor_total"].sum()
unidades = df["quantidade"].sum()
media_por_registro = df["valor_total"].mean()

print(f"Faturamento total: R$ {faturamento:.2f}")
print(f"Unidades vendidas: {unidades}")
print(f"Valor médio por registro: R$ {media_por_registro:.2f}")

print("\n 9 - Agrupando e Ordenando Dados")
receita_por_produto = (
    df.groupby("produto") # groupby é a função que agrupa os conteúdos repetidos da coluna mencionada
    ["valor_total"].sum().sort_values(ascending=False) # aqui estamos somando o valor total dos produtos e ordenando do maior para o menor
 
)

print(receita_por_produto)

df.to_csv("vendas_analisadas.csv", index=False, encoding="utf-8-sig")
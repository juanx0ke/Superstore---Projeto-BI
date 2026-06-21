#%%

import pandas as pd
import sqlite3

# 1. Lê o arquivo CSV (troque pelo nome do seu arquivo)
df = pd.read_csv("Superstore.csv", encoding="latin1")
conn = sqlite3.connect("superstore.db")

print("dados puxados com sucesso!!!")



# %%

#verificar comos os dados chegaram
print(df.head(10))

# %%

#Criar uma tabela limpa

#remove duplicadas

df_clean = df.drop_duplicates()

df_clean['Region'] = df_clean['Region'].str.upper().str.strip()
df_clean['Category'] = df_clean['Category'].str.upper().str.strip()
df_clean['Segment'] = df_clean['Segment'].str.upper().str.strip()


#%%

#Coverte datas e cria colunas de ano e mês

df_clean['Order Date'] = pd.to_datetime(df_clean['Order Date'], errors='coerce')
df_clean['OrderYear'] = df_clean['Order Date'].dt.year
df_clean['OrderMonth'] = df_clean['Order Date'].dt.month

#Corrige valores númericos negativos
df_clean.loc[df_clean['Sales'] < 0 , 'Sales'] = None
df_clean.loc[df_clean['Profit'] < 0 , 'Profit'] = None
df_clean.loc[df_clean['Quantity'] < 0 , 'Quantity'] = None

#Salva tabela e limpa no banco
df_clean.to_sql("superstore_clean", conn, if_exists="replace",index=False)

print("Importação e limpeza concluídas! Tabela 'superstore_clean' pronta.")

conn.close()


# %%

conn = sqlite3.connect("superstore.db")
df_clean = pd.read_sql_query("SELECT * FROM superstore_clean LIMIT 10", conn)
print(df_clean.describe())
conn.close()


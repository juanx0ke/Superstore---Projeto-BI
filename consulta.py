#%%
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Tudo funcionando")

# Conecta ao banco

conn = sqlite3.connect("superstore.db")
df = pd.read_sql_query("SELECT * FROM superstore_clean", conn)

df.to_csv("superstore_clean.csv", index=False)

conn.close()
print("CSV GERADO COM SUCESSO!")

#%%

# 1. Vendas por região e ano
query1="""
SELECT Region, OrderYear, SUM(Sales) AS TotalSales
FROM superstore_clean
GROUP BY Region, OrderYear
ORDER BY TotalSales DESC;
"""
df_sales = pd.read_sql_query(query1,conn)
print(df_sales, )

# 2. Lucro por Categoria e Segmento
query2="""
SELECT Category, Segment, ROUND(SUM(Profit),2) AS TotalProfit
FROM superstore_clean
GROUP BY Category, Segment
ORDER BY TotalProfit DESC;
"""
df_profit = pd.read_sql_query(query2,conn)
print(df_profit)

# Gráfico de lucro por categoria
sns.barplot(x='Category', y='TotalProfit', hue='Segment', data=df_profit)
plt.title("Lucro por Categoria e Segmento")
plt.show()

# %%

# 3. Produtos mais vendidos
query3 ="""
SELECT "Product Name" AS Product, SUM(Sales) AS TotalSales
FROM superstore_clean
GROUP BY "Product Name"
Order BY TotalSales DESC
LIMIT 10;
"""
df_products = pd.read_sql_query(query3,conn)
print (df_products)

plt.figure()
sns.barplot(data=df_products, x="TotalSales", y="Product", palette="viridis")
plt.title("Top 10 produtos mais vendidos")
plt.xlabel("Vendas")
plt.ylabel("Produto")
plt.show
df_products["TotalSales"] = df_products["TotalSales"].apply(lambda x: f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
print(df_products)

#%%

# %%

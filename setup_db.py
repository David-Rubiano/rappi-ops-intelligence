import pandas as pd
import sqlite3
import openpyxl

# Cargar el dataset desde las hojas de Excel
df_metricas = pd.read_excel('datasets.xlsx', sheet_name='RAW_INPUT_METRICS')
df_orders = pd.read_excel('datasets.xlsx', sheet_name='RAW_ORDERS')

print(df_metricas.head())
print(df_orders.head())

# Parametrizar valores 
df_metricas.columns = [c.strip().replace(' ', '_').upper() for c in df_metricas.columns]
df_orders.columns = [c.strip().replace(' ', '_').upper() for c in df_orders.columns]

# Crear la conexión a la base de datos SQLite
conn = sqlite3.connect('db_rappi.db')

# Guardar los DataFrames en la base de datos
df_metricas.to_sql('metricas', conn, if_exists='replace', index=False)
df_orders.to_sql('orders', conn, if_exists='replace', index=False)

# validar datos cargados
# df_metricas_query = pd.read_sql_query("SELECT * FROM metrics LIMIT 5", conn)
# print(df_metricas_query)

# df_orders_query = pd.read_sql_query("SEECT * FROM orders LIMIT 5", conn)
# print(df_orders_query)

conn.close()
print("Datos cargados en la base de datos SQLite 'db_rappi.db' con éxito.")

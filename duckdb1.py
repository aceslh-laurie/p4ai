import duckdb
import pandas as pd


# 1. Create a simple DataFrame
df = pd.DataFrame({'id': [1, 2, 3], 'name': ['Alice', 'Bob', 'Charlie']})

# 2. Query the DataFrame directly with SQL
# DuckDB "sees" the 'df' variable in your local environment!
result = duckdb.query("SELECT * FROM df WHERE id > 1").to_df()

print(result)

df = pd.read_csv('https://raw.githubusercontent.com/txt2vz/pythonAI/refs/heads/main/planets.csv')
print(df)
#result = duckdb.query("SELECT 'Ring System?', COUNT(*) FROM df GROUP BY 'Ring System?'").to_df()
#print(result)
result = duckdb.query('SELECT "Ring System?" FROM df').to_df()
print(result)

result = duckdb.query('SELECT "Ring System?", COUNT(*) FROM df GROUP BY "Ring System?"').to_df()
print(result)
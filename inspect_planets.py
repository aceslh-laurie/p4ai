import pandas as pd

url = 'https://raw.githubusercontent.com/txt2vz/pythonAI/refs/heads/main/planets.csv'
df = pd.read_csv(url)
print(df.head())
print(df['Ring System?'].unique())
print(df['Ring System?'].value_counts())

import pandas as pd
df = pd.read_csv('data/raw/dataset.csv')

print(df.head(10))
print(df.tail(5))
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.isnull().sum())
print(df.describe())
print(df["Product ID"].nunique())
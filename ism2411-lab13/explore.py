# explore.py
# Author: Sophia Nofsinger
# Module 13 Lab: Retail Sales Explorer

# Reflection 1: A boolean filter lets you select only the rows that meet a certain criteria. For example, you can show only sales from the South region.
# Reflection 2: df["revenue"] selects one column, while df[["revenue"]] selects it as a DataFrame. This matters when performing operations that require a DataFrame.
# Reflection 3: Pandas makes it easier to work with large amounts of data because you can quickly filter, organize, and calculate information without manually going through every row.

import pandas as pd

df = pd.read_csv("unit4/ism2411-lab13/data/retail_sales.csv")
print("--- Exercise 1 ---")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("--- Exercise 2 ---")
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

print("--- Exercise 3 ---")
print(df.sort_values('revenue', ascending=False).head(5))

print("--- Exercise 4 ---")
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

print("--- Exercise 5 ---")
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

print("--- Exercise 6 ---")
print(df['region'].unique())
print(df['region'].value_counts())

print("--- Exercise 7 ---")
selected = df[['region', 'product', 'revenue']]
print(selected.shape)

print("--- Exercise 8 ---")
df.to_csv("unit4/ism2411-lab13/data/retail_sales_cleaned.csv", index=False)
print("File saved successfully!")
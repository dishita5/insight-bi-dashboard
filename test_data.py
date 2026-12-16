import pandas as pd

df = pd.read_csv("data/sales.csv")

print("Shape:")
print(df.shape)

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nTotal Sales:")
print(df["sales"].sum())

print("\nTotal Profit:")
print(df["profit"].sum())

print("\nSales by Region:")
print(
    df.groupby("region")["sales"]
    .sum()
    .sort_values(ascending=False)
)
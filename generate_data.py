import pandas as pd
import numpy as np

np.random.seed(42)

n = 5000

products = [
    "Laptop", "Smartphone", "Tablet", "Monitor",
    "Keyboard", "Mouse", "Headphones", "Printer",
    "Desk Chair", "Webcam"
]

categories = {
    "Laptop": "Electronics",
    "Smartphone": "Electronics",
    "Tablet": "Electronics",
    "Monitor": "Electronics",
    "Keyboard": "Accessories",
    "Mouse": "Accessories",
    "Headphones": "Accessories",
    "Printer": "Office",
    "Desk Chair": "Furniture",
    "Webcam": "Accessories"
}

regions = ["North", "South", "East", "West"]

dates = pd.date_range(
    start="2024-01-01",
    end="2025-12-31",
    periods=n
)

product_prices = {
    "Laptop": 70000,
    "Smartphone": 40000,
    "Tablet": 25000,
    "Monitor": 18000,
    "Keyboard": 3000,
    "Mouse": 1500,
    "Headphones": 5000,
    "Printer": 12000,
    "Desk Chair": 10000,
    "Webcam": 4000
}

products_selected = np.random.choice(products, n)
regions_selected = np.random.choice(regions, n)
quantities = np.random.randint(1, 6, n)

base_prices = np.array([
    product_prices[p] for p in products_selected
])

sales = (
    base_prices
    * quantities
    * np.random.uniform(0.85, 1.15, n)
)

profit_margin = np.random.uniform(0.08, 0.30, n)

profit = sales * profit_margin

df = pd.DataFrame({
    "date": dates,
    "region": regions_selected,
    "product": products_selected,
    "category": [
        categories[p] for p in products_selected
    ],
    "sales": sales.round(2),
    "quantity": quantities,
    "profit": profit.round(2)
})

df.to_csv("data/sales.csv", index=False)

print("Dataset created successfully!")
print(f"Rows: {len(df)}")
print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())
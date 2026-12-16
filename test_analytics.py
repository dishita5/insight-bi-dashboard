from analytics import (
    load_data,
    get_summary,
    sales_by_region,
    profit_by_region,
    sales_by_product,
    profit_by_category,
    monthly_sales,
    top_products,
)


df = load_data()

print("\nBUSINESS SUMMARY: ")

summary = get_summary(df)

for key, value in summary.items():
    print(f"{key}: {value:,.2f}")


print("\nSALES BY REGION: ")

print(sales_by_region(df))


print("\nPROFIT BY REGION: ")

print(profit_by_region(df))


print("\nTOP PRODUCTS: ")

print(top_products(df))


print("\nPROFIT BY CATEGORY: ")

print(profit_by_category(df))


print("\nMONTHLY SALES: ")

print(monthly_sales(df).head(10))
from pathlib import Path
import pandas as pd


def load_data():
    """Load and prepare the sales dataset."""

    df = pd.read_csv(Path(__file__).resolve().parent / "data" / "sales.csv")

    # Convert date column to datetime
    df["date"] = pd.to_datetime(df["date"])

    return df


def get_summary(df):
    """Return high-level business KPIs."""

    total_sales = df["sales"].sum()
    total_profit = df["profit"].sum()
    total_quantity = df["quantity"].sum()
    total_orders = len(df)

    profit_margin = (total_profit / total_sales) * 100 if total_sales else 0

    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "total_quantity": total_quantity,
        "total_orders": total_orders,
        "profit_margin": profit_margin,
    }


def sales_by_region(df):
    """Calculate sales by region."""

    result = (
        df.groupby("region")["sales"]
        .sum()
        .sort_values(ascending=False)
    )

    return result


def profit_by_region(df):
    """Calculate profit by region."""

    result = (
        df.groupby("region")["profit"]
        .sum()
        .sort_values(ascending=False)
    )

    return result


def sales_by_product(df):
    """Calculate sales by product."""

    result = (
        df.groupby("product")["sales"]
        .sum()
        .sort_values(ascending=False)
    )

    return result


def profit_by_category(df):
    """Calculate profit by category."""

    result = (
        df.groupby("category")["profit"]
        .sum()
        .sort_values(ascending=False)
    )

    return result


def monthly_sales(df):
    """Calculate monthly sales."""

    result = (
        df.groupby(df["date"].dt.to_period("M"))["sales"]
        .sum()
    )

    result.index = result.index.astype(str)

    return result


def top_products(df, n=5):
    """Return the top N products by sales."""

    result = (
        df.groupby("product")["sales"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
    )

    return result
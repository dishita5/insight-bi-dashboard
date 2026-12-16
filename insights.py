"""Deterministic question routing for the local analytics demo."""
from analytics import (sales_by_region, profit_by_region, sales_by_product,
                       profit_by_category, monthly_sales, get_summary)

def answer_question(question, df):
    q = question.lower().strip()
    if not q or df.empty:
        return None
    if any(w in q for w in ("month", "monthly")) and any(w in q for w in ("sales", "revenue", "perform")):
        values = monthly_sales(df).sort_values(ascending=False)
        return "Monthly revenue", values, "Highest-revenue month"
    if "region" in q or "area" in q or "market" in q:
        if any(w in q for w in ("profit", "earning", "profitable", "earn")):
            return "Profit by region", profit_by_region(df), "Highest-profit region"
        if any(w in q for w in ("sales", "revenue", "best", "top", "perform")):
            return "Sales by region", sales_by_region(df), "Highest-sales region"
    if any(w in q for w in ("product", "item")) and any(w in q for w in ("sales", "revenue", "selling", "top", "best")):
        return "Sales by product", sales_by_product(df), "Highest-sales product"
    if any(w in q for w in ("category", "categories")) and any(w in q for w in ("profit", "profitable", "earning", "top", "best")):
        return "Profit by category", profit_by_category(df), "Highest-profit category"
    if any(w in q for w in ("summary", "overview", "overall", "total", "kpi")):
        return "Business overview", get_summary(df), "Summary"
    return None

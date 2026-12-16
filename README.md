# Insight BI — Business Intelligence Analyst

A Streamlit retail analytics dashboard, redesigned for portfolio presentation. It is an offline adaptation of the original GenAI Business Intelligence Analyst project, with a local, deterministic question-routing feature. The demo does not call an external AI service or require credentials.

## Features

- Four KPI cards: revenue, profit, order count and profit margin.
- Five interactive charts: monthly revenue, regional sales, top-selling products, category profit and regional profit.
- Global date, region and category filters.
- Local answers to supported business questions, including highest-revenue month.
- Sortable transaction table and filtered CSV download.
- Synthetic dataset of 5,000 retail transactions covering 2024–2025.

## Run on Windows

Open the extracted folder in VS Code and run the following in its PowerShell terminal:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL printed in the terminal (usually http://localhost:8501). Python 3.12 or newer is recommended. Stop the server with Ctrl+C.

## Checks

```powershell
.\.venv\Scripts\python.exe test_data.py
.\.venv\Scripts\python.exe test_analytics.py
.\.venv\Scripts\python.exe test_insights.py
```

With no filters, expected results are ₹284,791,866.67 revenue, ₹53,471,413 profit, 5,000 orders and 18.78% margin. South leads sales and profit; Laptop leads product sales; Electronics leads category profit.

## Structure

- `app.py`: user interface, chart definitions, filters and data explorer
- `analytics.py`: data loading and aggregation
- `insights.py`: deterministic question routing
- `style.css` and `.streamlit/config.toml`: dashboard styling
- `data/sales.csv`: synthetic dataset
- `generate_data.py`: generates the synthetic data
- `test_*.py`: data, analytics and question checks

## Validation and limitations

Python syntax checks, analytics scripts, question-routing assertions, actual Plotly chart serialization, date/region/category filtering, filtered CSV output, and empty-data handling passed. UI pathways were exercised through a simulated Streamlit interface because the audit environment could not download Streamlit. Local live browser rendering should be confirmed before publishing.

This is a portfolio demonstration, not production sales data or a general-purpose conversational AI. No credentials or virtual environment are included.

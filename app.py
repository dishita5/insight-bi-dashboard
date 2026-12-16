from pathlib import Path
from html import escape

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from analytics import (
    load_data, get_summary, monthly_sales, sales_by_region, profit_by_region,
    top_products, profit_by_category
)
from insights import answer_question

st.set_page_config(page_title="Business Intelligence Analyst", page_icon="📊", layout="wide")
ROOT = Path(__file__).resolve().parent
st.markdown("<style>" + (ROOT / "style.css").read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)

BLUE = "#2563EB"
TEAL = "#0F9B8E"
PURPLE = "#8762C6"
COLORS = ["#2563EB", "#70A5F9", "#A5C7F8", "#CCDFF6", "#E1EAF5"]
FONT = "Arial, sans-serif"

def money(x):
    if abs(x) >= 1_000_000:
        return f"₹{x/1_000_000:,.2f}M"
    if abs(x) >= 1_000:
        return f"₹{x/1_000:,.1f}K"
    return f"₹{x:,.0f}"

def chart_heading(title, subtitle):
    st.markdown(f'<div class="chart-title">{escape(title)}</div><div class="chart-sub">{escape(subtitle)}</div>', unsafe_allow_html=True)

def kpi(label, value, foot, icon, tone=""):
    st.markdown(f'''<div class="kpi-card {tone}">
       <div class="kpi-top"><span class="kpi-label">{escape(label)}</span><span class="kpi-icon">{escape(icon)}</span></div>
       <div class="kpi-value">{escape(value)}</div><div class="kpi-foot">{escape(foot)}</div>
       </div>''', unsafe_allow_html=True)

def base_layout(fig, height=300):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#FFFFFF",
        margin=dict(l=12,r=20,t=18,b=16),
        font=dict(family=FONT, size=12, color="#52637B"),
        showlegend=False, hoverlabel=dict(bgcolor="#FFFFFF", font_size=13, font_color="#17253B"),
        xaxis=dict(showline=False, zeroline=False, gridcolor="#EDF2F7"),
        yaxis=dict(showline=False, zeroline=False, gridcolor="#EDF2F7")
    )
    return fig

def trend_chart(values):
    dates = pd.to_datetime(values.index)
    fig = go.Figure(go.Scatter(
        x=dates, y=values.values, mode="lines+markers", line=dict(color=BLUE, width=3),
        marker=dict(size=5,color=BLUE), fill="tozeroy", fillcolor="rgba(37,99,235,0.09)",
        hovertemplate="%{x|%b %Y}<br>Revenue: ₹%{y:,.2f}<extra></extra>"
    ))
    base_layout(fig, 306)
    fig.update_xaxes(showgrid=False, tickformat="%b %y", nticks=7, tickangle=0)
    fig.update_yaxes(tickprefix="₹", tickformat=".2s", rangemode="tozero")
    return fig

def rank_chart(values, color=BLUE, height=295):
    values = values.sort_values(ascending=True)
    colors = ["#BBD0EF"] * len(values)
    if colors: colors[-1] = color
    fig = go.Figure(go.Bar(
        x=values.values, y=values.index.astype(str), orientation="h",
        marker=dict(color=colors), text=[money(x) for x in values.values],
        textposition="outside", cliponaxis=False, textfont=dict(size=11,color="#334B68"),
        hovertemplate="%{y}<br>₹%{x:,.2f}<extra></extra>"
    ))
    base_layout(fig, height)
    fig.update_layout(margin=dict(l=4,r=65,t=14,b=13), bargap=.39)
    fig.update_xaxes(showgrid=True, tickprefix="₹", tickformat=".2s", range=[0, float(values.max())*1.28] if len(values) and values.max()>0 else [0,1])
    fig.update_yaxes(showgrid=False, automargin=True, tickfont=dict(size=12))
    return fig

def category_chart(values):
    fig = go.Figure(go.Pie(
        labels=values.index, values=values.values, hole=.68, sort=False,
        marker=dict(colors=[BLUE,TEAL,PURPLE,"#F0B65D"][:len(values)],line=dict(color="white",width=3)),
        textinfo="percent", textposition="inside",
        hovertemplate="%{label}<br>Profit: ₹%{value:,.2f}<br>%{percent}<extra></extra>"
    ))
    base_layout(fig, 295)
    fig.update_layout(showlegend=True, legend=dict(orientation="h", y=-.13, x=.5, xanchor="center", font=dict(size=11)), margin=dict(l=10,r=10,t=14,b=45),
                      annotations=[dict(text=f"<b>{money(values.sum())}</b><br><span style='font-size:11px'>Total profit</span>",x=.5,y=.5,font=dict(size=17,color="#17253B"),showarrow=False)])
    return fig

def plot(fig, key):
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False,"responsive":True}, key=key)

@st.cache_data
def cached_sales():
    return load_data()

df_all = cached_sales()
min_date, max_date = df_all["date"].min().date(), df_all["date"].max().date()

def reset_filters():
    st.session_state.date_filter = (min_date,max_date)
    st.session_state.region_filter = []
    st.session_state.category_filter = []

with st.sidebar:
    st.markdown('<div class="sidebar-brand"><div class="brand-icon">▥</div><div class="brand-text">Insight BI<div class="brand-sub">Retail analytics</div></div></div>', unsafe_allow_html=True)
    st.markdown("**Dashboard filters**")
    period = st.date_input("Date range", (min_date,max_date), min_value=min_date,max_value=max_date,key="date_filter")
    regions = st.multiselect("Region", sorted(df_all["region"].unique()), placeholder="All regions", key="region_filter")
    categories = st.multiselect("Product category", sorted(df_all["category"].unique()), placeholder="All categories", key="category_filter")
    st.button("Reset filters", on_click=reset_filters, use_container_width=True)
    st.markdown('<div class="sidebar-rule"></div>', unsafe_allow_html=True)
    st.markdown("**About the data**")
    st.caption(f"{len(df_all):,} synthetic retail transactions · 2024–2025. Filters apply to every chart, insight and export.")
    st.caption("Offline portfolio demo · no external AI requests.")

if not isinstance(period, (list, tuple)) or len(period)!=2:
    st.info("Select a start and end date to apply the date filter.")
    start,end=min_date,max_date
else:
    start,end=period
    if start>end: start,end=end,start

df = df_all[(df_all.date.dt.date>=start)&(df_all.date.dt.date<=end)]
if regions: df=df[df.region.isin(regions)]
if categories: df=df[df.category.isin(categories)]
date_label = f"{start:%d %b %Y} – {end:%d %b %Y}"
st.markdown(f'''<section class="hero"><div class="hero-main">
  <h1>Business Intelligence Analyst</h1>
  <p>Monitor retail performance, discover trends and investigate business questions.</p>
  </div><div class="hero-period"><strong>Reporting period</strong><br>{escape(date_label)}</div></section>''', unsafe_allow_html=True)

if df.empty:
    st.warning("No transactions match the selected filters. Adjust the date range or reset your filters.")
    st.stop()

summary = get_summary(df)
cols = st.columns(4, gap="small")
with cols[0]: kpi("Total revenue", money(summary["total_sales"]), f"₹{summary['total_sales']:,.0f} in sales", "₹")
with cols[1]: kpi("Total profit", money(summary["total_profit"]), f"₹{summary['total_profit']:,.0f} recorded profit", "↗", "teal")
with cols[2]: kpi("Total orders", f"{summary['total_orders']:,}", f"{summary['total_quantity']:,} units sold", "▤", "violet")
with cols[3]: kpi("Profit margin", f"{summary['profit_margin']:.2f}%", "Profit as a share of revenue", "%", "amber")

overview, ask, explorer = st.tabs(["Overview", "Business questions", "Data explorer"])
with overview:
    left,right=st.columns([1.7,1], gap="medium")
    with left:
        with st.container(border=True):
            chart_heading("Revenue over time", "Monthly sales performance · INR")
            plot(trend_chart(monthly_sales(df)), "trend")
    with right:
        with st.container(border=True):
            chart_heading("Sales by region", "Revenue contribution by market · INR")
            plot(rank_chart(sales_by_region(df), height=306),"regions-sales")
    left,right=st.columns([1.13,1], gap="medium")
    with left:
        with st.container(border=True):
            chart_heading("Top-selling products", "Top five products by revenue · INR")
            plot(rank_chart(top_products(df), color=BLUE, height=315),"products")
    with right:
        with st.container(border=True):
            chart_heading("Profit by category", "Category share of total profit")
            plot(category_chart(profit_by_category(df)),"category-profit")
    with st.container(border=True):
        chart_heading("Profit by region", "Regional profitability · INR")
        plot(rank_chart(profit_by_region(df),color=TEAL,height=250),"regions-profit")

with ask:
    st.subheader("Ask a business question")
    st.caption("Explore the filtered dataset using supported keyword-based questions. Answers are calculated locally, not generated by AI.")
    examples = [
        ("Best region by sales","Which region has the highest sales?"),
        ("Best region by profit","Which region has the highest profit?"),
        ("Top-selling product","Which product has the highest sales?"),
        ("Top profit category","Which category is most profitable?"),
        ("Peak revenue month","Which month has the highest revenue?")
    ]
    if "question" not in st.session_state: st.session_state.question=""
    def choose_question(q):
        st.session_state.question=q
        st.session_state.submitted_question=q
    for col,(label,q) in zip(st.columns(len(examples),gap="small"),examples):
        with col: st.button(label,on_click=choose_question,args=(q,),use_container_width=True)
    entry,action = st.columns([4,1], vertical_alignment="bottom")
    with entry:
        st.text_input("Your question",placeholder="e.g. Which region has the highest revenue?",key="question")
    with action:
        if st.button("Analyze",type="primary",use_container_width=True):
            st.session_state.submitted_question=st.session_state.question
    if "submitted_question" in st.session_state:
        question = st.session_state.submitted_question.strip()
        if not question:
            st.warning("Enter a business question to continue.")
        else:
            answer = answer_question(question,df)
            if answer is None:
                st.info("This question is not one of the supported topics. Try the examples above, or ask for an overall business summary.")
            elif isinstance(answer[1],pd.Series):
                heading,values,metric=answer
                winner,amount=values.index[0],float(values.iloc[0])
                share=amount/values.sum()*100 if values.sum() else 0
                st.markdown(f'''<div class="result-panel"><div class="result-label">{escape(metric)}</div>
                    <div class="result-value">{escape(str(winner))} · {escape(money(amount))}</div>
                    <div class="result-note">{share:.1f}% of the total within your selected filters.</div></div>''', unsafe_allow_html=True)
                with st.container(border=True):
                    chart_heading(heading,"Verified results from the filtered dataset")
                    plot(rank_chart(values.head(10),height=max(250,min(480,len(values.head(10))*41+75))),"answer-chart")
                    table=values.rename("Amount (INR)").reset_index()
                    table.columns=["Name","Amount (INR)"]
                    with st.expander("View complete ranking"):
                        st.dataframe(table,hide_index=True,use_container_width=True,column_config={"Amount (INR)":st.column_config.NumberColumn(format="₹ %.2f")})
            else:
                st.success(f"Across {summary['total_orders']:,} orders, revenue was {money(summary['total_sales'])}, profit was {money(summary['total_profit'])}, and the profit margin was {summary['profit_margin']:.2f}%.")

with explorer:
    st.subheader("Explore transactions")
    st.caption(f"{len(df):,} records match your filters. Sort by any column or download the selected data.")
    st.download_button("Download filtered CSV",data=df.to_csv(index=False).encode("utf-8"),file_name="filtered_retail_sales.csv",mime="text/csv")
    columns_config={
        "date":st.column_config.DateColumn("Date",format="DD MMM YYYY"),
        "sales":st.column_config.NumberColumn("Sales (INR)",format="₹ %.2f"),
        "profit":st.column_config.NumberColumn("Profit (INR)",format="₹ %.2f"),
        "quantity":st.column_config.NumberColumn("Quantity",format="%d"),
        "region":"Region","product":"Product","category":"Category",
    }
    st.dataframe(df,hide_index=True,use_container_width=True,column_config=columns_config,height=500)


import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Afficionado | Business Analytics",
    page_icon="☕",
    layout="wide"
)

# ================= CUSTOM THEME =================
st.markdown("""
<style>
.stApp {
    background-color: #10131c;
    color: #f5f5f5;
}
.block-container {
    padding-top: 2rem;
}
[data-testid="stMetric"] {
    background: #1c2230;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #343b4d;
}
[data-testid="stMetricLabel"] {
    color: #b9c2d0;
}
h1, h2, h3 {
    color: #f5f5f5;
}
</style>
""", unsafe_allow_html=True)

# ================= LOAD DATA =================
file_path = (
    Path(__file__).resolve().parent.parent
    / "dataset"
    / "Afficionado Coffee Roasters.xlsx"
)

@st.cache_data
def load_data(path):
    return pd.read_excel(path)

df = load_data(str(file_path))

df["revenue"] = df["transaction_qty"] * df["unit_price"]

df["hour"] = pd.to_datetime(
    df["transaction_time"],
    format="%H:%M:%S"
).dt.hour

# ================= HEADER =================
st.title("☕ Afficionado Coffee Roasters")
st.markdown("### Business Intelligence & Demand Analytics")
st.caption(
    "Sales Performance | Store Insights | Customer Demand Patterns"
)

st.divider()

# ================= SIDEBAR FILTERS =================
st.sidebar.title("Dashboard Filters")

stores = sorted(df["store_location"].dropna().unique())
categories = sorted(df["product_category"].dropna().unique())

selected_stores = st.sidebar.multiselect(
    "Select Stores",
    stores,
    default=stores
)

selected_categories = st.sidebar.multiselect(
    "Select Product Categories",
    categories,
    default=categories
)

filtered_df = df[
    df["store_location"].isin(selected_stores)
    & df["product_category"].isin(selected_categories)
]

if filtered_df.empty:
    st.warning("Please select at least one store and category.")
    st.stop()

# ================= KPI CARDS =================
st.subheader("Business Performance Overview")

total_revenue = filtered_df["revenue"].sum()
total_quantity = filtered_df["transaction_qty"].sum()
total_transactions = len(filtered_df)
total_stores = filtered_df["store_location"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"${total_revenue:,.2f}")
c2.metric("Quantity Sold", f"{total_quantity:,}")
c3.metric("Transactions", f"{total_transactions:,}")
c4.metric("Active Stores", total_stores)

st.divider()

# ================= HOURLY DEMAND =================
st.subheader("📊 Hourly Demand Analysis")

hourly = (
    filtered_df.groupby("hour")["transaction_qty"]
    .sum()
    .reset_index()
)

peak_hour = hourly.loc[
    hourly["transaction_qty"].idxmax(), "hour"
]

peak_quantity = hourly["transaction_qty"].max()

col1, col2 = st.columns([2, 1])

with col1:
    fig1 = px.bar(
        hourly,
        x="hour",
        y="transaction_qty",
        title="Coffee Demand by Hour",
        labels={
            "hour": "Hour of Day",
            "transaction_qty": "Quantity Sold"
        },
        template="plotly_dark",
        color="transaction_qty",
        color_continuous_scale="Sunset"
    )
    fig1.update_layout(
        paper_bgcolor="#1c2230",
        plot_bgcolor="#1c2230"
    )
    st.plotly_chart(fig1, width="stretch")

with col2:
    st.markdown("#### Peak Demand Insight")
    st.metric("Peak Hour", f"{int(peak_hour):02d}:00")
    st.metric("Quantity Sold", f"{peak_quantity:,}")
    st.info(
        "This is the highest observed demand hour "
        "in the selected data."
    )

st.divider()

# ================= STORE PERFORMANCE =================
st.subheader("🏬 Store Performance")

store_revenue = (
    filtered_df.groupby("store_location")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

fig2 = px.bar(
    store_revenue,
    x="store_location",
    y="revenue",
    title="Revenue by Store",
    text_auto=",.0f",
    template="plotly_dark",
    color="revenue",
    color_continuous_scale="Teal"
)

fig2.update_layout(
    paper_bgcolor="#1c2230",
    plot_bgcolor="#1c2230"
)

st.plotly_chart(fig2, width="stretch")

st.divider()

# ================= CATEGORY ANALYSIS =================
st.subheader("☕ Product Category Analysis")

category_data = (
    filtered_df.groupby("product_category")
    .agg(
        quantity=("transaction_qty", "sum"),
        revenue=("revenue", "sum")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

col1, col2 = st.columns(2)

with col1:
    fig3 = px.pie(
        category_data,
        names="product_category",
        values="quantity",
        title="Quantity Share by Category",
        hole=0.45,
        template="plotly_dark"
    )
    st.plotly_chart(fig3, width="stretch")

with col2:
    fig4 = px.bar(
        category_data,
        x="product_category",
        y="revenue",
        title="Revenue by Product Category",
        template="plotly_dark",
        color="revenue",
        color_continuous_scale="Sunset"
    )
    st.plotly_chart(fig4, width="stretch")

st.divider()

# ================= TOP PRODUCTS =================
st.subheader("🏆 Top 10 Products by Quantity Sold")

top_products = (
    filtered_df.groupby("product_type")["transaction_qty"]
    .sum()
    .nlargest(10)
    .reset_index()
    .sort_values("transaction_qty")
)

fig5 = px.bar(
    top_products,
    x="transaction_qty",
    y="product_type",
    orientation="h",
    title="Best-Selling Product Types",
    template="plotly_dark",
    color="transaction_qty",
    color_continuous_scale="Teal"
)

st.plotly_chart(fig5, width="stretch")

# ================= DATA SUMMARY =================
with st.expander("View Business Data Summary"):
    st.dataframe(category_data, width="stretch")

st.caption(
    "Afficionado Coffee Roasters | Sales & Demand Analytics Project"
)


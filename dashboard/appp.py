import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="Afficionado | Premium Analytics",
    page_icon="☕",
    layout="wide"
)

THEMES = {
    "Dark Luxury": {
        "bg": "#17110D",
        "card": "#2A1E17",
        "gold": "#E0B56E",
        "text": "#F5EFE6",
        "muted": "#B9A58E",
        "border": "#59432F",
        "grid": "#49372B",
        "template": "plotly_dark"
    },
    "Light Luxury": {
        "bg": "#F7F1E8",
        "card": "#FFFFFF",
        "gold": "#93612F",
        "text": "#302116",
        "muted": "#80664D",
        "border": "#E1D2BF",
        "grid": "#E9DDCF",
        "template": "plotly_white"
    }
}

selected_theme = st.sidebar.selectbox(
    "Choose Your Experience",
    list(THEMES.keys())
)

theme = THEMES[selected_theme]

BG = theme["bg"]
CARD = theme["card"]
GOLD = theme["gold"]
TEXT = theme["text"]
MUTED = theme["muted"]
BORDER = theme["border"]
GRID = theme["grid"]
TEMPLATE = theme["template"]

st.markdown(f"""
<style>
.stApp {{
    background-color: {BG} !important;
    color: {TEXT} !important;
    color-scheme: {"dark" if selected_theme == "Dark Luxury" else "light"};
}}

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {{
    background-color: {BG} !important;
    color: {TEXT} !important;
}}

[data-testid="stHeader"] {{
    background-color: {BG} !important;
}}

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div {{
    background-color: {CARD} !important;
    color: {TEXT} !important;
}}

h1, h2, h3, h4 {{
    color: {GOLD} !important;
}}

p, label,
[data-testid="stMarkdownContainer"],
[data-testid="stCaptionContainer"] {{
    color: {TEXT} !important;
}}

[data-testid="stMetric"] {{
    background-color: {CARD} !important;
    border: 1px solid {BORDER} !important;
    padding: 22px;
    border-radius: 18px;
}}

[data-testid="stMetricLabel"] {{
    color: {MUTED} !important;
}}

[data-testid="stMetricValue"] {{
    color: {GOLD} !important;
}}

[data-testid="stPlotlyChart"] {{
    background-color: {CARD} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 16px;
    padding: 10px;
}}

[data-testid="stSelectbox"],
[data-testid="stMultiSelect"] {{
    color: {TEXT} !important;
}}

.stButton > button,
.stDownloadButton > button {{
    background-color: {GOLD} !important;
    color: {BG} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 10px;
    font-weight: 600;
}}

[data-testid="stDataFrame"] {{
    border: 1px solid {BORDER} !important;
    border-radius: 12px;
}}

[data-testid="stExpander"] {{
    background-color: {CARD} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 12px;
}}

hr {{
    border-color: {BORDER} !important;
}}

.block-container {{
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}}

</style>
""", unsafe_allow_html=True)


# ================= LOAD DATA =================

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "dataset" / "Afficionado Coffee Roasters.xlsx"


@st.cache_data
def load_data(path):
    return pd.read_excel(path)


if not file_path.exists():
    st.error(f"Dataset not found: {file_path}")
    st.stop()

df = load_data(str(file_path))

df["revenue"] = df["transaction_qty"] * df["unit_price"]

df["hour"] = pd.to_datetime(
    df["transaction_time"],
    format="%H:%M:%S"
).dt.hour


# ================= CHART STYLE =================

def style_chart(fig, title=None):
    fig.update_layout(
        template=TEMPLATE,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(
            color=TEXT,
            family="Arial"
        ),
        title=dict(
            text=title,
            font=dict(
                color=GOLD,
                size=19
            )
        ),
        margin=dict(
            l=30,
            r=30,
            t=65,
            b=35
        ),
        xaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID
        ),
        yaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID
        ),
        legend=dict(
            font=dict(color=TEXT)
        )
    )
    return fig


# ================= HEADER =================

st.title("☕ AFFICCIONADO COFFEE ROASTERS")

st.markdown("### PREMIUM BUSINESS INTELLIGENCE")

st.caption(
    "Sales Analytics • Store Performance • Demand Insights"
)

st.divider()


# ================= SIDEBAR =================

st.sidebar.markdown("# ☕ AFFICCIONADO")
st.sidebar.caption("PREMIUM ANALYTICS")
st.sidebar.markdown("---")

st.sidebar.markdown("---")

stores = sorted(df["store_location"].dropna().unique())
categories = sorted(df["product_category"].dropna().unique())

selected_stores = st.sidebar.multiselect(
    "Select Stores",
    stores,
    default=stores
)

selected_categories = st.sidebar.multiselect(
    "Select Categories",
    categories,
    default=categories
)

filtered_df = df[
    df["store_location"].isin(selected_stores)
    & df["product_category"].isin(selected_categories)
]

if filtered_df.empty:
    st.warning("Select at least one store and category.")
    st.stop()

st.sidebar.markdown("---")
st.sidebar.caption("AFFICCIONADO | ANALYTICS PROJECT")


# ================= BUSINESS OVERVIEW =================

st.subheader("✦ BUSINESS OVERVIEW")

revenue = filtered_df["revenue"].sum()
quantity = filtered_df["transaction_qty"].sum()
transactions = len(filtered_df)
store_count = filtered_df["store_location"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("TOTAL REVENUE", f"${revenue:,.2f}")
c2.metric("UNITS SOLD", f"{quantity:,}")
c3.metric("TRANSACTIONS", f"{transactions:,}")
c4.metric("ACTIVE STORES", store_count)

st.divider()


# ================= HOURLY DEMAND =================

st.subheader("✦ HOURLY DEMAND INTELLIGENCE")

hourly = (
    filtered_df.groupby("hour")["transaction_qty"]
    .sum()
    .reset_index()
    .sort_values("hour")
)

peak = hourly.loc[hourly["transaction_qty"].idxmax()]

col1, col2 = st.columns([2, 1])

with col1:

    fig = px.area(
        hourly,
        x="hour",
        y="transaction_qty",
        markers=True,
        template=TEMPLATE
    )

    fig.update_traces(
        line_color=GOLD,
        fillcolor=GOLD,
        marker_color=GOLD
    )

    fig = style_chart(
        fig,
        "Coffee Demand Throughout the Day"
    )

    fig.update_layout(
        xaxis_title="Hour of Day",
        yaxis_title="Units Sold"
    )

    st.plotly_chart(fig, width="stretch")

with col2:

    st.markdown("#### PEAK DEMAND")

    st.metric(
        "Peak Hour",
        f"{int(peak['hour']):02d}:00"
    )

    st.metric(
        "Units Sold",
        f"{int(peak['transaction_qty']):,}"
    )

    st.info(
        "Highest observed demand hour in the selected dataset."
    )

st.divider()


# ================= STORE PERFORMANCE =================

st.subheader("✦ STORE PERFORMANCE")

store_data = (
    filtered_df.groupby("store_location")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

fig2 = px.bar(
    store_data,
    x="store_location",
    y="revenue",
    color="revenue",
    text_auto=",.0f",
    color_continuous_scale=["#6F4E37", GOLD]
)

fig2 = style_chart(
    fig2,
    "Revenue Contribution by Store"
)

fig2.update_layout(
    xaxis_title="Store",
    yaxis_title="Revenue ($)"
)

st.plotly_chart(fig2, width="stretch")

st.divider()


# ================= CATEGORY ANALYSIS =================

st.subheader("✦ PRODUCT CATEGORY INTELLIGENCE")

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
        hole=0.55,
        color_discrete_sequence=[
            "#D4A056",
            "#8B5E3C",
            "#A67C52",
            "#C87941",
            "#E5C18A",
            "#70452B"
        ]
    )

    fig3 = style_chart(
        fig3,
        "Category-wise Sales Share"
    )

    st.plotly_chart(fig3, width="stretch")

with col2:

    fig4 = px.bar(
        category_data,
        x="product_category",
        y="revenue",
        color="revenue",
        color_continuous_scale=["#6F4E37", GOLD]
    )

    fig4 = style_chart(
        fig4,
        "Revenue by Product Category"
    )

    fig4.update_layout(
        xaxis_title="Product Category",
        yaxis_title="Revenue ($)"
    )

    st.plotly_chart(fig4, width="stretch")

st.divider()


# ================= TOP PRODUCTS =================

st.subheader("✦ BEST-SELLING PRODUCTS")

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
    color="transaction_qty",
    color_continuous_scale=["#6F4E37", GOLD]
)

fig5 = style_chart(
    fig5,
    "Top 10 Products by Quantity Sold"
)

fig5.update_layout(
    xaxis_title="Quantity Sold",
    yaxis_title="Product"
)

st.plotly_chart(fig5, width="stretch")


# ================= BUSINESS REPORT =================

st.divider()

st.subheader("✦ DOWNLOAD BUSINESS REPORT")

csv = category_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Category Report (CSV)",
    data=csv,
    file_name="afficionado_category_report.csv",
    mime="text/csv"
)

with st.expander("View Category Data"):
    st.dataframe(category_data, width="stretch")


# ================= HOURLY DEMAND PLANNING =================

st.divider()

st.subheader("✦ HOURLY DEMAND PLANNING")

hourly_report = (
    filtered_df.groupby("hour")["transaction_qty"]
    .sum()
    .reset_index()
    .sort_values("hour")
)

fig6 = px.line(
    hourly_report,
    x="hour",
    y="transaction_qty",
    markers=True
)

fig6.update_traces(
    line_color=GOLD,
    marker_color=GOLD,
    line_width=3
)

fig6 = style_chart(
    fig6,
    "Hourly Demand Pattern"
)

fig6.update_layout(
    xaxis_title="Hour of Day",
    yaxis_title="Units Sold"
)

st.plotly_chart(fig6, width="stretch")

st.download_button(
    label="Download Hourly Demand Report",
    data=hourly_report.to_csv(index=False).encode("utf-8"),
    file_name="hourly_demand_report.csv",
    mime="text/csv"
)


# ================= FOOTER =================

st.markdown("---")

st.caption(
    "AFFICCIONADO COFFEE ROASTERS | PREMIUM ANALYTICS"
)

st.caption(
    "Demand analysis is based on the available transaction data."
)
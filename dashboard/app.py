
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="Afficionado | Premium Analytics",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

THEMES = {
    "Dark Luxury": {
        "bg": "#17110D",
        "card": "#2A1E17",
        "card_alt": "#35251B",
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
        "card_alt": "#F0E5D7",
        "gold": "#93612F",
        "text": "#302116",
        "muted": "#80664D",
        "border": "#E1D2BF",
        "grid": "#E9DDCF",
        "template": "plotly_white"
    }
}

selected_theme = st.sidebar.selectbox(
    "✦ Choose Your Experience",
    list(THEMES.keys())
)

theme = THEMES[selected_theme]

BG = theme["bg"]
CARD = theme["card"]
CARD_ALT = theme["card_alt"]
GOLD = theme["gold"]
TEXT = theme["text"]
MUTED = theme["muted"]
BORDER = theme["border"]
GRID = theme["grid"]
TEMPLATE = theme["template"]

PALETTE = [
    "#D4A056",
    "#8B5E3C",
    "#A67C52",
    "#C87941",
    "#E5C18A",
    "#70452B",
    "#B58A5A",
    "#D9B98C"
]

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

:root {{
    --bg: {BG};
    --card: {CARD};
    --card-alt: {CARD_ALT};
    --gold: {GOLD};
    --text: {TEXT};
    --muted: {MUTED};
    --border: {BORDER};
}}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {{
    background: var(--bg) !important;
    color: var(--text) !important;
}}

[data-testid="stHeader"] {{
    background: transparent !important;
}}

.block-container {{
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}}

html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
}}

h1, h2, h3, h4 {{
    color: var(--gold) !important;
    font-family: 'Playfair Display', Georgia, serif !important;
}}

h1 {{
    font-size: 40px !important;
    font-weight: 800 !important;
}}

h2, h3 {{
    letter-spacing: 0.4px;
}}

p, label, li,
[data-testid="stMarkdownContainer"] {{
    color: var(--text);
}}

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div:first-child {{
    background: var(--card) !important;
}}

[data-testid="stSidebar"] {{
    border-right: 1px solid var(--border);
}}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {{
    color: var(--gold) !important;
}}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {{
    color: var(--text) !important;
}}

[data-testid="stSidebar"] .stMultiSelect,
[data-testid="stSidebar"] .stSelectbox {{
    margin-bottom: 12px;
}}

[data-baseweb="select"] > div {{
    background: var(--card-alt) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
}}

[data-testid="stMetric"] {{
    background: var(--card);
    border: 1px solid var(--border);
    padding: 18px 20px;
    border-radius: 16px;
    transition: all 0.25s ease;
}}

[data-testid="stMetric"]:hover {{
    transform: translateY(-4px);
    box-shadow: 0 10px 28px rgba(180, 130, 70, 0.16);
}}

[data-testid="stMetricLabel"] {{
    color: var(--muted) !important;
}}

[data-testid="stMetricValue"] {{
    color: var(--gold) !important;
}}

.premium-kpi {{
    position: relative;
    overflow: hidden;
    min-height: 158px;
    padding: 21px;
    background: linear-gradient(145deg, var(--card-alt), var(--card));
    border: 1px solid var(--border);
    border-radius: 17px;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    animation: fadeUp 0.65s ease both;
}}

.premium-kpi:hover {{
    transform: translateY(-6px);
    box-shadow: 0 13px 32px rgba(180, 130, 70, 0.17);
}}

.kpi-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 19px;
}}

.kpi-icon {{
    font-size: 23px;
    color: var(--gold);
}}

.kpi-indicator {{
    color: var(--gold);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.4px;
}}

.kpi-label {{
    color: var(--muted);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
}}

.kpi-value {{
    color: var(--gold);
    font-family: 'Playfair Display', Georgia, serif;
    font-size: clamp(23px, 2.1vw, 31px);
    font-weight: 800;
    margin: 7px 0;
    overflow-wrap: anywhere;
}}

.kpi-description {{
    color: var(--muted);
    font-size: 12px;
}}

.kpi-accent {{
    position: absolute;
    bottom: 0;
    left: 0;
    height: 3px;
    width: 100%;
    background: linear-gradient(90deg, transparent, var(--gold), transparent);
}}

.hero {{
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, var(--card-alt), var(--card), var(--bg));
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 34px;
    margin-bottom: 22px;
}}

.hero::after {{
    content: "☕";
    position: absolute;
    right: 42px;
    top: 10px;
    font-size: 105px;
    opacity: 0.10;
    transform: rotate(-15deg);
}}

.hero-eyebrow {{
    color: var(--gold);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 4px;
    margin-bottom: 13px;
}}

.hero-title {{
    color: var(--text);
    font-family: 'Playfair Display', Georgia, serif;
    font-size: clamp(29px, 4vw, 43px);
    font-weight: 800;
    margin-bottom: 8px;
}}

.hero-subtitle {{
    color: var(--muted);
    font-size: 14px;
    letter-spacing: 0.5px;
}}

.section-tag {{
    color: var(--gold);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 5px;
}}

[data-testid="stPlotlyChart"] {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 8px;
    transition: border-color 0.25s ease;
}}

[data-testid="stPlotlyChart"]:hover {{
    border-color: var(--gold);
}}

[data-testid="stMarkdownContainer"] hr {{
    border-color: var(--border) !important;
    margin: 27px 0;
}}

.stButton > button,
.stDownloadButton > button {{
    background: var(--gold) !important;
    color: var(--bg) !important;
    border: 1px solid var(--gold) !important;
    border-radius: 9px !important;
    font-weight: 800 !important;
    transition: all 0.2s ease;
}}

.stButton > button:hover,
.stDownloadButton > button:hover {{
    transform: translateY(-2px);
    filter: brightness(1.08);
    box-shadow: 0 5px 15px rgba(180, 130, 70, 0.2);
}}

[data-testid="stDataFrame"] {{
    border: 1px solid var(--border);
    border-radius: 12px;
}}

[data-testid="stAlert"] {{
    border-radius: 12px;
}}

@keyframes fadeUp {{
    from {{
        opacity: 0;
        transform: translateY(13px);
    }}
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

@media (max-width: 768px) {{
    .block-container {{
        padding-left: 1rem;
        padding-right: 1rem;
    }}

    .hero {{
        padding: 24px;
    }}

    .hero::after {{
        right: 12px;
        font-size: 65px;
    }}
}}
</style>
""", unsafe_allow_html=True)


# ================= DATA =================

BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "dataset" / "Afficionado Coffee Roasters.xlsx"


@st.cache_data
def load_data(path):
    return pd.read_excel(path)


if not file_path.exists():
    st.error(f"Dataset not found: {file_path}")
    st.stop()

df = load_data(str(file_path))

required_columns = [
    "transaction_id",
    "transaction_time",
    "transaction_qty",
    "store_location",
    "unit_price",
    "product_category",
    "product_type"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(f"Missing dataset columns: {', '.join(missing_columns)}")
    st.stop()

df["revenue"] = df["transaction_qty"] * df["unit_price"]

df["hour"] = pd.to_datetime(
    df["transaction_time"].astype(str),
    format="%H:%M:%S",
    errors="coerce"
).dt.hour

df = df.dropna(subset=["hour", "revenue", "transaction_qty"])
df["hour"] = df["hour"].astype(int)


# ================= CHART DESIGN =================

def style_chart(fig, title=None, height=420):
    fig.update_layout(
        template=TEMPLATE,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        height=height,
        font=dict(
            family="DM Sans, sans-serif",
            size=12,
            color=TEXT
        ),
        title=dict(
            text=title,
            font=dict(
                family="Playfair Display, Georgia, serif",
                size=20,
                color=GOLD
            ),
            x=0.03,
            xanchor="left"
        ),
        margin=dict(l=45, r=30, t=75, b=50),
        hoverlabel=dict(
            bgcolor=CARD_ALT,
            bordercolor=GOLD,
            font=dict(color=TEXT, size=13)
        ),
        hovermode="closest",
        xaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID,
            linecolor=BORDER,
            tickfont=dict(color=MUTED),
            title_font=dict(color=GOLD)
        ),
        yaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID,
            linecolor=BORDER,
            tickfont=dict(color=MUTED),
            title_font=dict(color=GOLD)
        ),
        legend=dict(
            font=dict(color=TEXT),
            bgcolor="rgba(0,0,0,0)"
        )
    )

    return fig


# ================= SIDEBAR =================

st.sidebar.markdown(f"""
<div style="padding:12px 4px 20px 4px;">
    <div style="font-size:35px;margin-bottom:5px;">☕</div>
    <div style="font-family:Georgia,serif;font-size:22px;font-weight:800;color:{GOLD};">
        AFFICCIONADO
    </div>
    <div style="font-size:10px;letter-spacing:2px;color:{MUTED};">
        PREMIUM ANALYTICS
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### ✦ Dashboard Filters")

stores = sorted(df["store_location"].dropna().unique().tolist())
categories = sorted(df["product_category"].dropna().unique().tolist())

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
].copy()

if filtered_df.empty:
    st.warning("Please select at least one store and one category.")
    st.stop()

st.sidebar.markdown("---")
st.sidebar.markdown("### ✦ Current Selection")
st.sidebar.caption(f"Stores selected: {len(selected_stores)}")
st.sidebar.caption(f"Categories selected: {len(selected_categories)}")
st.sidebar.caption(f"Records analyzed: {len(filtered_df):,}")

st.sidebar.markdown("---")
st.sidebar.caption("AFFICCIONADO COFFEE ROASTERS")
st.sidebar.caption("Retail Business Intelligence")


# ================= HEADER =================

st.markdown(f"""
<div class="hero">
    <div class="hero-eyebrow">PREMIUM COFFEE BUSINESS INTELLIGENCE</div>
    <div class="hero-title">☕ AFFICCIONADO</div>
    <div class="hero-subtitle">
        Sales Analytics · Store Performance · Product Intelligence · Demand Insights
    </div>
</div>
""", unsafe_allow_html=True)


# ================= BUSINESS OVERVIEW =================

st.markdown('<div class="section-tag">01 / BUSINESS OVERVIEW</div>', unsafe_allow_html=True)
st.subheader("Business Performance at a Glance")

revenue = filtered_df["revenue"].sum()
quantity = filtered_df["transaction_qty"].sum()
transactions = filtered_df["transaction_id"].nunique()
store_count = filtered_df["store_location"].nunique()

average_transaction = revenue / transactions if transactions else 0
average_units = quantity / transactions if transactions else 0

k1, k2, k3, k4 = st.columns(4)

metrics = [
    ("TOTAL REVENUE", f"${revenue:,.2f}", "◈", "Total sales value"),
    ("UNITS SOLD", f"{quantity:,.0f}", "☕", "Products sold"),
    ("TRANSACTIONS", f"{transactions:,}", "▤", "Unique transactions"),
    ("AVG. TRANSACTION", f"${average_transaction:,.2f}", "↗", "Revenue per transaction")
]

for col, (label, value, symbol, description) in zip(
    [k1, k2, k3, k4], metrics
):
    with col:
        st.markdown(f"""
        <div class="premium-kpi">
            <div class="kpi-top">
                <span class="kpi-icon">{symbol}</span>
                <span class="kpi-indicator">● ANALYTICS</span>
            </div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-description">{description}</div>
            <div class="kpi-accent"></div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("")
info1, info2, info3 = st.columns(3)

info1.metric("Active Stores", f"{store_count:,}")
info2.metric("Average Units / Transaction", f"{average_units:.2f}")
info3.metric("Filtered Records", f"{len(filtered_df):,}")


# ================= HOURLY DEMAND =================

st.divider()
st.markdown('<div class="section-tag">02 / DEMAND INTELLIGENCE</div>', unsafe_allow_html=True)
st.subheader("Hourly Coffee Demand")

hourly = (
    filtered_df.groupby("hour")
    .agg(
        units_sold=("transaction_qty", "sum"),
        revenue=("revenue", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .reset_index()
    .sort_values("hour")
)

peak = hourly.loc[hourly["units_sold"].idxmax()]
slow = hourly.loc[hourly["units_sold"].idxmin()]

col1, col2 = st.columns([2.2, 1])

with col1:
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=hourly["hour"],
        y=hourly["units_sold"],
        mode="lines+markers",
        name="Units Sold",
        line=dict(color=GOLD, width=4, shape="spline"),
        marker=dict(
            size=9,
            color=GOLD,
            line=dict(width=2, color=CARD)
        ),
        fill="tozeroy",
        fillcolor="rgba(212,160,86,0.16)",
        hovertemplate="<b>%{x}:00</b><br>Units Sold: %{y:,.0f}<extra></extra>"
    ))

    fig = style_chart(fig, "Coffee Demand Throughout the Day", 440)
    fig.update_layout(
        xaxis_title="Hour of Day",
        yaxis_title="Units Sold",
        xaxis=dict(
            tickmode="linear",
            dtick=1,
            gridcolor=GRID,
            linecolor=BORDER
        )
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="hourly_demand_main"
    )

with col2:
    st.markdown("#### PEAK HOUR")

    st.metric(
        "Highest Demand",
        f"{int(peak['hour']):02d}:00",
        f"{int(peak['units_sold']):,} units"
    )

    st.metric(
        "Lowest Demand",
        f"{int(slow['hour']):02d}:00",
        f"{int(slow['units_sold']):,} units"
    )

    st.metric(
        "Peak Hour Revenue",
        f"${peak['revenue']:,.2f}"
    )

    st.info(
        "These insights describe observed demand in the selected transaction records."
    )


# ================= STORE PERFORMANCE =================

st.divider()
st.markdown('<div class="section-tag">03 / STORE INTELLIGENCE</div>', unsafe_allow_html=True)
st.subheader("Store Performance Analysis")

store_data = (
    filtered_df.groupby("store_location")
    .agg(
        revenue=("revenue", "sum"),
        units_sold=("transaction_qty", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

store_data["revenue_share"] = (
    store_data["revenue"] / store_data["revenue"].sum() * 100
)

fig2 = go.Figure()

fig2.add_trace(go.Bar(
    x=store_data["store_location"],
    y=store_data["revenue"],
    marker=dict(
        color=store_data["revenue"],
        colorscale=[
            [0, "#6F4E37"],
            [0.5, "#A67C52"],
            [1, GOLD]
        ],
        line=dict(color=CARD, width=1)
    ),
    text=store_data["revenue"].map(lambda x: f"${x:,.0f}"),
    textposition="outside",
    hovertemplate=(
        "<b>%{x}</b><br>"
        "Revenue: $%{y:,.2f}"
        "<extra></extra>"
    )
))

fig2 = style_chart(fig2, "Revenue Contribution by Store", 430)
fig2.update_layout(
    xaxis_title="Store Location",
    yaxis_title="Revenue ($)",
    showlegend=False
)

st.plotly_chart(
    fig2,
    width="stretch",
    key="store_performance"
)

st.markdown("#### Store Performance Details")
st.divider()

st.markdown(
    '<div class="section-tag">STORE CONTRIBUTION ANALYSIS</div>',
    unsafe_allow_html=True
)

st.subheader("Revenue Contribution by Store")

fig_contribution = go.Figure()

fig_contribution.add_trace(go.Pie(
    labels=store_data["store_location"],
    values=store_data["revenue"],
    hole=0.65,
    textinfo="label+percent",
    marker=dict(
        colors=PALETTE[:len(store_data)],
        line=dict(color=CARD, width=3)
    ),
    hovertemplate=(
        "<b>%{label}</b><br>"
        "Revenue: $%{value:,.2f}<br>"
        "Contribution: %{percent}"
        "<extra></extra>"
    )
))

fig_contribution = style_chart(
    fig_contribution,
    "Store Revenue Contribution",
    430
)

st.plotly_chart(
    fig_contribution,
    width="stretch",
    key="store_contribution"
)
st.dataframe(
    store_data.style.format({
        "revenue": "${:,.2f}",
        "units_sold": "{:,.0f}",
        "transactions": "{:,.0f}",
        "revenue_share": "{:.2f}%"
    }),
    width="stretch",
    hide_index=True
)

# ================= TRANSACTION VALUE ANALYSIS =================

st.divider()

st.markdown(
    '<div class="section-tag">TRANSACTION INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.subheader("Average Transaction Value by Store")

transaction_data = (
    filtered_df.groupby("store_location")
    .agg(
        revenue=("revenue", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .reset_index()
)

transaction_data["average_transaction_value"] = (
    transaction_data["revenue"] /
    transaction_data["transactions"]
)

transaction_data = transaction_data.sort_values(
    "average_transaction_value",
    ascending=False
)

fig_transaction = px.bar(
    transaction_data,
    x="store_location",
    y="average_transaction_value",
    text_auto=".2f",
    color="average_transaction_value",
    color_continuous_scale=["#6F4E37", "#A67C52", "#E0B56E"]
)

fig_transaction = style_chart(
    fig_transaction,
    "Average Transaction Value by Store",
    430
)

fig_transaction.update_layout(
    xaxis_title="Store Location",
    yaxis_title="Average Transaction Value ($)",
    coloraxis_showscale=False
)

st.plotly_chart(
    fig_transaction,
    width="stretch",
    key="average_transaction_store"
)

st.dataframe(
    transaction_data.style.format({
        "revenue": "${:,.2f}",
        "transactions": "{:,.0f}",
        "average_transaction_value": "${:,.2f}"
    }),
    width="stretch",
    hide_index=True
)
# ================= CATEGORY ANALYSIS =================

st.divider()
st.markdown('<div class="section-tag">04 / CATEGORY INTELLIGENCE</div>', unsafe_allow_html=True)
st.subheader("Product Category Performance")

category_data = (
    filtered_df.groupby("product_category")
    .agg(
        quantity=("transaction_qty", "sum"),
        revenue=("revenue", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

category_data["revenue_share"] = (
    category_data["revenue"] / category_data["revenue"].sum() * 100
)

col1, col2 = st.columns(2)

with col1:
    fig3 = go.Figure()

    fig3.add_trace(go.Pie(
        labels=category_data["product_category"],
        values=category_data["quantity"],
        hole=0.65,
        sort=True,
        textinfo="percent",
        textposition="inside",
        marker=dict(
            colors=PALETTE[:len(category_data)],
            line=dict(color=CARD, width=3)
        ),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Units Sold: %{value:,.0f}<br>"
            "Sales Share: %{percent}"
            "<extra></extra>"
        )
    ))

    fig3 = style_chart(fig3, "Category-wise Sales Share", 430)
    fig3.update_layout(
        showlegend=True,
        legend=dict(
            orientation="h",
            y=-0.12,
            x=0.5,
            xanchor="center"
        )
    )

    st.plotly_chart(
        fig3,
        width="stretch",
        key="category_pie"
    )

with col2:
    fig4 = go.Figure()

    fig4.add_trace(go.Bar(
        x=category_data["product_category"],
        y=category_data["revenue"],
        marker=dict(
            color=category_data["revenue"],
            colorscale=[
                [0, "#6F4E37"],
                [0.5, "#A67C52"],
                [1, GOLD]
            ],
            line=dict(color=CARD, width=1)
        ),
        text=category_data["revenue"].map(lambda x: f"${x:,.0f}"),
        textposition="outside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Revenue: $%{y:,.2f}"
            "<extra></extra>"
        )
    ))

    fig4 = style_chart(fig4, "Revenue by Product Category", 430)
    fig4.update_layout(
        xaxis_title="Product Category",
        yaxis_title="Revenue ($)",
        showlegend=False
    )

    st.plotly_chart(
        fig4,
        width="stretch",
        key="category_revenue"
    )

st.markdown("#### Category Performance Details")
st.dataframe(
    category_data.style.format({
        "quantity": "{:,.0f}",
        "revenue": "${:,.2f}",
        "transactions": "{:,.0f}",
        "revenue_share": "{:.2f}%"
    }),
    width="stretch",
    hide_index=True
)


# ================= PRODUCT ANALYSIS =================

st.divider()
st.markdown('<div class="section-tag">05 / PRODUCT INTELLIGENCE</div>', unsafe_allow_html=True)
st.subheader("Best-Selling Products")

product_data = (
    filtered_df.groupby("product_type")
    .agg(
        units_sold=("transaction_qty", "sum"),
        revenue=("revenue", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .reset_index()
    .sort_values("units_sold", ascending=False)
)

top_products = (
    product_data.head(10)
    .sort_values("units_sold", ascending=True)
)

fig5 = go.Figure()

fig5.add_trace(go.Bar(
    x=top_products["units_sold"],
    y=top_products["product_type"],
    orientation="h",
    marker=dict(
        color=top_products["units_sold"],
        colorscale=[
            [0, "#6F4E37"],
            [0.5, "#A67C52"],
            [1, GOLD]
        ],
        line=dict(color=CARD, width=1)
    ),
    text=top_products["units_sold"].map(lambda x: f"{x:,.0f}"),
    textposition="outside",
    hovertemplate=(
        "<b>%{y}</b><br>"
        "Units Sold: %{x:,.0f}"
        "<extra></extra>"
    )
))

fig5 = style_chart(fig5, "Top 10 Products by Quantity Sold", 480)
fig5.update_layout(
    xaxis_title="Quantity Sold",
    yaxis_title="Product Type",
    showlegend=False
)

st.plotly_chart(
    fig5,
    width="stretch",
    key="top_products"
)

st.markdown("#### Product Revenue Ranking")
st.dataframe(
    product_data.head(10).style.format({
        "units_sold": "{:,.0f}",
        "revenue": "${:,.2f}",
        "transactions": "{:,.0f}"
    }),
    width="stretch",
    hide_index=True
)

# ================= PRODUCT PERFORMANCE MATRIX =================

st.divider()

st.markdown(
    '<div class="section-tag">PRODUCT PERFORMANCE MATRIX</div>',
    unsafe_allow_html=True
)

st.subheader("Product Revenue vs Units Sold")

fig_matrix = px.scatter(
    product_data,
    x="units_sold",
    y="revenue",
    size="transactions",
    color="revenue",
    hover_name="product_type",
    color_continuous_scale=["#6F4E37", "#A67C52", "#E0B56E"],
    size_max=55
)

fig_matrix = style_chart(
    fig_matrix,
    "Product Sales Performance Matrix",
    480
)

fig_matrix.update_layout(
    xaxis_title="Units Sold",
    yaxis_title="Revenue ($)",
    coloraxis_showscale=False
)

st.plotly_chart(
    fig_matrix,
    width="stretch",
    key="product_performance_matrix"
)
# ================= REVENUE DISTRIBUTION =================

st.divider()

st.markdown(
    '<div class="section-tag">REVENUE DISTRIBUTION</div>',
    unsafe_allow_html=True
)

st.subheader("Revenue Distribution by Product")

revenue_distribution = (
    filtered_df.groupby("product_type")
    ["revenue"].sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

fig_distribution = go.Figure()

fig_distribution.add_trace(go.Treemap(
    labels=revenue_distribution["product_type"],
    parents=[""] * len(revenue_distribution),
    values=revenue_distribution["revenue"],
    marker=dict(
        colors=revenue_distribution["revenue"],
        colorscale=[
            [0, "#6F4E37"],
            [0.5, "#A67C52"],
            [1, GOLD]
        ]
    ),
    textinfo="label+percent entry",
    hovertemplate=(
        "<b>%{label}</b><br>"
        "Revenue: $%{value:,.2f}"
        "<extra></extra>"
    )
))

fig_distribution = style_chart(
    fig_distribution,
    "Product Revenue Distribution",
    500
)

st.plotly_chart(
    fig_distribution,
    width="stretch",
    key="revenue_distribution"
)
# ================= STORE EFFICIENCY ANALYSIS =================

st.divider()

st.markdown(
    '<div class="section-tag">STORE EFFICIENCY</div>',
    unsafe_allow_html=True
)

st.subheader("Average Units Sold per Transaction by Store")

efficiency_data = (
    filtered_df.groupby("store_location")
    .agg(
        units_sold=("transaction_qty", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .reset_index()
)

efficiency_data["average_units"] = (
    efficiency_data["units_sold"] /
    efficiency_data["transactions"]
)

efficiency_data = efficiency_data.sort_values(
    "average_units",
    ascending=False
)

fig_efficiency = px.bar(
    efficiency_data,
    x="store_location",
    y="average_units",
    color="average_units",
    text_auto=".2f",
    color_continuous_scale=["#6F4E37", "#A67C52", "#E0B56E"]
)

fig_efficiency = style_chart(
    fig_efficiency,
    "Store Transaction Efficiency",
    430
)

fig_efficiency.update_layout(
    xaxis_title="Store Location",
    yaxis_title="Average Units per Transaction",
    coloraxis_showscale=False
)

st.plotly_chart(
    fig_efficiency,
    width="stretch",
    key="store_efficiency"
)

st.dataframe(
    efficiency_data.style.format({
        "units_sold": "{:,.0f}",
        "transactions": "{:,.0f}",
        "average_units": "{:.2f}"
    }),
    width="stretch",
    hide_index=True
)
# ================= CATEGORY COMPARISON =================

st.divider()

st.markdown(
    '<div class="section-tag">CATEGORY COMPARISON</div>',
    unsafe_allow_html=True
)

st.subheader("Category Revenue vs Units Sold")

fig_category_comparison = go.Figure()

fig_category_comparison.add_trace(go.Bar(
    x=category_data["product_category"],
    y=category_data["quantity"],
    name="Units Sold",
    marker_color=GOLD
))

fig_category_comparison.add_trace(go.Scatter(
    x=category_data["product_category"],
    y=category_data["revenue"],
    name="Revenue",
    mode="lines+markers",
    yaxis="y2",
    line=dict(color="#C87941", width=3),
    marker=dict(size=10)
))

fig_category_comparison = style_chart(
    fig_category_comparison,
    "Category Sales Comparison",
    450
)

fig_category_comparison.update_layout(
    xaxis_title="Product Category",
    yaxis_title="Units Sold",
    yaxis2=dict(
        title="Revenue ($)",
        overlaying="y",
        side="right",
        showgrid=False
    ),
    legend=dict(
        orientation="h",
        y=1.12,
        x=1,
        xanchor="right"
    )
)

st.plotly_chart(
    fig_category_comparison,
    width="stretch",
    key="category_comparison"
)
# ================= DATA QUALITY REPORT =================

st.divider()

st.markdown(
    '<div class="section-tag">DATA QUALITY</div>',
    unsafe_allow_html=True
)

st.subheader("Dataset Quality Overview")

quality1, quality2, quality3, quality4 = st.columns(4)

total_records = len(filtered_df)
duplicate_records = filtered_df.duplicated().sum()
missing_values = filtered_df.isna().sum().sum()
complete_records = total_records - filtered_df.isna().any(axis=1).sum()

quality1.metric("Total Records", f"{total_records:,}")
quality2.metric("Duplicate Rows", f"{duplicate_records:,}")
quality3.metric("Missing Values", f"{missing_values:,}")
quality4.metric("Complete Records", f"{complete_records:,}")

quality_data = pd.DataFrame({
    "Column": filtered_df.columns,
    "Missing Values": filtered_df.isna().sum().values,
    "Data Type": filtered_df.dtypes.astype(str).values
})

st.dataframe(
    quality_data,
    width="stretch",
    hide_index=True
)
# ================= BUSINESS INSIGHTS =================

st.divider()
st.markdown('<div class="section-tag">06 / BUSINESS INTELLIGENCE</div>', unsafe_allow_html=True)
st.subheader("Business Insights & Observations")

best_store = store_data.iloc[0]
best_category = category_data.iloc[0]
best_product = product_data.iloc[0]

insight1, insight2 = st.columns(2)

with insight1:
    st.markdown(f"""
    <div style="background:{CARD};border:1px solid {BORDER};border-radius:15px;padding:21px;min-height:155px;">
        <div style="color:{GOLD};font-size:11px;font-weight:800;letter-spacing:1.5px;">
            TOP-PERFORMING STORE
        </div>
        <div style="font-family:Georgia,serif;font-size:24px;color:{TEXT};font-weight:700;margin:12px 0;">
            {best_store['store_location']}
        </div>
        <div style="color:{MUTED};font-size:13px;">
            Revenue generated: ${best_store['revenue']:,.2f}
        </div>
    </div>
    """, unsafe_allow_html=True)

with insight2:
    st.markdown(f"""
    <div style="background:{CARD};border:1px solid {BORDER};border-radius:15px;padding:21px;min-height:155px;">
        <div style="color:{GOLD};font-size:11px;font-weight:800;letter-spacing:1.5px;">
            LEADING PRODUCT CATEGORY
        </div>
        <div style="font-family:Georgia,serif;font-size:24px;color:{TEXT};font-weight:700;margin:12px 0;">
            {best_category['product_category']}
        </div>
        <div style="color:{MUTED};font-size:13px;">
            Revenue generated: ${best_category['revenue']:,.2f}
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("")
st.info(
    f"**Product observation:** {best_product['product_type']} "
    f"has the highest unit sales in the selected data, with "
    f"{best_product['units_sold']:,.0f} units sold."
)

st.info(
    f"**Demand observation:** The highest recorded demand is at "
    f"{int(peak['hour']):02d}:00, with {peak['units_sold']:,.0f} units sold."
)

# ================= STORE-WISE HOURLY DEMAND =================

st.divider()

st.markdown(
    '<div class="section-tag">STORE DEMAND ANALYSIS</div>',
    unsafe_allow_html=True
)

st.subheader("Store-wise Hourly Demand")

store_hourly = (
    filtered_df.groupby(["store_location", "hour"])
    .agg(
        units_sold=("transaction_qty", "sum"),
        revenue=("revenue", "sum"),
        transactions=("transaction_id", "nunique")
    )
    .reset_index()
)

fig_store_hourly = px.line(
    store_hourly,
    x="hour",
    y="units_sold",
    color="store_location",
    markers=True
)

fig_store_hourly = style_chart(
    fig_store_hourly,
    "Hourly Demand Across Stores",
    480
)

fig_store_hourly.update_layout(
    xaxis_title="Hour of Day",
    yaxis_title="Units Sold",
    xaxis=dict(dtick=1)
)

st.plotly_chart(
    fig_store_hourly,
    width="stretch",
    key="store_hourly_demand"
)

st.dataframe(
    store_hourly,
    width="stretch",
    hide_index=True
)
# ================= HOURLY DEMAND HEATMAP =================

st.divider()

st.markdown(
    '<div class="section-tag">DEMAND PATTERN ANALYSIS</div>',
    unsafe_allow_html=True
)

st.subheader("Store-wise Hourly Demand Heatmap")

heatmap_data = store_hourly.pivot(
    index="store_location",
    columns="hour",
    values="units_sold"
).fillna(0)

fig_heatmap = px.imshow(
    heatmap_data,
    labels={
        "x": "Hour of Day",
        "y": "Store Location",
        "color": "Units Sold"
    },
    color_continuous_scale=[
        "#2A1E17",
        "#8B5E3C",
        "#D4A056",
        "#F5D69A"
    ],
    aspect="auto"
)

fig_heatmap = style_chart(
    fig_heatmap,
    "Hourly Demand Intensity by Store",
    500
)

fig_heatmap.update_layout(
    xaxis=dict(
        title="Hour of Day",
        dtick=1
    ),
    yaxis_title="Store Location"
)

st.plotly_chart(
    fig_heatmap,
    width="stretch",
    key="store_hourly_heatmap"
)
# ================= HISTORICAL DEMAND SUMMARY =================

st.divider()

st.markdown(
    '<div class="section-tag">FORECASTING INSIGHTS</div>',
    unsafe_allow_html=True
)

st.subheader("Historical Demand Summary")

hourly_summary = (
    filtered_df.groupby("hour")
    .agg(
        total_units=("transaction_qty", "sum"),
        total_revenue=("revenue", "sum"),
        total_transactions=("transaction_id", "nunique")
    )
    .reset_index()
)

peak_hour_row = hourly_summary.loc[
    hourly_summary["total_units"].idxmax()
]

slow_hour_row = hourly_summary.loc[
    hourly_summary["total_units"].idxmin()
]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Highest Demand Hour",
        f'{int(peak_hour_row["hour"]):02d}:00'
    )

with col2:
    st.metric(
        "Lowest Demand Hour",
        f'{int(slow_hour_row["hour"]):02d}:00'
    )

with col3:
    st.metric(
        "Peak Hour Units",
        f'{peak_hour_row["total_units"]:,.0f}'
    )

st.caption(
    "Based on historical transaction records. "
    "These figures describe past demand and are not future predictions."
)
# ================= STORE PEAK DEMAND =================

st.divider()

st.markdown(
    '<div class="section-tag">PEAK DEMAND ANALYSIS</div>',
    unsafe_allow_html=True
)

st.subheader("Peak Demand by Store")

store_peak = (
    store_hourly.loc[
        store_hourly.groupby("store_location")["units_sold"].idxmax()
    ]
    .sort_values("units_sold", ascending=False)
    .reset_index(drop=True)
)

store_peak = store_peak.rename(columns={
    "hour": "peak_hour",
    "units_sold": "peak_units",
    "revenue": "peak_hour_revenue",
    "transactions": "peak_transactions"
})

fig_peak = px.bar(
    store_peak,
    x="store_location",
    y="peak_units",
    text_auto=".0f",
    color="peak_units",
    color_continuous_scale=["#6F4E37", "#A67C52", "#E0B56E"]
)

fig_peak = style_chart(
    fig_peak,
    "Highest Demand Hour by Store",
    430
)

fig_peak.update_layout(
    xaxis_title="Store Location",
    yaxis_title="Peak Hour Units Sold",
    coloraxis_showscale=False
)

st.plotly_chart(
    fig_peak,
    width="stretch",
    key="store_peak_demand"
)

st.dataframe(
    store_peak.style.format({
        "peak_hour": "{:02d}:00",
        "peak_units": "{:,.0f}",
        "peak_hour_revenue": "${:,.2f}",
        "peak_transactions": "{:,.0f}"
    }),
    width="stretch",
    hide_index=True
)
# ================= PEAK HOUR PLANNING =================

st.divider()

st.markdown(
    '<div class="section-tag">OPERATIONAL PLANNING</div>',
    unsafe_allow_html=True
)

st.subheader("Top 3 Peak Hours by Store")

top_peak_hours = (
    store_hourly
    .sort_values(
        ["store_location", "units_sold"],
        ascending=[True, False]
    )
    .groupby("store_location")
    .head(3)
    .copy()
)

top_peak_hours["hour"] = (
    top_peak_hours["hour"].astype(int).astype(str).str.zfill(2) + ":00"
)

top_peak_hours = top_peak_hours.rename(columns={
    "store_location": "Store",
    "hour": "Peak Hour",
    "units_sold": "Units Sold",
    "revenue": "Revenue",
    "transactions": "Transactions"
})

st.dataframe(
    top_peak_hours,
    width="stretch",
    hide_index=True,
    column_config={
        "Revenue": st.column_config.NumberColumn(
            "Revenue",
            format="$%.2f"
        )
    }
)

st.caption(
    "Planning insight based on historical hourly transaction totals. "
    "Use these patterns as a reference for staffing and inventory planning, "
    "not as guaranteed future demand."
)
# ================= FORECASTING MODEL READINESS =================

st.divider()

st.markdown(
    '<div class="section-tag">PREDICTIVE ANALYTICS</div>',
    unsafe_allow_html=True
)

st.subheader("Forecasting Model Readiness")

model_data = pd.DataFrame({
    "Model": [
        "Naive Forecast",
        "Moving Average",
        "ARIMA",
        "Exponential Smoothing",
        "Gradient Boosting"
    ],
    "Purpose": [
        "Baseline comparison",
        "Smooth demand fluctuations",
        "Time-series forecasting",
        "Trend and seasonality",
        "Non-linear demand patterns"
    ],
    "Data Requirement": [
        "Sequential historical data",
        "Sequential historical data",
        "Continuous time series",
        "Time-indexed observations",
        "Historical features and target"
    ],
    "Current Status": [
        "Needs date sequence",
        "Needs date sequence",
        "Needs date sequence",
        "Needs date sequence",
        "Needs suitable time features"
    ]
})

st.dataframe(
    model_data,
    width="stretch",
    hide_index=True
)

st.info(
    "The supplied dataset does not contain transaction_date. "
    "Therefore, chronological daily forecasting and reliable "
    "forecast accuracy evaluation require additional date-level data."
)

# ================= EXECUTIVE SUMMARY =================

st.divider()

st.markdown(
    '<div class="section-tag">MANAGEMENT OVERVIEW</div>',
    unsafe_allow_html=True
)

st.subheader("Executive Summary")

total_revenue = filtered_df["revenue"].sum()
total_units = filtered_df["transaction_qty"].sum()
total_transactions = filtered_df["transaction_id"].nunique()

average_revenue = (
    total_revenue / total_transactions
    if total_transactions else 0
)

summary_col1, summary_col2 = st.columns(2)

with summary_col1:
    st.metric("Total Revenue", f"${total_revenue:,.2f}")
    st.metric("Total Units Sold", f"{total_units:,.0f}")

with summary_col2:
    st.metric("Total Transactions", f"{total_transactions:,}")
    st.metric("Average Transaction Value", f"${average_revenue:,.2f}")

st.markdown("#### Key Management Findings")

st.write(
    f"• The business generated ${total_revenue:,.2f} "
    f"from {total_transactions:,} transactions."
)

st.write(
    f"• A total of {total_units:,.0f} product units were sold."
)

st.write(
    "• Store-wise and hourly analysis can help management "
    "understand historical demand patterns."
)

st.write(
    "• Daily future forecasting requires transaction-date data, "
    "which is not available in the supplied dataset."
)
# ================= PROJECT METHODOLOGY =================

st.divider()

st.markdown(
    '<div class="section-tag">PROJECT DOCUMENTATION</div>',
    unsafe_allow_html=True
)

st.subheader("Project Methodology")

with st.expander("View Analytical Methodology", expanded=False):

    st.markdown("""
    **1. Data Preparation**
    - Imported transaction records from Excel.
    - Checked missing values and duplicate records.
    - Created revenue using quantity multiplied by unit price.
    - Extracted hour information from transaction time.

    **2. Exploratory Data Analysis**
    - Analysed total revenue and units sold.
    - Compared store-wise performance.
    - Evaluated product and category performance.
    - Identified historical hourly demand patterns.

    **3. Demand Analysis**
    - Compared hourly demand across stores.
    - Identified historical peak and low-demand hours.
    - Created store-wise demand heatmaps.

    **4. Business Insights**
    - Evaluated revenue contribution by store.
    - Identified leading product categories.
    - Developed inventory and staffing planning insights.

    **5. Forecasting Limitation**
    - The supplied dataset does not contain transaction dates.
    - Reliable daily forecasting and chronological model validation
      cannot be performed using the available fields alone.
    """)

st.caption(
    "Analysis is based on the supplied Afficionado Coffee Roasters dataset."
)
# ================= BUSINESS RECOMMENDATIONS =================

st.divider()

st.markdown(
    '<div class="section-tag">BUSINESS STRATEGY</div>',
    unsafe_allow_html=True
)

st.subheader("Business Recommendations")

overall_hourly = (
    filtered_df.groupby("hour")["transaction_qty"]
    .sum()
)

peak_hour = int(overall_hourly.idxmax())
slow_hour = int(overall_hourly.idxmin())

store_revenue = (
    filtered_df.groupby("store_location")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

top_store = store_revenue.index[0]

category_revenue = (
    filtered_df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

top_category = category_revenue.index[0]

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Demand Planning")
    st.write(
        f"• Highest historical demand occurs around {peak_hour:02d}:00."
    )
    st.write(
        f"• Review staffing and inventory requirements around the "
        f"{peak_hour:02d}:00 demand peak."
    )
    st.write(
        f"• The lowest historical demand occurs around {slow_hour:02d}:00."
    )

with col2:
    st.markdown("#### Business Performance")
    st.write(
        f"• Highest revenue-generating store: {top_store}."
    )
    st.write(
        f"• Leading product category by revenue: {top_category}."
    )
    st.write(
        "• Review store-wise and category-wise performance "
        "to support inventory decisions."
    )

st.caption(
    "Recommendations are derived from historical filtered transaction data."
)
# ================= HOURLY PLANNING =================

st.divider()
st.markdown('<div class="section-tag">07 / OPERATIONAL PLANNING</div>', unsafe_allow_html=True)
st.subheader("Hourly Revenue & Demand Planning")

fig6 = go.Figure()

fig6.add_trace(go.Bar(
    x=hourly["hour"],
    y=hourly["units_sold"],
    name="Units Sold",
    marker_color=GOLD,
    opacity=0.78,
    hovertemplate="Hour: %{x}:00<br>Units: %{y:,.0f}<extra></extra>"
))

fig6.add_trace(go.Scatter(
    x=hourly["hour"],
    y=hourly["revenue"],
    name="Revenue",
    mode="lines+markers",
    yaxis="y2",
    line=dict(color="#C87941", width=3, shape="spline"),
    marker=dict(size=7),
    hovertemplate="Hour: %{x}:00<br>Revenue: $%{y:,.2f}<extra></extra>"
))

fig6 = style_chart(fig6, "Hourly Units Sold vs Revenue", 450)

fig6.update_layout(
    xaxis_title="Hour of Day",
    yaxis=dict(
        title="Units Sold",
        gridcolor=GRID
    ),
    yaxis2=dict(
        title="Revenue ($)",
        overlaying="y",
        side="right",
        showgrid=False,
        tickfont=dict(color=MUTED),
        title_font=dict(color=GOLD)
    ),
    legend=dict(
        orientation="h",
        y=1.12,
        x=1,
        xanchor="right"
    )
)

st.plotly_chart(
    fig6,
    width="stretch",
    key="hourly_planning"
)


# ================= BUSINESS REPORTS =================

st.divider()
st.markdown('<div class="section-tag">08 / REPORTING CENTER</div>', unsafe_allow_html=True)
st.subheader("Download Business Reports")

report1, report2, report3, report4 = st.columns(4)

with report1:
    st.download_button(
        "Category Report",
        data=category_data.to_csv(index=False).encode("utf-8"),
        file_name="afficionado_category_report.csv",
        mime="text/csv",
        use_container_width=True
    )

with report2:
    st.download_button(
        "Store Report",
        data=store_data.to_csv(index=False).encode("utf-8"),
        file_name="afficionado_store_report.csv",
        mime="text/csv",
        use_container_width=True
    )

with report3:
    st.download_button(
        "Product Report",
        data=product_data.to_csv(index=False).encode("utf-8"),
        file_name="afficionado_product_report.csv",
        mime="text/csv",
        use_container_width=True
    )

with report4:
    st.download_button(
        "Hourly Report",
        data=hourly.to_csv(index=False).encode("utf-8"),
        file_name="afficionado_hourly_report.csv",
        mime="text/csv",
        use_container_width=True
    )

with st.expander("Preview Filtered Transaction Data"):
    st.dataframe(
        filtered_df,
        width="stretch",
        hide_index=True
    )


# ================= FOOTER =================

st.markdown("---")

st.markdown(f"""
<div style="text-align:center;padding:18px 5px;">
    <div style="font-family:Georgia,serif;color:{GOLD};font-size:19px;font-weight:700;">
        ☕ AFFICCIONADO COFFEE ROASTERS
    </div>
    <div style="color:{MUTED};font-size:11px;letter-spacing:1.5px;margin-top:7px;">
        PREMIUM RETAIL ANALYTICS · BUSINESS INTELLIGENCE
    </div>
    <div style="color:{MUTED};font-size:10px;margin-top:12px;">
        Insights are based on the available transaction records.
    </div>
</div>
""", unsafe_allow_html=True)

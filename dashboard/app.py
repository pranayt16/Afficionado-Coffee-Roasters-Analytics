
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="Afficionado | Business Analytics",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "dataset" / "Afficionado Coffee Roasters.xlsx"

THEMES = {
    "Dark": {
        "bg": "#090A0C",
        "sidebar": "#101215",
        "card": "#14171B",
        "card_alt": "#1C2025",
        "text": "#F1F3F5",
        "muted": "#9299A3",
        "accent": "#C8CDD4",
        "border": "#30353D",
        "grid": "#292E35",
        "button_bg": "#D7DBE0",
        "button_text": "#111317",
        "plot_template": "plotly_dark",
        "palette": [
            "#E2E5E9", "#BFC5CD", "#9AA2AD",
            "#7C8591", "#626B77", "#AEB5BE",
            "#D0D5DB", "#858E99"
        ]
    },
    "Light": {
        "bg": "#F5F6F8",
        "sidebar": "#FFFFFF",
        "card": "#FFFFFF",
        "card_alt": "#ECEFF2",
        "text": "#20242A",
        "muted": "#737B86",
        "accent": "#555E69",
        "border": "#DDE1E6",
        "grid": "#E7EAEE",
        "button_bg": "#252A31",
        "button_text": "#FFFFFF",
        "plot_template": "plotly_white",
        "palette": [
            "#252A31", "#515B67", "#78828E",
            "#929CA8", "#AAB2BB", "#BBC2CA",
            "#D0D5DC", "#69737F"
        ]
    }
}

@st.cache_data(show_spinner=False)
def load_data(path):
    return pd.read_excel(path)

if not FILE_PATH.exists():
    st.error(f"Dataset not found: {FILE_PATH}")
    st.stop()

df = load_data(str(FILE_PATH))

required_columns = [
    "transaction_id",
    "transaction_time",
    "transaction_qty",
    "store_location",
    "unit_price",
    "product_category",
    "product_type"
]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    st.error(f"Missing dataset columns: {', '.join(missing)}")
    st.stop()

df["revenue"] = df["transaction_qty"] * df["unit_price"]

df["hour"] = pd.to_datetime(
    df["transaction_time"].astype(str),
    format="%H:%M:%S",
    errors="coerce"
).dt.hour

df = df.dropna(
    subset=["hour", "revenue", "transaction_qty"]
).copy()

df["hour"] = df["hour"].astype(int)

st.sidebar.markdown("""
<div class="brand">
    <div class="brand-icon">☕</div>
    <div class="brand-name">AFFICIONADO</div>
    <div class="brand-sub">BUSINESS ANALYTICS</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### Appearance")

theme_name = st.sidebar.radio(
    "Choose dashboard theme",
    ["Dark", "Light"],
    horizontal=True,
    label_visibility="collapsed"
)

T = THEMES[theme_name]

BG = T["bg"]
CARD = T["card"]
CARD_ALT = T["card_alt"]
TEXT = T["text"]
MUTED = T["muted"]
ACCENT = T["accent"]
BORDER = T["border"]
GRID = T["grid"]
PALETTE = T["palette"]

st.markdown(f"""
<style>
:root {{
    --bg: {BG};
    --sidebar: {T["sidebar"]};
    --card: {CARD};
    --card-alt: {CARD_ALT};
    --text: {TEXT};
    --muted: {MUTED};
    --accent: {ACCENT};
    --border: {BORDER};
    --grid: {GRID};
}}

html, body, [class*="css"], [data-testid="stMarkdownContainer"] {{
    font-family: -apple-system, BlinkMacSystemFont,
    "SF Pro Text", "Helvetica Neue", Arial, sans-serif !important;
}}

.stApp, [data-testid="stAppViewContainer"],
[data-testid="stMain"] {{
    background: var(--bg) !important;
    color: var(--text) !important;
}}

[data-testid="stHeader"] {{
    background: transparent !important;
}}

.block-container {{
    max-width: 1480px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}}

h1, h2, h3, h4 {{
    color: var(--text) !important;
    font-family: -apple-system, BlinkMacSystemFont,
    "SF Pro Display", "Helvetica Neue", Arial, sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: -0.4px;
}}

h1 {{ font-size: 30px !important; }}
h2 {{ font-size: 22px !important; }}
h3 {{ font-size: 18px !important; }}

p, label, li {{
    color: var(--text);
}}

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div:first-child {{
    background: var(--sidebar) !important;
}}

[data-testid="stSidebar"] {{
    border-right: 1px solid var(--border);
}}

.brand {{
    padding: 12px 4px 18px;
}}

.brand-icon {{
    font-size: 34px;
    margin-bottom: 5px;
}}

.brand-name {{
    color: var(--text);
    font-size: 21px;
    font-weight: 700;
    letter-spacing: -0.6px;
}}

.brand-sub {{
    color: var(--muted);
    font-size: 10px;
    letter-spacing: 2px;
    margin-top: 3px;
}}

[data-baseweb="select"] > div {{
    background: var(--card-alt) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
}}

[data-testid="stMetric"] {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px 18px;
    transition: border-color .2s ease, transform .2s ease;
}}

[data-testid="stMetric"]:hover {{
    border-color: var(--accent);
    transform: translateY(-2px);
}}

[data-testid="stMetricLabel"] {{
    color: var(--muted) !important;
}}

[data-testid="stMetricValue"] {{
    color: var(--text) !important;
    font-weight: 650 !important;
}}

.premium-kpi {{
    min-height: 148px;
    padding: 20px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    transition: transform .2s ease, border-color .2s ease;
}}

.premium-kpi:hover {{
    transform: translateY(-3px);
    border-color: var(--accent);
}}

.kpi-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 17px;
}}

.kpi-icon {{
    font-size: 20px;
    color: var(--accent);
}}

.kpi-indicator {{
    color: var(--muted);
    font-size: 10px;
    font-weight: 600;
    letter-spacing: .8px;
}}

.kpi-label {{
    color: var(--muted);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: .8px;
}}

.kpi-value {{
    color: var(--text);
    font-size: clamp(23px, 2vw, 30px);
    font-weight: 650;
    margin: 8px 0;
    overflow-wrap: anywhere;
}}

.kpi-description {{
    color: var(--muted);
    font-size: 12px;
}}

.kpi-accent {{
    height: 2px;
    width: 100%;
    margin-top: 14px;
    background: var(--accent);
    opacity: .65;
}}

.hero {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 30px;
    margin-bottom: 22px;
    position: relative;
    overflow: hidden;
}}

.hero::after {{
    content: "";
    position: absolute;
    right: -35px;
    top: -65px;
    width: 190px;
    height: 190px;
    border: 1px solid var(--border);
    border-radius: 50%;
    opacity: .7;
}}

.hero-eyebrow {{
    color: var(--muted);
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 1.8px;
    margin-bottom: 12px;
}}

.hero-title {{
    color: var(--text);
    font-size: clamp(29px, 4vw, 42px);
    font-weight: 650;
    letter-spacing: -0.5px;
    margin-bottom: 8px;
}}

.hero-subtitle {{
    color: var(--muted);
    font-size: 13px;
}}

.section-tag {{
    color: var(--muted);
    font-size: 10px;
    font-weight: 650;
    letter-spacing: 1.2px;
    margin-bottom: 5px;
}}

[data-testid="stPlotlyChart"] {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 5px;
}}

[data-testid="stMarkdownContainer"] hr {{
    border-color: var(--border) !important;
    margin: 24px 0;
}}

.stButton > button,
.stDownloadButton button {{
    background: #C8CDD4 !important;
    color: #111318 !important;
    border: 1px solid #AEB4BD !important;
    font-weight: 600 !important;
    opacity: 1 !important;
    transition: all 0.2s ease;
}}

.stDownloadButton button:hover {{
    background: #FFFFFF !important;
    color: #090A0C !important;
    border-color: #FFFFFF !important;
    }}
.stButton > button:hover,
.stDownloadButton > button:hover {{
    opacity: .82;
    transform: translateY(-1px);
}}

[data-testid="stDataFrame"] {{
    border: 1px solid var(--border);
    border-radius: 10px;
}}

[data-testid="stAlert"] {{
    border-radius: 10px;
}}

@media (prefers-reduced-motion: no-preference) {{
    .block-container {{
        animation: pageIn .35s ease-out;
    }}

    @keyframes pageIn {{
        from {{ opacity: 0; transform: translateY(5px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
}}

@media (max-width: 768px) {{
    .block-container {{
        padding-left: 1rem;
        padding-right: 1rem;
    }}

    .hero {{
        padding: 22px;
    }}
}}
</style>
""", unsafe_allow_html=True)

def style_chart(fig, title=None, height=420):
    fig.update_layout(
        template=T["plot_template"],
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        height=height,
        font=dict(
            family="-apple-system, BlinkMacSystemFont, "
                   "SF Pro Text, Helvetica Neue, Arial, sans-serif",
            size=12,
            color=TEXT
        ),
        title=dict(
            text=title,
            font=dict(size=19, color=TEXT),
            x=0.03,
            xanchor="left"
        ),
        margin=dict(l=45, r=30, t=70, b=50),
        hoverlabel=dict(
            bgcolor=CARD_ALT,
            bordercolor=ACCENT,
            font=dict(color=TEXT, size=13)
        ),
        hovermode="closest",
        xaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID,
            linecolor=BORDER,
            tickfont=dict(color=MUTED),
            title_font=dict(color=ACCENT)
        ),
        yaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID,
            linecolor=BORDER,
            tickfont=dict(color=MUTED),
            title_font=dict(color=ACCENT)
        ),
        legend=dict(
            font=dict(color=TEXT),
            bgcolor="rgba(0,0,0,0)"
        ),
        transition=dict(duration=350, easing="cubic-in-out")
    )
    return fig

st.sidebar.markdown("---")
st.sidebar.markdown("### Dashboard Filters")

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

filtered_df = df.loc[
    df["store_location"].isin(selected_stores)
    & df["product_category"].isin(selected_categories)
]

if filtered_df.empty:
    st.warning("Please select at least one store and one category.")
    st.stop()

st.sidebar.markdown("---")
st.sidebar.markdown("### Current Selection")
st.sidebar.caption(f"Stores selected: {len(selected_stores)}")
st.sidebar.caption(f"Categories selected: {len(selected_categories)}")
st.sidebar.caption(f"Records analyzed: {len(filtered_df):,}")
st.sidebar.markdown("---")
st.sidebar.caption("AFFICIONADO COFFEE ROASTERS")
st.sidebar.caption("Retail Business Intelligence")

# HEADER

st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">
        COFFEE RETAIL · BUSINESS ANALYTICS
    </div>
    <div class="hero-title">☕ AFFICIONADO</div>
    <div class="hero-subtitle">
        Sales, Store Performance, Product Mix and Historical Demand
    </div>
</div>
""", unsafe_allow_html=True)

# BUSINESS OVERVIEW

st.markdown(
    '<div class="section-tag">01 / BUSINESS OVERVIEW</div>',
    unsafe_allow_html=True
)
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

# HOURLY DEMAND

st.divider()
st.markdown(
    '<div class="section-tag">02 / DEMAND INTELLIGENCE</div>',
    unsafe_allow_html=True
)
st.subheader("Hourly Coffee Demand")

hourly_measure = st.radio("View metric", ["Quantity", "Revenue"], horizontal=True, key="hourly_metric")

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
    hourly_value = "units_sold" if hourly_measure == "Quantity" else "revenue"
    hourly_label = "Units Sold" if hourly_measure == "Quantity" else "Revenue ($)"
    fig.add_trace(go.Scatter(
        x=hourly["hour"],
        y=hourly[hourly_value],
        mode="lines+markers",
        name=hourly_label,
        line=dict(color=ACCENT, width=3, shape="spline"),
        marker=dict(size=8, color=ACCENT, line=dict(width=2, color=CARD)),
        fill="tozeroy",
        fillcolor="rgba(130,140,150,0.12)",
        hovertemplate="<b>%{x}:00</b><br>%{y:,.2f}<extra></extra>"
    ))
    style_chart(fig, f"{hourly_label} Throughout the Day", 440)
    fig.update_layout(
        xaxis_title="Hour of Day",
        yaxis_title=hourly_label,
        xaxis=dict(tickmode="linear", dtick=1, gridcolor=GRID)
    )
    st.plotly_chart(fig, width="stretch", key="hourly_demand_main")

with col2:
    st.markdown("#### PEAK HOUR")
    st.metric("Highest Demand", f"{int(peak['hour']):02d}:00", f"{int(peak['units_sold']):,} units")
    st.metric("Lowest Demand", f"{int(slow['hour']):02d}:00", f"{int(slow['units_sold']):,} units")
    st.metric("Peak Hour Revenue", f"${peak['revenue']:,.2f}")
    st.info("These insights describe observed demand in the selected transaction records.")

# STORE PERFORMANCE

st.divider()
st.markdown(
    '<div class="section-tag">03 / STORE INTELLIGENCE</div>',
    unsafe_allow_html=True
)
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
        colorscale="Greys",
        line=dict(color=CARD, width=1)
    ),
    text=store_data["revenue"].map(lambda x: f"${x:,.0f}"),
    textposition="outside",
    hovertemplate="<b>%{x}</b><br>Revenue: $%{y:,.2f}<extra></extra>"
))
style_chart(fig2, "Revenue Contribution by Store", 430)
fig2.update_layout(
    xaxis_title="Store Location",
    yaxis_title="Revenue ($)",
    showlegend=False
)
st.plotly_chart(fig2, width="stretch", key="store_performance")

st.markdown("#### Store Revenue Contribution")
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
    hovertemplate="<b>%{label}</b><br>Revenue: $%{value:,.2f}<br>Contribution: %{percent}<extra></extra>"
))
style_chart(fig_contribution, "Store Revenue Contribution", 430)
st.plotly_chart(fig_contribution, width="stretch", key="store_contribution")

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

# TRANSACTION VALUE ANALYSIS

st.divider()
st.markdown(
    '<div class="section-tag">04 / TRANSACTION INTELLIGENCE</div>',
    unsafe_allow_html=True
)
st.subheader("Transaction Value Analysis")

transaction_data = (
    filtered_df.groupby("transaction_id")
    .agg(
        transaction_value=("revenue", "sum"),
        units=("transaction_qty", "sum")
    )
    .reset_index()
)

t1, t2 = st.columns(2)
t1.metric("Average Transaction Value", f"${transaction_data['transaction_value'].mean():,.2f}")
t2.metric("Average Units per Transaction", f"{transaction_data['units'].mean():.2f}")

fig_transaction = px.histogram(
    transaction_data,
    x="transaction_value",
    nbins=25,
    title="Distribution of Transaction Values",
    labels={"transaction_value": "Transaction Value ($)"}
)
style_chart(fig_transaction)
st.plotly_chart(fig_transaction, width="stretch")

# CATEGORY PERFORMANCE

st.divider()
st.markdown(
    '<div class="section-tag">05 / CATEGORY INTELLIGENCE</div>',
    unsafe_allow_html=True
)
st.subheader("Product Category Performance")

category_data = (
    filtered_df.groupby("product_category")
    .agg(
        revenue=("revenue", "sum"),
        units_sold=("transaction_qty", "sum")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

category_data["revenue_share"] = (
    category_data["revenue"] / category_data["revenue"].sum() * 100
)

c1, c2 = st.columns(2)

with c1:
    fig_category = px.bar(
        category_data,
        x="revenue",
        y="product_category",
        orientation="h",
        title="Revenue by Product Category",
        text_auto=".2s",
        labels={"revenue": "Revenue ($)", "product_category": "Category"}
    )
    fig_category.update_layout(yaxis={"categoryorder": "total ascending"})
    style_chart(fig_category)
    st.plotly_chart(fig_category, width="stretch")

with c2:
    fig_category_share = px.pie(
        category_data,
        names="product_category",
        values="revenue",
        hole=0.65,
        title="Category Revenue Contribution"
    )
    style_chart(fig_category_share)
    st.plotly_chart(fig_category_share, width="stretch")

st.dataframe(
    category_data.style.format({
        "revenue": "${:,.2f}",
        "units_sold": "{:,.0f}",
        "revenue_share": "{:.2f}%"
    }),
    width="stretch",
    hide_index=True
)

# PRODUCT PERFORMANCE

st.divider()
st.markdown(
    '<div class="section-tag">06 / PRODUCT INTELLIGENCE</div>',
    unsafe_allow_html=True
)
st.subheader("Product Performance")

product_data = (
    filtered_df.groupby("product_type")
    .agg(
        revenue=("revenue", "sum"),
        units_sold=("transaction_qty", "sum"),
        transactions=("transaction_qty", "count")
    )
    .reset_index()
    .sort_values("revenue", ascending=False)
)

p1, p2 = st.columns(2)

with p1:
    fig_products = px.bar(
        product_data.head(10),
        x="revenue",
        y="product_type",
        orientation="h",
        title="Top 10 Products by Revenue",
        text_auto=".2s",
        labels={"revenue": "Revenue ($)", "product_type": "Product"}
    )
    fig_products.update_layout(yaxis={"categoryorder": "total ascending"})
    style_chart(fig_products)
    st.plotly_chart(fig_products, width="stretch")

with p2:
    fig_units = px.bar(
        product_data.head(10),
        x="units_sold",
        y="product_type",
        orientation="h",
        title="Top 10 Products by Units Sold",
        text_auto=True,
        labels={"units_sold": "Units Sold", "product_type": "Product"}
    )
    fig_units.update_layout(yaxis={"categoryorder": "total ascending"})
    style_chart(fig_units)
    st.plotly_chart(fig_units, width="stretch")

st.dataframe(product_data, width="stretch", hide_index=True)

# STORE-WISE PEAK DEMAND

st.divider()
st.markdown(
    '<div class="section-tag">07 / STORE DEMAND PATTERNS</div>',
    unsafe_allow_html=True
)
st.subheader("Store-wise Peak Demand")

store_peak = (
    filtered_df.groupby(["store_location", "hour"])
    .agg(
        units_sold=("transaction_qty", "sum"),
        revenue=("revenue", "sum")
    )
    .reset_index()
)

store_peak = store_peak.sort_values(
    ["store_location", "units_sold"],
    ascending=[True, False]
)

peak_hours = (
    store_peak.groupby("store_location")
    .first()
    .reset_index()
    .rename(columns={
        "hour": "peak_hour",
        "units_sold": "peak_units",
        "revenue": "peak_hour_revenue"
    })
)

st.dataframe(
    peak_hours.style.format({
        "peak_units": "{:,.0f}",
        "peak_hour_revenue": "${:,.2f}"
    }),
    width="stretch",
    hide_index=True
)

heatmap_data = filtered_df.pivot_table(
    index="store_location",
    columns="hour",
    values="transaction_qty",
    aggfunc="sum",
    fill_value=0
)

fig_heatmap = px.imshow(
    heatmap_data,
    aspect="auto",
    title="Store-wise Hourly Demand Heatmap",
    color_continuous_scale="Greys",
    labels={
        "x": "Hour of Day",
        "y": "Store Location",
        "color": "Units Sold"
    }
)
style_chart(fig_heatmap)
st.plotly_chart(fig_heatmap, width="stretch")

# PEAK DEMAND INSIGHTS

st.divider()
st.markdown(
    '<div class="section-tag">08 / PEAK DEMAND INSIGHTS</div>',
    unsafe_allow_html=True
)
st.subheader("Peak Demand Insights")

peak_summary = (
    store_peak.groupby("hour")["units_sold"]
    .sum()
    .reset_index()
    .sort_values("units_sold", ascending=False)
)

peak_hour = int(peak_summary.iloc[0]["hour"])
peak_units = int(peak_summary.iloc[0]["units_sold"])
lowest_hour = int(peak_summary.sort_values("units_sold").iloc[0]["hour"])

q1, q2, q3 = st.columns(3)
q1.metric("Highest Demand Hour", f"{peak_hour:02d}:00")
q2.metric("Units at Peak Hour", f"{peak_units:,}")
q3.metric("Lowest Demand Hour", f"{lowest_hour:02d}:00")

fig_peak = px.bar(
    peak_summary.sort_values("hour"),
    x="hour",
    y="units_sold",
    title="Hourly Demand Across All Stores",
    labels={"hour": "Hour of Day", "units_sold": "Units Sold"}
)
fig_peak.add_vline(
    x=peak_hour,
    line_dash="dash",
    line_width=2,
    line_color=ACCENT,
    annotation_text="Peak Hour"
)
style_chart(fig_peak)
st.plotly_chart(fig_peak, width="stretch")

# HOURLY REVENUE ANALYSIS

st.divider()
st.markdown(
    '<div class="section-tag">09 / REVENUE INTELLIGENCE</div>',
    unsafe_allow_html=True
)
st.subheader("Hourly Revenue Analysis")

hourly_revenue = (
    filtered_df.groupby("hour")
    .agg(
        revenue=("revenue", "sum"),
        units_sold=("transaction_qty", "sum")
    )
    .reset_index()
    .sort_values("hour")
)

fig_hourly_revenue = px.line(
    hourly_revenue,
    x="hour",
    y="revenue",
    markers=True,
    title="Revenue Trend Throughout the Day",
    labels={"hour": "Hour of Day", "revenue": "Revenue ($)"}
)
fig_hourly_revenue.update_traces(
    line=dict(color=ACCENT, width=3),
    marker=dict(size=7, color=ACCENT)
)
style_chart(fig_hourly_revenue)
st.plotly_chart(fig_hourly_revenue, width="stretch")

# BUSINESS RECOMMENDATIONS

st.divider()
st.markdown(
    '<div class="section-tag">10 / BUSINESS ACTION PLAN</div>',
    unsafe_allow_html=True
)
st.subheader("Business Recommendations")

top_store = store_data.iloc[0]["store_location"]
top_category = category_data.iloc[0]["product_category"]
top_product = product_data.iloc[0]["product_type"]

recommendations = [
    f"Prioritize staff availability around {peak_hour:02d}:00, when demand is highest.",
    f"Review inventory planning for the highest-revenue store: {top_store}.",
    f"Give additional attention to the leading product category: {top_category}.",
    f"Review stock and promotion opportunities for the leading product: {top_product}.",
    "Use hourly demand patterns to plan staffing and reduce unnecessary waiting times.",
    "Review store-level performance regularly to identify operational improvements."
]

for recommendation in recommendations:
    st.markdown(f"- {recommendation}")

# DATA EXPORT

st.divider()
st.markdown(
    '<div class="section-tag">11 / REPORTING CENTER</div>',
    unsafe_allow_html=True
)
st.subheader("Download Analysis Data")

export_col1, export_col2 = st.columns(2)

with export_col1:
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Filtered Dataset",
        data=csv_data,
        file_name="afficionado_filtered_data.csv",
        mime="text/csv",
        width="stretch"
    )

with export_col2:
    hourly_csv = hourly_revenue.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Hourly Analysis",
        data=hourly_csv,
        file_name="afficionado_hourly_analysis.csv",
        mime="text/csv",
        width="stretch"
    )



# FOOTER

st.divider()

st.markdown(f"""
<div style="
    text-align:center;
    padding:20px 0 10px;
    color:{MUTED};
">
    <div style="
        color:{TEXT};
        font-size:14px;
        font-weight:650;
        letter-spacing:1px;
    ">
        AFFICIONADO COFFEE ROASTERS
    </div>
    <div style="font-size:12px;margin-top:7px;">
        Retail Analytics & Peak Demand Intelligence
    </div>
    <div style="font-size:11px;margin-top:10px;">
        Data-Driven Forecasting & Peak Demand Prediction Project
    </div>
</div>
""", unsafe_allow_html=True)
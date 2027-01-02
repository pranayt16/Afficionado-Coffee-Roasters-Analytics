from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "Afficionado Coffee Roasters.xlsx"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

REQUIRED_COLUMNS = [
    "transaction_id", "year", "transaction_time", "transaction_qty",
    "store_id", "store_location", "product_id", "unit_price",
    "product_category", "product_type", "product_detail"
]


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_excel(DATA_PATH)
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")

    df["transaction_time"] = pd.to_datetime(
        df["transaction_time"].astype(str), format="%H:%M:%S", errors="coerce"
    )
    df["hour"] = df["transaction_time"].dt.hour
    df["revenue"] = df["transaction_qty"] * df["unit_price"]
    df = df.dropna(subset=["hour", "transaction_qty", "unit_price"]).copy()
    df["hour"] = df["hour"].astype(int)

    reports = {
        "hourly_demand.csv": df.groupby("hour", as_index=False)["transaction_qty"].sum().sort_values("hour"),
        "hourly_forecasting_data.csv": df.groupby("hour", as_index=False)["transaction_qty"].sum().sort_values("hour"),
        "hourly_summary.csv": df.groupby("hour", as_index=False).agg(
            total_transactions=("transaction_id", "nunique"),
            total_quantity=("transaction_qty", "sum"),
            total_revenue=("revenue", "sum")
        ).sort_values("hour"),
        "hourly_store_demand.csv": df.groupby(["store_id", "store_location", "hour"], as_index=False)["transaction_qty"].sum().sort_values(["store_id", "hour"]),
        "store_revenue.csv": df.groupby(["store_id", "store_location"], as_index=False)["revenue"].sum().sort_values("revenue", ascending=False),
        "category_revenue.csv": df.groupby("product_category", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False),
        "category_demand.csv": df.groupby("product_category", as_index=False)["transaction_qty"].sum().sort_values("transaction_qty", ascending=False),
        "product_revenue.csv": df.groupby("product_type", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False),
        "product_demand.csv": df.groupby("product_type", as_index=False)["transaction_qty"].sum().sort_values("transaction_qty", ascending=False),
    }

    store_hourly = reports["hourly_store_demand.csv"]
    peak_indices = store_hourly.groupby("store_id")["transaction_qty"].idxmax()
    reports["store_peak_demand.csv"] = store_hourly.loc[peak_indices].sort_values("store_id").reset_index(drop=True)

    for filename, report in reports.items():
        report.to_csv(REPORT_DIR / filename, index=False)

    # A dated transaction field is required for chronological model evaluation.
    limitation = pd.DataFrame([{
        "evaluation_status": "NOT PERFORMED",
        "reason": "The supplied dataset contains year and time-of-day only; it has no transaction_date or complete timestamp.",
        "impact": "Daily/store forecasting, chronological train-test splitting, rolling validation, forecast intervals and forecast accuracy cannot be validated from this file.",
        "available_analysis": "Historical hour-of-day, store, category, product, quantity and revenue analysis."
    }])
    limitation.to_csv(REPORT_DIR / "forecasting_readiness.csv", index=False)

    print("Dataset loaded successfully")
    print(f"Rows analysed: {len(df):,}")
    print(f"Total revenue: ${df['revenue'].sum():,.2f}")
    print(f"Total units sold: {df['transaction_qty'].sum():,.0f}")
    print(f"Reports saved: {len(reports) + 1}")
    print("Forecasting status: NOT VALIDATABLE - transaction_date is absent.")


if __name__ == "__main__":
    main()

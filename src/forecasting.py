import pandas as pd
from pathlib import Path

# Project dataset path
BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "dataset" / "Afficionado Coffee Roasters.xlsx"

# Load dataset
df = pd.read_excel(file_path)

# Display basic information
print("Dataset Loaded Successfully!")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())
# Calculate Revenue
df["revenue"] = df["transaction_qty"] * df["unit_price"]

# Extract Hour from Transaction Time
df["hour"] = pd.to_datetime(
    df["transaction_time"],
    format="%H:%M:%S"
).dt.hour

# Hourly Demand Analysis
hourly_demand = (
    df.groupby("hour")["transaction_qty"]
    .sum()
    .reset_index()
)

# Sort by demand
hourly_demand = hourly_demand.sort_values(
    "transaction_qty",
    ascending=False
)

print("\nHourly Demand Analysis:")
print(hourly_demand)

# Find Peak Demand Hour
peak_hour = hourly_demand.iloc[0]

print("\nPeak Demand Hour:")
print(peak_hour)
# Save Hourly Demand Report

report_path = BASE_DIR / "reports" / "hourly_forecasting_data.csv"

hourly_demand.sort_values("hour").to_csv(
    report_path,
    index=False
)

print("\nHourly Demand Report Saved Successfully!")
print(report_path)

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

X = hourly_demand[["hour"]]
y = hourly_demand["transaction_qty"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\nModel Evaluation")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 2))
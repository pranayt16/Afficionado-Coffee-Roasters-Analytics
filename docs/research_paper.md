# Data-Driven Forecasting & Peak Demand Prediction for Afficionado Coffee Roasters

**Project research report**  
**Author:** PRANAV TAKSANDE

## Abstract

This study analyses 149,116 transaction records from Afficionado Coffee Roasters to describe sales, store performance, product mix and intraday demand. The supplied workbook contains 11 columns, including transaction year and time of day, but no transaction date. The analysis therefore establishes historical demand patterns and identifies the data requirements for reliable forecasting. It does not claim validated daily or future predictions.

## 1. Introduction

Coffee retail operations experience changing demand across hours, stores and product groups. Understanding these differences can support staffing, stock allocation and operational planning. The project examines available transaction-level data and evaluates whether it supports the requested short- and medium-term forecasting workflow.

## 2. Dataset and preparation

The workbook contains 149,116 rows and 11 columns: transaction ID, year, transaction time, quantity, store ID, store location, product ID, unit price, product category, product type and product detail. All 11 columns were present in the inspected dataset; the dataset contained no missing values and no fully duplicated rows. Revenue was calculated as `transaction_qty × unit_price`. The hour was extracted from `transaction_time`.

**Critical limitation:** the workbook contains `year = 2025` but no month, day or transaction-date field. A full timestamp cannot be reconstructed from year and time of day alone. The record order is not evidence of chronological order.

## 3. Method

Descriptive aggregations were created for hour, store, product category and product type. Hourly store demand was grouped by store and hour, and each store's highest observed hour was identified. Revenue was calculated at transaction-row level and then aggregated. No chronological train/test split or forecasting model evaluation was performed because the required date index is absent.

## 4. Results

| Measure | Observed result |
|---|---:|
| Records | 149,116 |
| Revenue | $698,812.33 |
| Units sold | 214,470 |
| Transactions | 149,116 |
| Stores | 3 |

### Store revenue

| Store location | Revenue |
|---|---:|
| Hell's Kitchen | $236,511.17 |
| Lower Manhattan | $232,243.91 |
| Astoria | $230,057.25 |

### Category performance

Coffee generated the highest category revenue ($269,952.45), followed by Tea ($196,405.95) and Bakery ($82,315.64). Coffee also had the highest category quantity (89,250 units), followed by Tea (69,737) and Bakery (23,214).

### Hourly demand

Aggregate observed demand was highest at 10:00 (26,713 units), followed by 09:00 (25,370) and 08:00 (25,197). The lowest observed hour was 20:00 (880 units). All three stores recorded their highest aggregate hourly quantity at 10:00: store 3 had 7,388 units, store 5 had 9,452 and store 8 had 9,873.

### Product performance

Barista Espresso was the highest-revenue product type ($91,406.20). Brewed Chai tea recorded $77,081.95, followed by Hot chocolate at $72,416.00. Brewed Chai tea had the highest product-type quantity in the supplied aggregation.

## 5. Interpretation and recommendations

1. Use the observed 08:00–10:00 demand concentration as a starting point for reviewing staffing and replenishment plans; validate with dated daily records before making predictive schedules.
2. Review store-level stock and staffing independently rather than assuming identical demand across locations.
3. Prioritise monitoring of Coffee and Tea because they lead category revenue and quantity.
4. Track product-level availability for Barista Espresso and Brewed Chai tea.
5. Do not use the current hour-of-day aggregates as a future forecast or model-accuracy benchmark.

## 6. Forecasting feasibility and next steps

The project brief requests daily store revenue, hourly transaction volume, category daily demand, 1–7 day and 14–30 day horizons, lag features, rolling features, chronological validation, multiple forecasting models and prediction intervals. Those steps require dated observations. The current file cannot support day-of-week, daily lags, rolling 3/7-day features, chronological holdout or forward validation. Adding synthetic dates would create false evidence and is not appropriate.

The data owner should provide a transaction date or complete timestamp for each row. After that, build continuous store-hour and store-day series, handle missing intervals, create lag/calendar/store features, evaluate naive and statistical/ML baselines with rolling-origin validation, and report MAE, RMSE, MAPE and peak-demand capture separately by store. Prediction intervals should be calibrated from genuine out-of-sample errors.

## 7. Conclusion

The available dataset supports meaningful historical business intelligence: store revenue is relatively close across the three locations, Coffee and Tea dominate category sales, and 10:00 is the strongest aggregate demand hour. However, the absence of transaction dates prevents defensible daily forecasting and future accuracy claims. The dashboard and analysis make this limitation explicit and provide a clear path to completing the predictive component once dated data is supplied.

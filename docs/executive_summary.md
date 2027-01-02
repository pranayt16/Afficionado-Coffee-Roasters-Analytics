# Executive Summary

**Afficionado Coffee Roasters — Retail Analytics and Forecasting Readiness**  
**Prepared by:** PRANAV TAKSANDE

## Purpose

This project analyses transaction records to support evidence-based decisions about store performance, product mix, hourly demand, inventory review and staffing.

## Key findings

- The supplied dataset contains **149,116 transactions**, **214,470 units sold** and **$698,812.33** in recorded revenue.
- Hell's Kitchen generated the highest store revenue at **$236,511.17**, followed by Lower Manhattan ($232,243.91) and Astoria ($230,057.25).
- Coffee was the leading category by revenue (**$269,952.45**) and quantity (**89,250 units**); Tea was second.
- The highest observed aggregate hourly demand was at **10:00**, with **26,713 units**.
- All three stores had their highest observed hourly quantity at 10:00 in the supplied records.

## Recommended operational actions

1. Review staffing coverage around the observed morning demand concentration, especially 08:00–10:00.
2. Review inventory allocation separately for each store using its observed hourly and product mix.
3. Monitor Coffee and Tea category availability and the leading product types.
4. Refresh the analysis regularly when new, dated transactions become available.

## Important data limitation

The workbook contains a year and time-of-day field but **no transaction date**. It cannot establish what was sold on each day or the chronological sequence of sales. Therefore, tomorrow/next-week forecasts, 14–30-day forecasts, forecast accuracy, prediction intervals and validated model comparisons cannot be responsibly produced from this file. No synthetic dates have been added.

## Information needed to complete forecasting

The data owner should provide a transaction date or full timestamp for every transaction. With that addition, the project can build store-hour and store-day time series, train and validate forecasting models using time-based splits, quantify uncertainty and report store-specific forecast performance.

## Deliverables

The project includes a Streamlit dashboard, Python reporting script, exploratory notebook, generated CSV reports, this executive summary and a research report. The dashboard presents observed historical patterns and clearly labels the forecasting limitation.

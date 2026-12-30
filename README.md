# ☕ Afficionado Coffee Roasters – Business Intelligence & Demand Analytics

## Project Overview

An interactive Business Intelligence dashboard developed to analyze sales performance, store efficiency, product performance, and historical coffee demand for Afficionado Coffee Roasters.

The project transforms transaction-level data into actionable business insights through interactive visualizations, KPIs, and downloadable reports.

## Business Objectives

- Analyze overall revenue and sales performance.
- Identify top-performing stores and product categories.
- Understand hourly coffee demand patterns.
- Evaluate product performance and sales contribution.
- Support operational planning using historical demand insights.
- Present business findings through an interactive dashboard.

## Key Performance Indicators

| KPI | Value |
|---|---:|
| Total Revenue | $698,812.33 |
| Units Sold | 214,470 |
| Transactions | 149,116 |
| Average Transaction Value | $4.69 |
| Active Stores | 3 |

## Dashboard Features

- Business Performance Overview
- Hourly Demand Intelligence
- Store Performance Analysis
- Product Category Intelligence
- Best-Selling Product Analysis
- Revenue and Units Sold Comparison
- Store-wise Hourly Demand Heatmap
- Historical Peak Demand Analysis
- Data Quality Report
- Executive Summary
- Business Recommendations
- CSV Report Downloads
- Interactive Filters
- Light Luxury and Dark Luxury Themes

## Technology Stack

- Python
- Streamlit
- Pandas
- Plotly
- Excel Dataset
- Git & GitHub

## Key Business Findings

- Total recorded revenue is $698,812.33.
- Hell's Kitchen is the highest revenue-generating store.
- Coffee is the leading product category by revenue.
- The highest historical demand occurs at 10:00.
- Brewed Chai tea has the highest unit sales in the selected data.

## Data Quality

| Quality Metric | Result |
|---|---:|
| Total Records | 149,116 |
| Duplicate Rows | 0 |
| Missing Values | 0 |
| Complete Records | 149,116 |

## Forecasting Limitation

The supplied dataset does not contain a `transaction_date` field. Therefore, reliable chronological daily forecasting and forecast accuracy evaluation require additional date-level data.

The dashboard presents historical demand analysis and operational planning insights rather than claiming validated future predictions.

## Project Structure

```text
Afficionado_Coffee_Project/
│
├── dashboard/
│   └── app.py
│
├── dataset/
│   └── Afficionado Coffee Roasters.xlsx
│
├── notebooks/
├── reports/
├── src/
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/pranayt16/Afficionado-Coffee-Roasters-Analytics.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

## Project Author

**PRANAV TAKSANDE**

Data Analytics | Python | Business Intelligence

## Repository

[Afficionado Coffee Roasters Analytics](https://github.com/pranayt16/Afficionado-Coffee-Roasters-Analytics)
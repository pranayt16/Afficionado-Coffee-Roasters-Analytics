# Afficionado Coffee Roasters — Retail Analytics & Forecasting Readiness

An interactive Streamlit dashboard and Python analysis pipeline for exploring transaction-level sales, store performance, product mix and hourly demand at Afficionado Coffee Roasters.

## 🚀 Live Dashboard

[**Open Live Dashboard →**](https://afficionado-coffee-roasters-analytics-sve2ocj5xc3shdk8uh6w8v.streamlit.app/)

## 🛠️ Tech Stack

- **Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Plotly
- **Dashboard:** Streamlit
- **Tools:** VS Code, Git, GitHub


## Project scope

The supplied workbook contains 149,116 transaction records and 11 fields. It includes a year field (`2025`) and time of day (`transaction_time`), but **does not include a transaction date**. Consequently, this repository reports historical patterns and forecasting-data readiness. It does not claim validated tomorrow/next-week forecasts, forecast accuracy, prediction intervals or chronological model comparisons.

## Dashboard

- Overall revenue, units and transaction KPIs
- Store, category and product performance
- Hourly demand and hourly revenue views
- Store-wise peak hours and demand heatmap
- Business recommendations based on observed patterns
- Downloadable filtered and hourly datasets
- Dark and light monochrome themes with a restrained system-font stack
- Explicit forecasting-readiness assessment

## Dataset fields

`transaction_id`, `year`, `transaction_time`, `transaction_qty`, `store_id`, `store_location`, `product_id`, `unit_price`, `product_category`, `product_type`, `product_detail`.

## Run locally

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\\Scripts\\Activate.ps1
```

Git Bash:

```bash
source .venv/Scripts/activate
```

Install and generate reports:

```bash
python -m pip install -r requirements.txt
python src/forecasting.py
```

Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

## Project structure

```text
Afficionado_Coffee_Project/
├── dashboard/
│   └── app.py
├── dataset/
│   └── Afficionado Coffee Roasters.xlsx
├── docs/
│   ├── executive_summary.md
│   └── research_paper.md
├── notebooks/
│   └── 01_data_exploration.ipynb
├── reports/
│   ├── category_demand.csv
│   ├── category_revenue.csv
│   ├── forecasting_readiness.csv
│   ├── hourly_demand.csv
│   ├── hourly_forecasting_data.csv
│   ├── hourly_store_demand.csv
│   ├── hourly_summary.csv
│   ├── product_demand.csv
│   ├── product_revenue.csv
│   ├── store_peak_demand.csv
│   └── store_revenue.csv
├── src/
│   └── forecasting.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Key observed results

- Revenue: **$698,812.33**
- Units sold: **214,470**
- Transactions: **149,116**
- Stores: **3**
- Highest aggregate hourly demand: **10:00**
- Highest revenue store: **Hell's Kitchen**
- Highest revenue category: **Coffee**

These are totals/patterns in the supplied records, not daily trends. The workbook has no transaction-date field, so they must not be interpreted as time-series forecasts.

## Data required to complete forecasting

Obtain a transaction date or full timestamp for every record from the data owner. With dates available, construct store-hour and store-day series, fill missing intervals appropriately, create lag/rolling/calendar features, and evaluate models using chronological splits and rolling validation. Only then should forecast horizons, MAE/RMSE/MAPE, peak-demand capture and prediction intervals be reported.

## Author

**PRANAV TAKSANDE**  
Data Analytics · Python · Business Intelligence

## Repository

https://github.com/pranayt16/Afficionado-Coffee-Roasters-Analytics

## Dashboard Screenshots

### Business Overview
![Business Overview](screenshots/overview.png)

### Hourly Demand
![Hourly Demand](screenshots/hourly-demand.png)

### Store Revenue
![Store Revenue](screenshots/store-revenue.png)

### Product Category Performance
![Product Category Performance](screenshots/category-performance.png)

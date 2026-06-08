# Germany's Energiewende — Power Data Analysis

An end-to-end data analytics project exploring Germany's energy transition
(*Energiewende*) using daily electricity data. Built with **Python (pandas)**,
**PostgreSQL**, and **Power BI**.

![Dashboard](dashboard/dashboard.png)

## Business questions

Germany has rapidly expanded its renewable energy generation. This project answers:

1. How has the share of renewables (wind + solar) in electricity consumption changed over time?
2. Is there a seasonal pattern in wind and solar generation?
3. How does electricity demand differ between weekdays and weekends?

## Data

- **Source:** [Open Power System Data (OPSD)](https://open-power-system-data.org/) — daily time series for Germany.
- **Period:** 2006–2017, daily resolution.
- **Fields:** date, electricity consumption, wind generation, solar generation (GWh/day).
- **Note:** wind data begins around 2010 and solar around 2012, so the renewable-share
  analysis focuses on the complete years 2012–2017.

## Tech stack

| Tool | Role |
|------|------|
| Python (pandas) | Data loading, cleaning, exploration |
| PostgreSQL | Data storage and SQL analysis |
| Power BI | Interactive dashboard |

## Method

1. Loaded and explored the daily dataset in pandas — checked data types, missing values, and time coverage.
2. Loaded the cleaned table into PostgreSQL.
3. Wrote SQL queries (aggregations, `GROUP BY`, date functions, `CASE`) to answer the business questions.
4. Built an interactive Power BI dashboard with KPI cards and three supporting visuals.

## Key findings

- **Renewables nearly doubled their share** of electricity consumption, rising from
  ~15.7% in 2012 to ~27.4% in 2017 (**+11.7 percentage points**).
- **Clear seasonality:** solar generation peaks in summer (June–August), while wind
  generation peaks in winter (November–February) — the two sources complement each other
  across the year.
- **Demand is higher on weekdays** (~1,423 GWh/day) than on weekends (~1,159 GWh/day),
  reflecting industrial and commercial activity.

## Repository structure

```
energiewende-analysis/
├── py/
│   └── code.py                  # pandas cleaning & exploration
├── sql/
│   └── analysis_queries.sql     # PostgreSQL analysis queries
├── dashboard/
│   ├── energiewende.pbix        # Power BI dashboard
│   └── dashboard.png            # dashboard screenshot
├── data/
│   └── raw/                     # source data (see link below)
└── README.md
```

## How to reproduce

1. Download the dataset:
   [`opsd_germany_daily.csv`](https://raw.githubusercontent.com/jenfly/opsd/master/opsd_germany_daily.csv)
2. Run `py/code.py` to clean the data and load it into PostgreSQL.
3. Open `sql/analysis_queries.sql` to reproduce the analysis queries.
4. Open `dashboard/energiewende.pbix` in Power BI Desktop to explore the dashboard.

---

*Built as a portfolio project to demonstrate an end-to-end analytics workflow:
Python → SQL → BI.*

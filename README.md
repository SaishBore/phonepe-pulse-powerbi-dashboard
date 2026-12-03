# PhonePe Pulse: Digital Payments Dashboard (Power BI)

An interactive, three-page Power BI dashboard that explores India's digital payments using the public [PhonePe Pulse](https://github.com/PhonePe/pulse) data (2018 Q1 to 2026 Q2). It includes a geographic map of India, 10 dropdown controls, top-N rankings, growth analysis (YoY, QoQ, CAGR) and engagement KPIs.

**Author:** **Saish Bhalchandra Bore**
[LinkedIn](https://www.linkedin.com/in/saish-bore-59068926b)

## Screenshots

| Overview | Trends & Growth | Top Performers |
|---|---|---|
| ![Overview](screenshots/overview.png) | ![Trends](screenshots/trends_growth.png) | ![Top Performers](screenshots/top_performers.png) |

## What the dashboard shows

- **Overview:** six KPI cards (transactions, amount, average value, registered users, CAGR, transactions per user), a filled map of India, and a Top N states chart.
- **Trends & Growth:** quarterly trend line, transaction mix (P2P, Retail, Utility), a quarterly growth table, and a growth-over-time chart.
- **Top Performers:** top 10 districts by transactions, top 10 states by registered users, and transactions per registered user for all 36 states and union territories.

### The 10 dropdowns

Year, Quarter, Region, State, District, Show on map (count, amount or average value), Number of States (5, 10 or 15), Transaction type, Growth measure (YoY or QoQ), and Trend metric (transactions or registered users).

## Key insights

- About **437 billion transactions** worth about **₹587 trillion** were recorded between 2018 Q1 and 2026 Q2, an average of roughly ₹1,342 per transaction.
- Transactions grew at a **CAGR of 97.2%** from 2018 to 2025, but YoY growth has slowed from about 62% (late 2023) to about 24% (2026 Q2).
- **Retail** is 58.7% of transactions, **P2P** 34.1% and **Utility** 7.2%.
- **Maharashtra, Karnataka and Telangana** lead by transaction volume. **Bengaluru Urban** is the top district at 28.3 billion transactions, nearly twice Pune.
- **Uttar Pradesh** has the most registered users (about 90.6 million) but only about 416 transactions per user, against about 1,228 in Telangana. This engagement gap is the biggest opportunity in the data.
- Small north-eastern states and Ladakh have the highest average payment value (₹1,900 to ₹2,100), while Maharashtra's is about ₹1,172.

## Repository structure

```
.
├── README.md
├── dashboard/
│   ├── PhonePe_Dashboard.pbix      # Power BI report
│   └── PhonePe_Theme.json          # purple theme used in the report
├── data/                           # cleaned CSV tables used by the report
│   ├── aggregated_transaction.csv
│   ├── aggregated_user.csv
│   ├── map_transaction.csv
│   ├── map_user.csv
│   ├── top_transaction.csv
│   └── top_user.csv
├── scripts/
│   └── phonepe_json_to_csv.py      # clones PhonePe Pulse and converts JSON to CSV
├── screenshots/
└── docs/
    └── PhonePe_Project_Report.pdf  # full project report
```

## How to use

1. Install [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (Windows).
2. Download `dashboard/PhonePe_Dashboard.pbix` and open it.
3. If Power BI says the data source can't be found, go to **Home → Transform data → Data source settings**, choose **Change Source**, and point each table to the matching file in the `data/` folder.
4. If the map is blank, enable it in **File → Options and settings → Options → Security → Use Map and Filled Map visuals**, then restart Power BI.

### Rebuilding the data from scratch

```bash
pip install pandas
python scripts/phonepe_json_to_csv.py
```

The script clones the PhonePe Pulse repository (requires Git) and writes the CSV tables to a `csv_output` folder.

## Method in brief

1. **Extract:** Python script clones the PhonePe Pulse repository.
2. **Transform:** JSON files are flattened into six CSV tables, with state and district names standardised.
3. **Model:** a date table (DimDate) and a state table with regions (DimState) connect all six tables through 12 many-to-one relationships.
4. **Measure:** DAX measures for totals, averages, latest-quarter registered users, ranking, YoY, QoQ and CAGR.
5. **Visualise:** three pages at 1920 x 1080 with a PhonePe-style purple theme.

## Data notes and limitations

- Source: PhonePe Pulse (https://github.com/PhonePe/pulse), released under the CDLA-Permissive-2.0 open data licence. The data belongs to PhonePe.
- The current repository no longer publishes **app opens**, **device brands**, **insurance data** or **pincode rankings**, so those were not included. Engagement is measured as transactions per registered user.
- Transaction **amount** is available only at district level, so state totals are sums of districts.
- **Registered users** is a running total, so the dashboard uses the latest quarter in the selection and never adds it across quarters. Summing across states counts anyone registered in more than one state twice.
- The **District** dropdown filters the transaction cards only, because the user tables are not linked at district level.

## Tools

Python (pandas) · Power Query · DAX · Power BI Desktop

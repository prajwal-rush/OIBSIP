# Retail Sales Data Analysis (EDA) — Oasis Infobyte Task 1

## Project overview
This project explores retail transaction data to identify sales trends, product performance, category contribution, and customer-demographic patterns.

## Objectives
- Inspect dataset structure, data types, missing values, and duplicates.
- Calculate descriptive statistics and key sales KPIs.
- Analyze monthly revenue and sales by product/category.
- Explore customer age and gender distributions.
- Export charts and summary tables for reporting.

## Repository structure
```text
.
├── data/
│   └── retail_sales.csv
├── outputs/
│   ├── analysis_summary.txt
│   ├── category_revenue.csv
│   ├── descriptive_statistics.csv
│   ├── monthly_sales.csv
│   └── top_products.csv
├── src/
│   └── analysis.py
├── requirements.txt
└── README.md
```

## Setup and run
Place the supplied `retail_sales.csv` dataset in the `data/` folder, then run:
```bash
python -m pip install -r requirements.txt
python src/analysis.py
```

## Dataset note
The practice dataset supplied with the project package is synthetic. It should not be described as real company/customer data.

## Tools
Python, pandas, matplotlib.

## Key findings from the supplied dataset
- 600 rows and 10 columns.
- No missing cells and no duplicate rows.
- Total sales: 330,386.31.
- Average transaction sales: 550.64.
- Highest-revenue product: Laptop (93,558.16).
- Highest-revenue category: Electronics (282,752.20).

The script generates charts and summary tables in the `outputs/` directory.

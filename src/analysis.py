from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "retail_sales.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
date_col = next((c for c in df.columns if c.lower() in {"order_date", "date", "transaction_date"}), None)
if date_col:
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

print("DATASET OVERVIEW")
print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
print("\nData types:\n", df.dtypes)
print("\nMissing values:\n", df.isna().sum())
print(f"\nDuplicate rows: {df.duplicated().sum()}")

numeric = df.select_dtypes(include="number")
numeric.describe().to_csv(OUT / "descriptive_statistics.csv")

sales_col = next((c for c in df.columns if c.lower() in {"sales", "total_amount", "revenue"}), None)
product_col = next((c for c in df.columns if c.lower() == "product"), None)
category_col = next((c for c in df.columns if c.lower() == "category"), None)
gender_col = next((c for c in df.columns if c.lower() == "gender"), None)
age_col = next((c for c in df.columns if c.lower() == "age"), None)

summary = [
    "RETAIL SALES EDA — SUMMARY",
    f"Rows: {len(df):,}",
    f"Columns: {len(df.columns)}",
    f"Duplicate rows: {df.duplicated().sum()}",
    f"Total missing cells: {int(df.isna().sum().sum())}",
]
if sales_col:
    summary.append(f"Total sales: {df[sales_col].sum():,.2f}")
    summary.append(f"Average transaction sales: {df[sales_col].mean():,.2f}")

if date_col and sales_col:
    monthly = df.dropna(subset=[date_col]).assign(
        Month=df[date_col].dt.to_period("M").astype(str)
    ).groupby("Month")[sales_col].sum()
    monthly.to_csv(OUT / "monthly_sales.csv", header=["Sales"])
    ax = monthly.plot(kind="line", marker="o", figsize=(10, 5), title="Monthly Sales")
    ax.set_xlabel("Month"); ax.set_ylabel("Sales")
    plt.xticks(rotation=45, ha="right"); plt.tight_layout()
    plt.savefig(OUT / "monthly_sales.png", dpi=160); plt.close()

if product_col and sales_col:
    top = df.groupby(product_col)[sales_col].sum().sort_values(ascending=False).head(10)
    top.to_csv(OUT / "top_products.csv", header=["Sales"])
    ax = top.sort_values().plot(kind="barh", figsize=(9, 5), title="Top 10 Products by Sales")
    ax.set_xlabel("Sales"); ax.set_ylabel("Product")
    plt.tight_layout(); plt.savefig(OUT / "top_products.png", dpi=160); plt.close()
    if len(top):
        summary.append(f"Highest-revenue product: {top.index[0]} ({top.iloc[0]:,.2f})")

if category_col and sales_col:
    category = df.groupby(category_col)[sales_col].sum().sort_values(ascending=False)
    category.to_csv(OUT / "category_revenue.csv", header=["Sales"])
    ax = category.plot(kind="bar", figsize=(8, 5), title="Revenue by Category")
    ax.set_xlabel("Category"); ax.set_ylabel("Sales")
    plt.xticks(rotation=30, ha="right"); plt.tight_layout()
    plt.savefig(OUT / "category_revenue.png", dpi=160); plt.close()
    if len(category):
        summary.append(f"Top revenue category: {category.index[0]} ({category.iloc[0]:,.2f})")

demo_cols = [c for c in [gender_col, age_col] if c]
if demo_cols:
    fig, axes = plt.subplots(1, len(demo_cols), figsize=(6 * len(demo_cols), 4))
    if len(demo_cols) == 1:
        axes = [axes]
    for ax, col in zip(axes, demo_cols):
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col].dropna().plot(kind="hist", bins=12, ax=ax, title=f"{col} Distribution")
        else:
            df[col].value_counts().plot(kind="bar", ax=ax, title=f"{col} Distribution")
        ax.set_xlabel(col)
    plt.tight_layout(); plt.savefig(OUT / "customer_demographics.png", dpi=160); plt.close()

(OUT / "analysis_summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
print("\n".join(summary))
print(f"\nOutputs saved to: {OUT}")

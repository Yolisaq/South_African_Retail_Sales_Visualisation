
# ============================================================
# SOUTH AFRICAN RETAIL SALES - DATA VISUALISATION PROJECT
# Technology: Python, Pandas, Matplotlib
# IDE: Visual Studio Code
#
# Run in PowerShell:
# python data_visualisation.py
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ------------------------------------------------------------
# 1. FILE CONFIGURATION
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "south_african_retail_sales.csv"
OUTPUT_FILE = BASE_DIR / "retail_sales_dashboard.png"

# ------------------------------------------------------------
# 2. LOAD DATASET
# ------------------------------------------------------------

print("\nLoading South African retail sales dataset...")

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}\n"
        "Ensure the CSV file is in the same folder as this script."
    )

df = pd.read_csv(DATA_FILE, parse_dates=["Date"])

# ------------------------------------------------------------
# 3. DATA CLEANING AND PREPARATION
# ------------------------------------------------------------

# Remove duplicate records
df = df.drop_duplicates()

# Remove rows with missing critical values
required_columns = [
    "Date", "Province", "Category", "Product",
    "Quantity", "Unit_Price_ZAR", "Revenue_ZAR"
]

df = df.dropna(subset=required_columns)

# Ensure numerical columns contain numeric values
numeric_columns = [
    "Quantity", "Unit_Price_ZAR", "Revenue_ZAR"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df = df.dropna(subset=numeric_columns)

# Create a month column
df["Month"] = df["Date"].dt.to_period("M").astype(str)

print("Dataset loaded and prepared successfully!")
print(f"Total records analysed: {len(df)}")

# ------------------------------------------------------------
# 4. KEY PERFORMANCE INDICATORS (KPIs)
# ------------------------------------------------------------

total_revenue = df["Revenue_ZAR"].sum()
total_units = df["Quantity"].sum()
total_transactions = len(df)
average_revenue = df["Revenue_ZAR"].mean()

# ------------------------------------------------------------
# 5. DATA ANALYSIS
# ------------------------------------------------------------

monthly_sales = (
    df.groupby("Month")["Revenue_ZAR"]
    .sum()
    .sort_index()
)

province_sales = (
    df.groupby("Province")["Revenue_ZAR"]
    .sum()
    .sort_values(ascending=False)
)

category_sales = (
    df.groupby("Category")["Revenue_ZAR"]
    .sum()
    .sort_values(ascending=False)
)

product_quantity = (
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=True)
)

channel_sales = (
    df.groupby("Sales_Channel")["Revenue_ZAR"]
    .sum()
    .sort_values(ascending=False)
)

# ------------------------------------------------------------
# 6. CREATE DATA VISUALISATION DASHBOARD
# ------------------------------------------------------------

plt.rcParams["font.family"] = "DejaVu Sans"

fig, axes = plt.subplots(
    2, 2,
    figsize=(17, 11)
)

fig.suptitle(
    "SOUTH AFRICAN RETAIL SALES DASHBOARD - 2025",
    fontsize=19,
    fontweight="bold",
    y=0.98
)

# ------------------------------------------------------------
# CHART 1: MONTHLY REVENUE TREND
# ------------------------------------------------------------

axes[0, 0].plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2.5
)

axes[0, 0].set_title(
    "Monthly Revenue Trend",
    fontsize=13,
    fontweight="bold"
)

axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Revenue (ZAR)")

axes[0, 0].tick_params(
    axis="x",
    rotation=45
)

axes[0, 0].grid(
    True,
    linestyle="--",
    alpha=0.4
)

# ------------------------------------------------------------
# CHART 2: REVENUE BY PROVINCE
# ------------------------------------------------------------

axes[0, 1].bar(
    province_sales.index,
    province_sales.values
)

axes[0, 1].set_title(
    "Revenue by Province",
    fontsize=13,
    fontweight="bold"
)

axes[0, 1].set_xlabel("Province")
axes[0, 1].set_ylabel("Revenue (ZAR)")

axes[0, 1].tick_params(
    axis="x",
    rotation=55
)

axes[0, 1].grid(
    axis="y",
    linestyle="--",
    alpha=0.4
)

# ------------------------------------------------------------
# CHART 3: REVENUE SHARE BY CATEGORY
# ------------------------------------------------------------

axes[1, 0].pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.75
)

axes[1, 0].set_title(
    "Revenue Share by Product Category",
    fontsize=13,
    fontweight="bold"
)

# ------------------------------------------------------------
# CHART 4: QUANTITY SOLD BY PRODUCT
# ------------------------------------------------------------

axes[1, 1].barh(
    product_quantity.index,
    product_quantity.values
)

axes[1, 1].set_title(
    "Quantity Sold by Product",
    fontsize=13,
    fontweight="bold"
)

axes[1, 1].set_xlabel("Units Sold")
axes[1, 1].set_ylabel("Product")

axes[1, 1].grid(
    axis="x",
    linestyle="--",
    alpha=0.4
)

# ------------------------------------------------------------
# 7. SAVE DASHBOARD
# ------------------------------------------------------------
# ------------------------------------------------------------
# 7. DISPLAY AND SAVE DASHBOARD
# ------------------------------------------------------------

plt.tight_layout(rect=[0, 0, 1, 0.95])

# Save dashboard
plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

print("\nDashboard successfully generated!")
print(f"Dashboard location: {OUTPUT_FILE}")

# Display dashboard on screen
plt.show()

# ------------------------------------------------------------
# 8. BUSINESS INTELLIGENCE REPORT
# ------------------------------------------------------------

print("\n" + "=" * 50)
print("       SOUTH AFRICAN RETAIL SALES REPORT")
print("=" * 50)

print(f"Total Revenue:       R{total_revenue:,.2f}")
print(f"Total Units Sold:    {total_units:,}")
print(f"Total Transactions:  {total_transactions:,}")
print(f"Average Transaction: R{average_revenue:,.2f}")

print("\n--- TOP PERFORMERS ---")

print(
    f"Top Province: {province_sales.idxmax()}"
    f" (R{province_sales.max():,.2f})"
)

print(
    f"Top Category: {category_sales.idxmax()}"
    f" (R{category_sales.max():,.2f})"
)

print(
    f"Top Selling Product: {product_quantity.idxmax()}"
    f" ({product_quantity.max()} units)"
)

print(
    f"Top Sales Channel: {channel_sales.idxmax()}"
)

print("\n" + "=" * 50)
print("DATA VISUALISATION PROJECT COMPLETED!")
print("=" * 50)

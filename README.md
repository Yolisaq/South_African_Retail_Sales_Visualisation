# 🇿🇦 South African Retail Sales – Data Visualisation 📊

A Python-based data visualisation and business intelligence project exploring a simulated South African retail sales dataset for 2025. The project uses **Pandas** for data preparation and analysis and **Matplotlib** to create a four-chart dashboard.

> ⚠️ **Data Note:** The dataset is simulated for learning and portfolio demonstration. It does not represent actual transactions from South African retailers or official government statistics.

## 📌 Project Overview

The analysis explores retail revenue, product performance, provincial sales and sales channels. The Python script cleans the data, calculates key performance indicators (KPIs), performs grouped analysis and generates a dashboard.

## 🛠️ Technologies Used

- 🐍 **Python** – Programming language used for data analysis.
- 🐼 **Pandas** – Data loading, cleaning, transformation and aggregation.
- 📊 **Matplotlib** – Charts and dashboard visualisation.
- 💻 **Visual Studio Code** – Development environment.

## 📂 Dataset

**File:** `south_african_retail_sales.csv`

The supplied sample dataset contains **36 simulated retail sales records** from 2025. It includes fields used to analyse:

- 📅 Transaction date
- 📍 Province
- 🛍️ Product category and product
- 🔢 Quantity sold
- 💰 Unit price in South African rand (ZAR)
- 💵 Revenue in South African rand (ZAR)
- 🛒 Sales channel

## 🧹 Data Preparation

The script performs the following preparation steps:

1. Loads the CSV file and parses the `Date` column as dates.
2. Removes duplicate records.
3. Removes rows with missing critical fields.
4. Converts quantity, unit price and revenue fields to numeric values.
5. Creates a month field for monthly revenue analysis.

## 📈 Key Performance Indicators (KPIs)

The script calculates:

- 💰 Total revenue
- 📦 Total units sold
- 🧾 Total transactions analysed
- 📊 Average transaction revenue

It also identifies the top-performing province, product category, product and sales channel.

## 📊 Data Visualisations

The dashboard contains four visualisations:

| # | Visualisation | What it shows |
|---|---|---|
| 1️⃣ | Monthly Revenue Trend | Revenue movement across the months of 2025 |
| 2️⃣ | Revenue by Province | Revenue comparison across South African provinces |
| 3️⃣ | Revenue Share by Product Category | Each category's contribution to total revenue |
| 4️⃣ | Quantity Sold by Product | Unit sales comparison across products |

## 🖼️ Dashboard Preview

The script generates `retail_sales_dashboard.png` in the project folder.

![South African Retail Sales Dashboard](retail_sales_dashboard.png)

## 📁 Project Structure

```text
Data Visualisation/
├── data_visualisation.py
├── south_african_retail_sales.csv
├── retail_sales_dashboard.png
└── README.md
```

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```powershell
git clone https://github.com/Yolisaq/South_African_Retail_Sales_Visualisation.git
cd South_African_Retail_Sales_Visualisation
```

### 2️⃣ Create and Activate a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3️⃣ Install Dependencies

```powershell
python -m pip install pandas matplotlib
```

### 4️⃣ Run the Project

```powershell
python data_visualisation.py
```

The script saves the dashboard image and displays the charts. It also prints a business intelligence summary in the terminal.

## 📤 Project Output

- 🖼️ `retail_sales_dashboard.png` – Generated dashboard image.
- 📋 **Terminal Report** – Calculated KPIs and top-performing sales dimensions.

## 🎯 Skills Demonstrated

- 📥 Data loading and inspection
- 🧹 Data cleaning and preparation
- 🔍 Exploratory Data Analysis (EDA)
- 🐼 Data aggregation with Pandas
- 📈 KPI calculation
- 📊 Data visualisation with Matplotlib
- 💡 Communicating business performance through charts

## ⚠️ Limitations

This is a portfolio demonstration using simulated data. Findings are illustrative and should not be interpreted as evidence of actual South African retail market performance.

## 👨‍💻 Author

**Yolisa Qadi**

🔗 GitHub: [@Yolisaq](https://github.com/Yolisaq)

📂 Project Repository: [South African Retail Sales – Data Visualisation](https://github.com/Yolisaq/South_African_Retail_Sales_Visualisation)

---

⭐ If you find this project useful, feel free to explore the repository and follow my GitHub profile.

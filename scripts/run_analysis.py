import sqlite3
import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Style
sns.set(style="whitegrid")

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Connect to database
conn = sqlite3.connect("database/sales.db")

print("📊 Sales Analysis Started")
print("🕒 Time:", datetime.now())

# ======================
# SQL QUERIES
# ======================

# Region-wise Sales
region_query = """
SELECT region, SUM(sales_amount) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC
"""
region_df = pd.read_sql(region_query, conn)
region_df.to_csv("reports/region_sales_report.csv", index=False)

# Product-wise Sales
product_query = """
SELECT product, SUM(sales_amount) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC
"""
product_df = pd.read_sql(product_query, conn)
product_df.to_csv("reports/product_sales_report.csv", index=False)

# Monthly Sales Trend
monthly_query = """
SELECT strftime('%Y-%m', date) AS month, SUM(sales_amount) AS monthly_sales
FROM sales
GROUP BY month
ORDER BY month
"""
monthly_df = pd.read_sql(monthly_query, conn)
monthly_df.to_csv("reports/monthly_sales_report.csv", index=False)

conn.close()

# ======================
# VISUALIZATIONS
# ======================

# 1️⃣ Region-wise Sales (Bar Chart)
plt.figure(figsize=(6,4))
sns.barplot(data=region_df, x="region", y="total_sales")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.show()

# 2️⃣ Product-wise Sales (Bar Chart)
plt.figure(figsize=(6,4))
sns.barplot(data=product_df, x="product", y="total_revenue")
plt.title("Total Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# 3️⃣ Monthly Sales Trend (Line Chart)
plt.figure(figsize=(6,4))
sns.lineplot(data=monthly_df, x="month", y="monthly_sales", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("\n✅ Analysis, reports, and visualizations completed successfully.")

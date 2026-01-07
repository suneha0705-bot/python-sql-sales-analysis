# 🗄️ Python + SQL Sales Analysis Project

## 📌 Overview
This project demonstrates an end-to-end **sales data analysis workflow** using **Python and SQL**.  
Sales data is stored in a relational SQLite database, queried using advanced SQL, and analyzed using Python to generate structured business reports.

The goal of this project is to show how raw sales data can be transformed into **actionable business insights** using real-world tools and techniques.

---

## 🧠 Business Problem
Organizations need to understand:
- Which regions generate the most revenue
- Which products contribute the highest sales
- How sales change over time

Manually analyzing large datasets is inefficient and error-prone.  
This project automates the analysis using **SQL + Python integration**.

---

## ⚙️ Solution Approach
1. Load sales data from CSV into a **SQLite database**
2. Design a relational table structure
3. Write **advanced SQL queries** for analysis
4. Execute SQL queries using Python
5. Export results into **business-ready CSV reports**
6. Present insights for decision-making

---

## 🛠️ Technologies Used
- Python
- SQL (SQLite)
- Pandas
- CSV Data Handling
- Git & GitHub

---

## 📂 Project Structure
python-sql-sales-analysis/
│
├── data/
│ └── sales_data.csv
│
├── database/
│ └── sales.db
│
├── scripts/
│ ├── create_database.py
│ └── run_analysis.py
│
├── reports/
│ ├── region_sales_report.csv
│ ├── product_sales_report.csv
│ └── monthly_sales_report.csv
│
├── README.md
├── requirements.txt
└── .gitignore


---

## 🗄️ Database Design
The project uses a **relational SQLite database** with a structured sales table.

### Sales Table Schema
- `sale_id` (Primary Key)
- `date`
- `product`
- `region`
- `sales_amount`

This design supports efficient aggregation and analysis using SQL.

---

## 🔍 SQL Queries Implemented

### 1️⃣ Region-wise Sales
```sql
SELECT region, SUM(sales_amount) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC;

2️⃣ Product-wise Revenue
SELECT product, SUM(sales_amount) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC;

3️⃣ Monthly Sales Trend
SELECT strftime('%Y-%m', date) AS month, SUM(sales_amount) AS monthly_sales
FROM sales
GROUP BY month
ORDER BY month;

📊 Reports Generated

The analysis produces structured CSV reports:

Region Sales Report – Revenue by region

Product Sales Report – Revenue by product

Monthly Sales Report – Time-based sales trend

These reports can be directly used by business teams.

📈 Key Insights

Certain regions contribute significantly more to total revenue

A small number of products generate the majority of sales

Monthly analysis reveals consistent sales patterns over time

💡 Business Impact

Helps identify high-performing regions and products

Supports inventory planning and sales strategy

Enables data-driven decision-making using automated reports

## 📊 Visualizations

The project includes visual representations to communicate insights effectively:

• Bar chart showing total sales by region  
• Bar chart showing revenue contribution by product  
• Line chart illustrating monthly sales trends  

These visualizations help stakeholders quickly understand performance patterns and make data-driven decisions.


▶️ How to Run the Project
Step 1: Install dependencies
pip install -r requirements.txt

Step 2: Create database
python scripts/create_database.py

Step 3: Run analysis
python scripts/run_analysis.py

Integrate larger datasets

Add dashboards using Streamlit

Extend database with customer and category tables

👩‍💻 Author

Sneha Thakur
Python Developer | Data Analyst (Entry-Level)

⭐ If you find this project useful, feel free to star the repository!

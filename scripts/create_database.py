import sqlite3
import pandas as pd
import os

# Create folders if not exist
os.makedirs("database", exist_ok=True)

# Connect to database
conn = sqlite3.connect("database/sales.db")

# Load CSV
df = pd.read_csv("data/sales_data.csv")

# Create table
conn.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    product TEXT,
    region TEXT,
    sales_amount INTEGER
)
""")

# Insert data
df.to_sql("sales", conn, if_exists="replace", index=False)

conn.close()
print("Database created and data inserted successfully.")

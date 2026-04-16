import pandas as pd
import sqlite3

# Load CSV files
products = pd.read_csv("products.csv")
inventory = pd.read_csv("inventory.csv")
sales = pd.read_csv("sales.csv")

# Connect to SQLite database
conn = sqlite3.connect("electronics_inventory.db")

# Store tables
products.to_sql("products", conn, if_exists="replace", index=False)
inventory.to_sql("inventory", conn, if_exists="replace", index=False)
sales.to_sql("sales", conn, if_exists="replace", index=False)

print("Data loaded into SQL database successfully!")

# Verify record counts
cursor = conn.cursor()

for table in ["products", "inventory", "sales"]:
    count = cursor.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table} records:", count)

conn.close()
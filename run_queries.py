import sqlite3

conn = sqlite3.connect("electronics_inventory.db")
cursor = conn.cursor()

print("\nTop Selling Products")

query = """
SELECT p.product_name,
SUM(s.quantity) as total_sold
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_sold DESC
LIMIT 5
"""

for row in cursor.execute(query):
    print(row)

print("\nLow Stock Products")

query = """
SELECT p.product_name,
i.stock_level,
i.reorder_level
FROM inventory i
JOIN products p ON i.product_id = p.product_id
WHERE i.stock_level < i.reorder_level
"""

for row in cursor.execute(query):
    print(row)

print("\nSales by Category")

query = """
SELECT p.category,
SUM(s.quantity) as total_sales
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC
"""

for row in cursor.execute(query):
    print(row)

conn.close()
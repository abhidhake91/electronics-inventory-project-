import pandas as pd
import random

# ----------------------
# Product categories
# ----------------------

categories = [
    "Smartphones",
    "Laptops",
    "Tablets",
    "Headphones",
    "Smart Watches",
    "Accessories"
]

suppliers = [
    "TechSource Ltd",
    "Global Devices Inc",
    "ElectroHub",
    "NextGen Suppliers",
    "Prime Electronics"
]

# ----------------------
# Generate Products
# ----------------------

products = []

for i in range(1, 31):

    product = {
        "product_id": i,
        "product_name": f"Product_{i}",
        "category": random.choice(categories),
        "supplier": random.choice(suppliers),
        "price": random.randint(50, 1500)
    }

    products.append(product)

products_df = pd.DataFrame(products)

# ----------------------
# Generate Inventory
# ----------------------

inventory = []

for p in products:

    inventory.append({
        "product_id": p["product_id"],
        "stock_level": random.randint(10, 200),
        "reorder_level": random.randint(20, 50)
    })

inventory_df = pd.DataFrame(inventory)

# ----------------------
# Generate Sales Data
# ----------------------

sales = []

for i in range(1, 201):

    sales.append({
        "sale_id": i,
        "product_id": random.randint(1, 30),
        "quantity": random.randint(1, 5),
        "sale_date": pd.Timestamp.today() - pd.Timedelta(days=random.randint(1, 60))
    })

sales_df = pd.DataFrame(sales)

# ----------------------
# Save CSV files
# ----------------------

products_df.to_csv("products.csv", index=False)
inventory_df.to_csv("inventory.csv", index=False)
sales_df.to_csv("sales.csv", index=False)

print("Data generated successfully!")
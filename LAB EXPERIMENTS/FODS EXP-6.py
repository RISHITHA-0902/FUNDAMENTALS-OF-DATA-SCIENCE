import pandas as pd

order_data = pd.DataFrame({
    "customer_id": [1, 1, 2, 2, 2],
    "order_date": ["2026-01-03", "2026-01-10", "2026-01-05", "2026-02-01", "2026-02-10"],
    "product_name": ["Pen", "Book", "Pen", "Bag", "Book"],
    "order_quantity": [2, 1, 3, 1, 2]
})

order_data["order_date"] = pd.to_datetime(order_data["order_date"])

print("Total Orders:")
print(order_data.groupby("customer_id").size())

print("Average Order Quantity:")
print(order_data.groupby("product_name")["order_quantity"].mean())

print("Earliest Order Date:", order_data["order_date"].min())
print("Latest Order Date:", order_data["order_date"].max())

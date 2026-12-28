import pandas as pd

df = pd.read_csv("sales.csv")

df["order_date"] = pd.to_datetime(df["order_date"])

last_month = df[df["order_date"] >= pd.Timestamp.today() - pd.DateOffset(months=1)]

top5 = last_month.groupby("product_name")["quantity"].sum().nlargest(5)

print("Top 5 Products:")
print(top5)

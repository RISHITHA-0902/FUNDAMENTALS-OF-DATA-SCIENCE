import pandas as pd

property_data = pd.DataFrame({
    "property_id": [1, 2, 3, 4],
    "location": ["A", "B", "A", "B"],
    "bedrooms": [3, 5, 2, 6],
    "area": [1200, 2000, 900, 2500],
    "listing_price": [400000, 600000, 300000, 750000]
})

print("Average Price by Location:")
print(property_data.groupby("location")["listing_price"].mean())

print("Properties with More Than 4 Bedrooms:")
print((property_data["bedrooms"] > 4).sum())

print("Property with Largest Area:")
print(property_data.loc[property_data["area"].idxmax()])

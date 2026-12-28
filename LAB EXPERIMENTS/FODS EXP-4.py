import numpy as np

# Quarterly sales data
sales_data = np.array([10000, 15000, 20000, 25000])

# Calculate total sales
total_sales = np.sum(sales_data)

# Calculate percentage increase from Q1 to Q4
percentage_increase = (
    (sales_data[3] - sales_data[0]) / sales_data[0]
) * 100

print("Total Sales:", total_sales)
print("Percentage Increase:", percentage_increase, "%")

import numpy as np

# Sample house data
# Columns: Bedrooms, Square Footage, Sale Price
house_data = np.array([
    [2, 1000, 200000],
    [3, 1500, 300000],
    [5, 2000, 500000],
    [6, 2500, 600000],
    [4, 1800, 400000],
    [5, 2200, 550000]
])

# Select houses with more than 4 bedrooms
selected_houses = house_data[house_data[:, 0] > 4]

# Calculate average sale price
average_price = np.mean(selected_houses[:, 2])

print("Average Sale Price:", average_price)

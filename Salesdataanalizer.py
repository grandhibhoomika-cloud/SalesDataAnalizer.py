# Sales Data Analyzer using NumPy

import numpy as np

# Product names
products = np.array(["Laptop", "Mobile", "Tablet", "Headphones", "Smartwatch"])

# Monthly sales data (Units Sold)
# Rows = Products
# Columns = Months (Jan, Feb, Mar)

sales = np.array([
    [120, 135, 150],   # Laptop
    [200, 220, 210],   # Mobile
    [90, 100, 95],     # Tablet
    [150, 160, 170],   # Headphones
    [110, 120, 130]    # Smartwatch
])

# Product prices
prices = np.array([50000, 20000, 15000, 2000, 5000])

print("========== SALES DATA ANALYZER ==========\n")

# Display sales data
months = ["January", "February", "March"]

for i in range(len(products)):
    print(f"{products[i]} Sales:")
    for j in range(len(months)):
        print(f"  {months[j]}: {sales[i][j]} units")
    print()

print("-----------------------------------------")

# Total units sold for each product
total_units = np.sum(sales, axis=1)

print("\nTotal Units Sold:")
for i in range(len(products)):
    print(f"{products[i]}: {total_units[i]} units")

print("\n-----------------------------------------")

# Revenue calculation
# Revenue = Total Units * Price
revenue = total_units * prices

print("\nRevenue Generated:")
for i in range(len(products)):
    print(f"{products[i]}: ₹{revenue[i]}")

print("\n-----------------------------------------")

# Total company revenue
total_revenue = np.sum(revenue)

print(f"\nTotal Company Revenue: ₹{total_revenue}")

print("\n-----------------------------------------")

# Best-selling product
best_product = products[np.argmax(total_units)]
best_sales = np.max(total_units)

print(f"\nBest Selling Product: {best_product}")
print(f"Units Sold: {best_sales}")

print("\n-----------------------------------------")

# Least-selling product
least_product = products[np.argmin(total_units)]
least_sales = np.min(total_units)

print(f"\nLeast Selling Product: {least_product}")
print(f"Units Sold: {least_sales}")

print("\n-----------------------------------------")

# Monthly sales analysis
monthly_sales = np.sum(sales, axis=0)

print("\nMonthly Sales Summary:")
for i in range(len(months)):
    print(f"{months[i]}: {monthly_sales[i]} units")

print("\n-----------------------------------------")

# Average sales for each product
average_sales = np.mean(sales, axis=1)

print("\nAverage Monthly Sales:")
for i in range(len(products)):
    print(f"{products[i]}: {average_sales[i]:.2f} units")

print("\n-----------------------------------------")

# Highest revenue product
highest_revenue_product = products[np.argmax(revenue)]
highest_revenue = np.max(revenue)

print(f"\nHighest Revenue Product: {highest_revenue_product}")
print(f"Revenue: ₹{highest_revenue}")

print("\n-----------------------------------------")

# Performance grading
print("\nProduct Performance Grades:")

for i in range(len(products)):

    if total_units[i] >= 500:
        grade = "Excellent"
    elif total_units[i] >= 400:
        grade = "Very Good"
    elif total_units[i] >= 300:
        grade = "Good"
    else:
        grade = "Average"

    print(f"{products[i]}: {grade}")

print("\n========== ANALYSIS COMPLETED ==========")

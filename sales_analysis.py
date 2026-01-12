import pandas as pd

# Load the dataset
df = pd.read_csv("sales_data.csv")

# Fill missing values
df = df.fillna(0)

# Total sales
total_sales = df['Total_Sales'].sum()

# Best selling product
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

# Basic statistics
average_sales = df['Total_Sales'].mean()
highest_sales = df['Total_Sales'].max()
lowest_sales = df['Total_Sales'].min()

# Print report
print("📊 SALES DATA ANALYSIS REPORT")
print("-----------------------------")
print("Total Sales: ₹", total_sales)
print("Best Selling Product:", best_product)
print("Average Sales:", average_sales)
print("Highest Sales:", highest_sales)
print("Lowest Sales:", lowest_sales)

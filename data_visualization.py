import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("visualization_output", exist_ok=True)

# Load dataset
df = pd.read_csv("Sample_Superstore.csv")

# Display dataset overview
print("\n========== DATASET OVERVIEW ==========")

print("\nTotal Records:", len(df))
print("\nDataset Columns:")
print(df.columns.tolist())

print("\nFirst Five Records:")
print(df.head())

print("\nDataset Information:")
df.info()

# Set visualization style
sns.set_theme(style="whitegrid")

# 1. Sales by Category
plt.figure(figsize=(8, 5))
sales_category = df.groupby("Category")["Sales"].sum()
sales_category.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualization_output/sales_by_category.png")
plt.close()

# 2. Profit by Region
plt.figure(figsize=(8, 5))
profit_region = df.groupby("Region")["Profit"].sum()
profit_region.plot(kind="bar")
plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("visualization_output/profit_by_region.png")
plt.close()

# 3. Sales Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Sales"], bins=30, kde=True)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("visualization_output/sales_distribution.png")
plt.close()

# 4. Profit Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Profit"], bins=30, kde=True)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("visualization_output/profit_distribution.png")
plt.close()

# 5. Sales by Customer Segment
plt.figure(figsize=(8, 5))
segment_sales = df.groupby("Segment")["Sales"].sum()
segment_sales.plot(kind="bar")
plt.title("Sales by Customer Segment")
plt.xlabel("Segment")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualization_output/sales_by_segment.png")
plt.close()

# 6. Correlation Heatmap
plt.figure(figsize=(9, 6))
numeric_df = df.select_dtypes(include="number")
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Sales Dataset Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualization_output/correlation_heatmap.png")
plt.close()

print("\nTASK 3 COMPLETED SUCCESSFULLY!")
print("All charts saved in visualization_output folder.")
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# --- Load and inspect your data ---
try:
    df = pd.read_csv('your_sales_data.csv')  # Replace with your actual file path
    print("Dataset loaded successfully.")
    print("\nAvailable columns:", df.columns.tolist())
    print("\nFirst 5 rows:")
    print(df.head())
except Exception as e:
    print(f"Error loading file: {e}")
    exit()

# --- Basic Sales Analysis ---
print("\n--- Basic Sales Statistics ---")
print("Total sales:", df['Sales'].sum())
print("Average sales per product:", df['Sales'].mean())
print("Number of unique products:", df['Product'].nunique())

# --- Top Selling Products ---
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products by Sales:")
print(top_products)

# --- Visualizations ---
# 1. Top Products Bar Chart
plt.figure(figsize=(12, 6))
sns.barplot(x=top_products.values, y=top_products.index, palette='viridis')
plt.title('Top 10 Products by Sales', fontsize=16)
plt.xlabel('Total Sales', fontsize=12)
plt.ylabel('Product', fontsize=12)
plt.tight_layout()
plt.show()

# 2. Sales Distribution
plt.figure(figsize=(12, 6))
sns.histplot(df['Sales'], bins=30, color='skyblue')
plt.title('Distribution of Sales', fontsize=16)
plt.xlabel('Sales Amount', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.tight_layout()
plt.show()

# 3. Pie Chart of Sales Contribution
if len(top_products) > 1:
    plt.figure(figsize=(8, 8))
    plt.pie(top_products, labels=top_products.index, autopct='%1.1f%%', startangle=90)
    plt.title('Sales Contribution by Top Products', fontsize=16)
    plt.tight_layout()
    plt.show()

print("\nSales Analysis Complete! 📊")

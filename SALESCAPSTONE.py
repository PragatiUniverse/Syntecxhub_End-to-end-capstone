#  Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('ggplot')

#  Load Dataset
# Make sure "Sample - Superstore.csv" is in same folder
df = pd.read_csv("Sample - Superstore.csv", encoding='latin1')

print("Dataset Loaded Successfully!\n")
print("First 5 Rows:")
print(df.head())

#  Data Cleaning
print("\nChecking Missing Values:\n", df.isnull().sum())

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Remove duplicates
df = df.drop_duplicates()

print("\nDataset Shape After Cleaning:", df.shape)

#  KPI Calculations
total_revenue = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_order_value = df['Sales'].mean()

top_region = df.groupby('Region')['Profit'].sum().idxmax()
top_category = df.groupby('Category')['Sales'].sum().idxmax()

print("\n========== KPI SUMMARY ==========")
print("Total Revenue: ₹", round(total_revenue, 2))
print("Total Profit: ₹", round(total_profit, 2))
print("Average Order Value: ₹", round(avg_order_value, 2))
print("Top Region by Profit:", top_region)
print("Top Category by Sales:", top_category)

#  Monthly Sales Trend
df['Month-Year'] = df['Order Date'].dt.to_period('M')
monthly_sales = df.groupby('Month-Year')['Sales'].sum()

plt.figure(figsize=(12,6))
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#  Profit by Region
region_profit = df.groupby('Region')['Profit'].sum().sort_values()

plt.figure(figsize=(8,5))
region_profit.plot(kind='bar')
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.show()

#  Top 10 Sub-Categories by Sales
top_products = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
top_products.plot(kind='bar')
plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#  Loss-Making Sub-Categories
loss_categories = df.groupby('Sub-Category')['Profit'].sum().sort_values().head(5)

print("\nLoss Making Sub-Categories:\n")
print(loss_categories)

#  Sales vs Profit Scatter Plot
plt.figure(figsize=(8,6))
plt.scatter(df['Sales'], df['Profit'])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

#  Save Cleaned Data
df.to_csv("cleaned_superstore.csv", index=False)

print("\nProject Completed Successfully ")
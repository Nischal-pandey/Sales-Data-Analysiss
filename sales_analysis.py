import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

df = pd.read_csv("C:/Users/Nischal pandey/Desktop/Sales-Data-Analysis/sales.csv", encoding="utf-8", delimiter=",")
df = pd.read_csv("sales.csv")
# Create output folder
if not os.path.exists('output'):
    os.makedirs('output')

# Load dataset
df = pd.read_csv('sales.csv')

# Data Cleaning
df.dropna(inplace=True)
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create Month Column
df['Month'] = df['Order Date'].dt.month

# Monthly Sales Trend
monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot(kind='line', marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.savefig('output/monthly_sales.png')
plt.close()

# Top Products

top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top_products.plot(kind='bar')
plt.title('Top 10 Products')
plt.xlabel('Product')
plt.ylabel('Sales')
plt.savefig('output/top_products.png')
plt.close()

# Seasonal Analysis

plt.figure(figsize=(10,5))
sns.barplot(x='Month', y='Sales', data=df)
plt.title('Seasonal Sales')
plt.savefig('output/seasonal_sales.png')
plt.close()

# Region Wise Sales (Optional)
if 'Region' in df.columns:
    region_sales = df.groupby('Region')['Sales'].sum()
    
    plt.figure(figsize=(10,5))
    region_sales.plot(kind='bar')
    plt.title('Region Wise Sales')
    plt.savefig('output/region_sales.png')
    plt.close()

print("Analysis Completed! Check output folder.")
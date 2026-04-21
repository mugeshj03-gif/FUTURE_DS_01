

# 1. IMPORT LIBRARIES

import pandas as pd
import matplotlib.pyplot as plt

# 2. LOAD DATA

df = pd.read_csv(r"E:\retail\online_retail.csv", encoding='latin1')
print("Initial Data:")
print(df.head())

# 3. DATA CLEANING AREA

# Remove missing CustomerID
df = df.dropna(subset=['CustomerID'])
# Convert CustomerID to integer
df['CustomerID'] = df['CustomerID'].astype(int)
# Remove cancelled orders (Invoice starting with 'C')
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
# Remove negative or zero quantity
df = df[df['Quantity'] > 0]
# Remove negative price (safety check)
df = df[df['UnitPrice'] > 0]


#PREPARE DATA

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['Revenue'] = df['Quantity'] * df['UnitPrice']


# CREATE DATA FOR GRAPHS

# 1. Monthly Revenue
monthly_sales = df.groupby(['Year','Month'])['Revenue'].sum().reset_index()
monthly_sales['Date'] = pd.to_datetime(monthly_sales[['Year','Month']].assign(DAY=1))

# 2. Top Products
top_products = df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(10)

# 3. Country Sales
country_sales = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(10)

# 4. Top Customers
top_customers = df.groupby('CustomerID')['Revenue'].sum().sort_values(ascending=False).head(10)


# CREATE ONE DASHBOARD


fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# ---- 1. Revenue Trend ----
axes[0, 0].plot(monthly_sales['Date'], monthly_sales['Revenue'])
axes[0, 0].set_title("Monthly Revenue Trend")
axes[0, 0].tick_params(axis='x', rotation=45)

# ---- 2. Top Products ----
top_products.plot(kind='bar', ax=axes[0, 1])
axes[0, 1].set_title("Top 10 Products")
axes[0, 1].tick_params(axis='x', rotation=60)

# ---- 3. Countries ----
country_sales.plot(kind='bar', ax=axes[1, 0])
axes[1, 0].set_title("Top Countries")
axes[1, 0].tick_params(axis='x', rotation=45)

# ---- 4. Customers ----
top_customers.plot(kind='bar', ax=axes[1, 1])
axes[1, 1].set_title("Top Customers")
axes[1, 1].tick_params(axis='x', rotation=45)

# Layout fix
plt.tight_layout()

# Show 
plt.show()

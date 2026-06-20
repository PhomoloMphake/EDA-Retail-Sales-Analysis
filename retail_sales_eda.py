import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Retail Sales Data - Exploratory Data Analysis

#Load dataset
df = pd.read_csv("retail_sales_dataset.csv")

# Basic information
print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])
# plt.show()

print("\nFirst 5 Rows:")
print(df.head())

print("\nDESCRIPTIVE STATISTICS")
print(df.describe())

print("\nGender Distribution")
print(df['Gender'].value_counts())

print("\nProduct Category Distribution")
print(df['Product Category'].value_counts())

# Gender Distribution Graph
plt.figure(figsize=(6,4))
sns.countplot(x='Gender', data=df)
plt.title('Gender Distribution')
plt.savefig('gender_distribution.png')
plt.show()
# plt.show()

# Product Category Distribution Graph
plt.figure(figsize=(8,5))
sns.countplot(x='Product Category', data=df)
plt.title('Product Category Distribution')
plt.savefig('product_category_distribution.png')
plt.show()
# plt.show()

print("\nRevenue by Product Category")
print(df.groupby('Product Category')['Total Amount'].sum())

# Create Month column
df['Month'] = df['Date'].dt.month_name()
# plt.show()

monthly_sales = df.groupby('Month')['Total Amount'].sum()

print("\nMonthly Sales")
print(monthly_sales)

revenue = df.groupby('Product Category')['Total Amount'].sum()

plt.figure(figsize=(8,5))
revenue.plot(kind='bar')
plt.title('Revenue by Product Category')
plt.ylabel('Revenue')
plt.savefig('revenue_by_category.png')
plt.show()

monthly_sales = df.groupby('Month')['Total Amount'].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot(kind='line', marker='o')
plt.title('Monthly Sales Trend')
plt.ylabel('Total Sales')
plt.xlabel('Month')
plt.xticks(rotation=45)
plt.savefig('monthly_sales_trend.png')
plt.show()

# Correlation Heatmap

plt.figure(figsize=(8,5))

correlation = df.corr(numeric_only=True)

sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.savefig('correlation_heatmap.png')
plt.show()
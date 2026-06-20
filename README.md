# Retail Sales Data 

## Project Overview

This project performs Exploratory Data Analysis (EDA) on a retail sales dataset to understand customer behavior, product performance, revenue trends, and relationships between variables.

The goal is to clean, analyze, and visualize retail sales data to generate meaningful business insights.

---

## Dataset

The dataset contains 1000 retail transactions with the following information:

- Transaction ID
- Date
- Customer ID
- Gender
- Age
- Product Category
- Quantity
- Price per Unit
- Total Amount

---

## Tools Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Jupyter / VS Code

---

## Data Analysis Performed

The analysis included:

- Checking dataset structure
- Handling date formatting
- Checking missing values
- Checking duplicate records
- Descriptive statistics
- Customer analysis
- Product category analysis
- Revenue analysis
- Monthly sales trend analysis
- Correlation analysis

---

## Key Findings

### Customer Insights

- The customer base is almost evenly distributed:
  - Female customers: 510
  - Male customers: 490

### Product Insights

Most purchased categories:

1. Clothing - 351 transactions
2. Electronics - 342 transactions
3. Beauty - 307 transactions

### Revenue Insights

Highest revenue categories:

1. Electronics - 156,905
2. Clothing - 155,580
3. Beauty - 143,515

### Sales Trend

- Highest sales month: May (53,150)
- Lowest sales month: September (23,620)

### Correlation Findings

- Price per Unit has a strong relationship with Total Amount (0.85)
- Quantity has a positive relationship with Total Amount (0.37)

---

## Visualizations

### Gender Distribution

![Gender Distribution](gender_distribution.png)

### Product Category Distribution

![Product Category Distribution](product_category_distribution.png)

### Revenue by Category

![Revenue by Category](revenue_by_category.png)

### Monthly Sales Trend

![Monthly Sales Trend](monthly_sales_trend.png)

### Correlation Heatmap

![Correlation Heatmap](correlation_heatmap.png)

---

## Conclusion
The analysis shows that electronics products generate the highest revenue, while clothing has the highest number of transactions. Sales performance changes throughout the year, showing opportunities for targeted marketing and inventory planning.
"""
Course: ISM 2411
Lab: Lab 15 — Aggregate & Chart — Capstone Warm-up
Student Name: Joshua Eisenberg

Self-Assessment Questions:
1. Yes, if someone looked at any of my four charts for 10 seconds, they could get the main point right away because the titles and axis labels clearly explain what is being measured, and each chart type fits the data. If I wanted to make them even easier to read at a glance, I could add the exact dollar numbers on top of the bars so nobody has to estimate off the y-axis.

2. Key Findings with Context:
- Q1 (Revenue by Region): The South region drove $605,454.95 in revenue, which is 28.6% above the regional average of $470,758.98.
- Q2 (Monthly Revenue Trend): December drove $199,684.11 in revenue, which is 26.5% above the monthly average of $157,883.43.
- Q3 (Order Size Distribution): The median order size was $144.99 while the mean was $409.32, meaning the average is 182.3% above the median because a few large bulk orders pull the mean up.

3. The trickiest part was keeping track of where the files were saving and making sure the charts folder and file paths lined up between my computer and GitHub. Now that I have the workflow down, setting up the folders and checking date parsing right at the start will make the final capstone a lot smoother.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])

# ==============================================================================
# CHART 1: Revenue by Region
# Business Question: Which sales region generates the highest total revenue?
# ==============================================================================
print("--- Exercise 1 ---")
q1 = df.groupby('region')['revenue'].sum().reset_index().sort_values('revenue', ascending=False)
print(q1)

plt.figure(figsize=(8, 5))
plt.bar(q1['region'], q1['revenue'], color=['#1f77b4', '#2ca02c', '#ff7f0e', '#9467bd'])
plt.title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png')
plt.close()

# Q1 Finding: The South region is the top-performing region, generating $605,454.95 in total revenue.

# ==============================================================================
# CHART 2: Monthly Revenue Trend
# Business Question: How does total sales revenue trend across all 12 months?
# ==============================================================================
print("--- Exercise 2 ---")
df['month'] = df['order_date'].dt.month
q2 = df.groupby('month')['revenue'].sum().reset_index()
print(q2)

plt.figure(figsize=(9, 5))
plt.plot(q2['month'], q2['revenue'], marker='o', linewidth=2, color='#1f77b4')
plt.xticks(range(1, 13))
plt.title('Monthly Revenue Trend (2025)')
plt.xlabel('Month')
plt.ylabel('Total Revenue ($)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('charts/q2_monthly_trend.png')
plt.close()

# Q2 Finding: December (Month 12) was the peak revenue month at $199,684.11, which is 26.5% above the monthly average of $157,883.43.

# ==============================================================================
# CHART 3: Order Size Distribution
# Business Question: How are individual order revenue sizes distributed?
# ==============================================================================
print("--- Exercise 3 ---")
print("Median revenue:", df['revenue'].median())
print("Mean revenue:", df['revenue'].mean())

plt.figure(figsize=(8, 5))
plt.hist(df['revenue'], bins=20, color='#2ca02c', edgecolor='black')
plt.title('Distribution of Order Sizes (Revenue)')
plt.xlabel('Order Revenue ($)')
plt.ylabel('Number of Orders')
plt.tight_layout()
plt.savefig('charts/q3_order_distribution.png')
plt.close()

# Q3 Finding: The distribution is right-skewed (mean $409.32 is much higher than median $144.99), meaning a business analyst should use the median to represent a typical order because large bulk orders inflate the mean.

# ==============================================================================
# CHART 4: Custom Business Question — Revenue by Product Category
# Business Question: Which product categories drive the most total revenue?
# ==============================================================================
print("--- Exercise 4 ---")
q4 = df.groupby('product_category')['revenue'].sum().reset_index().sort_values('revenue', ascending=False)
print(q4)

# Chart type justification: A vertical bar chart is ideal for comparing total revenue across discrete product categories so managers can immediately rank top and bottom performers.
plt.figure(figsize=(9, 5))
plt.bar(q4['product_category'], q4['revenue'], color='#ff7f0e')
plt.title('Total Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig('charts/q4_custom.png')
plt.close()

# ==============================================================================
# EXERCISE 5: Seaborn Equivalent of Chart 1 (Revenue by Region)
# ==============================================================================
print("--- Exercise 5 ---")
plt.figure(figsize=(8, 5))
sns.barplot(data=q1, x='region', y='revenue', hue='region', palette='viridis', legend=False)
plt.title('Total Revenue by Region (Seaborn)')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png')
plt.close()

# Seaborn observation: Seaborn's sns.barplot() accepts the DataFrame directly via data=, x=, and y= parameters and applies a cleaner default color palette and styling with less manual formatting code than matplotlib's plt.bar().

# ==============================================================================
# EXERCISE 6: Multiple Aggregations by Region
# ==============================================================================
print("--- Exercise 6 ---")
q6 = df.groupby('region').agg(
    total_revenue=('revenue', 'sum'),
    order_count=('order_id', 'count')
).reset_index()
q6['avg_order_value'] = (q6['total_revenue'] / q6['order_count']).round(2)
print(q6)

# Exercise 6 Answers: The South region has the most orders (1,465 orders), while the North region has the highest average order value at $454.00 per order.
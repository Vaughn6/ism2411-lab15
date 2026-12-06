import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# EXERCISE 1
# Revenue by Region
df = pd.read_csv("data/clean_sales.csv")
region_revenue = (
    df.groupby("region")["revenue"]
      .sum()
      .reset_index()
      .sort_values("revenue", ascending=False)
)
print(region_revenue)
plt.figure(figsize=(8,5))
plt.bar(
    region_revenue["region"],
    region_revenue["revenue"],
    color="steelblue"
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig(
    "charts/q1_revenue_by_region.png",
    dpi=150,
    bbox_inches="tight"
)
plt.show()
# Finding:
# South generated the highest revenue at $605,454.95, followed by West at $494,539.65.
# EXERCISE 2
# Monthly Revenue Trend
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
monthly_revenue = (
    df.groupby("month")["revenue"]
      .sum()
      .reset_index()
)
print("\nMonthly Revenue:")
print(monthly_revenue)
plt.figure(figsize=(8,5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    linewidth=2
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig(
    "charts/q2_monthly_trend.png",
    dpi=150,
    bbox_inches="tight"
)
plt.show()
# Finding:
# December had the highest revenue at $199,684.11, approximately 27.6% above the monthly average revenue.

# EXERCISE 3
# Order Size Distribution

plt.figure(figsize=(8,5))
plt.hist(
    df["revenue"],
    bins=20,
    color="green",
    edgecolor="black"
)
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(
    "charts/q3_order_distribution.png",
    dpi=150,
    bbox_inches="tight"
)
plt.show()
print("\nMean Order Revenue:")
print(df["revenue"].mean())
print("\nMedian Order Revenue:")
print(df["revenue"].median())
# Finding:
# The distribution is right-skewed because the mean order revenue ($409.32) is much higher than the median ($144.99). This suggests a small number of large orders are increasing the average, so analysts may prefer the median when describing a typical order.

# EXERCISE 4
# Which product category generates the most total revenue?
# Bar chart is appropriate because we are comparing revenue across categories.
category_revenue = (
    df.groupby("product_category")["revenue"]
      .sum()
      .reset_index()
      .sort_values("revenue", ascending=False)
)
print("\nRevenue by Product Category:")
print(category_revenue)
plt.figure(figsize=(8,5))
plt.bar(
    category_revenue["product_category"],
    category_revenue["revenue"],
    color="purple"
)
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig(
    "charts/q4_custom.png",
    dpi=150,
    bbox_inches="tight"
)
plt.show()
# Finding:
# Electronics generated the highest total revenue at $622,376.87, followed by Furniture at $404,981.45. Paper generated the lowest revenue at $123,157.69.
# EXERCISE 5
# Seaborn Version of Q1
plt.figure(figsize=(8,5))
sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue"
)
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.show()
# Difference:
# Seaborn produces a more polished chart with less formatting code and improved default styling compared to matplotlib.
# EXERCISE 6
# Multiple Aggregations
region_summary = (
    df.groupby("region")
      .agg(
          total_revenue=("revenue", "sum"),
          order_count=("order_id", "count")
      )
)
print("\nRegion Summary:")
print(region_summary)
# Answer:
# South has the most orders with 1,465 orders and also generated the highest
# total revenue at $605,454.95.
# Average Order Value:
# East  = 308161.67 / 897  = $343.55
# North = 474879.66 / 1046 = $454.00
# South = 605454.95 / 1465 = $413.28
# West  = 494539.65 / 1179 = $419.46
# North has the highest average order value at approximately $454.00 per order.
# =====================================
# REFLECTION QUESTIONS
# =====================================
# 1. The charts communicate the key findings clearly because they use appropriate chart types, descriptive titles, and labeled axes. A viewer could quickly identify the main trends and comparisons.
# 2. South generated $605,454.95 in revenue, the highest among all regions. December generated $199,684.11 in revenue, approximately 27.6% above the monthly average revenue. Electronics generated $622,376.87 in revenue, the highest among all product categories.
# 3. The most challenging part was determining which chart type best answered each business question. This lab improved my understanding of data aggregation, visualization, and communicating business insights with charts.
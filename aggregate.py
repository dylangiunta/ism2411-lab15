# Self Reflection Questions
# 1. Yes. Someone could look at the charts and state the key finding quickly.
# 2. So for Q1, The south region drove revenue 655,000 in revenue, which was 28% greater than average. 
# For Q2 Month 8 generated about $240,000 in revenue, which was about 40% higher than the average month. 
# For Q3 The median order value was $145.49. The distribution is skewed to the right, indicating that most orders were small and only a few orders had very high revenue.
# 3. What was difficult in this lab was updating the varibles before using plt. commands to create the chart. Still somewhat iffy on those. 


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
print("---Exercise 1---")

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df.groupby("region")["revenue"].sum().reset_index())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index().sort_values("revenue", ascending=False)
by_region["aov"] = by_region["revenue"] / by_region["order_id"]

df['month'] = df['order_date'].dt.month

# The difference between the matplot and the seaborn version is that seaborn is sharper visually, and makes 
# statistical analysis easier to create.
plt.figure(figsize=(10,5))
sns.barplot(
    data=by_region,
    x="region",
    y="revenue",
    hue="region",
    palette="viridis",
    legend=False
)
plt.title("Total Revenue by Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_region.png", dpi=150)
plt.show()
print("Top region:", by_region.iloc[0]["region"],
      f"${by_region.iloc[0]['revenue']:,.0f}")

print("---Exercise 2---")

monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month"); plt.ylabel("Revenue ($)")
plt.xticks(range(1,13))
plt.tight_layout()
plt.savefig("charts/q2_monthly.png", dpi=150)
plt.show()

print("---Exercise 3---")
# This chart is skewed to the right, and a business analyst would have to choose median because it is less resistant to outliers and
# more representative of the whole "population" because of that. 
plt.figure(figsize=(8,5))
sns.histplot(df["revenue"], bins=30, kde=True, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)"); plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/q3_distribution.png", dpi=150)
plt.show()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")

print("---Exercise 4---")
# I chose this business category because knowing which products generated the most revenue is another 
# important thing to know in a business context. 
by_category = (
    df.groupby("product_category")["revenue"]
      .sum()
      .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))

by_category.plot(
    kind="bar",
    color="#f59e0b"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/q4_category_revenue.png", dpi=150)
plt.show()

print("Top category:",
      by_category.index[0],
      f"${by_category.iloc[0]:,.0f}")

print("---Exercise 5---")
print(" Exercise 5 comment is up with exercise 1 where I changed it to seaborn")

print("---Exercise 6---")

region_stats = df.groupby("region").agg({
    "revenue": ["sum", "count"]
})

region_stats.columns = ["total_revenue", "order_count"]

region_stats["avg_order_value"] = (
    region_stats["total_revenue"] /
    region_stats["order_count"]
)

print(region_stats)

most_orders = region_stats["order_count"].idxmax()
highest_avg = region_stats["avg_order_value"].idxmax()

print("\nRegion with most orders:", most_orders)
print("Region with highest average order value:", highest_avg)

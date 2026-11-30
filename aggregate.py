# Self Reflection Questions

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
print("---Exercise 1---")

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df.groupby("region")["revenue"].sum().reset_index())

print("---Exercise 2---")
df["month"] = df["order_date"].dt.month
print(df.info())


by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("revenue", Ascending=False))

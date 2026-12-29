import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sales = pd.read_csv("data/p110_daily_sales.csv", parse_dates=["date"])
skus = pd.read_csv("data/p110_skus.csv")
df = sales.merge(skus, on="sku_id")

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
daily = sales.groupby("date")["units"].mean()
axes[0, 0].plot(daily.index, daily.values, linewidth=0.8)
axes[0, 0].set_title("Mean daily units per SKU over time")
axes[0, 0].tick_params(axis="x", rotation=30)

weekday = sales.assign(wd=sales["date"].dt.day_name()).groupby("wd")["units"].mean()
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
axes[0, 1].bar(order, weekday[order].values)
axes[0, 1].set_title("Mean units by weekday")
axes[0, 1].tick_params(axis="x", rotation=30)

axes[1, 0].hist(sales["units"], bins=40)
axes[1, 0].set_title("Distribution of daily units (target)")

cat = df.groupby("category")["units"].mean()
axes[1, 1].bar(cat.index, cat.values)
axes[1, 1].set_title("Mean units by category")

plt.tight_layout()
plt.savefig("week2_eda.png", dpi=120)
print("saved week2_eda.png")
print("weekday means:", {d: round(weekday[d], 1) for d in order})
print("category means:", {c: round(v, 1) for c, v in cat.items()})

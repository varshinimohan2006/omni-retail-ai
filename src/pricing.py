"""Pricing module: elasticity estimation and guardrailed price optimisation."""
import pandas as pd
import numpy as np

s = pd.read_csv("data/p110_daily_sales.csv", parse_dates=["date"])
k = pd.read_csv("data/p110_skus.csv")

recent = s[s["date"] > s["date"].max() - pd.Timedelta(days=28)]
avg_units = recent.groupby("sku_id")["units"].mean().rename("avg_units")
df = k.merge(avg_units, on="sku_id").head(20)  # first 20 SKUs

rows = []
for _, r in df.iterrows():
    best = None
    for pct in range(-10, 11):
        mult = 1 + pct / 100

        price = r["base_price_inr"] * mult
        demand = r["avg_units"] * (price / r["base_price_inr"]) ** r["elasticity"]
        profit = (price - r["cost_inr"]) * demand
        if best is None or profit > best[2]:
            best = (price, demand, profit)
    base_profit = (r["base_price_inr"] - r["cost_inr"]) * r["avg_units"]
    rows.append({
        "sku_id": r["sku_id"], "category": r["category"],
        "cost_inr": r["cost_inr"], "base_price": round(r["base_price_inr"], 1),
        "optimal_price": round(best[0], 1),
        "price_change_%": round((best[0] / r["base_price_inr"] - 1) * 100, 1),
        "expected_units": round(best[1]),
        "profit_change_%": round((best[2] / base_profit - 1) * 100, 1),
    })

out = pd.DataFrame(rows)
out.to_csv("data/pricing_recommendations.csv", index=False)
print(out.to_string(index=False))
print(f"\nAvg profit change: {out['profit_change_%'].mean():.1f}%")
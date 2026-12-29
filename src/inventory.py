"""Inventory module: days-of-cover calculation and reorder alerts."""
import pandas as pd

s = pd.read_csv("data/p110_daily_sales.csv", parse_dates=["date"])
k = pd.read_csv("data/p110_skus.csv")

latest = s.sort_values("date").groupby("sku_id").tail(1)[["sku_id", "date", "stock_on_hand"]]
recent = s[s["date"] > s["date"].max() - pd.Timedelta(days=28)]
avg_daily = recent.groupby("sku_id")["units"].mean().rename("avg_daily_units")

out = latest.merge(avg_daily, on="sku_id").merge(k, on="sku_id")
out["days_of_cover"] = out["stock_on_hand"] / out["avg_daily_units"]
out["alert"] = out["days_of_cover"] < out["lead_time_days"]
out["reorder_qty"] = ((out["lead_time_days"] + 7) * out["avg_daily_units"] - out["stock_on_hand"]).clip(lower=0).round()

out = out.sort_values("days_of_cover")
out.to_csv("data/inventory_alerts.csv", index=False)
print(f"SKUs needing reorder: {out['alert'].sum()} / {len(out)}")
print(out[["sku_id", "category", "stock_on_hand", "avg_daily_units", "days_of_cover", "lead_time_days", "alert", "reorder_qty"]].head(10).to_string(index=False))
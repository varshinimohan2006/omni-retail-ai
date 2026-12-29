"""Demand forecasting module: weekday-aware baseline, MAPE evaluation."""
import pandas as pd
import numpy as np

s = pd.read_csv("data/p110_daily_sales.csv", parse_dates=["date"])
s = s.sort_values(["sku_id", "date"])

cutoff = s["date"].max() - pd.Timedelta(days=30)
train = s[s["date"] <= cutoff]
test = s[s["date"] > cutoff].copy()

# Baseline: predict each SKU's last 7-day average units
train = train.copy()
test["weekday"] = test["date"].dt.day_of_week
train["weekday"] = train["date"].dt.day_of_week
recent = train[train["date"] > cutoff - pd.Timedelta(days=56)]
pred = recent.groupby(["sku_id", "weekday"])["units"].mean()
test["predicted"] = test.set_index(["sku_id", "weekday"]).index.map(pred)

mape = (abs(test["units"] - test["predicted"]) / test["units"]).mean() * 100
print(f"Test rows: {len(test)}")
print(f"Baseline MAPE: {mape:.2f}%")
print(test[["sku_id", "date", "units", "predicted"]].head(10).to_string(index=False))
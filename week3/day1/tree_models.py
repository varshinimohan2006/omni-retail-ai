import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

sales = pd.read_csv("data/p110_daily_sales.csv", parse_dates=["date"])
skus = pd.read_csv("data/p110_skus.csv")
df = sales.merge(skus, on="sku_id", how="left").sort_values(["sku_id", "date"])

df["weekday"] = df["date"].dt.day_of_week
df["is_weekend"] = (df["weekday"] >= 5).astype(int)
df["price_ratio"] = df["price_inr"] / df["base_price_inr"]
df["margin_pct"] = (df["base_price_inr"] - df["cost_inr"]) / df["base_price_inr"]
df["lag_7"] = df.groupby("sku_id")["units"].shift(7)
df["roll_mean_7"] = df.groupby("sku_id")["units"].transform(
    lambda s: s.shift(1).rolling(7).mean()
)
df = df.dropna().reset_index(drop=True)

features = ["price_inr", "price_ratio", "stock_on_hand", "is_weekend",
            "lag_7", "roll_mean_7", "cost_inr", "base_price_inr",
            "lead_time_days", "elasticity", "margin_pct"]
X = pd.get_dummies(df[features + ["category", "weekday"]],
                   columns=["category", "weekday"], drop_first=True)
y = df["units"]

cutoff = df["date"].max() - pd.Timedelta(days=60)
train = df["date"] <= cutoff
X_train, X_test = X[train], X[~train]
y_train, y_test = y[train], y[~train]
print(f"Train: {len(X_train)} rows | Test (last 60 days): {len(X_test)} rows")

models = {
    "DecisionTree_depth3": DecisionTreeRegressor(max_depth=3, random_state=42),
    "DecisionTree_depth8": DecisionTreeRegressor(max_depth=8, random_state=42),
    "DecisionTree_full": DecisionTreeRegressor(random_state=42),
    "RandomForest": RandomForestRegressor(n_estimators=300, n_jobs=-1, random_state=42),
}

rows, preds = [], {}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    preds[name] = pred
    rmse = np.sqrt(mean_squared_error(y_test, pred))
    mae = mean_absolute_error(y_test, pred)
    mape = np.mean(np.abs((y_test - pred) / y_test)) * 100
    r2 = r2_score(y_test, pred)
    rows.append({"model_name": name, "rmse": round(rmse, 2),
                 "mae": round(mae, 2), "mape_pct": round(mape, 2),
                 "r2": round(r2, 4)})
    print(f"{name}: RMSE={rmse:.2f} MAE={mae:.2f} MAPE={mape:.2f}% R2={r2:.4f}")

results = pd.DataFrame(rows)
print("\n", results.to_string(index=False))
print("\nDay 1 best was Lasso: MAPE=9.95% R2=0.9222")

rf = models["RandomForest"]
imp = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nRandom Forest feature importances:\n", imp.round(4).to_string())

best = results.loc[results["mape_pct"].idxmin(), "model_name"]
out = df.loc[~train, ["date", "sku_id"]].copy()
out["actual"] = y_test.values
out["predicted"] = np.round(preds[best], 2)
print(f"\nBest model: {best}\n", out.head(5).to_string(index=False))
out.to_csv("models/tree_predictions.csv", index=False)

old = pd.read_csv("models/results.csv")
new = results.assign(date=pd.Timestamp.today().date())
pd.concat([old, new], ignore_index=True).to_csv("models/results.csv", index=False)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].scatter(y_test, preds[best], alpha=0.3, s=10)
axes[0].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--")
axes[0].set_xlabel("Actual units"); axes[0].set_ylabel("Predicted units")
axes[0].set_title(f"Predicted vs Actual ({best})")
imp.head(10).sort_values().plot(kind="barh", ax=axes[1])
axes[1].set_xlabel("Importance")
axes[1].set_title("Random Forest Feature Importance (top 10)")
plt.tight_layout()
plt.savefig("week3/day1/w3d1_tree_models.png", dpi=150)
print("Saved models/tree_predictions.csv, updated models/results.csv, week3/day1/w3d1_tree_models.png")

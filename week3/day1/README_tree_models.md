# Week 3 Day 1 (continued): Decision Tree & Random Forest

Same features and same last-60-days test split as Day 1, for a fair comparison.

## Results

| Model | RMSE | MAE | MAPE % | R2 |
| --- | --- | --- | --- | --- |
| DecisionTree (depth 3) | 30.31 | 22.26 | 13.99 | 0.8232 |
| DecisionTree (depth 8) | 18.25 | 13.30 | 8.32 | 0.9359 |
| DecisionTree (full) | 23.14 | 16.91 | 10.58 | 0.8970 |
| RandomForest (300 trees) | 16.89 | 12.29 | 7.54 | 0.9451 |
| Lasso (Day 1 best) | 20.11 | 14.86 | 9.95 | 0.9222 |

## Learnings

- Depth 3 underfits: too simple to capture the pattern.
- Full-depth tree overfits: memorises train data, test MAPE worsens to 10.58%.
- Random Forest averages 300 trees, so variance drops and it beats every Day 1 linear model.
- Feature importance: roll_mean_7 (0.74) and lag_7 (0.15) dominate, then price_ratio (0.048) and is_weekend (0.025). Recent demand history is the strongest signal.
- Caution: roll_mean_7 uses only past days (shifted), so no leakage, but such dominance means the model mostly extrapolates recent demand.

## Files

- tree_models.py: training and evaluation script
- w3d1_tree_models.png: predicted vs actual + feature importance
- ../../models/tree_predictions.csv: Random Forest test predictions
- ../../models/results.csv: all model results so far

## Run

py -3.12 week3\day1\tree_models.py

# Week 3 Day 1: Linear Regression (Scikit-Learn)

## Objective
OLS, gradient descent basics, first regression model with scikit-learn,
applied to OmniRetail AI daily sales forecasting.

## What was done
- Merged p110_daily_sales.csv (32,400 rows) with p110_skus.csv (60 SKUs)
- Features: price, price/base-price ratio, stock, is_weekend, lag_7,
  7-day rolling mean (shifted, no leakage), cost, base price,
  lead time, elasticity, margin %, category and weekday one-hot
- Time-based split: last 60 days as test set (no random shuffle)
- Trained and compared LinearRegression, Ridge, Lasso
- Metrics: RMSE, MAE, MAPE, R2 (see models/results.csv)
- Plots: predicted vs actual, residuals (w3d1_linear_regression.png)

## Files
- linear_regression.py: training + evaluation script
- ../../models/results.csv: model comparison table
- ../../models/linear_predictions.csv: actual vs predicted, test set

## Viva notes
- R2 = 0.85: model explains 85% of variance in daily units sold;
  remaining 15% is noise/other factors not in the features.
- Ridge vs Lasso: Ridge shrinks all coefficients, better when many
  correlated features; Lasso zeroes some out, better for feature
  selection when only few features matter.
- Linear regression assumptions: linearity, independent errors,
  constant error variance (homoscedasticity), normally distributed
  residuals, no strong multicollinearity.

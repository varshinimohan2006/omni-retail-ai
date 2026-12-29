# Week 1 Tasks

## 1. Restate the Brief
OmniRetail AI is a decision system for a retailer that combines
demand forecasting, inventory alerts, and dynamic pricing, so stock
and price decisions are data-driven instead of manual.
Done looks like: a forecast under 15% MAPE, reorder alerts before
stock runs out, and price recommendations that raise profit
without breaking guardrails.

## 2. Data Inventory
- `aiml_ecommerce_clickstream.csv`: 1,000 rows
- `aiml_product_reviews.csv`: 800 rows
- `p110_skus.csv`: 60 SKUs (inventory)
- `p110_daily_sales.csv`: 32,400 rows, 60 SKUs, 2025-06-01 to 2026-11-22, no missing values
- Grain: one row per SKU per day in daily sales
- Risks: clickstream/reviews are small samples; sales history is synthetic

## 3. Criteria Mapping
- Forecasting accuracy -> weekday-aware model, MAPE 9.89% (target < 15%)
- Inventory -> days-of-cover alerts, 38 of 60 SKUs need reorder
- Pricing -> elasticity grid search within +/-10% guardrail, +19.5% expected profit
- Engineering -> `src/data_pipeline.py`, `src/baseline_model.py`, `src/forecast.py`, `src/inventory.py`, `src/pricing.py` all run end to end
## Literature / Repo Review (3 Sources)

### 1. Prophet - Taylor and Letham (2018), "Forecasting at Scale", The American Statistician
Repo: facebook/prophet. Decomposes a time series into trend + seasonality (Fourier terms) + holidays, fit as a generalised additive model. Handles missing days and outliers well and needs little tuning.
**What I take from it:** our sales have strong weekday seasonality, so a seasonal decomposition is the right structure. My current weekday-aware baseline is a simple version of this; Prophet is the Week 4 upgrade, and its trend/seasonality split will explain forecasts to managers.

### 2. M5 Forecasting Competition - Makridakis et al. (2022), International Journal of Forecasting
42,840 Walmart item-store daily sales series. Winning solutions used gradient boosting (LightGBM) with lag and rolling-mean features, and were scored with WRMSSE. Simple seasonal baselines were hard to beat on many series.
**What I take from it:** feature engineering (lags, rolling means, weekday, price) plus XGBoost is a proven path for SKU-level retail demand, and every model must be compared against a seasonal naive baseline before claiming improvement. That is why I report MAPE against a baseline first.

### 3. MLflow - Zaharia et al. (2018), "Accelerating the Machine Learning Lifecycle with MLflow"
Repo: mlflow/mlflow. Tracks parameters, metrics, and artefacts for every experiment run, with a model registry for versioning.
**What I take from it:** the acceptance criteria require 10+ logged experiments. Logging each forecast/pricing run (features, hyperparameters, MAPE) in MLflow from Week 4 makes model selection auditable instead of relying on notebook outputs.

| Source | Module it informs | Decision it drives |
| --- | --- | --- |
| Prophet (2018) | Forecast | Seasonal decomposition, explainable components |
| M5 competition (2022) | Forecast + features | Lag/rolling features, XGBoost, baseline-first evaluation |
| MLflow (2018) | All modules | Experiment tracking for 10+ runs |

## Detailed Model Architecture (Class Diagram)

```mermaid
classDiagram
    class DataPipeline {
        +load_sales() DataFrame
        +clean() DataFrame
        +feature_engineer() DataFrame
    }
    class ForecastModel {
        +train(df)
        +predict(horizon_days) DataFrame
        +evaluate() MAPE
    }
    class InventoryAlerts {
        +days_of_cover(stock, daily_demand) float
        +flag_skus(lead_time) DataFrame
    }
    class PricingEngine {
        +elasticity(df) float
        +optimise_price(bounds) float
        +expected_profit_change() float
    }
    class Dashboard {
        +show_kpis()
        +show_forecast()
        +show_alerts()
    }
    DataPipeline --> ForecastModel : cleaned_df
    DataPipeline --> InventoryAlerts : stock + demand
    DataPipeline --> PricingEngine : price + units
    ForecastModel --> Dashboard : predictions
    InventoryAlerts --> Dashboard : flagged SKUs
    PricingEngine --> Dashboard : recommended prices
```

Data flow: raw CSVs enter DataPipeline, which outputs one cleaned, feature-engineered frame. Each module reads only the columns it needs and writes a small output table (forecast, alerts, pricing), which the Dashboard reads. No module calls another module directly, so each can be retrained or replaced independently.

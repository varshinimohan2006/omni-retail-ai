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
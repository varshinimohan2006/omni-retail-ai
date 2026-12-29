# Week 2: Problem Definition and Data Understanding

## ML task type
The core task is **regression / time-series forecasting**: predict daily `units` sold per SKU. It is not classification (no label classes) and not clustering (SKUs already have categories). Two supporting tasks sit on top of the forecast: inventory alerts are a rule on forecast demand (days of cover vs lead time), and pricing is an optimisation using price elasticity. A secondary classification framing is possible later (will this SKU stock out within lead time: yes/no), but regression comes first because both other modules need a demand number.

## Data explored (actual values)
- `p110_daily_sales.csv`: 32,400 rows = 60 SKUs x 540 days, 2025-06-01 to 2026-11-22, no missing values.
- Columns: `sku_id` (categorical ID, 60 values), `date` (datetime), `price_inr` (numeric, mean 216.09, range 26.60-483.60), `units` (numeric target, mean 143.44, median 142, range 24-417), `stock_on_hand` (numeric, mean 795, range 20-2,398).
- `p110_skus.csv`: 60 rows. `category` perfectly balanced: Grocery 15, Beverage 15, Home 15, Personal 15. `cost_inr` mean 159.35, `base_price_inr` mean 218.26, `lead_time_days` 2-10 (mean 6), `elasticity` -2.50 to -0.80 (mean -1.60, always negative as expected).
- Also in the pack: clickstream (1,000 rows) and product reviews (800 rows), not needed for the forecast baseline.

## Class balance / target distribution
There are no classes to balance. The regression target `units` is well spread (std 66.54 around mean 143.44, median 142 close to the mean, so roughly symmetric), with 0% zero-sales days and 0% zero-stock days. That means no zero-inflation problem and MAPE is safe to use (no division by zero). Category balance is exact (15 each), so per-category metrics will be comparable.

## Three modelling approaches
1. **Weekday-aware seasonal baseline (done, Week 1):** predict units from the same weekday average per SKU. Current MAPE 9.89%, already under the 15% target. This is the number every fancier model must beat.
2. **Gradient boosting (XGBoost/LightGBM) with lag features:** one global model over all 60 SKUs using lag 1/7/14 units, rolling means, weekday, price vs base price, category and elasticity. Expected to capture price and promotion effects the baseline misses. Risk: leakage if lags are built wrong, so features must only use past rows.
3. **Prophet per SKU (and LSTM as stretch):** Prophet handles trend + weekly/yearly seasonality per SKU with little tuning; 60 separate fits is fine at this size. LSTM needs far more data per SKU than 540 points to beat the above, so it is a stretch goal only if time permits, not the main path.
Decision: keep (1) as the benchmark, build (2) in Weeks 4-5, try (3) for comparison, log all of them in MLflow and pick by MAPE on a time-based holdout (last 60 days), never a random split.

## Approach note mapped to acceptance criteria
- All 3 modules working: forecast, inventory and pricing skeletons already produce output CSVs; each gets a real model in its phase.
- MLflow logs 10+ experiments: log baseline, XGBoost variants, Prophet and pricing runs from Week 4.
- MAPE under 15%: baseline is 9.89%; holdout evaluation must confirm it out of sample.
- Pricing tested on 20+ SKUs: pricing runs on all 60 SKUs, guardrailed to plus/minus 10% of current price, expected profit change currently +19.5%.
- Manager dashboard with KPIs: FastAPI backend serving forecast, alerts (38 of 60 SKUs flagged) and pricing outputs.

## Risks and open questions
- Data is clean and balanced in a way real retail data is not: no missing values, no zero-sales or zero-stock days, exactly 15 SKUs per category. Real OmniRetail data will have stockouts that hide true demand, returns, and promotions. Question: is this synthetic, and will a messier extract follow?
- No promotion, holiday, store or channel columns, yet the client is omnichannel with 200 SKUs while the pack has 60. Question: forecast per SKU overall or per channel/store?
- Elasticity is given per SKU in the data. In production it must be estimated from price changes; if prices barely moved historically, estimates will be noisy.
- Lead time is a single fixed number per SKU (2-10 days). Real lead times vary; alerts should ideally use a safety-stock buffer.
- Price in sales data vs base_price_inr: how much price variation exists per SKU decides whether pricing experiments are identifiable.
- Success metric risk: MAPE under 15% is already met by the baseline in sample, so the real test is the time-based holdout and per-category MAPE, not the headline number.

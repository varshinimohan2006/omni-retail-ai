# Data dictionary: OmniRetail AI

All data is synthetic (seeded generator), created for training. Names, companies and figures are fictional.

## Files
- `p110_skus.csv`
- `p110_daily_sales.csv`

## skus (60 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| sku_id | text | SKU0001 |  |
| category | text | Grocery |  |
| cost_inr | integer | 74 |  |
| base_price_inr | number | 110.3 |  |
| lead_time_days | integer | 9 |  |
| elasticity | number | -0.8 |  |

## daily_sales (32400 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| sku_id | text | SKU0001 | skus.sku_id |
| date | date | 2025-06-01 |  |
| price_inr | number | 110.3 |  |
| units | integer | 150 |  |
| stock_on_hand | integer | 610 |  |

## Where to look for each brief question
| Question | Data |
|---|---|
| Forecast (MAPE < 15%) | daily_sales.units |
| Dynamic pricing on 20 SKUs | daily_sales.price_inr, units; skus.cost_inr |
| Replenishment alerts | daily_sales.stock_on_hand; skus.lead_time_days |

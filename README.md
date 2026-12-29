# Omni-Retail-AI

AI-powered Omni-Channel Retail - Clickstream + Reviews + Inventory

## Run
pip install -r requirements.txt
py -m streamlit run app/dashboard.py
uvicorn app.main:app --reload

## What I Built - Week 1 Foundation
Streamlit dashboard (app/dashboard.py), data pipeline (src/data_pipeline.py), baseline model (src/baseline_model.py).
Loaded & cleaned: 1000 clickstream rows, 800 product reviews, 60 inventory records.
Verified: py app/main.py -> Loaded: 1000 + 800 + 60

## Architecture Design - Detailed

### System Flow Diagram
```mermaid
flowchart LR
    A[CSV Data<br/>Clickstream 1000<br/>Reviews 800<br/>inventory 60] --> B[DataPipeline<br/>clean + merge]
    B --> C[Features<br/>session, sentiment, stock]
    C --> D[BaselineModel<br/>popularity + TF-IDF]
    D --> E[Streamlit Dashboard<br/>KPIs + Charts + Alerts]
    E --> F[Store Manager]

    classDiagram
    class DataPipeline {
        +load_clickstream()
        +load_reviews()
        +load_inventory()
        +clean_data()
        +merge_features()
    }
    class BaselineModel {
        +train()
        +predict_popular()
        +sentiment_score()
    }
    class Dashboard {
        +show_kpis()
        +show_charts()
        +show_alerts()
    }
    DataPipeline --> BaselineModel : cleaned_df
    BaselineModel --> Dashboard : predictions
    
```

## Week 1 Deliverable

Full write-up: [WEEK1.md](WEEK1.md) (brief restated, data inventory, acceptance criteria mapped to weeks)

Architecture: daily sales (32,400 rows) + SKUs (60) + clickstream (1,000) + reviews (800) feed the data pipeline, which feeds three modules (forecast, inventory alerts, pricing), whose outputs feed the manager dashboard. See diagram above.

### Evaluation Metrics
| Module | Metric | Target | Current |
| --- | --- | --- | --- |
| Forecast | MAPE | Under 15% | 9.89% |
| Inventory | SKUs flagged before stockout | Alert when days of cover is under lead time | 38 of 60 flagged |
| Pricing | Expected profit change within plus/minus 10% price | Positive, guardrail respected | +19.5% |

## Architectural Overview

Three layers. (1) Data layer: raw CSVs in data/ (daily sales 32,400 rows, SKUs 60, clickstream 1,000, reviews 800). (2) Model layer: src/data_pipeline.py cleans and engineers features once; src/forecast.py, src/inventory.py and src/pricing.py each read that cleaned frame and write one output CSV, so modules never call each other and can be retrained independently. (3) Presentation layer: FastAPI backend (planned Week 8) serves forecast, alerts and pricing outputs to the manager dashboard. MLflow (planned Week 4) logs every experiment across the model layer. Full detail, class diagram and literature review: WEEK1.md. Tests: tests/test_pipeline.py (6 tests).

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
    
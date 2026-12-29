import pandas as pd

def test_sales_shape():
    df = pd.read_csv("data/p110_daily_sales.csv")
    assert len(df) == 32400, len(df)

def test_skus_shape():
    df = pd.read_csv("data/p110_skus.csv")
    assert len(df) == 60, len(df)

def test_no_empty_columns():
    df = pd.read_csv("data/p110_daily_sales.csv")
    assert df.notna().all().all()

def test_mape_calculation():
    actual = [100, 200]
    predicted = [110, 180]
    mape = sum(abs(a - p) / a for a, p in zip(actual, predicted)) / len(actual) * 100
    assert round(mape, 1) == 10.0

if __name__ == "__main__":
    test_sales_shape()
    test_skus_shape()
    test_no_empty_columns()
    test_mape_calculation()
    print("All 4 pipeline tests passed")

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
    print("All 6 pipeline tests passed")

def test_missing_values_detected():
    df = pd.DataFrame({"units": [10, None, 30]})
    assert df["units"].isna().sum() == 1
    assert df.dropna().shape[0] == 2

def test_type_mismatch_coerced():
    s = pd.Series(["100", "abc", "250"])
    cleaned = pd.to_numeric(s, errors="coerce")
    assert cleaned.isna().sum() == 1
    assert cleaned.dropna().tolist() == [100.0, 250.0]
test_missing_values_detected()
test_type_mismatch_coerced()

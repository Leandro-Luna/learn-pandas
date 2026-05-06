"""Tests for Module 4: I/O & File Formats."""

import pandas as pd


def test_ex02_json_roundtrip():
    """Exercise 3.2: JSON round-trip preserves data."""
    from ex02_json_roundtrip import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert len(result) == 25, f"Expected 25 rows, got {len(result)}"
    expected_cols = {"customer_id", "name", "email", "country", "signup_date"}
    assert set(result.columns) == expected_cols, f"Unexpected columns: {set(result.columns)}"
    assert result["customer_id"].iloc[0] == 1, "First customer_id should be 1"


def test_ex03_schema():
    """Exercise 3.3: Schema enforcement with explicit dtypes."""
    from ex03_schema import solve

    df, has_nulls = solve()

    assert isinstance(df, pd.DataFrame), "First element must be a DataFrame"
    assert isinstance(has_nulls, bool), "Second element must be a bool"
    assert len(df) == 500, f"Expected 500 rows, got {len(df)}"
    assert df["order_id"].dtype == "int64", f"order_id should be int64, got {df['order_id'].dtype}"
    assert df["customer_id"].dtype == "int64"
    assert df["product_id"].dtype == "int64"
    assert df["quantity"].dtype == "int64"
    assert has_nulls is False, "There should be no nulls in key columns"

"""Tests for Module 4: DuckDB Intro."""

import pandas as pd


def test_ex01_sql_query():
    """Exercise 4.1: SQL filter on DataFrame."""
    from ex01_sql_query import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert len(result) > 0, "Result should not be empty"
    assert all(result["quantity"] > 2), "All rows should have quantity > 2"
    # Original data has 500 rows; rows with quantity > 2 should be a subset
    assert len(result) < 500, "Should have fewer rows than original"
    expected_cols = {"order_id", "customer_id", "product_id", "quantity", "region", "order_date"}
    assert set(result.columns) == expected_cols


def test_ex03_read_parquet():
    """Exercise 4.3: Read parquet via DuckDB."""
    from ex03_read_parquet import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert len(result) == 500, f"Expected 500 rows, got {len(result)}"
    expected_cols = {"order_id", "customer_id", "product_id", "quantity", "region", "order_date"}
    assert set(result.columns) == expected_cols

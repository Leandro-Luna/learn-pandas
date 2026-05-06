"""Tests for Module 6: Delta Tables."""

import pandas as pd
from pathlib import Path


DELTA_PATH = "student_output/module_06/sales_delta"


def test_ex01_write_delta():
    """Exercise 5.1: Delta table should exist after writing."""
    from ex01_write_delta import solve

    path = solve()
    delta_dir = Path(path)

    assert delta_dir.exists(), f"Delta table directory not found: {path}"
    assert (delta_dir / "_delta_log").exists(), "Missing _delta_log directory"

    # Verify we can read it
    from deltalake import DeltaTable

    dt = DeltaTable(path)
    df = dt.to_pandas()
    assert len(df) == 500, f"Expected 500 rows, got {len(df)}"


def test_ex02_read_delta():
    """Exercise 5.2: Read delta table back to pandas."""
    from ex02_read_delta import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert len(result) == 500, f"Expected 500 rows, got {len(result)}"
    expected_cols = {"order_id", "customer_id", "product_id", "quantity", "region", "order_date"}
    assert set(result.columns) == expected_cols


def test_ex03_delta_duckdb():
    """Exercise 5.3: Query delta table with DuckDB."""
    from ex03_delta_duckdb import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert len(result) > 0, "Result should not be empty"
    assert all(result["region"] == "North"), "All rows should be North region"


def test_ex04_append_delta():
    """Exercise 5.4: Append to delta table."""
    from ex04_append_delta import solve

    v_before, v_after, count = solve()

    assert v_after > v_before, f"Version should increase: {v_before} -> {v_after}"
    assert count > 500, f"Row count should be > 500 after append, got {count}"

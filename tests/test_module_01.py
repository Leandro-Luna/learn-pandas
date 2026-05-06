"""Tests for Module 1: Pandas Basics."""

import pandas as pd
import numpy as np


def test_ex03_dtypes():
    """Exercise 1.3: signup_date should be datetime64."""
    from ex03_dtypes import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert len(result) == 25, f"Expected 25 rows, got {len(result)}"
    assert "signup_date" in result.columns, "Missing signup_date column"
    assert np.issubdtype(
        result["signup_date"].dtype, np.datetime64
    ), f"signup_date should be datetime64, got {result['signup_date'].dtype}"
    assert list(result.columns) == [
        "customer_id", "name", "email", "country", "signup_date"
    ], f"Unexpected columns: {list(result.columns)}"


def test_ex05_missing_data():
    """Exercise 1.5: Clean nulls from sales_with_nulls.csv."""
    from ex05_missing_data import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    # Should have no nulls at all
    assert result.isnull().sum().sum() == 0, f"Found nulls:\n{result.isnull().sum()}"
    # Should have fewer rows than 500 (dropped null regions)
    assert len(result) < 500, f"Expected fewer than 500 rows (dropped null regions), got {len(result)}"
    assert len(result) == 485, f"Expected 485 rows (500 - 15 null regions), got {len(result)}"
    # quantity should have no NaN (filled with median)
    assert result["quantity"].isna().sum() == 0, "quantity should have no nulls after fillna"


def test_ex08_conditional():
    """Exercise 1.8: Conditional columns with pd.cut() and boolean."""
    from ex08_conditional import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert len(result) == 500, f"Expected 500 rows, got {len(result)}"

    expected_cols = ["order_id", "product_id", "name", "quantity", "price",
                     "line_total", "size_category", "high_value"]
    assert list(result.columns) == expected_cols, f"Unexpected columns: {list(result.columns)}"

    # Check size_category values
    valid_categories = {"small", "medium", "large"}
    actual_categories = set(result["size_category"].unique())
    assert actual_categories.issubset(valid_categories), f"Invalid categories: {actual_categories}"

    # Check line_total computation
    assert (result["line_total"] == result["quantity"] * result["price"]).all(), \
        "line_total should equal quantity * price"

    # Check high_value is boolean and consistent with line_total
    assert result["high_value"].dtype == bool, f"high_value should be bool, got {result['high_value'].dtype}"
    assert (result.loc[result["high_value"], "line_total"] > 100).all(), \
        "high_value=True rows should have line_total > 100"

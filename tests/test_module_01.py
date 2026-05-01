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

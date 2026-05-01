"""Tests for Module 2: Transforms & Aggregations."""

import pandas as pd


def test_ex04_ranking():
    """Exercise 2.4: Products ranked by total quantity sold."""
    from ex04_ranking import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert "product_id" in result.columns, "Missing product_id column"
    assert "name" in result.columns, "Missing name column"
    assert "total_quantity_sold" in result.columns, "Missing total_quantity_sold column"
    assert "rank" in result.columns, "Missing rank column"

    # Rank 1 should have the highest total_quantity_sold
    assert result.iloc[0]["rank"] == 1, "First row should have rank 1"
    assert (
        result.iloc[0]["total_quantity_sold"] >= result.iloc[1]["total_quantity_sold"]
    ), "Rank 1 should have highest total"

    # All products should be present
    assert len(result) == 30, f"Expected 30 products, got {len(result)}"

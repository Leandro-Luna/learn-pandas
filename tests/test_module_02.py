"""Tests for Module 2: Joins, Transforms & Aggregations."""

import pandas as pd


def test_ex04_anti_join():
    """Exercise 2.4: Find customers with zero orders."""
    from ex04_anti_join import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    expected_cols = ["customer_id", "name", "country"]
    assert list(result.columns) == expected_cols, f"Unexpected columns: {list(result.columns)}"

    # Verify these customers truly have no orders
    sales = pd.read_csv("data/raw/sales.csv")
    sales_customer_ids = set(sales["customer_id"].unique())
    for _, row in result.iterrows():
        assert row["customer_id"] not in sales_customer_ids, \
            f"Customer {row['customer_id']} has orders but appeared in anti-join result"


def test_ex07_apply_map():
    """Exercise 2.7: Apply and map custom functions."""
    from ex07_apply_map import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    assert len(result) == 30, f"Expected 30 products, got {len(result)}"

    expected_cols = ["product_id", "name", "category", "price", "price_tier", "display_name"]
    assert list(result.columns) == expected_cols, f"Unexpected columns: {list(result.columns)}"

    # Check price_tier values
    valid_tiers = {"budget", "mid-range", "premium"}
    assert set(result["price_tier"].unique()).issubset(valid_tiers), \
        f"Invalid tiers: {set(result['price_tier'].unique())}"

    # Check tier logic
    for _, row in result.iterrows():
        if row["price"] <= 10:
            assert row["price_tier"] == "budget", f"Price {row['price']} should be budget"
        elif row["price"] <= 50:
            assert row["price_tier"] == "mid-range", f"Price {row['price']} should be mid-range"
        else:
            assert row["price_tier"] == "premium", f"Price {row['price']} should be premium"

    # Check display_name format
    first = result.iloc[0]
    expected_display = f"{first['name']} (${first['price']:.2f})"
    assert first["display_name"] == expected_display, \
        f"Expected '{expected_display}', got '{first['display_name']}'"


def test_ex08_ranking():
    """Exercise 2.8: Products ranked by total quantity sold."""
    from ex08_ranking import solve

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

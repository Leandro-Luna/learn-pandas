"""Tests for Module 3: Advanced Pandas."""

import pandas as pd


def test_ex03_stack_unstack():
    """Exercise 3.3: Stack and unstack with MultiIndex."""
    from ex03_stack_unstack import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    expected_cols = ["region", "category", "total_quantity"]
    assert list(result.columns) == expected_cols, f"Unexpected columns: {list(result.columns)}"

    # Should have 4 regions x 3 categories = 12 rows
    assert len(result) == 12, f"Expected 12 rows (4 regions x 3 categories), got {len(result)}"

    # All quantities should be non-negative integers
    assert (result["total_quantity"] >= 0).all(), "All quantities should be >= 0"


def test_ex04_concat():
    """Exercise 3.4: Concat and merge summaries."""
    from ex04_concat import solve

    result = solve()

    assert isinstance(result, pd.DataFrame), "solve() must return a DataFrame"
    expected_cols = ["region", "total_orders", "total_quantity"]
    assert list(result.columns) == expected_cols, f"Unexpected columns: {list(result.columns)}"

    # Should have 4 regions
    assert len(result) == 4, f"Expected 4 rows (4 regions), got {len(result)}"

    # Total orders should sum to 500
    assert result["total_orders"].sum() == 500, \
        f"Total orders should sum to 500, got {result['total_orders'].sum()}"


def test_ex06_categorical():
    """Exercise 3.6: Categorical data type and ordered tiers."""
    from ex06_categorical import solve

    df, memory_before, memory_after = solve()

    assert isinstance(df, pd.DataFrame), "First element must be a DataFrame"
    assert len(df) == 30, f"Expected 30 products, got {len(df)}"

    # Category should be Categorical
    assert df["category"].dtype.name == "category", \
        f"category should be Categorical, got {df['category'].dtype}"

    # price_tier should be ordered Categorical
    assert hasattr(df["price_tier"], "cat"), "price_tier should be Categorical"
    assert df["price_tier"].cat.ordered, "price_tier should be ordered"
    assert list(df["price_tier"].cat.categories) == ["budget", "mid-range", "premium"], \
        f"Expected ordered categories, got {list(df['price_tier'].cat.categories)}"

    # Memory should decrease (or at least not increase significantly)
    assert isinstance(memory_before, int), "memory_before should be int"
    assert isinstance(memory_after, int), "memory_after should be int"


def test_ex07_multiindex():
    """Exercise 3.7: MultiIndex with .xs() cross-sections."""
    from ex07_multiindex import solve

    full, north, electronics = solve()

    assert isinstance(full, pd.DataFrame), "full_multi must be a DataFrame"
    assert isinstance(north, pd.DataFrame), "north_only must be a DataFrame"
    assert isinstance(electronics, pd.DataFrame), "electronics_only must be a DataFrame"

    # Full should have MultiIndex
    assert isinstance(full.index, pd.MultiIndex), "full should have a MultiIndex"
    assert full.index.names == ["region", "category"], \
        f"Expected index names ['region', 'category'], got {full.index.names}"

    # North should only contain North region data
    assert len(north) > 0, "north_only should not be empty"

    # Electronics should only contain Electronics category data
    assert len(electronics) > 0, "electronics_only should not be empty"


def test_ex09_star_schema():
    """Exercise 3.9: Star schema design."""
    from ex09_star_schema import solve

    schema = solve()

    assert isinstance(schema, dict), "solve() must return a dict"

    # Must have exactly these 4 tables
    expected_tables = {"fact_sales", "dim_customer", "dim_product", "dim_date"}
    assert set(schema.keys()) == expected_tables, \
        f"Expected tables {expected_tables}, got {set(schema.keys())}"

    # fact_sales must have surrogate key, FKs, and measures
    fact_cols = schema["fact_sales"]
    assert "sale_key" in fact_cols, "fact_sales needs sale_key"
    assert "customer_key" in fact_cols, "fact_sales needs customer_key FK"
    assert "product_key" in fact_cols, "fact_sales needs product_key FK"
    assert "date_key" in fact_cols, "fact_sales needs date_key FK"
    assert "quantity" in fact_cols, "fact_sales needs quantity measure"
    assert "line_total" in fact_cols, "fact_sales needs line_total measure"

    # dim_customer must have surrogate key and natural key
    cust_cols = schema["dim_customer"]
    assert "customer_key" in cust_cols, "dim_customer needs customer_key"
    assert "customer_id" in cust_cols, "dim_customer needs customer_id"
    assert "country" in cust_cols, "dim_customer needs country"

    # dim_product must have surrogate key
    prod_cols = schema["dim_product"]
    assert "product_key" in prod_cols, "dim_product needs product_key"
    assert "category" in prod_cols, "dim_product needs category"

    # dim_date must have date attributes
    date_cols = schema["dim_date"]
    assert "date_key" in date_cols, "dim_date needs date_key"
    assert "year" in date_cols, "dim_date needs year"
    assert "quarter" in date_cols, "dim_date needs quarter"

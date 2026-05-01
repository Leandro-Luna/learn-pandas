# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas", "duckdb", "pyarrow"]
# ///
"""Generate all expected output files for file-based exercise validation."""

import pandas as pd
import duckdb
from pathlib import Path

DATA_DIR = Path("data/raw")
EXPECTED_DIR = Path("data/expected")


def main() -> None:
    sales = pd.read_csv(DATA_DIR / "sales.csv")
    products = pd.read_csv(DATA_DIR / "products.csv")
    customers = pd.read_csv(DATA_DIR / "customers.csv")

    # ── Module 1 ──────────────────────────────────────────────
    mod1 = EXPECTED_DIR / "module_01"
    mod1.mkdir(parents=True, exist_ok=True)

    # 1.1: Filter quantity >= 3
    filtered = sales[sales["quantity"] >= 3]
    filtered.to_csv(mod1 / "ex01_filtered_sales.csv", index=False)
    print(f"1.1: {len(filtered)} rows")

    # 1.2: Select and sort
    selected = sales[["order_id", "product_id", "quantity"]].sort_values(
        "quantity", ascending=False
    )
    selected.to_csv(mod1 / "ex02_sorted_sales.csv", index=False)
    print(f"1.2: {len(selected)} rows")

    # 1.4: Price stats by category
    stats = (
        products.groupby("category")["price"]
        .agg(["count", "mean", "min", "max"])
        .reset_index()
    )
    stats.to_csv(mod1 / "ex04_price_stats.csv", index=False)
    print(f"1.4: {len(stats)} rows")

    # ── Module 2 ──────────────────────────────────────────────
    mod2 = EXPECTED_DIR / "module_02"
    mod2.mkdir(parents=True, exist_ok=True)

    # 2.1: Revenue by region
    merged = pd.merge(sales, products, on="product_id")
    merged["total_revenue"] = merged["quantity"] * merged["price"]
    revenue = (
        merged.groupby("region")["total_revenue"]
        .sum()
        .reset_index()
    )
    revenue.to_csv(mod2 / "ex01_revenue_by_region.csv", index=False)
    print(f"2.1: {len(revenue)} rows")

    # 2.2: Customer summary
    merged_c = pd.merge(sales, customers, on="customer_id")
    summary = (
        merged_c.groupby(["customer_id", "name"])
        .agg(order_count=("order_id", "count"), total_quantity=("quantity", "sum"))
        .reset_index()
        .sort_values("total_quantity", ascending=False)
    )
    summary.to_csv(mod2 / "ex02_customer_summary.csv", index=False)
    print(f"2.2: {len(summary)} rows")

    # 2.3: Pivot table
    sales_copy = sales.copy()
    sales_copy["month"] = pd.to_datetime(sales_copy["order_date"]).dt.month
    pivot = pd.pivot_table(
        sales_copy, index="region", columns="month", values="order_id", aggfunc="count"
    )
    pivot = pivot.fillna(0).astype(int).reset_index()
    pivot.to_csv(mod2 / "ex03_pivot_orders.csv", index=False)
    print(f"2.3: {len(pivot)} rows")

    # ── Module 3 ──────────────────────────────────────────────
    mod3 = EXPECTED_DIR / "module_03"
    mod3.mkdir(parents=True, exist_ok=True)

    # 3.1: Sales as parquet
    sales.to_parquet(mod3 / "ex01_sales.parquet", compression="snappy", index=False)
    print(f"3.1: parquet written")

    # 3.4: Region split (just North for validation)
    north = sales[sales["region"] == "North"]
    north.to_csv(mod3 / "ex04_region_north.csv", index=False)
    print(f"3.4: {len(north)} North rows")

    # ── Module 4 ──────────────────────────────────────────────
    mod4 = EXPECTED_DIR / "module_04"
    mod4.mkdir(parents=True, exist_ok=True)

    # 4.2: Category revenue via DuckDB
    result = duckdb.sql("""
        SELECT
            p.category,
            SUM(s.quantity * p.price) as total_revenue
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        GROUP BY p.category
        ORDER BY total_revenue DESC
    """).df()
    result.to_csv(mod4 / "ex02_category_revenue.csv", index=False)
    print(f"4.2: {len(result)} rows")

    # 4.4: Customer ranks via DuckDB
    ranks = duckdb.sql("""
        SELECT
            c.customer_id,
            c.name,
            COUNT(*) as order_count,
            ROW_NUMBER() OVER (ORDER BY COUNT(*) DESC) as rank
        FROM sales s
        JOIN customers c ON s.customer_id = c.customer_id
        GROUP BY c.customer_id, c.name
        ORDER BY rank
    """).df()
    ranks.to_csv(mod4 / "ex04_customer_ranks.csv", index=False)
    print(f"4.4: {len(ranks)} rows")

    print("\nAll expected outputs generated!")


if __name__ == "__main__":
    main()

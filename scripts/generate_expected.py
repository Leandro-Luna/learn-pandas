# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas", "duckdb", "pyarrow"]
# ///
"""Generate all expected output files for file-based exercise validation."""

import pandas as pd
import duckdb
import random
from pathlib import Path

DATA_DIR = Path("data/raw")
EXPECTED_DIR = Path("data/expected")


def main() -> None:
    sales = pd.read_csv(DATA_DIR / "sales.csv")
    products = pd.read_csv(DATA_DIR / "products.csv")
    customers = pd.read_csv(DATA_DIR / "customers.csv")

    # ── Module 1: Pandas Basics ───────────────────────────────────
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

    # 1.6: String operations
    cust = customers.copy()
    cust["name_lower"] = cust["name"].str.lower()
    cust["email_domain"] = cust["email"].str.split("@").str[1]
    cust["has_gmail"] = cust["email"].str.contains("gmail")
    string_ops = cust[["customer_id", "name", "name_lower", "email", "email_domain", "has_gmail"]]
    string_ops.to_csv(mod1 / "ex06_string_ops.csv", index=False)
    print(f"1.6: {len(string_ops)} rows")

    # 1.7: Date operations - Q1 filter
    s = sales.copy()
    s["order_date"] = pd.to_datetime(s["order_date"])
    s["year"] = s["order_date"].dt.year
    s["month"] = s["order_date"].dt.month
    s["day_of_week"] = s["order_date"].dt.dayofweek
    s["is_weekend"] = s["day_of_week"] >= 5
    q1 = s[s["month"].isin([1, 2, 3])]
    q1.to_csv(mod1 / "ex07_date_ops.csv", index=False)
    print(f"1.7: {len(q1)} rows")

    # 1.9: Frequency analysis
    order_counts = sales["region"].value_counts().reset_index()
    order_counts.columns = ["region", "order_count"]
    unique_cust = sales.groupby("region")["customer_id"].nunique().reset_index()
    unique_cust.columns = ["region", "unique_customers"]
    unique_prod = sales.groupby("region")["product_id"].nunique().reset_index()
    unique_prod.columns = ["region", "unique_products"]
    freq = order_counts.merge(unique_cust, on="region").merge(unique_prod, on="region")
    freq = freq.sort_values("order_count", ascending=False)
    freq.to_csv(mod1 / "ex09_frequency.csv", index=False)
    print(f"1.9: {len(freq)} rows")

    # 1.10: Mini pipeline
    pipeline = (
        pd.merge(sales, products, on="product_id")
        .query("category == 'Electronics' and quantity >= 2")
        .assign(revenue=lambda x: x["quantity"] * x["price"])
        .sort_values("revenue", ascending=False)
        .head(20)
        [["order_id", "order_date", "name", "quantity", "price", "revenue"]]
    )
    pipeline.to_csv(mod1 / "ex10_pipeline.csv", index=False)
    print(f"1.10: {len(pipeline)} rows")

    # ── Module 2: Joins, Transforms & Aggregations ────────────────
    mod2 = EXPECTED_DIR / "module_02"
    mod2.mkdir(parents=True, exist_ok=True)

    # 2.1: Revenue by region
    merged = pd.merge(sales, products, on="product_id")
    merged["total_revenue"] = merged["quantity"] * merged["price"]
    revenue = merged.groupby("region")["total_revenue"].sum().reset_index()
    revenue.to_csv(mod2 / "ex01_revenue_by_region.csv", index=False)
    print(f"2.1: {len(revenue)} rows")

    # 2.2: Left join - all customers
    merged_left = pd.merge(customers, sales, on="customer_id", how="left")
    left_result = merged_left.groupby(["customer_id", "name", "country"]).agg(
        order_count=("order_id", "count"),
        total_quantity=("quantity", "sum")
    ).reset_index()
    left_result["order_count"] = left_result["order_count"].astype(int)
    left_result["total_quantity"] = left_result["total_quantity"].fillna(0).astype(int)
    left_result = left_result.sort_values("customer_id")
    left_result.to_csv(mod2 / "ex02_left_join.csv", index=False)
    print(f"2.2: {len(left_result)} rows")

    # 2.3: Multi-key join
    m3 = pd.merge(sales, products, on="product_id")
    m3 = pd.merge(m3, customers, on="customer_id")
    m3["revenue"] = m3["quantity"] * m3["price"]
    multi_join = m3[["order_id"]].copy()
    multi_join["customer_name"] = m3["name_y"]
    multi_join["country"] = m3["country"]
    multi_join["product_name"] = m3["name_x"]
    multi_join["category"] = m3["category"]
    multi_join["quantity"] = m3["quantity"]
    multi_join["price"] = m3["price"]
    multi_join["revenue"] = m3["revenue"]
    multi_join = multi_join.sort_values("revenue", ascending=False)
    multi_join.to_csv(mod2 / "ex03_multi_join.csv", index=False)
    print(f"2.3: {len(multi_join)} rows")

    # 2.5: Customer summary
    merged_c = pd.merge(sales, customers, on="customer_id")
    summary = (
        merged_c.groupby(["customer_id", "name"])
        .agg(order_count=("order_id", "count"), total_quantity=("quantity", "sum"))
        .reset_index()
        .sort_values("total_quantity", ascending=False)
    )
    summary.to_csv(mod2 / "ex05_customer_summary.csv", index=False)
    print(f"2.5: {len(summary)} rows")

    # 2.6: Multi-agg by category
    mg = pd.merge(sales, products, on="product_id")
    mg["revenue"] = mg["quantity"] * mg["price"]
    multi_agg = mg.groupby("category").agg(
        total_orders=("order_id", "count"),
        total_quantity=("quantity", "sum"),
        total_revenue=("revenue", "sum"),
        avg_revenue=("revenue", "mean"),
        max_single_order=("revenue", "max"),
    ).reset_index()
    multi_agg["avg_revenue"] = multi_agg["avg_revenue"].round(2)
    multi_agg["max_single_order"] = multi_agg["max_single_order"].round(2)
    multi_agg = multi_agg.sort_values("total_revenue", ascending=False)
    multi_agg.to_csv(mod2 / "ex06_multi_agg.csv", index=False)
    print(f"2.6: {len(multi_agg)} rows")

    # 2.9: Monthly aggregation
    mg2 = pd.merge(sales, products, on="product_id")
    mg2["revenue"] = mg2["quantity"] * mg2["price"]
    mg2["order_date"] = pd.to_datetime(mg2["order_date"])
    mg2["year_month"] = mg2["order_date"].dt.strftime("%Y-%m")
    monthly = mg2.groupby("year_month").agg(
        monthly_orders=("order_id", "count"),
        monthly_revenue=("revenue", "sum"),
    ).reset_index().sort_values("year_month")
    monthly["cumulative_revenue"] = monthly["monthly_revenue"].cumsum()
    monthly["monthly_revenue"] = monthly["monthly_revenue"].round(2)
    monthly["cumulative_revenue"] = monthly["cumulative_revenue"].round(2)
    monthly.to_csv(mod2 / "ex09_monthly.csv", index=False)
    print(f"2.9: {len(monthly)} rows")

    # 2.10: Crosstab
    ct_merged = pd.merge(sales, products, on="product_id")
    ct = pd.crosstab(ct_merged["region"], ct_merged["category"])
    ct["total"] = ct.sum(axis=1)
    ct = ct.sort_values("total", ascending=False).reset_index()
    ct.to_csv(mod2 / "ex10_crosstab.csv", index=False)
    print(f"2.10: {len(ct)} rows")

    # ── Module 3: Advanced Pandas ─────────────────────────────────
    mod3 = EXPECTED_DIR / "module_03"
    mod3.mkdir(parents=True, exist_ok=True)

    # 3.1: Pivot table (moved from old 2.3)
    sales_copy = sales.copy()
    sales_copy["month"] = pd.to_datetime(sales_copy["order_date"]).dt.month
    pivot = pd.pivot_table(
        sales_copy, index="region", columns="month", values="order_id", aggfunc="count"
    )
    pivot = pivot.fillna(0).astype(int).reset_index()
    pivot.to_csv(mod3 / "ex01_pivot_orders.csv", index=False)
    print(f"3.1: {len(pivot)} rows")

    # 3.2: Melt
    wide = pd.read_csv(DATA_DIR / "monthly_sales_wide.csv")
    melted = pd.melt(wide, id_vars=["category"], var_name="month", value_name="total_quantity")
    melted["month"] = melted["month"].str.replace("month_", "").astype(int)
    melted = melted.sort_values(["category", "month"]).reset_index(drop=True)
    melted.to_csv(mod3 / "ex02_melted.csv", index=False)
    print(f"3.2: {len(melted)} rows")

    # 3.5: Window functions
    wm = pd.merge(sales, products, on="product_id")
    wm["revenue"] = wm["quantity"] * wm["price"]
    daily = wm.groupby("order_date")["revenue"].sum().reset_index()
    daily.columns = ["order_date", "daily_revenue"]
    daily = daily.sort_values("order_date")
    daily["cumulative_revenue"] = daily["daily_revenue"].cumsum()
    daily["rolling_7day_avg"] = daily["daily_revenue"].rolling(7).mean().round(2)
    daily.to_csv(mod3 / "ex05_window.csv", index=False)
    print(f"3.5: {len(daily)} rows")

    # 3.8: Explode tags
    tags_df = pd.read_csv(DATA_DIR / "order_tags.csv")
    tags_df["tags"] = tags_df["tags"].str.split(",")
    exploded = tags_df.explode("tags")
    tag_counts = exploded.groupby("tags")["order_id"].count().reset_index()
    tag_counts.columns = ["tag", "order_count"]
    tag_counts = tag_counts.sort_values("order_count", ascending=False)
    tag_counts.to_csv(mod3 / "ex08_exploded_tags.csv", index=False)
    print(f"3.8: {len(tag_counts)} rows")

    # 3.10: Dimension tables
    dim_customer = customers[["customer_id", "name", "email", "country"]].copy()
    dim_customer.insert(0, "customer_key", range(1, len(dim_customer) + 1))
    dim_customer.to_csv(mod3 / "ex10_dim_customer.csv", index=False)
    print(f"3.10 dim_customer: {len(dim_customer)} rows")

    dim_product = products[["product_id", "name", "category", "price"]].copy()
    dim_product.insert(0, "product_key", range(1, len(dim_product) + 1))
    dim_product.to_csv(mod3 / "ex10_dim_product.csv", index=False)
    print(f"3.10 dim_product: {len(dim_product)} rows")

    dates = pd.to_datetime(sales["order_date"]).drop_duplicates().sort_values()
    dim_date = pd.DataFrame({
        "full_date": dates.dt.strftime("%Y-%m-%d"),
        "year": dates.dt.year,
        "month": dates.dt.month,
        "day": dates.dt.day,
        "day_of_week": dates.dt.dayofweek,
        "quarter": dates.dt.quarter,
        "is_weekend": dates.dt.dayofweek >= 5,
    }).reset_index(drop=True)
    dim_date.insert(0, "date_key", range(1, len(dim_date) + 1))
    dim_date.to_csv(mod3 / "ex10_dim_date.csv", index=False)
    print(f"3.10 dim_date: {len(dim_date)} rows")

    # 3.11: Fact table
    df = pd.merge(sales, products[["product_id", "price"]], on="product_id")
    df = df.rename(columns={"price": "unit_price"})
    df = pd.merge(df, dim_customer[["customer_key", "customer_id"]], on="customer_id")
    df = pd.merge(df, dim_product[["product_key", "product_id"]], on="product_id")
    df = pd.merge(df, dim_date[["date_key", "full_date"]],
                  left_on="order_date", right_on="full_date")
    df["line_total"] = df["quantity"] * df["unit_price"]
    df = df.reset_index(drop=True)
    df.insert(0, "sale_key", range(1, len(df) + 1))
    fact = df[["sale_key", "order_id", "customer_key", "product_key",
               "date_key", "quantity", "unit_price", "line_total"]]
    fact.to_csv(mod3 / "ex11_fact_sales.csv", index=False)
    print(f"3.11: {len(fact)} rows")

    # 3.12: Star schema query
    fq = pd.merge(fact, dim_customer[["customer_key", "country"]], on="customer_key")
    fq = pd.merge(fq, dim_date[["date_key", "quarter"]], on="date_key")
    star_result = fq.groupby(["country", "quarter"])["line_total"].sum().reset_index()
    star_result.columns = ["country", "quarter", "total_revenue"]
    star_result["total_revenue"] = star_result["total_revenue"].round(2)
    star_result = star_result.sort_values(["country", "quarter"])
    star_result.to_csv(mod3 / "ex12_star_query.csv", index=False)
    print(f"3.12: {len(star_result)} rows")

    # ── Module 4: I/O & File Formats ──────────────────────────────
    mod4 = EXPECTED_DIR / "module_04"
    mod4.mkdir(parents=True, exist_ok=True)

    sales.to_parquet(mod4 / "ex01_sales.parquet", compression="snappy", index=False)
    print(f"4.1: parquet written")

    north = sales[sales["region"] == "North"]
    north.to_csv(mod4 / "ex04_region_north.csv", index=False)
    print(f"4.4: {len(north)} North rows")

    # ── Module 5: DuckDB ──────────────────────────────────────────
    mod5 = EXPECTED_DIR / "module_05"
    mod5.mkdir(parents=True, exist_ok=True)

    result = duckdb.sql("""
        SELECT p.category, SUM(s.quantity * p.price) as total_revenue
        FROM sales s JOIN products p ON s.product_id = p.product_id
        GROUP BY p.category ORDER BY total_revenue DESC
    """).df()
    result.to_csv(mod5 / "ex02_category_revenue.csv", index=False)
    print(f"5.2: {len(result)} rows")

    ranks = duckdb.sql("""
        SELECT c.customer_id, c.name, COUNT(*) as order_count,
               ROW_NUMBER() OVER (ORDER BY COUNT(*) DESC) as rank
        FROM sales s JOIN customers c ON s.customer_id = c.customer_id
        GROUP BY c.customer_id, c.name ORDER BY rank
    """).df()
    ranks.to_csv(mod5 / "ex04_customer_ranks.csv", index=False)
    print(f"5.4: {len(ranks)} rows")

    print("\nAll expected outputs generated!")


if __name__ == "__main__":
    main()

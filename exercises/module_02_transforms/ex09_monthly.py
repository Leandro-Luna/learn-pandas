"""
Exercise 2.9: Date-Based Aggregation
=======================================
1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge on product_id and compute revenue = quantity * price
3. Convert order_date to datetime and extract year_month as "YYYY-MM" string
4. Compute monthly totals:
   - monthly_orders: count of orders per month
   - monthly_revenue: sum of revenue per month
5. Add a cumulative_revenue column (running total of monthly_revenue)
6. Sort by year_month ascending

Save to student_output/module_02/ex09_monthly.csv
Expected columns: year_month, monthly_orders, monthly_revenue, cumulative_revenue
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read and merge
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # df = pd.merge(sales, products, on="product_id")
    # df["revenue"] = df["quantity"] * df["price"]

    # TODO: Extract year_month
    # df["order_date"] = pd.to_datetime(df["order_date"])
    # df["year_month"] = df["order_date"].dt.strftime("%Y-%m")

    # TODO: Monthly aggregation
    # monthly = df.groupby("year_month").agg(
    #     monthly_orders=("order_id", "count"),
    #     monthly_revenue=("revenue", "sum"),
    # ).reset_index()

    # TODO: Add cumulative revenue
    # monthly = monthly.sort_values("year_month")
    # monthly["cumulative_revenue"] = monthly["monthly_revenue"].cumsum()

    # TODO: Round revenue columns to 2 decimal places
    # monthly["monthly_revenue"] = monthly["monthly_revenue"].round(2)
    # monthly["cumulative_revenue"] = monthly["cumulative_revenue"].round(2)

    # TODO: Save
    output_path = Path("student_output/module_02/ex09_monthly.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # monthly.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

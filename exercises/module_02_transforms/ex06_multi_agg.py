"""
Exercise 2.6: GroupBy with Multiple Aggregations
===================================================
1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge on product_id
3. Compute revenue = quantity * price
4. Group by category and compute ALL of these in one .agg() call:
   - total_orders: count of order_id
   - total_quantity: sum of quantity
   - total_revenue: sum of revenue
   - avg_revenue: mean of revenue
   - max_single_order: max of revenue
5. Round avg_revenue and max_single_order to 2 decimal places
6. Sort by total_revenue descending

Save to student_output/module_02/ex06_multi_agg.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read and merge
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # df = pd.merge(sales, products, on="product_id")
    # df["revenue"] = df["quantity"] * df["price"]

    # TODO: GroupBy with multiple named aggregations
    # result = df.groupby("category").agg(
    #     total_orders=("order_id", "count"),
    #     total_quantity=("quantity", "sum"),
    #     total_revenue=("revenue", "sum"),
    #     avg_revenue=("revenue", "mean"),
    #     max_single_order=("revenue", "max"),
    # ).reset_index()

    # TODO: Round and sort
    # result["avg_revenue"] = result["avg_revenue"].round(2)
    # result["max_single_order"] = result["max_single_order"].round(2)
    # result = result.sort_values("total_revenue", ascending=False)

    # TODO: Save
    output_path = Path("student_output/module_02/ex06_multi_agg.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

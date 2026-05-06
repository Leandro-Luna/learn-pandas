"""
Exercise 1.9: Value Counts and Frequency Analysis
====================================================
Read data/raw/sales.csv:

1. Compute the number of orders per region using value_counts()
2. Compute the number of unique customers per region
3. Compute the number of unique products per region
4. Combine into a single DataFrame with columns:
   region, order_count, unique_customers, unique_products
5. Sort by order_count descending

Save to student_output/module_01/ex09_frequency.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read sales CSV
    # df = pd.read_csv("data/raw/sales.csv")

    # TODO: Order count per region
    # order_counts = df["region"].value_counts().reset_index()
    # order_counts.columns = ["region", "order_count"]

    # TODO: Unique customers per region
    # unique_cust = df.groupby("region")["customer_id"].nunique().reset_index()
    # unique_cust.columns = ["region", "unique_customers"]

    # TODO: Unique products per region
    # unique_prod = df.groupby("region")["product_id"].nunique().reset_index()
    # unique_prod.columns = ["region", "unique_products"]

    # TODO: Merge all three together on region
    # result = order_counts.merge(unique_cust, on="region").merge(unique_prod, on="region")
    # result = result.sort_values("order_count", ascending=False)

    # TODO: Save the result
    output_path = Path("student_output/module_01/ex09_frequency.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

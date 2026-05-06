"""
Exercise 1.10: Mini Pipeline (Combining Basics)
=================================================
Build a mini data pipeline that chains multiple operations:

1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge on product_id
3. Filter: only Electronics category, quantity >= 2
4. Add a column 'revenue' = quantity * price
5. Sort by revenue descending
6. Keep only the top 20 rows
7. Select columns: order_id, order_date, name, quantity, price, revenue
8. Save the result

Save to student_output/module_01/ex10_pipeline.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read both CSV files
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")

    # TODO: Chain the operations (you can do this step by step or in one chain)
    # result = (
    #     pd.merge(sales, products, on="product_id")
    #     .query("category == 'Electronics' and quantity >= 2")
    #     .assign(revenue=lambda x: x["quantity"] * x["price"])
    #     .sort_values("revenue", ascending=False)
    #     .head(20)
    #     [["order_id", "order_date", "name", "quantity", "price", "revenue"]]
    # )

    # TODO: Save the result
    output_path = Path("student_output/module_01/ex10_pipeline.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

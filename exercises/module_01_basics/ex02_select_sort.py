"""
Exercise 1.2: Select and Sort
==============================
Read data/raw/sales.csv, select only the columns: order_id, product_id, quantity.
Sort by quantity in descending order.
Save to student_output/module_01/ex02_sorted_sales.csv

Expected output columns: order_id, product_id, quantity
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read the sales CSV file
    # df = pd.read_csv(...)

    # TODO: Select only order_id, product_id, quantity columns
    # selected = ...

    # TODO: Sort by quantity descending
    # sorted_df = ...

    # TODO: Save the result
    output_path = Path("student_output/module_01/ex02_sorted_sales.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # sorted_df.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

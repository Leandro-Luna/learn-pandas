"""
Exercise 1.1: Load and Filter Sales
====================================
Read data/raw/sales.csv and filter rows where quantity >= 3.
Save the result to student_output/module_01/ex01_filtered_sales.csv

Expected output columns: order_id, customer_id, product_id, quantity, region, order_date
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read the sales CSV file
    # df = pd.read_csv(...)

    # TODO: Filter rows where quantity >= 3
    # filtered = ...

    # TODO: Save the result (don't include the index)
    output_path = Path("student_output/module_01/ex01_filtered_sales.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # filtered.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

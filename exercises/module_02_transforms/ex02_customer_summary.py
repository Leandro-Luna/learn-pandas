"""
Exercise 2.2: Customer Order Summary
======================================
1. Read data/raw/sales.csv and data/raw/customers.csv
2. Merge on customer_id
3. For each customer, compute:
   - order_count: number of orders
   - total_quantity: sum of quantity
4. Sort by total_quantity descending
5. Save to student_output/module_02/ex02_customer_summary.csv

Expected output columns: customer_id, name, order_count, total_quantity
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read both CSV files

    # TODO: Merge on customer_id

    # TODO: Group by customer_id and name, aggregate

    # TODO: Sort by total_quantity descending

    # TODO: Save the result
    output_path = Path("student_output/module_02/ex02_customer_summary.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    pass


if __name__ == "__main__":
    solve()

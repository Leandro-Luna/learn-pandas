"""
Exercise 2.3: Pivot Table
===========================
1. Read data/raw/sales.csv
2. Extract the month from order_date (as integer 1-12)
3. Create a pivot table:
   - rows: region
   - columns: month
   - values: count of orders (order_id)
4. Fill NaN with 0 and convert to int
5. Save to student_output/module_02/ex03_pivot_orders.csv

The output should have columns: region, 1, 2, 3, ..., 12
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read sales CSV

    # TODO: Extract month from order_date
    # df["month"] = pd.to_datetime(df["order_date"]).dt.month

    # TODO: Create pivot table
    # pivot = pd.pivot_table(...)

    # TODO: Reset index, fill NaN, convert to int

    # TODO: Save the result
    output_path = Path("student_output/module_02/ex03_pivot_orders.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    pass


if __name__ == "__main__":
    solve()

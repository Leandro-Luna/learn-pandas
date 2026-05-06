"""
Exercise 1.7: Date Operations
================================
Read data/raw/sales.csv and perform date operations:

1. Convert order_date to datetime
2. Extract: year, month, day_of_week (Monday=0, Sunday=6)
3. Create a column 'is_weekend' (True if Saturday or Sunday)
4. Filter to only Q1 orders (January, February, March)
5. Save the Q1 filtered result with columns:
   order_id, customer_id, product_id, quantity, region, order_date,
   year, month, day_of_week, is_weekend

Save to student_output/module_01/ex07_date_ops.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read sales CSV
    # df = pd.read_csv("data/raw/sales.csv")

    # TODO: Convert order_date to datetime
    # df["order_date"] = pd.to_datetime(df["order_date"])

    # TODO: Extract year, month, day_of_week
    # df["year"] = df["order_date"].dt.year
    # df["month"] = df["order_date"].dt.month
    # df["day_of_week"] = df["order_date"].dt.dayofweek

    # TODO: Create is_weekend column
    # df["is_weekend"] = df["day_of_week"] >= 5

    # TODO: Filter to Q1 (months 1, 2, 3)
    # q1 = df[df["month"].isin([1, 2, 3])]

    # TODO: Save the result
    output_path = Path("student_output/module_01/ex07_date_ops.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # q1.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

"""
Exercise 3.3: Schema Enforcement
==================================
1. Read data/raw/sales.csv with explicit dtypes:
   - order_id: int64
   - customer_id: int64
   - product_id: int64
   - quantity: int64
   - region: str (object)
   - order_date: str (object)
2. Validate that no key columns (order_id, customer_id, product_id) have null values
3. Return a tuple: (DataFrame, has_nulls: bool)

This exercise is pytest validated.
"""

import pandas as pd


def solve() -> tuple[pd.DataFrame, bool]:
    # TODO: Define dtype dict
    # dtypes = {...}

    # TODO: Read CSV with explicit dtypes
    # df = pd.read_csv(..., dtype=dtypes)

    # TODO: Check for nulls in key columns
    # key_cols = ["order_id", "customer_id", "product_id"]
    # has_nulls = df[key_cols].isnull().any().any()

    # TODO: Return the tuple
    return pd.DataFrame(), True  # Replace this


if __name__ == "__main__":
    df, has_nulls = solve()
    print(f"Dtypes:\n{df.dtypes}")
    print(f"\nHas nulls in key columns: {has_nulls}")

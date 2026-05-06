"""
Exercise 3.7: MultiIndex Operations
======================================
A MultiIndex (hierarchical index) lets you work with data at multiple levels.

1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge on product_id
3. Set a MultiIndex on (region, category) using .set_index()
4. Use .xs() (cross-section) to select all rows for region="North"
5. Use .xs() to select all rows for category="Electronics" at level 1
6. Return a tuple of 3 DataFrames:
   - full_multi: the full DataFrame with MultiIndex set
   - north_only: cross-section for North region
   - electronics_only: cross-section for Electronics category

This exercise is pytest validated.
"""

import pandas as pd


def solve() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    # TODO: Read and merge
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # df = pd.merge(sales, products, on="product_id")

    # TODO: Set MultiIndex
    # full_multi = df.set_index(["region", "category"])

    # TODO: Cross-section for North
    # north_only = full_multi.xs("North", level="region")

    # TODO: Cross-section for Electronics
    # electronics_only = full_multi.xs("Electronics", level="category")

    # TODO: Return all three
    return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()  # Replace this


if __name__ == "__main__":
    full, north, electronics = solve()
    print(f"Full MultiIndex shape: {full.shape}")
    print(f"North only shape: {north.shape}")
    print(f"Electronics only shape: {electronics.shape}")

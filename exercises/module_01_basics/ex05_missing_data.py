"""
Exercise 1.5: Handling Missing Data
=====================================
Read data/raw/sales_with_nulls.csv (this file has intentional null values).

1. Count how many nulls exist in each column
2. Fill null quantities with the median quantity
3. Drop rows where region is null
4. Return the cleaned DataFrame (pytest validated)

Expected: DataFrame with no nulls, fewer rows than original (dropped null regions).
"""

import pandas as pd


def solve() -> pd.DataFrame:
    # TODO: Read the CSV with nulls
    # df = pd.read_csv("data/raw/sales_with_nulls.csv")

    # TODO: Fill null quantities with the median
    # median_qty = df["quantity"].median()
    # df["quantity"] = df["quantity"].fillna(median_qty)

    # TODO: Drop rows where region is null
    # df = df.dropna(subset=["region"])

    # TODO: Return the cleaned DataFrame
    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(f"Shape: {result.shape}")
    print(f"Nulls per column:\n{result.isnull().sum()}")

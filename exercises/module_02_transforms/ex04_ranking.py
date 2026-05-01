"""
Exercise 2.4: Ranking Products
================================
1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge on product_id
3. Compute total_quantity_sold per product (sum of quantity)
4. Add a rank column (1 = most sold, using method='min')
5. Sort by rank ascending
6. Return the DataFrame (pytest validated)

Expected output columns: product_id, name, total_quantity_sold, rank
"""

import pandas as pd


def solve() -> pd.DataFrame:
    # TODO: Read both CSV files

    # TODO: Merge on product_id

    # TODO: Group by product_id and name, sum quantity

    # TODO: Add rank column (rank 1 = highest total_quantity_sold)
    # Use method='min' and ascending=False

    # TODO: Sort by rank ascending and return

    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.head(10))

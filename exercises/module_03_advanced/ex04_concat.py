"""
Exercise 3.4: Concat and Append
==================================
pd.concat() combines DataFrames vertically (stacking rows) or horizontally (adding columns).

1. Read data/raw/sales.csv
2. Split into two DataFrames:
   - first_half: first 250 rows
   - second_half: remaining rows
3. Use pd.concat() to combine them back together vertically
4. Verify the result has 500 rows (same as original)
5. Now create a "summary" DataFrame with one row per region:
   region, total_orders (count)
6. Create another summary: region, total_quantity (sum)
7. Use pd.concat() with axis=1 to combine them horizontally
   (or use merge - both are valid approaches)
8. Return the combined summary (pytest validated)

Expected columns: region, total_orders, total_quantity
"""

import pandas as pd


def solve() -> pd.DataFrame:
    # TODO: Read sales
    # df = pd.read_csv("data/raw/sales.csv")

    # TODO: Split and concat vertically
    # first_half = df.iloc[:250]
    # second_half = df.iloc[250:]
    # combined = pd.concat([first_half, second_half], ignore_index=True)
    # assert len(combined) == 500

    # TODO: Create two summary DataFrames
    # orders_by_region = df.groupby("region")["order_id"].count().reset_index()
    # orders_by_region.columns = ["region", "total_orders"]
    #
    # qty_by_region = df.groupby("region")["quantity"].sum().reset_index()
    # qty_by_region.columns = ["region", "total_quantity"]

    # TODO: Combine horizontally
    # result = pd.merge(orders_by_region, qty_by_region, on="region")

    # TODO: Return
    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result)

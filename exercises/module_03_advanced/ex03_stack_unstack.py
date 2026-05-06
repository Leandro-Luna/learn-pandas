"""
Exercise 3.3: Stack and Unstack
==================================
MultiIndex operations: stack converts columns to rows, unstack does the reverse.

1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge on product_id
3. Create a pivot table: index=region, columns=category, values=sum of quantity
4. Use .stack() to convert the pivoted columns back to rows
   This creates a Series with a MultiIndex (region, category)
5. Convert back to a DataFrame with reset_index()
6. Name the value column 'total_quantity'
7. Return the DataFrame (pytest validated)

Expected columns: region, category, total_quantity
"""

import pandas as pd


def solve() -> pd.DataFrame:
    # TODO: Read and merge
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # df = pd.merge(sales, products, on="product_id")

    # TODO: Create pivot table
    # pivot = pd.pivot_table(df, index="region", columns="category",
    #                        values="quantity", aggfunc="sum", fill_value=0)

    # TODO: Stack to convert columns to rows
    # stacked = pivot.stack()

    # TODO: Convert to DataFrame and name the column
    # result = stacked.reset_index()
    # result.columns = ["region", "category", "total_quantity"]

    # TODO: Return
    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result)

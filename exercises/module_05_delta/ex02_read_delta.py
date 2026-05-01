"""
Exercise 5.2: Read a Delta Table
===================================
1. Make sure you completed exercise 5.1 first
2. Read the Delta table from student_output/module_05/sales_delta/
3. Convert it to a pandas DataFrame
4. Return the DataFrame (pytest validated)

Hint: deltalake.DeltaTable(path).to_pandas()
"""

import pandas as pd


def solve() -> pd.DataFrame:
    delta_path = "student_output/module_05/sales_delta"

    # TODO: Read the Delta table
    # from deltalake import DeltaTable
    # dt = DeltaTable(delta_path)

    # TODO: Convert to pandas
    # df = dt.to_pandas()

    # TODO: Return the DataFrame
    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.head())
    print(f"\nShape: {result.shape}")

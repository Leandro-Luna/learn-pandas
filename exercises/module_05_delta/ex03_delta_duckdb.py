"""
Exercise 5.3: Delta Table with DuckDB
========================================
1. Make sure you completed exercise 5.1 first
2. Use DuckDB to query the Delta table at student_output/module_05/sales_delta/
3. Select all rows where region = 'North'
4. Return the result as a pandas DataFrame (pytest validated)

Hint: Install and load the delta extension, then use delta_scan()
"""

import pandas as pd
import duckdb


def solve() -> pd.DataFrame:
    delta_path = "student_output/module_05/sales_delta"

    # TODO: Install and load the DuckDB delta extension
    # duckdb.sql("INSTALL delta; LOAD delta;")

    # TODO: Query the delta table filtering for North region
    # result = duckdb.sql(f"""
    #     SELECT * FROM delta_scan('{delta_path}')
    #     WHERE region = 'North'
    # """).df()

    # TODO: Return the result
    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.head())
    print(f"\nRows: {len(result)}")

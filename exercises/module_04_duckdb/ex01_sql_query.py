"""
Exercise 4.1: SQL on DataFrames
=================================
1. Read data/raw/sales.csv into a pandas DataFrame
2. Use DuckDB to query it with SQL: select all rows where quantity > 2
3. Return the result as a pandas DataFrame (pytest validated)
"""

import pandas as pd
import duckdb


def solve() -> pd.DataFrame:
    # TODO: Read the sales CSV into a DataFrame named 'sales'
    # sales = pd.read_csv(...)

    # TODO: Use duckdb.sql() to query the DataFrame
    # DuckDB can reference local variables by name in SQL
    # result = duckdb.sql("SELECT * FROM sales WHERE quantity > 2").df()

    # TODO: Return the result
    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.head(10))
    print(f"\nRows: {len(result)}")

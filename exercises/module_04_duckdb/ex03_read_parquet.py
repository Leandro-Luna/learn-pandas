"""
Exercise 4.3: Read Parquet with DuckDB
========================================
1. First, make sure you completed exercise 3.1 (creates the parquet file)
2. Use DuckDB to read student_output/module_03/ex01_sales.parquet directly
   (no pandas read_parquet — use DuckDB's SQL to read the file)
3. Return the result as a pandas DataFrame (pytest validated)

If the parquet file doesn't exist, run exercise 3.1 first!
"""

import pandas as pd
import duckdb


def solve() -> pd.DataFrame:
    parquet_path = "student_output/module_03/ex01_sales.parquet"

    # TODO: Use DuckDB to read the parquet file directly with SQL
    # result = duckdb.sql(f"SELECT * FROM '{parquet_path}'").df()

    # TODO: Return the result
    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.head())
    print(f"\nShape: {result.shape}")

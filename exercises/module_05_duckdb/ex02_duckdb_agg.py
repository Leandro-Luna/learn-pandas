"""
Exercise 5.2: DuckDB Aggregations
====================================
1. Read data/raw/sales.csv and data/raw/products.csv
2. Use DuckDB SQL to join them and compute revenue per category
3. Revenue = quantity * price
4. Group by category, sum revenue as total_revenue
5. Sort by total_revenue descending
6. Save to student_output/module_05/ex02_category_revenue.csv

Expected output columns: category, total_revenue
"""

import pandas as pd
import duckdb
from pathlib import Path


def solve() -> None:
    # TODO: Read both CSV files into DataFrames
    # sales = pd.read_csv(...)
    # products = pd.read_csv(...)

    # TODO: Use DuckDB SQL to join, compute revenue, and aggregate
    # result = duckdb.sql('''
    #     SELECT ...
    #     FROM sales s
    #     JOIN products p ON s.product_id = p.product_id
    #     GROUP BY ...
    #     ORDER BY ...
    # ''').df()

    # TODO: Save the result
    output_path = Path("student_output/module_05/ex02_category_revenue.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

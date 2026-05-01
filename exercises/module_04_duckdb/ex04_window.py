"""
Exercise 4.4: DuckDB Window Functions
=======================================
1. Read data/raw/sales.csv and data/raw/customers.csv
2. Use DuckDB SQL with a window function to rank customers by their order count
3. Use ROW_NUMBER() OVER (ORDER BY order_count DESC) as rank
4. Include columns: customer_id, name, order_count, rank
5. Save to student_output/module_04/ex04_customer_ranks.csv

Expected output columns: customer_id, name, order_count, rank
"""

import pandas as pd
import duckdb
from pathlib import Path


def solve() -> None:
    # TODO: Read both CSV files
    # sales = pd.read_csv(...)
    # customers = pd.read_csv(...)

    # TODO: Use DuckDB SQL with window function
    # result = duckdb.sql('''
    #     SELECT
    #         c.customer_id,
    #         c.name,
    #         COUNT(*) as order_count,
    #         ROW_NUMBER() OVER (ORDER BY COUNT(*) DESC) as rank
    #     FROM sales s
    #     JOIN customers c ON s.customer_id = c.customer_id
    #     GROUP BY c.customer_id, c.name
    #     ORDER BY rank
    # ''').df()

    # TODO: Save the result
    output_path = Path("student_output/module_04/ex04_customer_ranks.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

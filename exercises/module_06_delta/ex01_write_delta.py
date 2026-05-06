"""
Exercise 6.1: Write a Delta Table
====================================
1. Read data/raw/sales.csv
2. Convert it to a PyArrow table
3. Write it as a Delta table to student_output/module_06/sales_delta/
4. Return the path as a string (pytest validated)

Hint: deltalake.write_deltalake(path, table)
"""

import pandas as pd
import pyarrow as pa
from pathlib import Path


def solve() -> str:
    delta_path = "student_output/module_06/sales_delta"

    # TODO: Read the sales CSV
    # df = pd.read_csv(...)

    # TODO: Convert to PyArrow table
    # table = pa.Table.from_pandas(df)

    # TODO: Write as Delta table
    # from deltalake import write_deltalake
    # Path(delta_path).parent.mkdir(parents=True, exist_ok=True)
    # write_deltalake(delta_path, table)

    # TODO: Return the path
    return delta_path


if __name__ == "__main__":
    path = solve()
    print(f"Delta table written to: {path}")

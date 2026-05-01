"""
Exercise 3.1: CSV to Parquet
==============================
1. Read data/raw/sales.csv
2. Write it as a parquet file with snappy compression
3. Save to student_output/module_03/ex01_sales.parquet
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read the sales CSV
    # df = pd.read_csv(...)

    # TODO: Write as parquet with snappy compression
    output_path = Path("student_output/module_03/ex01_sales.parquet")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # df.to_parquet(output_path, compression="snappy", index=False)

    pass


if __name__ == "__main__":
    solve()

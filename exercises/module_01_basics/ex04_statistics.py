"""
Exercise 1.4: Basic Statistics
================================
Read data/raw/products.csv and compute statistics per category:
- count of products
- mean price
- min price
- max price

Save to student_output/module_01/ex04_price_stats.csv

Expected output columns: category, count, mean, min, max
(The category column should be the index reset as a column)
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read the products CSV file
    # df = pd.read_csv(...)

    # TODO: Group by category and compute count, mean, min, max of price
    # stats = df.groupby("category")["price"].agg(["count", "mean", "min", "max"])

    # TODO: Reset index so category becomes a column
    # stats = stats.reset_index()

    # TODO: Save the result
    output_path = Path("student_output/module_01/ex04_price_stats.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # stats.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

"""
Exercise 2.1: GroupBy Revenue
==============================
1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge them on product_id
3. Compute total_revenue = quantity * price
4. Group by region and sum total_revenue
5. Save to student_output/module_02/ex01_revenue_by_region.csv

Expected output columns: region, total_revenue
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read both CSV files
    # sales = pd.read_csv(...)
    # products = pd.read_csv(...)

    # TODO: Merge on product_id
    # merged = pd.merge(...)

    # TODO: Compute total_revenue
    # merged["total_revenue"] = ...

    # TODO: Group by region and sum
    # result = ...

    # TODO: Save the result
    output_path = Path("student_output/module_02/ex01_revenue_by_region.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

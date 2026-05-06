"""
Exercise 2.10: Cross-Tab Analysis
====================================
1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge on product_id
3. Create a cross-tabulation using pd.crosstab():
   - rows: region
   - columns: category
   - values: count of orders
4. Add a 'total' column with the row sums
5. Sort by total descending

Save to student_output/module_02/ex10_crosstab.csv
The output should have columns: region, Accessories, Electronics, Office Supplies, total
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read and merge
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # df = pd.merge(sales, products, on="product_id")

    # TODO: Create cross-tabulation
    # ct = pd.crosstab(df["region"], df["category"])

    # TODO: Add total column
    # ct["total"] = ct.sum(axis=1)

    # TODO: Sort by total descending and reset index
    # ct = ct.sort_values("total", ascending=False).reset_index()

    # TODO: Save
    output_path = Path("student_output/module_02/ex10_crosstab.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # ct.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

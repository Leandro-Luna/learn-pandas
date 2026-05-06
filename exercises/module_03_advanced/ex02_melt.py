"""
Exercise 3.2: Melt (Unpivot)
===============================
The opposite of pivot: convert wide format to long format.

1. Read data/raw/monthly_sales_wide.csv
   This file has columns: category, month_01, month_02, ..., month_12
   Each value is the total quantity sold in that month.

2. Use pd.melt() to convert it to long format with columns:
   category, month, total_quantity

3. The 'month' column should contain just the month number as integer (1-12)
   (strip the "month_" prefix and convert to int)

4. Sort by category, then month

Save to student_output/module_03/ex02_melted.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read the wide-format CSV
    # df = pd.read_csv("data/raw/monthly_sales_wide.csv")

    # TODO: Melt from wide to long
    # melted = pd.melt(
    #     df,
    #     id_vars=["category"],
    #     var_name="month",
    #     value_name="total_quantity"
    # )

    # TODO: Clean up the month column: "month_01" -> 1
    # melted["month"] = melted["month"].str.replace("month_", "").astype(int)

    # TODO: Sort by category and month
    # melted = melted.sort_values(["category", "month"]).reset_index(drop=True)

    # TODO: Save
    output_path = Path("student_output/module_03/ex02_melted.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # melted.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

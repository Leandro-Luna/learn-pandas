"""
Exercise 4.4: Multi-File Output
=================================
1. Read data/raw/sales.csv
2. Split the data by region
3. Write each region's data to a separate CSV file under student_output/module_04/
   Files should be named: ex04_region_{region_lower}.csv
   e.g., ex04_region_north.csv, ex04_region_south.csv, etc.

Validation checks that ex04_region_north.csv exists and matches expected output.
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read sales CSV
    # df = pd.read_csv(...)

    output_dir = Path("student_output/module_04")
    output_dir.mkdir(parents=True, exist_ok=True)

    # TODO: Loop over each region and save
    # for region, group in df.groupby("region"):
    #     filename = f"ex04_region_{region.lower()}.csv"
    #     group.to_csv(output_dir / filename, index=False)

    pass


if __name__ == "__main__":
    solve()

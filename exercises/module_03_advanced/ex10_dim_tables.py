"""
Exercise 3.10: Dimensional Modeling - Build Dimension Tables
==============================================================
Now build the actual dimension tables from raw data.

1. Read data/raw/customers.csv and data/raw/products.csv and data/raw/sales.csv
2. Build dim_customer:
   - customer_key: integer starting at 1 (surrogate key)
   - customer_id, name, email, country (from customers.csv)
   Save to student_output/module_03/ex10_dim_customer.csv

3. Build dim_product:
   - product_key: integer starting at 1 (surrogate key)
   - product_id, name, category, price (from products.csv)
   Save to student_output/module_03/ex10_dim_product.csv

4. Build dim_date:
   - Extract all unique dates from sales.order_date
   - date_key: integer starting at 1
   - full_date: the date as string "YYYY-MM-DD"
   - year, month, day: integers
   - day_of_week: 0=Monday, 6=Sunday
   - quarter: 1-4
   - is_weekend: boolean
   - Sort by full_date ascending
   Save to student_output/module_03/ex10_dim_date.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    output_dir = Path("student_output/module_03")
    output_dir.mkdir(parents=True, exist_ok=True)

    # TODO: Read source data
    # customers = pd.read_csv("data/raw/customers.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # sales = pd.read_csv("data/raw/sales.csv")

    # TODO: Build dim_customer
    # dim_customer = customers[["customer_id", "name", "email", "country"]].copy()
    # dim_customer.insert(0, "customer_key", range(1, len(dim_customer) + 1))
    # dim_customer.to_csv(output_dir / "ex10_dim_customer.csv", index=False)

    # TODO: Build dim_product
    # dim_product = products[["product_id", "name", "category", "price"]].copy()
    # dim_product.insert(0, "product_key", range(1, len(dim_product) + 1))
    # dim_product.to_csv(output_dir / "ex10_dim_product.csv", index=False)

    # TODO: Build dim_date
    # dates = pd.to_datetime(sales["order_date"]).drop_duplicates().sort_values()
    # dim_date = pd.DataFrame({
    #     "full_date": dates.dt.strftime("%Y-%m-%d"),
    #     "year": dates.dt.year,
    #     "month": dates.dt.month,
    #     "day": dates.dt.day,
    #     "day_of_week": dates.dt.dayofweek,
    #     "quarter": dates.dt.quarter,
    #     "is_weekend": dates.dt.dayofweek >= 5,
    # }).reset_index(drop=True)
    # dim_date.insert(0, "date_key", range(1, len(dim_date) + 1))
    # dim_date.to_csv(output_dir / "ex10_dim_date.csv", index=False)

    pass


if __name__ == "__main__":
    solve()
    for f in Path("student_output/module_03").glob("ex10_dim_*.csv"):
        df = pd.read_csv(f)
        print(f"{f.name}: {len(df)} rows, columns: {list(df.columns)}")

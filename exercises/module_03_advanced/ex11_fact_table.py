"""
Exercise 3.11: Dimensional Modeling - Build Fact Table
========================================================
Build the fact_sales table by joining transactional data with dimension tables
to replace natural keys with surrogate keys.

1. Read data/raw/sales.csv and data/raw/products.csv
2. Read the dimension tables you created in exercise 3.10:
   - student_output/module_03/ex10_dim_customer.csv
   - student_output/module_03/ex10_dim_product.csv
   - student_output/module_03/ex10_dim_date.csv

3. Build fact_sales:
   - sale_key: integer starting at 1
   - order_id: from sales (degenerate dimension)
   - customer_key: look up from dim_customer using customer_id
   - product_key: look up from dim_product using product_id
   - date_key: look up from dim_date using order_date = full_date
   - quantity: from sales
   - unit_price: from products (via product_id)
   - line_total: quantity * unit_price

4. Select only the fact columns (no natural keys in the final output):
   sale_key, order_id, customer_key, product_key, date_key,
   quantity, unit_price, line_total

Save to student_output/module_03/ex11_fact_sales.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    output_dir = Path("student_output/module_03")
    output_dir.mkdir(parents=True, exist_ok=True)

    # TODO: Read source data
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")

    # TODO: Read dimension tables
    # dim_customer = pd.read_csv(output_dir / "ex10_dim_customer.csv")
    # dim_product = pd.read_csv(output_dir / "ex10_dim_product.csv")
    # dim_date = pd.read_csv(output_dir / "ex10_dim_date.csv")

    # TODO: Merge sales with products to get unit_price
    # df = pd.merge(sales, products[["product_id", "price"]], on="product_id")
    # df = df.rename(columns={"price": "unit_price"})

    # TODO: Look up customer_key
    # df = pd.merge(df, dim_customer[["customer_key", "customer_id"]],
    #               on="customer_id")

    # TODO: Look up product_key
    # df = pd.merge(df, dim_product[["product_key", "product_id"]],
    #               on="product_id")

    # TODO: Look up date_key
    # df = pd.merge(df, dim_date[["date_key", "full_date"]],
    #               left_on="order_date", right_on="full_date")

    # TODO: Compute line_total
    # df["line_total"] = df["quantity"] * df["unit_price"]

    # TODO: Add sale_key and select final columns
    # df = df.reset_index(drop=True)
    # df.insert(0, "sale_key", range(1, len(df) + 1))
    # fact = df[["sale_key", "order_id", "customer_key", "product_key",
    #            "date_key", "quantity", "unit_price", "line_total"]]
    # fact.to_csv(output_dir / "ex11_fact_sales.csv", index=False)

    pass


if __name__ == "__main__":
    solve()
    fact = pd.read_csv("student_output/module_03/ex11_fact_sales.csv")
    print(f"Fact table: {len(fact)} rows")
    print(f"Columns: {list(fact.columns)}")
    print(fact.head())

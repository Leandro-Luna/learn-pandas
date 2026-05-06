"""
Exercise 2.3: Multi-Key Join
==============================
1. Read data/raw/sales.csv, data/raw/products.csv, data/raw/customers.csv
2. Perform a 3-way join: sales -> products (on product_id) -> customers (on customer_id)
3. Create a summary with columns:
   order_id, customer_name, country, product_name, category, quantity, price, revenue
   where revenue = quantity * price, customer_name = customers.name, product_name = products.name
4. Sort by revenue descending
5. Save the result

Save to student_output/module_02/ex03_multi_join.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read all three CSV files
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # customers = pd.read_csv("data/raw/customers.csv")

    # TODO: Join sales with products
    # merged = pd.merge(sales, products, on="product_id", suffixes=("", "_prod"))

    # TODO: Join with customers
    # merged = pd.merge(merged, customers, on="customer_id", suffixes=("", "_cust"))

    # TODO: Compute revenue and select/rename columns
    # merged["revenue"] = merged["quantity"] * merged["price"]
    # result = merged[["order_id"]].copy()
    # result["customer_name"] = merged["name_cust"] if "name_cust" in merged.columns else merged["name"]
    # ... (handle column naming from suffixes)

    # TODO: Sort by revenue descending and save
    output_path = Path("student_output/module_02/ex03_multi_join.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

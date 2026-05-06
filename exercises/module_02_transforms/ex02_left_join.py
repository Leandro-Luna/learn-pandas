"""
Exercise 2.2: Left Join - All Customers with Orders
=====================================================
1. Read data/raw/sales.csv and data/raw/customers.csv
2. Perform a LEFT JOIN from customers to sales (keep ALL customers)
3. For each customer, compute:
   - order_count: number of orders (0 if no orders)
   - total_quantity: sum of quantity (0 if no orders)
4. Sort by customer_id ascending
5. Save with columns: customer_id, name, country, order_count, total_quantity

The key difference from an inner join: customers with zero orders should appear
with order_count=0 and total_quantity=0.

Save to student_output/module_02/ex02_left_join.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read both CSV files
    # customers = pd.read_csv("data/raw/customers.csv")
    # sales = pd.read_csv("data/raw/sales.csv")

    # TODO: Left join: customers on the left, sales on the right
    # merged = pd.merge(customers, sales, on="customer_id", how="left")

    # TODO: Aggregate per customer
    # result = merged.groupby(["customer_id", "name", "country"]).agg(
    #     order_count=("order_id", "count"),
    #     total_quantity=("quantity", "sum")
    # ).reset_index()

    # TODO: Fill NaN with 0 (customers with no orders)
    # result["order_count"] = result["order_count"].astype(int)
    # result["total_quantity"] = result["total_quantity"].fillna(0).astype(int)

    # TODO: Sort and save
    output_path = Path("student_output/module_02/ex02_left_join.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result.sort_values("customer_id").to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

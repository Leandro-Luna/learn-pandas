"""
Exercise 2.4: Anti-Join - Customers Without Orders
=====================================================
An "anti-join" finds rows in one table that have NO match in another.
pandas doesn't have a built-in anti-join, but you can use the merge indicator.

1. Read data/raw/sales.csv and data/raw/customers.csv
2. Use pd.merge() with indicator=True to find customers who have ZERO orders
3. Return a DataFrame with columns: customer_id, name, country
   containing only customers with no orders

This exercise is pytest validated.

Hint: merge with how="left" and indicator=True, then filter where _merge == "left_only"
"""

import pandas as pd


def solve() -> pd.DataFrame:
    # TODO: Read both CSV files
    # customers = pd.read_csv("data/raw/customers.csv")
    # sales = pd.read_csv("data/raw/sales.csv")

    # TODO: Get unique customer_ids from sales
    # sales_customers = sales[["customer_id"]].drop_duplicates()

    # TODO: Left merge with indicator
    # merged = pd.merge(customers, sales_customers, on="customer_id",
    #                   how="left", indicator=True)

    # TODO: Filter to left_only (customers not in sales)
    # no_orders = merged[merged["_merge"] == "left_only"]

    # TODO: Return customer_id, name, country
    # return no_orders[["customer_id", "name", "country"]].reset_index(drop=True)

    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(f"Customers with no orders: {len(result)}")
    print(result)

"""
Exercise 1.8: Conditional Columns
====================================
Read data/raw/sales.csv and data/raw/products.csv:

1. Merge sales with products on product_id
2. Compute line_total = quantity * price
3. Create a 'size_category' column using pd.cut() on line_total:
   - 'small':  line_total <= 50
   - 'medium': 50 < line_total <= 200
   - 'large':  line_total > 200
4. Create a 'high_value' boolean column: True if line_total > 100
5. Return the DataFrame with columns:
   order_id, product_id, name, quantity, price, line_total, size_category, high_value

This exercise is pytest validated.
"""

import pandas as pd
import numpy as np


def solve() -> pd.DataFrame:
    # TODO: Read both CSV files and merge
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # df = pd.merge(sales, products, on="product_id")

    # TODO: Compute line_total
    # df["line_total"] = df["quantity"] * df["price"]

    # TODO: Create size_category using pd.cut()
    # df["size_category"] = pd.cut(
    #     df["line_total"],
    #     bins=[0, 50, 200, float("inf")],
    #     labels=["small", "medium", "large"]
    # )

    # TODO: Create high_value boolean column
    # df["high_value"] = df["line_total"] > 100

    # TODO: Select required columns and return
    # return df[["order_id", "product_id", "name", "quantity", "price",
    #            "line_total", "size_category", "high_value"]]

    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.head(10))
    print(f"\nSize category distribution:\n{result['size_category'].value_counts()}")

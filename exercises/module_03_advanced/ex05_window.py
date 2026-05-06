"""
Exercise 3.5: Window Functions (Rolling & Cumulative)
=======================================================
pandas window functions let you compute values over a sliding window of rows.

1. Read data/raw/sales.csv and data/raw/products.csv
2. Merge and compute revenue = quantity * price
3. Compute daily revenue: group by order_date, sum revenue
4. Sort by order_date
5. Add these columns:
   - cumulative_revenue: running total using .cumsum()
   - rolling_7day_avg: 7-day rolling average of daily_revenue using .rolling(7).mean()
   - rolling_7day_avg should be rounded to 2 decimal places
6. Save with columns: order_date, daily_revenue, cumulative_revenue, rolling_7day_avg

Save to student_output/module_03/ex05_window.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read and merge
    # sales = pd.read_csv("data/raw/sales.csv")
    # products = pd.read_csv("data/raw/products.csv")
    # df = pd.merge(sales, products, on="product_id")
    # df["revenue"] = df["quantity"] * df["price"]

    # TODO: Daily revenue
    # daily = df.groupby("order_date")["revenue"].sum().reset_index()
    # daily.columns = ["order_date", "daily_revenue"]
    # daily = daily.sort_values("order_date")

    # TODO: Cumulative sum
    # daily["cumulative_revenue"] = daily["daily_revenue"].cumsum()

    # TODO: 7-day rolling average
    # daily["rolling_7day_avg"] = daily["daily_revenue"].rolling(7).mean().round(2)

    # TODO: Save
    output_path = Path("student_output/module_03/ex05_window.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # daily.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

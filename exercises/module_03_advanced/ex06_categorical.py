"""
Exercise 3.6: Categorical Data
=================================
Categorical data types save memory and enable ordered comparisons.

1. Read data/raw/products.csv
2. Convert 'category' to a pandas Categorical type
3. Create an ordered categorical column 'price_tier' with levels:
   budget < mid-range < premium
   (budget: price <= 10, mid-range: 10 < price <= 50, premium: price > 50)
4. Sort the DataFrame by price_tier (using the categorical ordering)
5. Return a tuple: (DataFrame, memory_before, memory_after)
   - memory_before: df['category'].memory_usage(deep=True) BEFORE converting to Categorical
   - memory_after: df['category'].memory_usage(deep=True) AFTER converting to Categorical

This exercise is pytest validated.
"""

import pandas as pd


def solve() -> tuple[pd.DataFrame, int, int]:
    # TODO: Read products
    # df = pd.read_csv("data/raw/products.csv")

    # TODO: Measure memory before
    # memory_before = df["category"].memory_usage(deep=True)

    # TODO: Convert category to Categorical
    # df["category"] = pd.Categorical(df["category"])

    # TODO: Measure memory after
    # memory_after = df["category"].memory_usage(deep=True)

    # TODO: Create ordered price_tier
    # def get_tier(price):
    #     if price <= 10: return "budget"
    #     elif price <= 50: return "mid-range"
    #     else: return "premium"
    # df["price_tier"] = pd.Categorical(
    #     df["price"].apply(get_tier),
    #     categories=["budget", "mid-range", "premium"],
    #     ordered=True
    # )

    # TODO: Sort by price_tier
    # df = df.sort_values("price_tier")

    # TODO: Return
    return pd.DataFrame(), 0, 0  # Replace this


if __name__ == "__main__":
    df, before, after = solve()
    print(f"Memory before: {before} bytes")
    print(f"Memory after: {after} bytes")
    print(f"Savings: {before - after} bytes ({(1 - after/before)*100:.1f}%)")
    print(f"\nPrice tier dtype: {df['price_tier'].dtype}")
    print(f"Ordered: {df['price_tier'].cat.ordered}")

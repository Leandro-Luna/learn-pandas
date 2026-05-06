"""
Exercise 2.7: Apply and Map
==============================
1. Read data/raw/products.csv
2. Use .map() to create a 'price_tier' column based on this mapping:
   - price <= 10: 'budget'
   - 10 < price <= 50: 'mid-range'
   - price > 50: 'premium'
   (Hint: use .apply() with a custom function, or pd.cut())
3. Use .apply() to create a 'display_name' column that formats as:
   "{name} (${price:.2f})" e.g. "Wireless Mouse ($29.99)"
4. Return the DataFrame with columns: product_id, name, category, price, price_tier, display_name

This exercise is pytest validated.
"""

import pandas as pd


def solve() -> pd.DataFrame:
    # TODO: Read products CSV
    # df = pd.read_csv("data/raw/products.csv")

    # TODO: Create price_tier using apply or pd.cut
    # def get_tier(price):
    #     if price <= 10:
    #         return "budget"
    #     elif price <= 50:
    #         return "mid-range"
    #     else:
    #         return "premium"
    # df["price_tier"] = df["price"].apply(get_tier)

    # TODO: Create display_name using apply on each row
    # df["display_name"] = df.apply(
    #     lambda row: f"{row['name']} (${row['price']:.2f})", axis=1
    # )

    # TODO: Return the result
    # return df[["product_id", "name", "category", "price", "price_tier", "display_name"]]

    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.head(10))
    print(f"\nPrice tier distribution:\n{result['price_tier'].value_counts()}")

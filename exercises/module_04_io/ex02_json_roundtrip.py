"""
Exercise 4.2: JSON Round-Trip
================================
1. Read data/raw/customers.csv
2. Write it as JSON with orient="records" to a string
3. Read the JSON string back into a DataFrame
4. Return the resulting DataFrame (pytest validated)

The round-tripped DataFrame should have the same columns and values
as the original (signup_date will be a string, that's ok).
"""

import pandas as pd


def solve() -> pd.DataFrame:
    # TODO: Read customers CSV
    # df = pd.read_csv(...)

    # TODO: Write to JSON string (orient="records")
    # json_str = df.to_json(orient="records")

    # TODO: Read back from JSON string
    # result = pd.read_json(json_str)

    # TODO: Return the result
    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.head())
    print(f"\nShape: {result.shape}")
    print(f"Columns: {list(result.columns)}")

"""
Exercise 1.3: Data Types and Info
==================================
Load data/raw/customers.csv and:
1. Convert the signup_date column to datetime type
2. Return the modified DataFrame

This exercise is validated via pytest, not file output.
Implement the solve() function so it returns a DataFrame.
"""

import pandas as pd


def solve() -> pd.DataFrame:
    # TODO: Read the customers CSV file
    # df = pd.read_csv(...)

    # TODO: Convert signup_date to datetime
    # df["signup_date"] = pd.to_datetime(...)

    # TODO: Return the DataFrame
    # return df

    return pd.DataFrame()  # Replace this


if __name__ == "__main__":
    result = solve()
    print(result.dtypes)
    print(f"\nShape: {result.shape}")

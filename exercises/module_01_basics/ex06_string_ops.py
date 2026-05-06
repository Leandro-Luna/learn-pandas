"""
Exercise 1.6: String Operations
=================================
Read data/raw/customers.csv and perform string operations:

1. Create a column 'name_lower' with the customer name in lowercase
2. Create a column 'email_domain' by extracting the domain from email
   (everything after the @)
3. Create a column 'has_gmail' (boolean) that is True if email contains 'gmail'
   (hint: none do in this dataset, so all should be False)
4. Save the result with columns:
   customer_id, name, name_lower, email, email_domain, has_gmail

Save to student_output/module_01/ex06_string_ops.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read customers CSV
    # df = pd.read_csv("data/raw/customers.csv")

    # TODO: Create name_lower using .str.lower()
    # df["name_lower"] = df["name"].str.lower()

    # TODO: Extract email domain using .str.split("@").str[1]
    # df["email_domain"] = df["email"].str.split("@").str[1]

    # TODO: Check if email contains 'gmail' using .str.contains()
    # df["has_gmail"] = df["email"].str.contains("gmail")

    # TODO: Select the required columns and save
    output_path = Path("student_output/module_01/ex06_string_ops.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # result = df[["customer_id", "name", "name_lower", "email", "email_domain", "has_gmail"]]
    # result.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

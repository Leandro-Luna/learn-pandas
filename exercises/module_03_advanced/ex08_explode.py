"""
Exercise 3.8: Explode and Normalize
======================================
Sometimes data contains lists or comma-separated values in a single cell.
pandas .explode() turns each element of a list into its own row.

1. Read data/raw/order_tags.csv
   This file has columns: order_id, customer_id, tags
   The 'tags' column contains comma-separated values like "urgent,priority,bulk"

2. Split the tags column into a list using .str.split(",")
3. Use .explode("tags") to create one row per tag
4. Compute a frequency table: how many orders have each tag
5. Sort by count descending
6. Save with columns: tag, order_count

Save to student_output/module_03/ex08_exploded_tags.csv
"""

import pandas as pd
from pathlib import Path


def solve() -> None:
    # TODO: Read order_tags CSV
    # df = pd.read_csv("data/raw/order_tags.csv")

    # TODO: Split tags into lists
    # df["tags"] = df["tags"].str.split(",")

    # TODO: Explode to one row per tag
    # exploded = df.explode("tags")

    # TODO: Count orders per tag
    # tag_counts = exploded.groupby("tags")["order_id"].count().reset_index()
    # tag_counts.columns = ["tag", "order_count"]
    # tag_counts = tag_counts.sort_values("order_count", ascending=False)

    # TODO: Save
    output_path = Path("student_output/module_03/ex08_exploded_tags.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # tag_counts.to_csv(output_path, index=False)

    pass


if __name__ == "__main__":
    solve()

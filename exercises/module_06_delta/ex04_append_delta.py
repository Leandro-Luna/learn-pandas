"""
Exercise 6.4: Append to Delta
================================
1. Make sure you completed exercise 6.1 first
2. Create 5 new fake sales rows (you can make up the data)
3. Append them to the existing Delta table at student_output/module_06/sales_delta/
4. Verify the table now has more rows than before
5. Return a tuple: (version_before, version_after, row_count_after)

Hint: write_deltalake with mode="append", DeltaTable.version()
"""

import pandas as pd
import pyarrow as pa


def solve() -> tuple[int, int, int]:
    delta_path = "student_output/module_06/sales_delta"

    # TODO: Open the existing Delta table and get current version
    # from deltalake import DeltaTable, write_deltalake
    # dt = DeltaTable(delta_path)
    # version_before = dt.version()

    # TODO: Create new rows as a DataFrame
    # new_data = pd.DataFrame({
    #     "order_id": [501, 502, 503, 504, 505],
    #     "customer_id": [1, 2, 3, 4, 5],
    #     "product_id": [1, 2, 3, 4, 5],
    #     "quantity": [1, 2, 3, 4, 5],
    #     "region": ["North", "South", "East", "West", "North"],
    #     "order_date": ["2024-12-01"] * 5,
    # })

    # TODO: Convert to PyArrow and append
    # table = pa.Table.from_pandas(new_data)
    # write_deltalake(delta_path, table, mode="append")

    # TODO: Re-read and get new version + row count
    # dt = DeltaTable(delta_path)
    # version_after = dt.version()
    # row_count_after = len(dt.to_pandas())

    # TODO: Return the tuple
    return (0, 0, 0)  # Replace this


if __name__ == "__main__":
    v_before, v_after, count = solve()
    print(f"Version before: {v_before}")
    print(f"Version after: {v_after}")
    print(f"Total rows: {count}")

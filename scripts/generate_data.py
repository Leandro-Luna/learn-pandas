# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas"]
# ///
"""Generate the sales.csv dataset with deterministic random data."""

import pandas as pd
import random

random.seed(42)

rows = []
for order_id in range(1, 501):
    customer_id = random.randint(1, 25)
    product_id = random.randint(1, 30)
    quantity = random.choices([1, 2, 3, 4, 5], weights=[40, 30, 15, 10, 5])[0]
    region = random.choice(["North", "South", "East", "West"])
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    date = f"2024-{month:02d}-{day:02d}"
    rows.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "product_id": product_id,
        "quantity": quantity,
        "region": region,
        "order_date": date,
    })

df = pd.DataFrame(rows)
df.to_csv("data/raw/sales.csv", index=False)
print(f"Generated {len(df)} sales rows")

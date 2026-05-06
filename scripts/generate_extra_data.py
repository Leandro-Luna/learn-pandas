# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas"]
# ///
"""Generate additional data files for expanded exercises."""

import pandas as pd
import random

random.seed(99)

# ── sales_with_nulls.csv ─────────────────────────────────────────
# Copy of sales.csv but with ~30 rows having nulls in quantity or region
sales = pd.read_csv("data/raw/sales.csv")
sales_nulls = sales.copy()

# Introduce nulls in quantity (15 rows)
null_qty_idx = random.sample(range(len(sales_nulls)), 15)
for i in null_qty_idx:
    sales_nulls.loc[i, "quantity"] = None

# Introduce nulls in region (15 rows, different from above)
remaining = [i for i in range(len(sales_nulls)) if i not in null_qty_idx]
null_region_idx = random.sample(remaining, 15)
for i in null_region_idx:
    sales_nulls.loc[i, "region"] = None

sales_nulls.to_csv("data/raw/sales_with_nulls.csv", index=False)
print(f"sales_with_nulls.csv: {len(sales_nulls)} rows, "
      f"{sales_nulls['quantity'].isna().sum()} null quantities, "
      f"{sales_nulls['region'].isna().sum()} null regions")

# ── order_tags.csv ────────────────────────────────────────────────
# Orders with a tags column containing comma-separated values
tags_pool = ["urgent", "priority", "bulk", "gift", "repeat", "new_customer",
             "discount", "express", "international", "wholesale"]

rows = []
for _, row in sales.head(100).iterrows():
    n_tags = random.randint(1, 3)
    tags = ",".join(random.sample(tags_pool, n_tags))
    rows.append({
        "order_id": row["order_id"],
        "customer_id": row["customer_id"],
        "tags": tags,
    })

order_tags = pd.DataFrame(rows)
order_tags.to_csv("data/raw/order_tags.csv", index=False)
print(f"order_tags.csv: {len(order_tags)} rows")

# ── monthly_sales.csv ────────────────────────────────────────────
# Pre-pivoted wide format for melt exercise
products = pd.read_csv("data/raw/products.csv")
merged = pd.merge(sales, products, on="product_id")
merged["month"] = pd.to_datetime(merged["order_date"]).dt.month
pivot = pd.pivot_table(merged, index="category", columns="month",
                       values="quantity", aggfunc="sum", fill_value=0)
pivot.columns = [f"month_{m:02d}" for m in pivot.columns]
pivot = pivot.reset_index()
pivot.to_csv("data/raw/monthly_sales_wide.csv", index=False)
print(f"monthly_sales_wide.csv: {len(pivot)} rows, {len(pivot.columns)} columns")

print("\nAll additional data files generated!")

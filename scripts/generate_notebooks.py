# /// script
# requires-python = ">=3.11"
# dependencies = ["nbformat"]
# ///
"""Generate Jupyter notebooks for all 6 learning modules."""

import nbformat as nbf
from pathlib import Path

NOTEBOOKS_DIR = Path("notebooks")
NOTEBOOKS_DIR.mkdir(exist_ok=True)


def make_nb(cells: list) -> nbf.NotebookNode:
    nb = nbf.v4.new_notebook()
    nb.cells = cells
    return nb


def md(source: str):
    return nbf.v4.new_markdown_cell(source.strip())


def code(source: str):
    return nbf.v4.new_code_cell(source.strip())


# ── Module 1: Pandas Basics ──────────────────────────────────────

nb1 = make_nb([
    md("""# Module 1: Pandas Basics

Welcome! This notebook teaches you the fundamentals of pandas - the most popular Python library for data manipulation.

## What is pandas?

pandas is a fast, powerful, and flexible data analysis library. It provides two main data structures:
- **Series**: A one-dimensional labeled array (like a column)
- **DataFrame**: A two-dimensional labeled data structure (like a spreadsheet or SQL table)
"""),
    md("""## 1.1 Reading Data

The most common way to load data is from CSV files using `pd.read_csv()`.
"""),
    code("""import pandas as pd

# Read a CSV file
sales = pd.read_csv("data/raw/sales.csv")

# Show the first 5 rows
sales.head()"""),
    code("""# Check the shape (rows, columns)
print(f"Shape: {sales.shape}")
print(f"Rows: {len(sales)}")"""),
    code("""# Get info about columns and data types
sales.info()"""),
    code("""# Quick statistical summary of numeric columns
sales.describe()"""),
    md("""## 1.2 Selecting Columns

You can select one or more columns using bracket notation.
"""),
    code("""# Select a single column (returns a Series)
quantities = sales["quantity"]
print(type(quantities))
quantities.head()"""),
    code("""# Select multiple columns (returns a DataFrame)
subset = sales[["order_id", "product_id", "quantity"]]
subset.head()"""),
    md("""## 1.3 Filtering Rows

Use boolean indexing to filter rows based on conditions.
"""),
    code("""# Filter rows where quantity >= 3
big_orders = sales[sales["quantity"] >= 3]
print(f"Orders with quantity >= 3: {len(big_orders)} out of {len(sales)}")
big_orders.head()"""),
    code("""# Multiple conditions: use & (and) and | (or)
# Must wrap each condition in parentheses
north_big = sales[(sales["region"] == "North") & (sales["quantity"] >= 3)]
print(f"North region, quantity >= 3: {len(north_big)} rows")"""),
    md("""## 1.4 Sorting

Use `.sort_values()` to sort by one or more columns.
"""),
    code("""# Sort by quantity descending
sorted_sales = sales.sort_values("quantity", ascending=False)
sorted_sales.head(10)"""),
    code("""# Sort by multiple columns
sorted_multi = sales.sort_values(["region", "quantity"], ascending=[True, False])
sorted_multi.head(10)"""),
    md("""## 1.5 Data Types

pandas infers data types when reading, but sometimes you need to convert them.
"""),
    code("""# Check data types
print(sales.dtypes)"""),
    code("""# Read customers and check the signup_date type
customers = pd.read_csv("data/raw/customers.csv")
print(f"signup_date type: {customers['signup_date'].dtype}")  # It's 'object' (string)!

# Convert to datetime
customers["signup_date"] = pd.to_datetime(customers["signup_date"])
print(f"After conversion: {customers['signup_date'].dtype}")  # Now it's datetime64

# Now you can do date operations
print(f"Earliest signup: {customers['signup_date'].min()}")
print(f"Latest signup: {customers['signup_date'].max()}")"""),
    md("""## 1.6 Handling Missing Data

Real-world data is messy. pandas represents missing values as `NaN` (Not a Number) or `NaT` (Not a Time).
"""),
    code("""# Load data with missing values
sales_nulls = pd.read_csv("data/raw/sales_with_nulls.csv")
print(f"Shape: {sales_nulls.shape}")
print(f"\\nNull counts per column:")
print(sales_nulls.isnull().sum())"""),
    code("""# Drop rows where region is null
clean = sales_nulls.dropna(subset=["region"])
print(f"After dropping null regions: {len(clean)} rows (from {len(sales_nulls)})")"""),
    code("""# Fill missing quantity with a default value
filled = sales_nulls.copy()
filled["quantity"] = filled["quantity"].fillna(0)
print(f"Null quantities after fill: {filled['quantity'].isnull().sum()}")"""),
    md("""## 1.7 String Operations

The `.str` accessor gives you vectorized string methods.
"""),
    code("""products = pd.read_csv("data/raw/products.csv")

# String operations on the 'name' column
print(products["name"].str.upper().head())
print()
print(products["name"].str.contains("Pro").head(10))"""),
    code("""# Extract parts of strings
print(products["name"].str.split(" ").str[0].head())  # First word
print()
print(products["name"].str.len().head())  # String length"""),
    md("""## 1.8 Date Operations

Once a column is datetime, you can extract components and do arithmetic.
"""),
    code("""# Parse dates
sales_dated = sales.copy()
sales_dated["order_date"] = pd.to_datetime(sales_dated["order_date"])

# Extract components
sales_dated["year"] = sales_dated["order_date"].dt.year
sales_dated["month"] = sales_dated["order_date"].dt.month
sales_dated["day_of_week"] = sales_dated["order_date"].dt.day_name()

sales_dated[["order_date", "year", "month", "day_of_week"]].head()"""),
    code("""# Filter by date range
mask = (sales_dated["order_date"] >= "2024-06-01") & (sales_dated["order_date"] < "2024-07-01")
june_sales = sales_dated[mask]
print(f"June 2024 orders: {len(june_sales)}")"""),
    md("""## 1.9 Conditional Columns

Create new columns based on conditions using `np.where()` or `np.select()`.
"""),
    code("""import numpy as np

# Binary condition with np.where
sales_tagged = sales.copy()
sales_tagged["size"] = np.where(sales_tagged["quantity"] >= 3, "large", "small")
print(sales_tagged["size"].value_counts())"""),
    code("""# Multiple conditions with np.select
conditions = [
    sales_tagged["quantity"] >= 5,
    sales_tagged["quantity"] >= 3,
    sales_tagged["quantity"] >= 1,
]
choices = ["bulk", "medium", "single"]

sales_tagged["tier"] = np.select(conditions, choices, default="unknown")
print(sales_tagged["tier"].value_counts())"""),
    md("""## 1.10 Value Counts and Frequency Analysis

Quick way to see the distribution of values in a column.
"""),
    code("""# Count occurrences
print(sales["region"].value_counts())
print()
# As percentages
print(sales["region"].value_counts(normalize=True).round(3))"""),
    md("""## 1.11 Method Chaining

pandas is designed for chaining operations in a pipeline style.
"""),
    code("""# Chain multiple operations together for clean, readable code
result = (
    pd.read_csv("data/raw/sales.csv")
    .assign(order_date=lambda df: pd.to_datetime(df["order_date"]))
    .query("quantity >= 2")
    .assign(month=lambda df: df["order_date"].dt.month)
    .groupby(["region", "month"])["quantity"]
    .sum()
    .reset_index()
    .sort_values(["region", "month"])
)
result.head(10)"""),
    md("""## Ready for Exercises!

You now have the basics to tackle Module 1 exercises (10 exercises). Run:

```bash
learn-pandas list 1        # See module 1 exercises
learn-pandas hint 1.1      # Get a hint
learn-pandas run 1.1       # Run your solution
learn-pandas validate 1.1  # Check your answer
```
"""),
])

# ── Module 2: Transforms & Joins ─────────────────────────────────

nb2 = make_nb([
    md("""# Module 2: Transforms, Joins & Aggregations

This module covers merging DataFrames with different join types, complex aggregations, apply/map, ranking, and crosstabs.
"""),
    md("""## 2.1 Join Types

`pd.merge()` supports multiple join types, just like SQL.
"""),
    code("""import pandas as pd

sales = pd.read_csv("data/raw/sales.csv")
products = pd.read_csv("data/raw/products.csv")
customers = pd.read_csv("data/raw/customers.csv")

# Inner join: only matching rows from both sides
inner = pd.merge(sales, products, on="product_id", how="inner")
print(f"Inner join: {len(inner)} rows")

# Left join: all rows from left, matching from right
left = pd.merge(sales, products, on="product_id", how="left")
print(f"Left join: {len(left)} rows")

# Outer join: all rows from both sides
outer = pd.merge(sales, products, on="product_id", how="outer")
print(f"Outer join: {len(outer)} rows")"""),
    md("""## 2.2 Multi-Table Joins

Chain merges to combine 3+ tables.
"""),
    code("""# Join sales -> products -> customers in one chain
full = (
    sales
    .merge(products, on="product_id")
    .merge(customers, on="customer_id")
)
print(f"Columns: {list(full.columns)}")
print(f"Rows: {len(full)}")
full[["order_id", "name_x", "name_y", "quantity", "price", "region"]].head()"""),
    md("""## 2.3 Anti-Join (Finding Non-Matches)

An anti-join finds rows in the left table that have NO match in the right table.
pandas doesn't have a built-in anti-join, but you can use indicator=True.
"""),
    code("""# Find customers who have never placed an order
merged = pd.merge(
    customers, sales,
    on="customer_id",
    how="left",
    indicator=True
)
# Rows with _merge == "left_only" are in customers but NOT in sales
no_orders = merged[merged["_merge"] == "left_only"]["customer_id"].unique()
print(f"Customers with no orders: {len(no_orders)}")
print(no_orders)"""),
    md("""## 2.4 Computed Columns and Revenue

Create new columns from existing ones.
"""),
    code("""# Add a revenue column
merged = pd.merge(sales, products, on="product_id")
merged["revenue"] = merged["quantity"] * merged["price"]
merged[["order_id", "name", "quantity", "price", "revenue"]].head()"""),
    md("""## 2.5 GroupBy with Named Aggregations

Use `.agg()` with keyword arguments for clean, named output columns.
"""),
    code("""# Revenue by region
revenue_by_region = (
    merged.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .rename(columns={"revenue": "total_revenue"})
)
revenue_by_region"""),
    code("""# Multiple aggregations with named outputs
customer_summary = (
    pd.merge(sales, customers, on="customer_id")
    .groupby(["customer_id", "name"])
    .agg(
        order_count=("order_id", "count"),
        total_quantity=("quantity", "sum")
    )
    .reset_index()
    .sort_values("total_quantity", ascending=False)
)
customer_summary.head(10)"""),
    md("""## 2.6 The apply() and map() Functions

`apply()` runs a function on each row or column. `map()` transforms each element in a Series.
"""),
    code("""# map() - transform a Series element-wise
region_codes = {"North": "N", "South": "S", "East": "E", "West": "W"}
sales_coded = sales.copy()
sales_coded["region_code"] = sales_coded["region"].map(region_codes)
sales_coded[["region", "region_code"]].head()"""),
    code("""# apply() on a DataFrame - runs function on each row
def classify_order(row):
    if row["quantity"] >= 5:
        return "bulk"
    elif row["quantity"] >= 3:
        return "medium"
    return "small"

sales_classified = sales.copy()
sales_classified["order_class"] = sales_classified.apply(classify_order, axis=1)
print(sales_classified["order_class"].value_counts())"""),
    code("""# apply() on a GroupBy - custom aggregation
def revenue_range(group):
    revenues = group["quantity"] * group["price"]
    return pd.Series({
        "min_revenue": revenues.min(),
        "max_revenue": revenues.max(),
        "range": revenues.max() - revenues.min()
    })

merged.groupby("region").apply(revenue_range, include_groups=False)"""),
    md("""## 2.7 Ranking

Use `.rank()` to assign ranks based on values.
"""),
    code("""# Rank products by total quantity sold
product_totals = (
    merged.groupby(["product_id", "name"])["quantity"]
    .sum()
    .reset_index()
    .rename(columns={"quantity": "total_quantity_sold"})
)

product_totals["rank"] = product_totals["total_quantity_sold"].rank(
    ascending=False, method="min"
).astype(int)

product_totals.sort_values("rank").head(10)"""),
    md("""## 2.8 Date-Based Aggregations

Group by time periods for time-series analysis.
"""),
    code("""# Monthly aggregation
sales_monthly = sales.copy()
sales_monthly["order_date"] = pd.to_datetime(sales_monthly["order_date"])
sales_monthly["month"] = sales_monthly["order_date"].dt.to_period("M")

monthly_summary = (
    sales_monthly.groupby("month")
    .agg(order_count=("order_id", "count"), total_qty=("quantity", "sum"))
    .reset_index()
)
monthly_summary.head()"""),
    md("""## 2.9 Crosstab

`pd.crosstab()` computes a frequency table (or aggregation) across two categorical variables.
"""),
    code("""# Count orders by region and product category
merged_with_dates = merged.copy()

cross = pd.crosstab(merged["region"], merged["category"], margins=True)
cross"""),
    code("""# Crosstab with a custom aggregation (sum of quantity)
cross_qty = pd.crosstab(
    merged["region"],
    merged["category"],
    values=merged["quantity"],
    aggfunc="sum",
    margins=True
)
cross_qty"""),
    md("""## Ready for Exercises!

Module 2 has 10 exercises covering all these topics.

```bash
learn-pandas list 2
learn-pandas hint 2.1
```
"""),
])

# ── Module 3: Advanced Pandas ────────────────────────────────────

nb3 = make_nb([
    md("""# Module 3: Advanced Pandas

This module covers reshaping (pivot, melt, stack/unstack), concatenation, window functions, categorical data, MultiIndex, explode, and a dimensional modeling capstone.
"""),
    md("""## 3.1 Pivot Tables

Pivot tables reshape "long" data into a "wide" matrix format.
"""),
    code("""import pandas as pd
import numpy as np

sales = pd.read_csv("data/raw/sales.csv")
products = pd.read_csv("data/raw/products.csv")
merged = pd.merge(sales, products, on="product_id")

# Add month column
merged["month"] = pd.to_datetime(merged["order_date"]).dt.month

# Pivot: rows=region, columns=month, values=count of orders
pivot = pd.pivot_table(
    merged,
    index="region",
    columns="month",
    values="order_id",
    aggfunc="count",
    fill_value=0
)
pivot"""),
    code("""# Pivot with sum of revenue
merged["revenue"] = merged["quantity"] * merged["price"]

pivot_rev = pd.pivot_table(
    merged,
    index="category",
    columns="region",
    values="revenue",
    aggfunc="sum",
    fill_value=0
)
pivot_rev"""),
    md("""## 3.2 Melt (Unpivot)

`pd.melt()` converts wide data to long format - the inverse of pivot.
"""),
    code("""# Read a wide-format dataset
wide = pd.read_csv("data/raw/monthly_sales_wide.csv")
print("Wide format:")
print(wide.head())"""),
    code("""# Melt to long format
long = pd.melt(
    wide,
    id_vars=["product_id"],
    var_name="month",
    value_name="sales"
)
print(f"\\nLong format ({len(long)} rows):")
long.head(10)"""),
    md("""## 3.3 Stack and Unstack

`stack()` and `unstack()` work with MultiIndex to pivot levels.
"""),
    code("""# Create a MultiIndex DataFrame
multi = merged.groupby(["region", "category"])["revenue"].sum()
print("Stacked (MultiIndex Series):")
print(multi.head(8))"""),
    code("""# Unstack: move inner index level to columns
unstacked = multi.unstack(fill_value=0)
print("\\nUnstacked (wide):")
print(unstacked)"""),
    code("""# Stack it back
restacked = unstacked.stack()
print("\\nRe-stacked:")
print(restacked.head(8))"""),
    md("""## 3.4 Concatenation

`pd.concat()` stacks DataFrames vertically or horizontally.
"""),
    code("""# Split data by region, then concatenate back
north = sales[sales["region"] == "North"]
south = sales[sales["region"] == "South"]

# Vertical concat (default axis=0)
combined = pd.concat([north, south], ignore_index=True)
print(f"North: {len(north)}, South: {len(south)}, Combined: {len(combined)}")"""),
    code("""# Horizontal concat (axis=1)
df1 = pd.DataFrame({"A": [1, 2, 3]})
df2 = pd.DataFrame({"B": [4, 5, 6]})
horiz = pd.concat([df1, df2], axis=1)
horiz"""),
    md("""## 3.5 Window Functions (Rolling, Expanding, EWM)

Window functions compute statistics over a sliding window of rows.
"""),
    code("""# Sort by date first
ts = sales.copy()
ts["order_date"] = pd.to_datetime(ts["order_date"])
daily = ts.groupby("order_date")["quantity"].sum().reset_index().sort_values("order_date")

# Rolling 7-day average
daily["rolling_7d_avg"] = daily["quantity"].rolling(window=7, min_periods=1).mean()

# Cumulative sum
daily["cumulative_qty"] = daily["quantity"].cumsum()

daily.head(15)"""),
    code("""# Expanding mean (mean of all data up to that point)
daily["expanding_mean"] = daily["quantity"].expanding().mean()

# Exponential weighted mean (more weight on recent values)
daily["ewm_7"] = daily["quantity"].ewm(span=7).mean()

daily[["order_date", "quantity", "rolling_7d_avg", "expanding_mean", "ewm_7"]].tail(10)"""),
    md("""## 3.6 Categorical Data

Use `pd.Categorical` for columns with a fixed set of values. Benefits: memory savings and logical ordering.
"""),
    code("""# Convert region to categorical
sales_cat = sales.copy()
sales_cat["region"] = pd.Categorical(
    sales_cat["region"],
    categories=["North", "South", "East", "West"],
    ordered=True
)
print(f"dtype: {sales_cat['region'].dtype}")
print(f"Categories: {sales_cat['region'].cat.categories.tolist()}")
print(f"Memory: {sales_cat['region'].nbytes} bytes vs {sales['region'].nbytes} bytes (object)")"""),
    code("""# Categorical ordering enables comparisons
print(sales_cat["region"].min())  # North (first in order)
print(sales_cat["region"].max())  # West (last in order)

# Sort respects category order, not alphabetical
sales_cat.sort_values("region").head()"""),
    md("""## 3.7 MultiIndex

A DataFrame can have multiple levels of row or column indices.
"""),
    code("""# Create a MultiIndex DataFrame
multi_df = merged.groupby(["region", "category"]).agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)
print(f"Index levels: {multi_df.index.names}")
multi_df"""),
    code("""# Access with .loc using tuples
print("North, Electronics:")
print(multi_df.loc[("North", "Electronics")])"""),
    code("""# Cross-section: get all categories for one region
print("\\nAll categories for South:")
print(multi_df.xs("South", level="region"))"""),
    md("""## 3.8 Explode (One-to-Many Expansion)

`explode()` transforms a list-like column into separate rows.
"""),
    code("""# Read order tags data (each order has comma-separated tags)
tags = pd.read_csv("data/raw/order_tags.csv")
print(f"Shape before: {tags.shape}")
tags.head()"""),
    code("""# Split the tags string into a list, then explode
tags["tags"] = tags["tags"].str.split(",")
exploded = tags.explode("tags").reset_index(drop=True)
print(f"Shape after explode: {exploded.shape}")
exploded.head(10)"""),
    code("""# Now you can count tag frequencies
print(exploded["tags"].value_counts())"""),
    md("""## 3.9 Dimensional Modeling Capstone

In data engineering, dimensional modeling organizes data into:
- **Dimension tables**: Descriptive attributes (who, what, where, when)
- **Fact tables**: Measurable events (orders, transactions, clicks)
- **Star schema**: One central fact table linked to dimension tables

This is how data warehouses are structured.
"""),
    code("""# Our source data
sales = pd.read_csv("data/raw/sales.csv")
products = pd.read_csv("data/raw/products.csv")
customers = pd.read_csv("data/raw/customers.csv")

print("Source tables:")
print(f"  sales: {sales.shape} - the events (facts)")
print(f"  products: {products.shape} - product attributes (dimension)")
print(f"  customers: {customers.shape} - customer attributes (dimension)")"""),
    md("""### Building Dimension Tables

Dimension tables should have:
- A surrogate key (integer primary key)
- Descriptive attributes
- No measures/metrics
"""),
    code("""# dim_product: clean product dimension
dim_product = products[["product_id", "name", "category", "price"]].copy()
dim_product = dim_product.rename(columns={"name": "product_name"})
print("dim_product:")
print(dim_product.head())"""),
    code("""# dim_customer: clean customer dimension
customers_clean = customers.copy()
customers_clean["signup_date"] = pd.to_datetime(customers_clean["signup_date"])

dim_customer = customers_clean[["customer_id", "name", "email", "signup_date"]].copy()
dim_customer = dim_customer.rename(columns={"name": "customer_name"})
print("\\ndim_customer:")
print(dim_customer.head())"""),
    code("""# dim_date: create a date dimension from the fact data
dates = pd.to_datetime(sales["order_date"].unique())
dim_date = pd.DataFrame({
    "date_key": dates.strftime("%Y%m%d").astype(int),
    "date": dates,
    "year": dates.year,
    "month": dates.month,
    "day": dates.day,
    "day_of_week": dates.day_name(),
    "quarter": dates.quarter,
}).sort_values("date").reset_index(drop=True)

print("\\ndim_date:")
print(dim_date.head())"""),
    md("""### Building the Fact Table

Fact tables contain:
- Foreign keys to dimension tables
- Measures (quantities, amounts, counts)
- No descriptive text (that belongs in dimensions)
"""),
    code("""# fact_sales: the central fact table
fact_sales = sales.copy()
fact_sales["order_date"] = pd.to_datetime(fact_sales["order_date"])
fact_sales["date_key"] = fact_sales["order_date"].dt.strftime("%Y%m%d").astype(int)

# Add revenue measure
fact_sales = fact_sales.merge(products[["product_id", "price"]], on="product_id")
fact_sales["revenue"] = fact_sales["quantity"] * fact_sales["price"]

# Keep only keys + measures
fact_sales = fact_sales[["order_id", "customer_id", "product_id", "date_key", "quantity", "revenue"]]
print("fact_sales:")
print(fact_sales.head())
print(f"\\nShape: {fact_sales.shape}")"""),
    md("""### Querying the Star Schema

Join fact to dimensions for analysis.
"""),
    code("""# Example: revenue by category and quarter
analysis = (
    fact_sales
    .merge(dim_product[["product_id", "category"]], on="product_id")
    .merge(dim_date[["date_key", "quarter"]], on="date_key")
    .groupby(["category", "quarter"])["revenue"]
    .sum()
    .reset_index()
    .sort_values(["category", "quarter"])
)
print("Revenue by category and quarter:")
print(analysis)"""),
    md("""## Ready for Exercises!

Module 3 has 12 exercises, including a 4-part dimensional modeling capstone (exercises 3.9-3.12).

```bash
learn-pandas list 3
learn-pandas hint 3.1
```
"""),
])

# ── Module 4: I/O & File Formats ─────────────────────────────────

nb4 = make_nb([
    md("""# Module 4: I/O & File Formats

Learn about different data formats, their tradeoffs, and how to work with them.
"""),
    md("""## 4.1 CSV vs Parquet vs JSON

| Feature | CSV | JSON | Parquet |
|---------|-----|------|---------|
| Human readable | Yes | Yes | No |
| File size | Large | Large | Small (compressed) |
| Schema | No | No | Yes (embedded) |
| Column types | Lost | Partial | Preserved |
| Read speed (large files) | Slow | Slow | Fast |
| Columnar | No | No | Yes |

**Rule of thumb**: Use CSV for small/human-readable data, Parquet for everything else in data pipelines.
"""),
    md("""## 4.2 Writing and Reading Parquet"""),
    code("""import pandas as pd

sales = pd.read_csv("data/raw/sales.csv")

# Write to parquet with snappy compression (default)
sales.to_parquet("/tmp/sales.parquet", compression="snappy", index=False)

# Read it back
sales_pq = pd.read_parquet("/tmp/sales.parquet")
print(f"CSV dtypes:\\n{sales.dtypes}\\n")
print(f"Parquet dtypes:\\n{sales_pq.dtypes}")"""),
    code("""# Compare file sizes
import os
csv_size = os.path.getsize("data/raw/sales.csv")
pq_size = os.path.getsize("/tmp/sales.parquet")
print(f"CSV: {csv_size:,} bytes")
print(f"Parquet: {pq_size:,} bytes")
print(f"Parquet is {csv_size/pq_size:.1f}x smaller")"""),
    md("""## 4.3 JSON Serialization"""),
    code("""customers = pd.read_csv("data/raw/customers.csv")

# Different JSON orientations
print("records orient (most common for APIs):")
print(customers.head(2).to_json(orient="records", indent=2))"""),
    code("""# Round-trip: write and read back
json_str = customers.to_json(orient="records")
customers_back = pd.read_json(json_str)
print(f"Original shape: {customers.shape}")
print(f"Round-trip shape: {customers_back.shape}")"""),
    md("""## 4.4 Schema Enforcement

Always be explicit about data types when reading from CSV.
"""),
    code("""# Without explicit dtypes (pandas guesses)
df = pd.read_csv("data/raw/sales.csv")
print("Inferred dtypes:")
print(df.dtypes)

# With explicit dtypes (you control it)
dtypes = {
    "order_id": "int64",
    "customer_id": "int64",
    "product_id": "int64",
    "quantity": "int64",
    "region": "object",
    "order_date": "object",
}
df_typed = pd.read_csv("data/raw/sales.csv", dtype=dtypes)
print("\\nExplicit dtypes:")
print(df_typed.dtypes)"""),
    code("""# Check for null values
key_cols = ["order_id", "customer_id", "product_id"]
null_counts = df_typed[key_cols].isnull().sum()
print(f"Null counts in key columns:\\n{null_counts}")
print(f"\\nAny nulls? {df_typed[key_cols].isnull().any().any()}")"""),
    md("""## 4.5 Multi-File Output

Split data into separate files for partitioned storage.
"""),
    code("""# Split sales by region
for region, group in sales.groupby("region"):
    path = f"/tmp/sales_{region.lower()}.csv"
    group.to_csv(path, index=False)
    print(f"Wrote {len(group)} rows to {path}")"""),
    md("""## Ready for Exercises!

```bash
learn-pandas list 4
```
"""),
])

# ── Module 5: DuckDB Intro ───────────────────────────────────────

nb5 = make_nb([
    md("""# Module 5: DuckDB Intro

DuckDB is an embedded analytical database - think "SQLite for analytics". It can query pandas DataFrames, Parquet files, and CSV files directly with SQL.
"""),
    md("""## 5.1 Why DuckDB?

- **Zero setup**: No server, no configuration. Just `import duckdb`.
- **SQL for analytics**: If you know SQL, you can query any data.
- **Fast**: Optimized for analytical queries (columnar, vectorized).
- **Interop**: Works directly with pandas DataFrames, Parquet, CSV, JSON.
"""),
    md("""## 5.2 Querying DataFrames with SQL"""),
    code("""import pandas as pd
import duckdb

# Read data into pandas first
sales = pd.read_csv("data/raw/sales.csv")
products = pd.read_csv("data/raw/products.csv")

# Query the DataFrame with SQL!
# DuckDB can reference local Python variables by name
result = duckdb.sql("SELECT * FROM sales WHERE quantity > 2 LIMIT 5").df()
result"""),
    code("""# Aggregations
duckdb.sql(\"\"\"
    SELECT region, COUNT(*) as order_count, SUM(quantity) as total_quantity
    FROM sales
    GROUP BY region
    ORDER BY total_quantity DESC
\"\"\").df()"""),
    md("""## 5.3 JOINs in DuckDB SQL"""),
    code("""# Join sales with products in SQL
duckdb.sql(\"\"\"
    SELECT
        p.category,
        SUM(s.quantity * p.price) as total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.category
    ORDER BY total_revenue DESC
\"\"\").df()"""),
    md("""## 5.4 Reading Files Directly

DuckDB can read files without loading them into pandas first.
"""),
    code("""# Read CSV directly
duckdb.sql("SELECT * FROM 'data/raw/products.csv' LIMIT 5").df()"""),
    code("""# Read Parquet directly (first create one)
sales.to_parquet("/tmp/duckdb_demo.parquet", index=False)

duckdb.sql(\"\"\"
    SELECT region, COUNT(*) as cnt
    FROM '/tmp/duckdb_demo.parquet'
    GROUP BY region
\"\"\").df()"""),
    md("""## 5.5 Window Functions

Window functions compute values across rows related to the current row.
"""),
    code("""customers = pd.read_csv("data/raw/customers.csv")

# Rank customers by their number of orders
duckdb.sql(\"\"\"
    SELECT
        c.customer_id,
        c.name,
        COUNT(*) as order_count,
        ROW_NUMBER() OVER (ORDER BY COUNT(*) DESC) as rank
    FROM sales s
    JOIN customers c ON s.customer_id = c.customer_id
    GROUP BY c.customer_id, c.name
    ORDER BY rank
    LIMIT 10
\"\"\").df()"""),
    code("""# Other window functions
duckdb.sql(\"\"\"
    SELECT
        region,
        order_date,
        quantity,
        SUM(quantity) OVER (PARTITION BY region ORDER BY order_date) as running_total,
        AVG(quantity) OVER (PARTITION BY region) as region_avg
    FROM sales
    ORDER BY region, order_date
    LIMIT 15
\"\"\").df()"""),
    md("""## Ready for Exercises!

```bash
learn-pandas list 5
```
"""),
])

# ── Module 6: Delta Tables ───────────────────────────────────────

nb6 = make_nb([
    md("""# Module 6: Delta Tables

Delta Lake is an open-source storage layer that brings reliability to data lakes. It provides:
- **ACID transactions**: Safe concurrent reads/writes
- **Schema enforcement**: Prevents bad data from entering
- **Time travel**: Query previous versions of your data
- **Audit history**: Track all changes with a transaction log
"""),
    md("""## 6.1 The Problem Delta Solves

Imagine writing a Parquet file and your job crashes halfway. You get a corrupt file. Or two jobs write to the same directory simultaneously. You get inconsistent data.

Delta Lake wraps Parquet files with a transaction log (`_delta_log/`) that tracks every change atomically.
"""),
    md("""## 6.2 Writing a Delta Table"""),
    code("""import pandas as pd
import pyarrow as pa
from deltalake import write_deltalake, DeltaTable
from pathlib import Path

# Read source data
sales = pd.read_csv("data/raw/sales.csv")

# Convert to PyArrow table (deltalake works with Arrow)
table = pa.Table.from_pandas(sales)

# Write as Delta table
delta_path = "/tmp/demo_delta"
# Clean up if exists
import shutil
if Path(delta_path).exists():
    shutil.rmtree(delta_path)

write_deltalake(delta_path, table)
print(f"Delta table written to {delta_path}")"""),
    code("""# Look at what was created
import os
for root, dirs, files in os.walk(delta_path):
    level = root.replace(delta_path, "").count(os.sep)
    indent = " " * 2 * level
    print(f"{indent}{os.path.basename(root)}/")
    sub_indent = " " * 2 * (level + 1)
    for file in files:
        size = os.path.getsize(os.path.join(root, file))
        print(f"{sub_indent}{file} ({size:,} bytes)")"""),
    md("""## 6.3 Reading a Delta Table"""),
    code("""# Read back to pandas
dt = DeltaTable(delta_path)
df = dt.to_pandas()
print(f"Read {len(df)} rows")
print(f"Version: {dt.version()}")
df.head()"""),
    md("""## 6.4 Appending Data"""),
    code("""# Create new rows
new_sales = pd.DataFrame({
    "order_id": [501, 502, 503],
    "customer_id": [1, 2, 3],
    "product_id": [10, 20, 30],
    "quantity": [1, 2, 3],
    "region": ["North", "South", "East"],
    "order_date": ["2024-12-01", "2024-12-02", "2024-12-03"],
})

# Append to existing Delta table
new_table = pa.Table.from_pandas(new_sales)
write_deltalake(delta_path, new_table, mode="append")

# Check new version
dt = DeltaTable(delta_path)
print(f"Version after append: {dt.version()}")
print(f"Total rows: {len(dt.to_pandas())}")"""),
    md("""## 6.5 Time Travel

You can query any previous version of the table.
"""),
    code("""# Read version 0 (before append)
dt_v0 = DeltaTable(delta_path, version=0)
print(f"Version 0 rows: {len(dt_v0.to_pandas())}")

# Read latest version
dt_latest = DeltaTable(delta_path)
print(f"Latest version rows: {len(dt_latest.to_pandas())}")"""),
    md("""## 6.6 Querying Delta with DuckDB"""),
    code("""import duckdb

# Install and load the delta extension
duckdb.sql("INSTALL delta; LOAD delta;")

# Query Delta table with SQL
result = duckdb.sql(f\"\"\"
    SELECT region, COUNT(*) as cnt, SUM(quantity) as total_qty
    FROM delta_scan('{delta_path}')
    GROUP BY region
    ORDER BY total_qty DESC
\"\"\").df()
result"""),
    md("""## 6.7 Transaction History"""),
    code("""# View the history of all operations
dt = DeltaTable(delta_path)
history = dt.history()
for entry in history:
    print(f"Version {entry['version']}: {entry['operation']} at {entry.get('timestamp', 'N/A')}")"""),
    md("""## Key Takeaways

1. **Delta = Parquet + Transaction Log** - Same fast columnar format, with reliability guarantees
2. **`write_deltalake(path, table)`** - Write/create a Delta table
3. **`write_deltalake(path, table, mode="append")`** - Add rows
4. **`DeltaTable(path).to_pandas()`** - Read back to pandas
5. **`DeltaTable(path, version=N)`** - Time travel to version N
6. **`delta_scan('path')`** in DuckDB - Query Delta with SQL

## Ready for Exercises!

```bash
learn-pandas list 6
```
"""),
])

# ── Write all notebooks ──────────────────────────────────────────

notebooks = {
    "01_pandas_basics.ipynb": nb1,
    "02_transforms_joins.ipynb": nb2,
    "03_advanced_pandas.ipynb": nb3,
    "04_io_formats.ipynb": nb4,
    "05_duckdb_intro.ipynb": nb5,
    "06_delta_tables.ipynb": nb6,
}

for name, nb in notebooks.items():
    path = NOTEBOOKS_DIR / name
    nbf.write(nb, str(path))
    print(f"Wrote {path} ({len(nb.cells)} cells)")

print("\nAll notebooks generated!")

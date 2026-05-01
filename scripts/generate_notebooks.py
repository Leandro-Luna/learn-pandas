# /// script
# requires-python = ">=3.11"
# dependencies = ["nbformat"]
# ///
"""Generate Jupyter notebooks for all 5 learning modules."""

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
    md("""## 1.6 Basic Aggregations

Use `.groupby()` and `.agg()` for quick summaries.
"""),
    code("""products = pd.read_csv("data/raw/products.csv")

# Group by category and compute stats
stats = products.groupby("category")["price"].agg(["count", "mean", "min", "max"])
stats"""),
    md("""## Ready for Exercises!

You now have the basics to tackle Module 1 exercises. Run:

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
    md("""# Module 2: Transforms & Aggregations

This module covers merging DataFrames, complex aggregations, pivot tables, and ranking.
"""),
    md("""## 2.1 Merging DataFrames

`pd.merge()` joins two DataFrames like SQL JOIN.
"""),
    code("""import pandas as pd

sales = pd.read_csv("data/raw/sales.csv")
products = pd.read_csv("data/raw/products.csv")
customers = pd.read_csv("data/raw/customers.csv")

# Inner join sales with products on product_id
merged = pd.merge(sales, products, on="product_id")
print(f"Sales columns: {list(sales.columns)}")
print(f"Products columns: {list(products.columns)}")
print(f"Merged columns: {list(merged.columns)}")
merged.head()"""),
    code("""# Different join types: inner (default), left, right, outer
# Left join keeps all rows from the left DataFrame
left_joined = pd.merge(sales, products, on="product_id", how="left")
print(f"Left join rows: {len(left_joined)}")"""),
    md("""## 2.2 Computed Columns

Create new columns from existing ones.
"""),
    code("""# Add a revenue column
merged["revenue"] = merged["quantity"] * merged["price"]
merged[["order_id", "name", "quantity", "price", "revenue"]].head()"""),
    md("""## 2.3 GroupBy with Multiple Aggregations

Use `.agg()` with named aggregations for clear output.
"""),
    code("""# Revenue by region
revenue_by_region = (
    merged.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .rename(columns={"revenue": "total_revenue"})
)
revenue_by_region"""),
    code("""# Multiple aggregations using agg with named output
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
    md("""## 2.4 Pivot Tables

Pivot tables reshape data into a matrix format.
"""),
    code("""# Extract month from order_date
sales_dated = sales.copy()
sales_dated["month"] = pd.to_datetime(sales_dated["order_date"]).dt.month

# Pivot: rows=region, columns=month, values=count of orders
pivot = pd.pivot_table(
    sales_dated,
    index="region",
    columns="month",
    values="order_id",
    aggfunc="count",
    fill_value=0
)
pivot"""),
    md("""## 2.5 Ranking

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
    md("""## Ready for Exercises!

```bash
learn-pandas list 2
learn-pandas hint 2.1
```
"""),
])

# ── Module 3: I/O & File Formats ─────────────────────────────────

nb3 = make_nb([
    md("""# Module 3: I/O & File Formats

Learn about different data formats, their tradeoffs, and how to work with them.
"""),
    md("""## 3.1 CSV vs Parquet vs JSON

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
    md("""## 3.2 Writing and Reading Parquet"""),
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
    md("""## 3.3 JSON Serialization"""),
    code("""customers = pd.read_csv("data/raw/customers.csv")

# Different JSON orientations
print("records orient (most common for APIs):")
print(customers.head(2).to_json(orient="records", indent=2))"""),
    code("""# Round-trip: write and read back
json_str = customers.to_json(orient="records")
customers_back = pd.read_json(json_str)
print(f"Original shape: {customers.shape}")
print(f"Round-trip shape: {customers_back.shape}")"""),
    md("""## 3.4 Schema Enforcement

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
    "region": "object",      # string
    "order_date": "object",  # keep as string, convert separately if needed
}
df_typed = pd.read_csv("data/raw/sales.csv", dtype=dtypes)
print("\\nExplicit dtypes:")
print(df_typed.dtypes)"""),
    code("""# Check for null values
key_cols = ["order_id", "customer_id", "product_id"]
null_counts = df_typed[key_cols].isnull().sum()
print(f"Null counts in key columns:\\n{null_counts}")
print(f"\\nAny nulls? {df_typed[key_cols].isnull().any().any()}")"""),
    md("""## 3.5 Multi-File Output

Split data into separate files for partitioned storage.
"""),
    code("""# Split sales by region
for region, group in sales.groupby("region"):
    path = f"/tmp/sales_{region.lower()}.csv"
    group.to_csv(path, index=False)
    print(f"Wrote {len(group)} rows to {path}")"""),
    md("""## Ready for Exercises!

```bash
learn-pandas list 3
```
"""),
])

# ── Module 4: DuckDB Intro ───────────────────────────────────────

nb4 = make_nb([
    md("""# Module 4: DuckDB Intro

DuckDB is an embedded analytical database - think "SQLite for analytics". It can query pandas DataFrames, Parquet files, and CSV files directly with SQL.
"""),
    md("""## 4.1 Why DuckDB?

- **Zero setup**: No server, no configuration. Just `import duckdb`.
- **SQL for analytics**: If you know SQL, you can query any data.
- **Fast**: Optimized for analytical queries (columnar, vectorized).
- **Interop**: Works directly with pandas DataFrames, Parquet, CSV, JSON.
"""),
    md("""## 4.2 Querying DataFrames with SQL"""),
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
    md("""## 4.3 JOINs in DuckDB SQL"""),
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
    md("""## 4.4 Reading Files Directly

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
    md("""## 4.5 Window Functions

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
learn-pandas list 4
```
"""),
])

# ── Module 5: Delta Tables ───────────────────────────────────────

nb5 = make_nb([
    md("""# Module 5: Delta Tables

Delta Lake is an open-source storage layer that brings reliability to data lakes. It provides:
- **ACID transactions**: Safe concurrent reads/writes
- **Schema enforcement**: Prevents bad data from entering
- **Time travel**: Query previous versions of your data
- **Audit history**: Track all changes with a transaction log
"""),
    md("""## 5.1 The Problem Delta Solves

Imagine writing a Parquet file and your job crashes halfway. You get a corrupt file. Or two jobs write to the same directory simultaneously. You get inconsistent data.

Delta Lake wraps Parquet files with a transaction log (`_delta_log/`) that tracks every change atomically.
"""),
    md("""## 5.2 Writing a Delta Table"""),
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
    md("""## 5.3 Reading a Delta Table"""),
    code("""# Read back to pandas
dt = DeltaTable(delta_path)
df = dt.to_pandas()
print(f"Read {len(df)} rows")
print(f"Version: {dt.version()}")
df.head()"""),
    md("""## 5.4 Appending Data"""),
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
    md("""## 5.5 Time Travel

You can query any previous version of the table.
"""),
    code("""# Read version 0 (before append)
dt_v0 = DeltaTable(delta_path, version=0)
print(f"Version 0 rows: {len(dt_v0.to_pandas())}")

# Read latest version
dt_latest = DeltaTable(delta_path)
print(f"Latest version rows: {len(dt_latest.to_pandas())}")"""),
    md("""## 5.6 Querying Delta with DuckDB"""),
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
    md("""## 5.7 Transaction History"""),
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
learn-pandas list 5
```
"""),
])

# ── Write all notebooks ──────────────────────────────────────────

notebooks = {
    "01_pandas_basics.ipynb": nb1,
    "02_transforms_joins.ipynb": nb2,
    "03_io_formats.ipynb": nb3,
    "04_duckdb_intro.ipynb": nb4,
    "05_delta_tables.ipynb": nb5,
}

for name, nb in notebooks.items():
    path = NOTEBOOKS_DIR / name
    nbf.write(nb, str(path))
    print(f"Wrote {path} ({len(nb.cells)} cells)")

print("\nAll notebooks generated!")

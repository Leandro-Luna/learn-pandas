# Learn Pandas - Learning Plan

A hands-on curriculum for junior data engineers to learn data processing with Python, pandas, DuckDB, and Delta tables.

## Prerequisites

- Python 3.11+
- Basic Python knowledge (variables, functions, loops, dicts)
- Command line familiarity

## Setup

```bash
# Clone the repo and install
git clone <repo-url>
cd learn-pandas
uv sync

# Launch the CLI
uv run learn-pandas
```

## How It Works

1. **Learn**: Each module has a Jupyter notebook with theory and worked examples
2. **Practice**: Each module has 4 exercises with TODO markers for you to complete
3. **Validate**: Run validation to check your work against expected output
4. **Track**: View your progress dashboard anytime

### Commands

```bash
learn-pandas list              # See all exercises
learn-pandas learn 1           # Get notebook path for module 1
learn-pandas run 1.1           # Run exercise 1.1
learn-pandas validate 1.1     # Check your solution
learn-pandas hint 1.1         # Get a hint
learn-pandas progress         # View progress dashboard
```

---

## Module 1: Pandas Basics (4 exercises)

**Notebook**: `notebooks/01_pandas_basics.ipynb`

### What You'll Learn
- Reading CSV and JSON files with `pd.read_csv()` and `pd.read_json()`
- Inspecting DataFrames: `.head()`, `.info()`, `.describe()`, `.shape`
- Selecting columns and filtering rows with boolean indexing
- Sorting with `.sort_values()`
- Understanding and converting data types

### Exercises
| ID  | Title | Type | Description |
|-----|-------|------|-------------|
| 1.1 | Load and Filter Sales | file | Filter sales where quantity >= 3 |
| 1.2 | Select and Sort | file | Select columns and sort by quantity |
| 1.3 | Data Types and Info | pytest | Convert signup_date to datetime |
| 1.4 | Basic Statistics | file | Compute price stats per category |

---

## Module 2: Transforms & Aggregations (4 exercises)

**Notebook**: `notebooks/02_transforms_joins.ipynb`

### What You'll Learn
- Merging/joining DataFrames with `pd.merge()`
- GroupBy aggregations with `.groupby().agg()`
- Pivot tables with `pd.pivot_table()`
- Creating computed columns
- Ranking with `.rank()`

### Exercises
| ID  | Title | Type | Description |
|-----|-------|------|-------------|
| 2.1 | GroupBy Revenue | file | Compute revenue per region |
| 2.2 | Customer Order Summary | file | Order count and quantity per customer |
| 2.3 | Pivot Table | file | Orders by region and month |
| 2.4 | Ranking Products | pytest | Rank products by total quantity sold |

---

## Module 3: I/O & File Formats (4 exercises)

**Notebook**: `notebooks/03_io_formats.ipynb`

### What You'll Learn
- File format tradeoffs: CSV vs JSON vs Parquet
- Writing and reading Parquet files (columnar, compressed)
- JSON serialization with different orient options
- Schema enforcement with explicit dtypes
- Splitting data into multiple output files

### Exercises
| ID  | Title | Type | Description |
|-----|-------|------|-------------|
| 3.1 | CSV to Parquet | file | Convert sales CSV to Parquet |
| 3.2 | JSON Round-Trip | pytest | Write/read JSON, verify integrity |
| 3.3 | Schema Enforcement | pytest | Read with explicit dtypes, check nulls |
| 3.4 | Multi-File Output | file | Split sales by region into files |

---

## Module 4: DuckDB Intro (4 exercises)

**Notebook**: `notebooks/04_duckdb_intro.ipynb`

### What You'll Learn
- What DuckDB is and why it's useful for data engineering
- Querying pandas DataFrames with SQL
- Reading Parquet files directly with DuckDB (no pandas needed)
- Aggregations and JOINs in SQL
- Window functions (ROW_NUMBER, RANK, etc.)

### Exercises
| ID  | Title | Type | Description |
|-----|-------|------|-------------|
| 4.1 | SQL on DataFrames | pytest | Filter a DataFrame using DuckDB SQL |
| 4.2 | DuckDB Aggregations | file | Revenue per category via SQL |
| 4.3 | Read Parquet with DuckDB | pytest | Read parquet without pandas |
| 4.4 | DuckDB Window Functions | file | Rank customers using SQL window functions |

---

## Module 5: Delta Tables (4 exercises)

**Notebook**: `notebooks/05_delta_tables.ipynb`

### What You'll Learn
- What Delta Lake is and why it matters (ACID transactions, time travel, schema enforcement)
- Writing Delta tables with the `deltalake` Python library
- Reading Delta tables back to pandas
- Querying Delta tables with DuckDB
- Appending data and understanding versioning

### Exercises
| ID  | Title | Type | Description |
|-----|-------|------|-------------|
| 5.1 | Write a Delta Table | pytest | Write sales as a Delta table |
| 5.2 | Read a Delta Table | pytest | Read Delta back to pandas |
| 5.3 | Delta Table with DuckDB | pytest | Query Delta with DuckDB SQL |
| 5.4 | Append to Delta | pytest | Append rows and check versioning |

---

## Suggested Pace

- **Week 1**: Modules 1-2 (pandas fundamentals)
- **Week 2**: Module 3 (file formats)
- **Week 3**: Modules 4-5 (DuckDB and Delta)

## Tips

- Read the notebook before attempting exercises
- Use `learn-pandas hint <id>` if you're stuck
- The exercise files have TODO comments showing exactly what to implement
- For file-based exercises, always check the expected output format in the docstring
- Don't hesitate to experiment in a Python REPL or Jupyter before writing your solution

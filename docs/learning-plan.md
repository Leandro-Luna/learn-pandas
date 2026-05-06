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
2. **Practice**: Each module has exercises with TODO markers for you to complete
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

## Module 1: Pandas Basics (10 exercises)

**Notebook**: `notebooks/01_pandas_basics.ipynb`

### What You'll Learn
- Reading CSV files with `pd.read_csv()`
- Inspecting DataFrames: `.head()`, `.info()`, `.describe()`, `.shape`
- Selecting columns and filtering rows with boolean indexing
- Sorting with `.sort_values()`
- Understanding and converting data types
- Handling missing data (`dropna`, `fillna`)
- String operations with `.str` accessor
- Date operations with `.dt` accessor
- Conditional columns with `np.where()` / `np.select()`
- Value counts and frequency analysis
- Method chaining

### Exercises
| ID   | Title | Type | Description |
|------|-------|------|-------------|
| 1.1  | Load and Filter Sales | file | Filter sales where quantity >= 3 |
| 1.2  | Select and Sort | file | Select columns and sort by quantity |
| 1.3  | Data Types | pytest | Convert signup_date to datetime |
| 1.4  | Basic Statistics | file | Compute price stats per category |
| 1.5  | Missing Data | file | Drop null regions from sales_with_nulls.csv |
| 1.6  | String Operations | file | Uppercase product names and filter by prefix |
| 1.7  | Date Operations | file | Extract month/year and filter by date range |
| 1.8  | Conditional Columns | pytest | Add size column based on quantity thresholds |
| 1.9  | Frequency Analysis | file | Value counts of regions |
| 1.10 | Mini Pipeline | file | Chain: read, filter, compute, group, sort |

---

## Module 2: Transforms, Joins & Aggregations (10 exercises)

**Notebook**: `notebooks/02_transforms_joins.ipynb`

### What You'll Learn
- Join types: inner, left, outer, anti-join
- Multi-table joins (3+ tables)
- GroupBy with named aggregations
- `apply()` and `map()` functions
- Ranking with `.rank()`
- Date-based aggregations (monthly/quarterly)
- Crosstab frequency tables

### Exercises
| ID   | Title | Type | Description |
|------|-------|------|-------------|
| 2.1  | Inner Join | file | Join sales with products, compute revenue by region |
| 2.2  | Left Join | file | Left join sales with customers |
| 2.3  | Multi-Table Join | file | Join sales + products + customers |
| 2.4  | Anti-Join | pytest | Find customers with no orders |
| 2.5  | Customer Summary | file | Aggregate order count and total quantity per customer |
| 2.6  | Multi-Aggregation | file | Multiple agg functions per group |
| 2.7  | Apply and Map | pytest | Use map for region codes, apply for classification |
| 2.8  | Ranking Products | pytest | Rank products by total quantity sold |
| 2.9  | Monthly Aggregation | file | Sum quantity by month |
| 2.10 | Crosstab | file | Region x category frequency table |

---

## Module 3: Advanced Pandas (12 exercises)

**Notebook**: `notebooks/03_advanced_pandas.ipynb`

### What You'll Learn
- Pivot tables and reshaping
- Melt (unpivot) wide to long format
- Stack and unstack with MultiIndex
- Concatenation (vertical and horizontal)
- Window functions (rolling, expanding, EWM)
- Categorical data types
- MultiIndex DataFrames
- Explode (list columns to rows)
- Dimensional modeling (star schema)

### Exercises
| ID   | Title | Type | Description |
|------|-------|------|-------------|
| 3.1  | Pivot Table | file | Pivot orders by region and month |
| 3.2  | Melt | file | Unpivot wide monthly sales to long format |
| 3.3  | Stack/Unstack | pytest | Stack and unstack a MultiIndex |
| 3.4  | Concat | pytest | Concatenate split DataFrames |
| 3.5  | Window Functions | file | Rolling 7-day average and cumulative sum |
| 3.6  | Categorical | pytest | Convert to ordered categorical, verify memory savings |
| 3.7  | MultiIndex | pytest | Create and query a MultiIndex DataFrame |
| 3.8  | Explode | file | Explode comma-separated tags into rows |
| 3.9  | Star Schema Design | pytest | Design dimension and fact table structure |
| 3.10 | Dimension Tables | file | Build dim_product and dim_customer |
| 3.11 | Fact Table | file | Build fact_sales with foreign keys and measures |
| 3.12 | Star Schema Query | file | Query the star schema for revenue by category and quarter |

---

## Module 4: I/O & File Formats (4 exercises)

**Notebook**: `notebooks/04_io_formats.ipynb`

### What You'll Learn
- File format tradeoffs: CSV vs JSON vs Parquet
- Writing and reading Parquet files (columnar, compressed)
- JSON serialization with different orient options
- Schema enforcement with explicit dtypes
- Splitting data into multiple output files

### Exercises
| ID  | Title | Type | Description |
|-----|-------|------|-------------|
| 4.1 | CSV to Parquet | file | Convert sales CSV to Parquet |
| 4.2 | JSON Round-Trip | pytest | Write/read JSON, verify integrity |
| 4.3 | Schema Enforcement | pytest | Read with explicit dtypes, check nulls |
| 4.4 | Multi-File Output | file | Split sales by region into files |

---

## Module 5: DuckDB Intro (4 exercises)

**Notebook**: `notebooks/05_duckdb_intro.ipynb`

### What You'll Learn
- What DuckDB is and why it's useful for data engineering
- Querying pandas DataFrames with SQL
- Reading Parquet files directly with DuckDB (no pandas needed)
- Aggregations and JOINs in SQL
- Window functions (ROW_NUMBER, RANK, etc.)

### Exercises
| ID  | Title | Type | Description |
|-----|-------|------|-------------|
| 5.1 | SQL on DataFrames | pytest | Filter a DataFrame using DuckDB SQL |
| 5.2 | DuckDB Aggregations | file | Revenue per category via SQL |
| 5.3 | Read Parquet with DuckDB | pytest | Read parquet without pandas |
| 5.4 | DuckDB Window Functions | file | Rank customers using SQL window functions |

---

## Module 6: Delta Tables (4 exercises)

**Notebook**: `notebooks/06_delta_tables.ipynb`

### What You'll Learn
- What Delta Lake is and why it matters (ACID transactions, time travel, schema enforcement)
- Writing Delta tables with the `deltalake` Python library
- Reading Delta tables back to pandas
- Querying Delta tables with DuckDB
- Appending data and understanding versioning

### Exercises
| ID  | Title | Type | Description |
|-----|-------|------|-------------|
| 6.1 | Write a Delta Table | pytest | Write sales as a Delta table |
| 6.2 | Read a Delta Table | pytest | Read Delta back to pandas |
| 6.3 | Delta Table with DuckDB | pytest | Query Delta with DuckDB SQL |
| 6.4 | Append to Delta | pytest | Append rows and check versioning |

---

## Suggested Pace

- **Week 1**: Modules 1-2 (pandas fundamentals + transforms)
- **Week 2**: Module 3 (advanced pandas + dimensional modeling)
- **Week 3**: Module 4 (file formats)
- **Week 4**: Modules 5-6 (DuckDB and Delta)

## Tips

- Read the notebook before attempting exercises
- Use `learn-pandas hint <id>` if you're stuck
- The exercise files have TODO comments showing exactly what to implement
- For file-based exercises, always check the expected output format in the docstring
- Don't hesitate to experiment in a Python REPL or Jupyter before writing your solution
- Exercises 3.9-3.12 form a capstone sequence — do them in order

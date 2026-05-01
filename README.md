# Learn Pandas

Interactive data engineering trainer for learning pandas, DuckDB, and Delta tables through hands-on exercises.

## Quick Start

```bash
# Install dependencies
uv sync

# Launch the trainer
uv run learn-pandas
```

## How It Works

1. **Learn** - Open a Jupyter notebook to study concepts: `learn-pandas learn 1`
2. **Practice** - Fill in the TODO markers in exercise files under `exercises/`
3. **Run** - Execute your solution: `learn-pandas run 1.1`
4. **Validate** - Check your answer: `learn-pandas validate 1.1`
5. **Track** - View progress: `learn-pandas progress`

## Modules

| # | Module | Topics |
|---|--------|--------|
| 1 | Pandas Basics | Read CSV, filter, select, sort, dtypes |
| 2 | Transforms & Aggregations | Merge/join, groupby, pivot, ranking |
| 3 | I/O & File Formats | Parquet, JSON, schema enforcement, multi-file |
| 4 | DuckDB Intro | SQL on DataFrames, read parquet, window functions |
| 5 | Delta Tables | Write/read delta, DuckDB integration, append, versioning |

## Commands

```bash
learn-pandas list              # List all 20 exercises
learn-pandas list 2            # List module 2 exercises only
learn-pandas learn 1           # Show notebook path for module 1
learn-pandas run 1.1           # Run exercise 1.1
learn-pandas validate 1.1     # Validate your solution
learn-pandas hint 1.1         # Get a hint
learn-pandas progress         # Progress dashboard
learn-pandas reset            # Reset all progress
```

See [docs/learning-plan.md](docs/learning-plan.md) for the full curriculum.

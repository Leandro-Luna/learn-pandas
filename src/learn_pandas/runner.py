"""Exercise registry and runner for learn-pandas."""

from __future__ import annotations

import importlib
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

from learn_pandas.output_checker import ValidationResult, validate_file

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
EXERCISES_DIR = PROJECT_ROOT / "exercises"
STUDENT_OUTPUT = PROJECT_ROOT / "student_output"
EXPECTED_DIR = PROJECT_ROOT / "data" / "expected"


@dataclass
class Exercise:
    id: str  # e.g. "1.1"
    title: str
    description: str
    module: str  # e.g. "module_01_basics"
    filename: str  # e.g. "ex01_load_filter.py"
    validation_type: str  # "file" or "pytest"
    expected_output: str | None = None  # relative path under data/expected/
    test_name: str | None = None  # pytest node id
    hints: list[str] = field(default_factory=list)

    @property
    def path(self) -> Path:
        return EXERCISES_DIR / self.module / self.filename

    @property
    def student_output_path(self) -> Path | None:
        if self.expected_output:
            return STUDENT_OUTPUT / self.expected_output
        return None

    @property
    def expected_output_path(self) -> Path | None:
        if self.expected_output:
            return EXPECTED_DIR / self.expected_output
        return None


# ── Exercise Registry ──────────────────────────────────────────────

EXERCISES: list[Exercise] = [
    # ── Module 1: Pandas Basics (10 exercises) ────────────────────
    Exercise(
        id="1.1", title="Load and Filter Sales",
        description="Read sales.csv and filter orders with quantity >= 3. Save the result.",
        module="module_01_basics", filename="ex01_load_filter.py",
        validation_type="file", expected_output="module_01/ex01_filtered_sales.csv",
        hints=["Use pd.read_csv() and boolean indexing with df[df['column'] >= value]"],
    ),
    Exercise(
        id="1.2", title="Select and Sort",
        description="Select order_id, product_id, quantity from sales and sort by quantity descending.",
        module="module_01_basics", filename="ex02_select_sort.py",
        validation_type="file", expected_output="module_01/ex02_sorted_sales.csv",
        hints=["Use df[['col1', 'col2']] for selection and df.sort_values()"],
    ),
    Exercise(
        id="1.3", title="Data Types and Info",
        description="Load customers.csv, convert signup_date to datetime, return the DataFrame.",
        module="module_01_basics", filename="ex03_dtypes.py",
        validation_type="pytest", test_name="tests/test_module_01.py::test_ex03_dtypes",
        hints=["Use pd.to_datetime() on the signup_date column"],
    ),
    Exercise(
        id="1.4", title="Basic Statistics",
        description="Compute count, mean, min, max of product prices per category.",
        module="module_01_basics", filename="ex04_statistics.py",
        validation_type="file", expected_output="module_01/ex04_price_stats.csv",
        hints=["Use df.groupby().agg() with a dict of aggregation functions"],
    ),
    Exercise(
        id="1.5", title="Handling Missing Data",
        description="Clean sales_with_nulls.csv: fill null quantities with median, drop null regions.",
        module="module_01_basics", filename="ex05_missing_data.py",
        validation_type="pytest", test_name="tests/test_module_01.py::test_ex05_missing_data",
        hints=["Use df['col'].fillna(median) and df.dropna(subset=['region'])"],
    ),
    Exercise(
        id="1.6", title="String Operations",
        description="Use .str accessor to create name_lower, email_domain, has_gmail columns.",
        module="module_01_basics", filename="ex06_string_ops.py",
        validation_type="file", expected_output="module_01/ex06_string_ops.csv",
        hints=["Use .str.lower(), .str.split('@').str[1], .str.contains()"],
    ),
    Exercise(
        id="1.7", title="Date Operations",
        description="Extract year/month/day_of_week, create is_weekend, filter to Q1.",
        module="module_01_basics", filename="ex07_date_ops.py",
        validation_type="file", expected_output="module_01/ex07_date_ops.csv",
        hints=["Use .dt.year, .dt.month, .dt.dayofweek, filter with .isin([1,2,3])"],
    ),
    Exercise(
        id="1.8", title="Conditional Columns",
        description="Create size_category with pd.cut() and high_value boolean from line totals.",
        module="module_01_basics", filename="ex08_conditional.py",
        validation_type="pytest", test_name="tests/test_module_01.py::test_ex08_conditional",
        hints=["Use pd.cut(bins=[0,50,200,inf], labels=['small','medium','large'])"],
    ),
    Exercise(
        id="1.9", title="Value Counts & Frequency",
        description="Compute order_count, unique_customers, unique_products per region.",
        module="module_01_basics", filename="ex09_frequency.py",
        validation_type="file", expected_output="module_01/ex09_frequency.csv",
        hints=["Use .value_counts(), .nunique(), and merge the results"],
    ),
    Exercise(
        id="1.10", title="Mini Pipeline",
        description="Chain: merge, filter Electronics qty>=2, compute revenue, top 20.",
        module="module_01_basics", filename="ex10_pipeline.py",
        validation_type="file", expected_output="module_01/ex10_pipeline.csv",
        hints=["Try method chaining with .query(), .assign(), .sort_values(), .head()"],
    ),
    # ── Module 2: Joins, Transforms & Aggregations (10 exercises) ─
    Exercise(
        id="2.1", title="Inner Join: Revenue by Region",
        description="Join sales with products, compute total_revenue per region.",
        module="module_02_transforms", filename="ex01_groupby_revenue.py",
        validation_type="file", expected_output="module_02/ex01_revenue_by_region.csv",
        hints=["Merge sales with products on product_id, then groupby region"],
    ),
    Exercise(
        id="2.2", title="Left Join: All Customers",
        description="Left join customers with sales, show all customers including those with 0 orders.",
        module="module_02_transforms", filename="ex02_left_join.py",
        validation_type="file", expected_output="module_02/ex02_left_join.csv",
        hints=["Use how='left' in pd.merge(), then fillna(0) for missing counts"],
    ),
    Exercise(
        id="2.3", title="Multi-Key Join",
        description="3-way join: sales -> products -> customers. Compute revenue per order.",
        module="module_02_transforms", filename="ex03_multi_join.py",
        validation_type="file", expected_output="module_02/ex03_multi_join.csv",
        hints=["Chain two pd.merge() calls, use suffixes to handle duplicate 'name' columns"],
    ),
    Exercise(
        id="2.4", title="Anti-Join: No Orders",
        description="Find customers who have zero orders using merge indicator.",
        module="module_02_transforms", filename="ex04_anti_join.py",
        validation_type="pytest", test_name="tests/test_module_02.py::test_ex04_anti_join",
        hints=["Use pd.merge(how='left', indicator=True), filter _merge=='left_only'"],
    ),
    Exercise(
        id="2.5", title="Customer Order Summary",
        description="Join sales with customers, count orders and total quantity per customer.",
        module="module_02_transforms", filename="ex05_customer_summary.py",
        validation_type="file", expected_output="module_02/ex05_customer_summary.csv",
        hints=["Use merge + groupby + agg with named aggregations"],
    ),
    Exercise(
        id="2.6", title="GroupBy Multiple Aggs",
        description="Compute total_orders, total_quantity, total/avg/max revenue per category.",
        module="module_02_transforms", filename="ex06_multi_agg.py",
        validation_type="file", expected_output="module_02/ex06_multi_agg.csv",
        hints=["Use .agg(name=('col', 'func')) for named aggregations"],
    ),
    Exercise(
        id="2.7", title="Apply and Map",
        description="Create price_tier and display_name columns using .apply() and custom functions.",
        module="module_02_transforms", filename="ex07_apply_map.py",
        validation_type="pytest", test_name="tests/test_module_02.py::test_ex07_apply_map",
        hints=["Use df['col'].apply(func) for column-wise, df.apply(func, axis=1) for row-wise"],
    ),
    Exercise(
        id="2.8", title="Ranking Products",
        description="Rank products by total quantity sold, add a rank column.",
        module="module_02_transforms", filename="ex08_ranking.py",
        validation_type="pytest", test_name="tests/test_module_02.py::test_ex08_ranking",
        hints=["Use groupby + sum for totals, then df['rank'] = df['total'].rank()"],
    ),
    Exercise(
        id="2.9", title="Date-Based Aggregation",
        description="Monthly orders, revenue, and cumulative revenue over time.",
        module="module_02_transforms", filename="ex09_monthly.py",
        validation_type="file", expected_output="module_02/ex09_monthly.csv",
        hints=["Use .dt.strftime('%Y-%m') for year_month, .cumsum() for running total"],
    ),
    Exercise(
        id="2.10", title="Cross-Tab Analysis",
        description="Cross-tabulation of region vs category with totals.",
        module="module_02_transforms", filename="ex10_crosstab.py",
        validation_type="file", expected_output="module_02/ex10_crosstab.csv",
        hints=["Use pd.crosstab(), add total column with .sum(axis=1)"],
    ),
    # ── Module 3: Advanced Pandas (12 exercises) ──────────────────
    Exercise(
        id="3.1", title="Pivot Table",
        description="Create a pivot table: rows=region, columns=month, values=order count.",
        module="module_03_advanced", filename="ex01_pivot.py",
        validation_type="file", expected_output="module_03/ex01_pivot_orders.csv",
        hints=["Extract month from order_date, then use pd.pivot_table()"],
    ),
    Exercise(
        id="3.2", title="Melt (Unpivot)",
        description="Convert wide monthly_sales_wide.csv to long format with pd.melt().",
        module="module_03_advanced", filename="ex02_melt.py",
        validation_type="file", expected_output="module_03/ex02_melted.csv",
        hints=["Use pd.melt(id_vars=['category'], var_name='month', value_name='total_quantity')"],
    ),
    Exercise(
        id="3.3", title="Stack and Unstack",
        description="Pivot then stack to reshape between wide and long with MultiIndex.",
        module="module_03_advanced", filename="ex03_stack_unstack.py",
        validation_type="pytest", test_name="tests/test_module_03.py::test_ex03_stack_unstack",
        hints=["Create pivot table, then .stack() to go back to long format"],
    ),
    Exercise(
        id="3.4", title="Concat and Append",
        description="Split, concat vertically, then build and merge summary DataFrames.",
        module="module_03_advanced", filename="ex04_concat.py",
        validation_type="pytest", test_name="tests/test_module_03.py::test_ex04_concat",
        hints=["Use pd.concat([df1, df2], ignore_index=True) for vertical stacking"],
    ),
    Exercise(
        id="3.5", title="Window Functions",
        description="Compute daily revenue with cumulative sum and 7-day rolling average.",
        module="module_03_advanced", filename="ex05_window.py",
        validation_type="file", expected_output="module_03/ex05_window.csv",
        hints=["Use .cumsum() and .rolling(7).mean()"],
    ),
    Exercise(
        id="3.6", title="Categorical Data",
        description="Convert to Categorical type, create ordered price tiers, measure memory savings.",
        module="module_03_advanced", filename="ex06_categorical.py",
        validation_type="pytest", test_name="tests/test_module_03.py::test_ex06_categorical",
        hints=["Use pd.Categorical(values, categories=[...], ordered=True)"],
    ),
    Exercise(
        id="3.7", title="MultiIndex Operations",
        description="Set MultiIndex, use .xs() for cross-section selection.",
        module="module_03_advanced", filename="ex07_multiindex.py",
        validation_type="pytest", test_name="tests/test_module_03.py::test_ex07_multiindex",
        hints=["Use df.set_index(['col1','col2']), then .xs('value', level='col1')"],
    ),
    Exercise(
        id="3.8", title="Explode and Normalize",
        description="Split comma-separated tags into rows with .explode(), count tag frequency.",
        module="module_03_advanced", filename="ex08_explode.py",
        validation_type="file", expected_output="module_03/ex08_exploded_tags.csv",
        hints=["Use .str.split(',') then .explode('tags')"],
    ),
    Exercise(
        id="3.9", title="Star Schema Design",
        description="Design a star schema: define fact_sales and 3 dimension tables.",
        module="module_03_advanced", filename="ex09_star_schema.py",
        validation_type="pytest", test_name="tests/test_module_03.py::test_ex09_star_schema",
        hints=["Return a dict with table names as keys and column name lists as values"],
    ),
    Exercise(
        id="3.10", title="Build Dimension Tables",
        description="Extract dim_customer, dim_product, dim_date with surrogate keys.",
        module="module_03_advanced", filename="ex10_dim_tables.py",
        validation_type="file", expected_output="module_03/ex10_dim_customer.csv",
        hints=["Add a surrogate key column starting at 1 with range(1, len(df)+1)"],
    ),
    Exercise(
        id="3.11", title="Build Fact Table",
        description="Create fact_sales by looking up surrogate keys from dimension tables.",
        module="module_03_advanced", filename="ex11_fact_table.py",
        validation_type="file", expected_output="module_03/ex11_fact_sales.csv",
        hints=["Merge with each dim table to get surrogate keys, then select fact columns"],
    ),
    Exercise(
        id="3.12", title="Query Star Schema",
        description="Join fact + dims to answer: total revenue per country per quarter.",
        module="module_03_advanced", filename="ex12_star_query.py",
        validation_type="file", expected_output="module_03/ex12_star_query.csv",
        hints=["Join fact_sales with dim_customer and dim_date, groupby country+quarter"],
    ),
    # ── Module 4: I/O & File Formats (4 exercises) ────────────────
    Exercise(
        id="4.1", title="CSV to Parquet",
        description="Read sales.csv and write it as a parquet file with snappy compression.",
        module="module_04_io", filename="ex01_csv_to_parquet.py",
        validation_type="file", expected_output="module_04/ex01_sales.parquet",
        hints=["Use df.to_parquet() with compression='snappy'"],
    ),
    Exercise(
        id="4.2", title="JSON Round-Trip",
        description="Read customers.csv, write as JSON (records orient), read it back.",
        module="module_04_io", filename="ex02_json_roundtrip.py",
        validation_type="pytest", test_name="tests/test_module_04.py::test_ex02_json_roundtrip",
        hints=["Use df.to_json(orient='records') and pd.read_json()"],
    ),
    Exercise(
        id="4.3", title="Schema Enforcement",
        description="Read sales.csv with explicit dtypes and validate no nulls in key columns.",
        module="module_04_io", filename="ex03_schema.py",
        validation_type="pytest", test_name="tests/test_module_04.py::test_ex03_schema",
        hints=["Pass dtype= dict to read_csv, use df.isnull().sum() to check"],
    ),
    Exercise(
        id="4.4", title="Multi-File Output",
        description="Split sales by region and write each region to a separate CSV file.",
        module="module_04_io", filename="ex04_multi_file.py",
        validation_type="file", expected_output="module_04/ex04_region_north.csv",
        hints=["Loop over df.groupby('region') and write each group"],
    ),
    # ── Module 5: DuckDB Intro (4 exercises) ──────────────────────
    Exercise(
        id="5.1", title="SQL on DataFrames",
        description="Use DuckDB to query a pandas DataFrame with SQL. Filter sales > quantity 2.",
        module="module_05_duckdb", filename="ex01_sql_query.py",
        validation_type="pytest", test_name="tests/test_module_05.py::test_ex01_sql_query",
        hints=["duckdb.sql('SELECT * FROM df WHERE quantity > 2').df()"],
    ),
    Exercise(
        id="5.2", title="DuckDB Aggregations",
        description="Use DuckDB SQL to compute revenue per product category.",
        module="module_05_duckdb", filename="ex02_duckdb_agg.py",
        validation_type="file", expected_output="module_05/ex02_category_revenue.csv",
        hints=["JOIN sales with products in SQL, GROUP BY category"],
    ),
    Exercise(
        id="5.3", title="Read Parquet with DuckDB",
        description="Use DuckDB to read a parquet file directly (without pandas) and return results.",
        module="module_05_duckdb", filename="ex03_read_parquet.py",
        validation_type="pytest", test_name="tests/test_module_05.py::test_ex03_read_parquet",
        hints=["duckdb.sql(\"SELECT * FROM 'path/to/file.parquet'\")"],
    ),
    Exercise(
        id="5.4", title="DuckDB Window Functions",
        description="Use DuckDB window functions to rank customers by order count.",
        module="module_05_duckdb", filename="ex04_window.py",
        validation_type="file", expected_output="module_05/ex04_customer_ranks.csv",
        hints=["Use ROW_NUMBER() OVER (ORDER BY count DESC) in SQL"],
    ),
    # ── Module 6: Delta Tables (4 exercises) ──────────────────────
    Exercise(
        id="6.1", title="Write a Delta Table",
        description="Write sales data as a Delta table using the deltalake library.",
        module="module_06_delta", filename="ex01_write_delta.py",
        validation_type="pytest", test_name="tests/test_module_06.py::test_ex01_write_delta",
        hints=["Use deltalake.write_deltalake(path, df) with a PyArrow table"],
    ),
    Exercise(
        id="6.2", title="Read a Delta Table",
        description="Read a Delta table back into a pandas DataFrame.",
        module="module_06_delta", filename="ex02_read_delta.py",
        validation_type="pytest", test_name="tests/test_module_06.py::test_ex02_read_delta",
        hints=["Use deltalake.DeltaTable(path).to_pandas()"],
    ),
    Exercise(
        id="6.3", title="Delta Table with DuckDB",
        description="Query a Delta table using DuckDB's delta extension.",
        module="module_06_delta", filename="ex03_delta_duckdb.py",
        validation_type="pytest", test_name="tests/test_module_06.py::test_ex03_delta_duckdb",
        hints=["Use duckdb.sql(\"SELECT * FROM delta_scan('path')\")"],
    ),
    Exercise(
        id="6.4", title="Append to Delta",
        description="Append new rows to an existing Delta table and verify version history.",
        module="module_06_delta", filename="ex04_append_delta.py",
        validation_type="pytest", test_name="tests/test_module_06.py::test_ex04_append_delta",
        hints=["Use write_deltalake with mode='append', check dt.version()"],
    ),
]

EXERCISE_MAP: dict[str, Exercise] = {ex.id: ex for ex in EXERCISES}


def get_exercise(exercise_id: str) -> Exercise | None:
    return EXERCISE_MAP.get(exercise_id)


def get_module_exercises(module_num: int) -> list[Exercise]:
    prefix = f"{module_num}."
    return [ex for ex in EXERCISES if ex.id.startswith(prefix)]


def run_exercise(exercise: Exercise) -> bool:
    """Run an exercise script."""
    if not exercise.path.exists():
        print(f"Exercise file not found: {exercise.path}")
        return False

    result = subprocess.run(
        [sys.executable, str(exercise.path)],
        cwd=str(PROJECT_ROOT),
        capture_output=True,
        text=True,
    )

    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr)

    return result.returncode == 0


def validate_exercise(exercise: Exercise) -> ValidationResult:
    """Validate an exercise result."""
    if exercise.validation_type == "file":
        if not exercise.student_output_path or not exercise.expected_output_path:
            return ValidationResult(
                passed=False,
                message="Exercise misconfigured: no output paths",
                details=[],
            )
        return validate_file(exercise.student_output_path, exercise.expected_output_path)

    elif exercise.validation_type == "pytest":
        if not exercise.test_name:
            return ValidationResult(
                passed=False,
                message="Exercise misconfigured: no test name",
                details=[],
            )
        result = subprocess.run(
            [sys.executable, "-m", "pytest", exercise.test_name, "-v", "--tb=short"],
            cwd=str(PROJECT_ROOT),
            capture_output=True,
            text=True,
        )
        passed = result.returncode == 0
        output_lines = (result.stdout + result.stderr).strip().split("\n")
        # Show last few lines which contain the result summary
        summary = output_lines[-5:] if len(output_lines) > 5 else output_lines
        return ValidationResult(
            passed=passed,
            message="Tests passed!" if passed else "Tests failed",
            details=summary,
        )

    return ValidationResult(
        passed=False,
        message=f"Unknown validation type: {exercise.validation_type}",
        details=[],
    )

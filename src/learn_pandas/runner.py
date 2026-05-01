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
    # Module 1: Pandas Basics
    Exercise(
        id="1.1",
        title="Load and Filter Sales",
        description="Read sales.csv and filter orders with quantity >= 3. Save the result.",
        module="module_01_basics",
        filename="ex01_load_filter.py",
        validation_type="file",
        expected_output="module_01/ex01_filtered_sales.csv",
        hints=["Use pd.read_csv() and boolean indexing with df[df['column'] >= value]"],
    ),
    Exercise(
        id="1.2",
        title="Select and Sort",
        description="Select order_id, product_id, quantity from sales and sort by quantity descending.",
        module="module_01_basics",
        filename="ex02_select_sort.py",
        validation_type="file",
        expected_output="module_01/ex02_sorted_sales.csv",
        hints=["Use df[['col1', 'col2']] for selection and df.sort_values()"],
    ),
    Exercise(
        id="1.3",
        title="Data Types and Info",
        description="Load customers.csv, convert signup_date to datetime, return the DataFrame.",
        module="module_01_basics",
        filename="ex03_dtypes.py",
        validation_type="pytest",
        test_name="tests/test_module_01.py::test_ex03_dtypes",
        hints=["Use pd.to_datetime() on the signup_date column"],
    ),
    Exercise(
        id="1.4",
        title="Basic Statistics",
        description="Compute count, mean, min, max of product prices per category.",
        module="module_01_basics",
        filename="ex04_statistics.py",
        validation_type="file",
        expected_output="module_01/ex04_price_stats.csv",
        hints=["Use df.groupby().agg() with a dict of aggregation functions"],
    ),
    # Module 2: Transforms & Aggregations
    Exercise(
        id="2.1",
        title="GroupBy Revenue",
        description="Join sales with products, compute total_revenue (quantity * price) per region.",
        module="module_02_transforms",
        filename="ex01_groupby_revenue.py",
        validation_type="file",
        expected_output="module_02/ex01_revenue_by_region.csv",
        hints=["Merge sales with products on product_id, then groupby region"],
    ),
    Exercise(
        id="2.2",
        title="Customer Order Summary",
        description="Join sales with customers, count orders and total quantity per customer.",
        module="module_02_transforms",
        filename="ex02_customer_summary.py",
        validation_type="file",
        expected_output="module_02/ex02_customer_summary.csv",
        hints=["Use merge + groupby + agg with named aggregations"],
    ),
    Exercise(
        id="2.3",
        title="Pivot Table",
        description="Create a pivot table: rows=region, columns=month, values=order count.",
        module="module_02_transforms",
        filename="ex03_pivot.py",
        validation_type="file",
        expected_output="module_02/ex03_pivot_orders.csv",
        hints=["Extract month from order_date, then use pd.pivot_table()"],
    ),
    Exercise(
        id="2.4",
        title="Ranking Products",
        description="Rank products by total quantity sold, add a rank column.",
        module="module_02_transforms",
        filename="ex04_ranking.py",
        validation_type="pytest",
        test_name="tests/test_module_02.py::test_ex04_ranking",
        hints=["Use groupby + sum for totals, then df['rank'] = df['total'].rank()"],
    ),
    # Module 3: I/O & File Formats
    Exercise(
        id="3.1",
        title="CSV to Parquet",
        description="Read sales.csv and write it as a parquet file with snappy compression.",
        module="module_03_io",
        filename="ex01_csv_to_parquet.py",
        validation_type="file",
        expected_output="module_03/ex01_sales.parquet",
        hints=["Use df.to_parquet() with compression='snappy'"],
    ),
    Exercise(
        id="3.2",
        title="JSON Round-Trip",
        description="Read customers.csv, write as JSON (records orient), read it back.",
        module="module_03_io",
        filename="ex02_json_roundtrip.py",
        validation_type="pytest",
        test_name="tests/test_module_03.py::test_ex02_json_roundtrip",
        hints=["Use df.to_json(orient='records') and pd.read_json()"],
    ),
    Exercise(
        id="3.3",
        title="Schema Enforcement",
        description="Read sales.csv with explicit dtypes and validate no nulls in key columns.",
        module="module_03_io",
        filename="ex03_schema.py",
        validation_type="pytest",
        test_name="tests/test_module_03.py::test_ex03_schema",
        hints=["Pass dtype= dict to read_csv, use df.isnull().sum() to check"],
    ),
    Exercise(
        id="3.4",
        title="Multi-File Output",
        description="Split sales by region and write each region to a separate CSV file.",
        module="module_03_io",
        filename="ex04_multi_file.py",
        validation_type="file",
        expected_output="module_03/ex04_region_north.csv",
        hints=["Loop over df.groupby('region') and write each group"],
    ),
    # Module 4: DuckDB Intro
    Exercise(
        id="4.1",
        title="SQL on DataFrames",
        description="Use DuckDB to query a pandas DataFrame with SQL. Filter sales > quantity 2.",
        module="module_04_duckdb",
        filename="ex01_sql_query.py",
        validation_type="pytest",
        test_name="tests/test_module_04.py::test_ex01_sql_query",
        hints=["duckdb.sql('SELECT * FROM df WHERE quantity > 2').df()"],
    ),
    Exercise(
        id="4.2",
        title="DuckDB Aggregations",
        description="Use DuckDB SQL to compute revenue per product category.",
        module="module_04_duckdb",
        filename="ex02_duckdb_agg.py",
        validation_type="file",
        expected_output="module_04/ex02_category_revenue.csv",
        hints=["JOIN sales with products in SQL, GROUP BY category"],
    ),
    Exercise(
        id="4.3",
        title="Read Parquet with DuckDB",
        description="Use DuckDB to read a parquet file directly (without pandas) and return results.",
        module="module_04_duckdb",
        filename="ex03_read_parquet.py",
        validation_type="pytest",
        test_name="tests/test_module_04.py::test_ex03_read_parquet",
        hints=["duckdb.sql(\"SELECT * FROM 'path/to/file.parquet'\")"],
    ),
    Exercise(
        id="4.4",
        title="DuckDB Window Functions",
        description="Use DuckDB window functions to rank customers by order count.",
        module="module_04_duckdb",
        filename="ex04_window.py",
        validation_type="file",
        expected_output="module_04/ex04_customer_ranks.csv",
        hints=["Use ROW_NUMBER() OVER (ORDER BY count DESC) in SQL"],
    ),
    # Module 5: Delta Tables
    Exercise(
        id="5.1",
        title="Write a Delta Table",
        description="Write sales data as a Delta table using the deltalake library.",
        module="module_05_delta",
        filename="ex01_write_delta.py",
        validation_type="pytest",
        test_name="tests/test_module_05.py::test_ex01_write_delta",
        hints=["Use deltalake.write_deltalake(path, df) with a PyArrow table"],
    ),
    Exercise(
        id="5.2",
        title="Read a Delta Table",
        description="Read a Delta table back into a pandas DataFrame.",
        module="module_05_delta",
        filename="ex02_read_delta.py",
        validation_type="pytest",
        test_name="tests/test_module_05.py::test_ex02_read_delta",
        hints=["Use deltalake.DeltaTable(path).to_pandas()"],
    ),
    Exercise(
        id="5.3",
        title="Delta Table with DuckDB",
        description="Query a Delta table using DuckDB's delta extension.",
        module="module_05_delta",
        filename="ex03_delta_duckdb.py",
        validation_type="pytest",
        test_name="tests/test_module_05.py::test_ex03_delta_duckdb",
        hints=["Use duckdb.sql(\"SELECT * FROM delta_scan('path')\")"],
    ),
    Exercise(
        id="5.4",
        title="Append to Delta",
        description="Append new rows to an existing Delta table and verify version history.",
        module="module_05_delta",
        filename="ex04_append_delta.py",
        validation_type="pytest",
        test_name="tests/test_module_05.py::test_ex04_append_delta",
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

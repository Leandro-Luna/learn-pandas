"""Output validation for file-based exercises."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path

import pandas as pd


@dataclass
class ValidationResult:
    passed: bool
    message: str
    details: list[str]


def _hash_df(df: pd.DataFrame) -> str:
    """Deterministic hash of a DataFrame's content."""
    # Sort by all columns for deterministic ordering
    df_sorted = df.sort_values(by=list(df.columns)).reset_index(drop=True)
    content = df_sorted.to_csv(index=False)
    return hashlib.sha256(content.encode()).hexdigest()[:16]


def validate_file(
    student_path: Path,
    expected_path: Path,
    check_schema: bool = True,
    check_row_count: bool = True,
    check_content: bool = True,
) -> ValidationResult:
    """Compare a student output file against expected output.

    Supports CSV and Parquet files.
    """
    details: list[str] = []

    # --- File existence ---
    if not student_path.exists():
        return ValidationResult(
            passed=False,
            message=f"Output file not found: {student_path}",
            details=[f"Expected file at: {student_path}"],
        )

    if not expected_path.exists():
        return ValidationResult(
            passed=False,
            message=f"Expected file not found: {expected_path} (internal error)",
            details=[],
        )

    # --- Read both files ---
    try:
        student_df = _read_file(student_path)
    except Exception as e:
        return ValidationResult(
            passed=False,
            message=f"Could not read student file: {e}",
            details=[],
        )

    expected_df = _read_file(expected_path)

    # --- Schema check ---
    if check_schema:
        expected_cols = list(expected_df.columns)
        student_cols = list(student_df.columns)
        if student_cols != expected_cols:
            details.append(f"Expected columns: {expected_cols}")
            details.append(f"Got columns:      {student_cols}")
            return ValidationResult(
                passed=False,
                message="Column mismatch",
                details=details,
            )
        details.append(f"Schema OK ({len(expected_cols)} columns)")

    # --- Row count ---
    if check_row_count:
        if len(student_df) != len(expected_df):
            details.append(f"Expected {len(expected_df)} rows, got {len(student_df)}")
            return ValidationResult(
                passed=False,
                message="Row count mismatch",
                details=details,
            )
        details.append(f"Row count OK ({len(expected_df)} rows)")

    # --- Content hash ---
    if check_content:
        student_hash = _hash_df(student_df)
        expected_hash = _hash_df(expected_df)
        if student_hash != expected_hash:
            # Show first differing rows for debugging
            diff = _find_first_diff(student_df, expected_df)
            details.append("Content does not match expected output")
            if diff:
                details.append(f"First difference at row ~{diff}")
            return ValidationResult(
                passed=False,
                message="Content mismatch",
                details=details,
            )
        details.append("Content hash matches")

    return ValidationResult(passed=True, message="All checks passed!", details=details)


def validate_schema_only(
    student_path: Path,
    expected_columns: list[str],
    expected_row_count: int | None = None,
) -> ValidationResult:
    """Lighter validation: just check columns and optionally row count."""
    details: list[str] = []

    if not student_path.exists():
        return ValidationResult(
            passed=False,
            message=f"Output file not found: {student_path}",
            details=[],
        )

    try:
        df = _read_file(student_path)
    except Exception as e:
        return ValidationResult(
            passed=False, message=f"Could not read file: {e}", details=[]
        )

    if list(df.columns) != expected_columns:
        details.append(f"Expected: {expected_columns}")
        details.append(f"Got:      {list(df.columns)}")
        return ValidationResult(passed=False, message="Column mismatch", details=details)

    if expected_row_count is not None and len(df) != expected_row_count:
        details.append(f"Expected {expected_row_count} rows, got {len(df)}")
        return ValidationResult(passed=False, message="Row count mismatch", details=details)

    details.append("Schema and row count OK")
    return ValidationResult(passed=True, message="All checks passed!", details=details)


def _read_file(path: Path) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    elif suffix == ".parquet":
        return pd.read_parquet(path)
    elif suffix == ".json":
        return pd.read_json(path)
    else:
        raise ValueError(f"Unsupported file format: {suffix}")


def _find_first_diff(student: pd.DataFrame, expected: pd.DataFrame) -> int | None:
    """Return index of first differing row (after sorting)."""
    s = student.sort_values(by=list(student.columns)).reset_index(drop=True)
    e = expected.sort_values(by=list(expected.columns)).reset_index(drop=True)
    min_len = min(len(s), len(e))
    for i in range(min_len):
        if not s.iloc[i].equals(e.iloc[i]):
            return i
    return None

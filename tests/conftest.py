"""Shared test fixtures."""

import sys
from pathlib import Path

# Ensure exercises are importable
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "exercises" / "module_01_basics"))
sys.path.insert(0, str(PROJECT_ROOT / "exercises" / "module_02_transforms"))
sys.path.insert(0, str(PROJECT_ROOT / "exercises" / "module_03_io"))
sys.path.insert(0, str(PROJECT_ROOT / "exercises" / "module_04_duckdb"))
sys.path.insert(0, str(PROJECT_ROOT / "exercises" / "module_05_delta"))

"""Progress tracking for learn-pandas exercises."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROGRESS_FILE = Path(".progress.json")


def _load() -> dict[str, Any]:
    if PROGRESS_FILE.exists():
        return json.loads(PROGRESS_FILE.read_text())
    return {}


def _save(data: dict[str, Any]) -> None:
    PROGRESS_FILE.write_text(json.dumps(data, indent=2) + "\n")


def mark(exercise_id: str, passed: bool) -> None:
    """Record an exercise result."""
    data = _load()
    data[exercise_id] = {
        "status": "passed" if passed else "failed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    _save(data)


def get_all() -> dict[str, Any]:
    """Return all progress entries."""
    return _load()


def reset() -> None:
    """Clear all progress."""
    if PROGRESS_FILE.exists():
        PROGRESS_FILE.unlink()

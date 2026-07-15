"""Generic JSON file read/write helpers used by all repositories.

Kept intentionally tiny: repositories own the schema, this module only
knows how to persist/load a list of plain dicts to/from a JSON file.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_json(path: Path, default: Any) -> Any:
    """Load JSON content from ``path``. Returns ``default`` if file is missing."""
    if not Path(path).exists():
        return default
    with open(path, "r", encoding="utf-8") as f:
        content = f.read().strip()
        if not content:
            return default
        return json.loads(content)


def save_json(path: Path, data: Any) -> None:
    """Persist ``data`` as pretty JSON to ``path``, creating parent dirs."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

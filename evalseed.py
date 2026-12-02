"""evalseed — a correction becomes the next eval row."""
from __future__ import annotations

import json
from pathlib import Path


def correct(path: Path, task: str, bad: str, fix: str) -> dict:
    if not task.strip() or not bad.strip() or not fix.strip():
        raise ValueError("task, bad, and fix required")
    if bad.strip() == fix.strip():
        raise ValueError("fix must differ from the bad answer")
    row = {"task": task.strip(), "bad": bad.strip(), "fix": fix.strip()}
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row) + "\n")
    return row


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

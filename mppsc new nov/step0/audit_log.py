"""Structured append-only JSONL audit logger for MPPSC Factory Studio (Steps 0 to 5)."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock
from typing import Any

_LOCK = Lock()


def _log_path(runtime_dir: Path) -> Path:
    p = runtime_dir / "logs" / "factory_audit.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def log_event(
    runtime_dir: Path,
    category: str,
    action: str,
    status: str,
    detail: dict[str, Any] | None = None,
    duration_ms: float | None = None,
) -> dict[str, Any]:
    """Append a structured audit event to runtime/logs/factory_audit.jsonl."""
    entry: dict[str, Any] = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "category": str(category),
        "action": str(action),
        "status": str(status),
    }
    if duration_ms is not None:
        entry["duration_ms"] = round(float(duration_ms), 1)
    if detail:
        entry["detail"] = detail

    line = json.dumps(entry, ensure_ascii=False)
    path = _log_path(runtime_dir)
    with _LOCK:
        with path.open("a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    return entry


def read_recent(runtime_dir: Path, limit: int = 150, category: str | None = None) -> list[dict[str, Any]]:
    """Return the most recent audit log entries (newest first)."""
    path = _log_path(runtime_dir)
    if not path.is_file():
        return []
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return []
    out: list[dict[str, Any]] = []
    for raw in reversed(lines):
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError:
            continue
        if category and obj.get("category") != category:
            continue
        out.append(obj)
        if len(out) >= limit:
            break
    return out

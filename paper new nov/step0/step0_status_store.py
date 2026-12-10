"""Thread-safe persistence for per-book Step 0 validation and testing status with cache tracking."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock
from typing import Any

_LOCK = Lock()


def _store_path(runtime_dir: Path) -> Path:
    p = runtime_dir / "validation_reports" / "per_book_status.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def load_all(runtime_dir: Path) -> dict[str, dict[str, Any]]:
    path = _store_path(runtime_dir)
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def _save_all(runtime_dir: Path, data: dict[str, dict[str, Any]]) -> None:
    path = _store_path(runtime_dir)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)


def file_fingerprint(md_path: Path | None) -> str:
    if md_path is None or not md_path.is_file():
        return ""
    try:
        st = md_path.stat()
        return f"{st.st_size}:{st.st_mtime_ns}"
    except OSError:
        return ""


def get_cached_entry(
    all_data: dict[str, dict[str, Any]],
    book_id: str,
    kind: str,
    fingerprint: str,
    mode: str | None = None,
) -> dict[str, Any] | None:
    """Return cached validation/testing entry if fingerprint matches (and mode matches when provided)."""
    rec = (all_data.get(book_id) or {}).get(kind)
    if not isinstance(rec, dict):
        return None
    if not fingerprint or rec.get("fingerprint") != fingerprint:
        return None
    if mode is not None and rec.get("mode") != mode:
        return None
    return {**rec, "from_cache": True}


def update_entries(runtime_dir: Path, updates: dict[str, dict[str, Any]], kind: str) -> None:
    """Persist fresh validation or testing entries per book_id."""
    if not updates:
        return
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with _LOCK:
        all_data = load_all(runtime_dir)
        for bid, entry in updates.items():
            rec = all_data.setdefault(bid, {})
            rec[kind] = {**entry, "ts": entry.get("ts") or ts, "from_cache": False}
        _save_all(runtime_dir, all_data)

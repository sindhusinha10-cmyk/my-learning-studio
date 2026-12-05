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


def save_report(
    runtime_dir: Path,
    step: str,
    kind: str,
    report: dict[str, Any],
) -> dict[str, Any]:
    """Persist a timestamped, SHA-256-bound report under runtime/reports/ and update index.json."""
    import hashlib
    reports_dir = runtime_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    ts_slug = ts.replace(":", "").replace("-", "")
    safe_step = "".join(c for c in str(step) if c.isalnum() or c in ("_", "-")) or "step"
    safe_kind = "".join(c for c in str(kind) if c.isalnum() or c in ("_", "-")) or "report"
    body_bytes = json.dumps(report, ensure_ascii=False, indent=2, default=str).encode("utf-8")
    sha256 = hashlib.sha256(body_bytes).hexdigest()
    rid = f"{ts_slug}_{safe_step}_{safe_kind}_{sha256[:8]}"
    fname = f"{rid}.json"
    (reports_dir / fname).write_bytes(body_bytes)

    ok_flag = bool(
        report.get("ok")
        if "ok" in report
        else (report.get("accepted_90") if "accepted_90" in report else report.get("verdict") == "ACCEPTED")
    )
    meta = {
        "id": rid,
        "ts": ts,
        "step": safe_step,
        "kind": safe_kind,
        "ok": ok_flag,
        "sha256": sha256,
        "filename": fname,
        "bytes": len(body_bytes),
    }
    idx_path = reports_dir / "index.json"
    with _LOCK:
        try:
            existing = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.is_file() else []
            if not isinstance(existing, list):
                existing = []
        except Exception:
            existing = []
        existing.insert(0, meta)
        idx_path.write_text(json.dumps(existing[:200], ensure_ascii=False, indent=2), encoding="utf-8")
    return meta


def list_reports(runtime_dir: Path, step: str | None = None, limit: int = 100) -> list[dict[str, Any]]:
    """List saved reports (newest first)."""
    idx_path = runtime_dir / "reports" / "index.json"
    if not idx_path.is_file():
        return []
    try:
        items = json.loads(idx_path.read_text(encoding="utf-8"))
        if not isinstance(items, list):
            return []
    except Exception:
        return []
    if step:
        items = [x for x in items if isinstance(x, dict) and x.get("step") == step]
    return items[:limit]


def get_report(runtime_dir: Path, report_id: str) -> dict[str, Any] | None:
    """Load one saved report JSON by id."""
    safe_id = "".join(c for c in str(report_id) if c.isalnum() or c in ("_", "-"))
    if not safe_id:
        return None
    target = runtime_dir / "reports" / f"{safe_id}.json"
    if not target.is_file():
        return None
    try:
        return json.loads(target.read_text(encoding="utf-8"))
    except Exception:
        return None

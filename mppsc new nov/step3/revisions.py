"""
Step 3 revision rounds.

Tracks iterative modification rounds (Round 1..4), Owner comments, checker
deltas, and the updated chapter HTML produced by each round.

Records are persisted under runtime/step3/revisions/{chapter_id}.json.
Deterministic, stdlib-only.
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REVISIONS_DIR = PROJECT / "runtime" / "step3" / "revisions"

MAX_ROUNDS = 4
ROUND_LABELS = [f"Round {n}" for n in range(1, MAX_ROUNDS + 1)]

_SAFE_ID_RE = re.compile(r"[^A-Za-z0-9._-]+")


def _now() -> str:
    return datetime.now(tz=timezone.utc).isoformat().replace("+00:00", "Z")


def _safe_chapter_id(chapter_id: str) -> str:
    safe = _SAFE_ID_RE.sub("_", str(chapter_id)).strip("._") or "chapter"
    return safe


def _revisions_path(chapter_id: str) -> Path:
    REVISIONS_DIR.mkdir(parents=True, exist_ok=True)
    return REVISIONS_DIR / f"{_safe_chapter_id(chapter_id)}.json"


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _checker_summary(results: Any) -> Dict[str, Any]:
    """Flatten a run_all_checkers payload into {name: ok} plus overall status."""
    summary: Dict[str, Any] = {"ok": False, "checkers": {}}
    if not isinstance(results, dict):
        return summary
    checkers = results.get("checkers") or []
    if not isinstance(checkers, list):
        checkers = [checkers]
    all_ok = True
    for c in checkers:
        if not isinstance(c, dict):
            continue
        name = str(c.get("name") or c.get("checker") or "unknown")
        ok = bool(c.get("ok"))
        summary["checkers"][name] = ok
        all_ok = all_ok and ok
    summary["ok"] = all_ok
    summary["count"] = len(summary["checkers"])
    return summary


def _checker_deltas(prev: Optional[Dict[str, Any]], curr: Dict[str, Any]) -> Dict[str, Any]:
    """Compare pass/fail status per checker between two rounds."""
    prev_map = (prev or {}).get("checkers") or {}
    curr_map = curr.get("checkers") or {}
    improved: List[str] = []
    regressed: List[str] = []
    stable: List[str] = []
    for name, ok in curr_map.items():
        was = prev_map.get(name)
        if was is None:
            stable.append(name)
        elif was and not ok:
            regressed.append(name)
        elif not was and ok:
            improved.append(name)
        else:
            stable.append(name)
    for name in prev_map:
        if name not in curr_map:
            stable.append(name)
    return {"improved": improved, "regressed": regressed, "stable": stable}


def load_revisions(chapter_id: str) -> Optional[Dict[str, Any]]:
    """Load the revision record for a chapter, or None if it has no rounds."""
    path = _revisions_path(chapter_id)
    if not path.is_file() or path.is_symlink():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict):
        return None
    data.setdefault("chapter_id", chapter_id)
    data.setdefault("rounds", [])
    data.setdefault("max_rounds", MAX_ROUNDS)
    data.setdefault("current_round", data.get("current_round", 0))
    return data


def list_revisions() -> List[str]:
    """Return every chapter id that has a revision record."""
    if not REVISIONS_DIR.is_dir():
        return []
    ids: List[str] = []
    for path in sorted(REVISIONS_DIR.glob("*.json")):
        if path.is_file() and not path.is_symlink():
            ids.append(path.stem)
    return ids


def record_round(
    chapter_id: str,
    round_no: int,
    chapter_data: Dict[str, Any],
    chapter_html: str,
    owner_comment: str,
    checker_results: Optional[Dict[str, Any]] = None,
    status: str = "draft",
) -> Dict[str, Any]:
    """Persist one modification round for a chapter. Round numbers must be 1..4."""
    if not isinstance(round_no, int) or isinstance(round_no, bool) or not 1 <= round_no <= MAX_ROUNDS:
        raise ValueError(f"round_no must be an integer between 1 and {MAX_ROUNDS}")
    if status not in ("draft", "held", "revised", "accepted"):
        status = "draft"

    record = load_revisions(chapter_id) or {
        "chapter_id": chapter_id,
        "title": str((chapter_data or {}).get("title") or chapter_id),
        "rounds": [],
        "max_rounds": MAX_ROUNDS,
        "current_round": 0,
        "created_at": _now(),
    }
    record["title"] = str((chapter_data or {}).get("title") or record.get("title") or chapter_id)

    summary = _checker_summary(checker_results or {})
    prev_summary = None
    for existing in reversed(record.get("rounds", [])):
        if existing.get("round") == round_no - 1:
            prev_summary = existing.get("checker_summary")
            break

    round_entry = {
        "round": round_no,
        "label": ROUND_LABELS[round_no - 1],
        "status": status,
        "owner_comment": str(owner_comment or ""),
        "checker_summary": summary,
        "checker_deltas": _checker_deltas(prev_summary, summary),
        "chapter_html_sha256": _sha256_text(chapter_html or ""),
        "chapter_html_bytes": len(chapter_html or ""),
        "created_at": _now(),
    }

    # Replace any existing entry for this round (re-record is idempotent per round).
    record["rounds"] = [e for e in record.get("rounds", []) if e.get("round") != round_no]
    record["rounds"].append(round_entry)
    record["rounds"].sort(key=lambda e: e["round"])
    record["current_round"] = max(record.get("current_round", 0), round_no)
    record["updated_at"] = _now()

    path = _revisions_path(chapter_id)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)
    return record


def next_round(chapter_id: str) -> int:
    """Return the next round number for a chapter (1 if none exist), capped at 4."""
    record = load_revisions(chapter_id)
    if not record or not record.get("rounds"):
        return 1
    return min(max((e["round"] for e in record["rounds"]), default=0) + 1, MAX_ROUNDS)


def revise_chapter(
    chapter_id: str,
    chapter_data: Dict[str, Any],
    owner_comment: str,
    round_no: Optional[int] = None,
    status: str = "draft",
    out_dir: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Run one revision round end to end: render chapters via step3.writer, run
    all Step 3 checkers, then persist the round record.

    Returns the round record plus generated file paths and checker results.
    """
    from . import writer as step3_writer
    from .checkers.run_all import run_all_checkers

    if round_no is None:
        round_no = next_round(chapter_id)

    chapter_data = dict(chapter_data or {})
    chapter_data.setdefault("chapter_id", chapter_id)
    chapter_data.setdefault("title", chapter_id)

    written = step3_writer.write_chapters(chapter_data, out_dir=out_dir)
    if not written:
        raise RuntimeError("Step 3 writer produced no chapter files")

    chapter_reports = []
    for wp in written:
        p = Path(wp)
        html = p.read_text(encoding="utf-8")
        r = run_all_checkers(
            chapter_data=chapter_data,
            chapter_html=html,
            html_path=p,
            runtime_dir=str(PROJECT / "runtime"),
        )
        r["chapter_id"] = chapter_id
        r["chapter_html_path"] = str(p)
        chapter_reports.append(r)

    merged_ok = all(bool(r.get("ok")) for r in chapter_reports)
    merged_checkers: Dict[str, Any] = {}
    for r in chapter_reports:
        for c in r.get("checkers", []) or []:
            if not isinstance(c, dict):
                continue
            name = str(c.get("name") or c.get("checker") or "unknown")
            prev = merged_checkers.get(name)
            if prev is None or (bool(prev.get("ok")) and not bool(c.get("ok"))):
                merged_checkers[name] = dict(c)
    merged_payload = {"ok": merged_ok, "checkers": list(merged_checkers.values())}

    record = record_round(
        chapter_id=chapter_id,
        round_no=round_no,
        chapter_data=chapter_data,
        chapter_html=Path(written[0]).read_text(encoding="utf-8"),
        owner_comment=owner_comment,
        checker_results=merged_payload,
        status=status,
    )
    return {
        "chapter_id": chapter_id,
        "round": round_no,
        "label": ROUND_LABELS[round_no - 1],
        "status": status,
        "generated": [Path(wp).name for wp in written],
        "checker_results": merged_payload,
        "checker_deltas": record["rounds"][-1]["checker_deltas"],
        "revision": record,
    }

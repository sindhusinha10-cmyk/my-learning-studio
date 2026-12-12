"""Allure 2 emitter for Step check files.

Reads the check files produced by the check runner at

    work/subjects/{slug}/reports/{step}/{substep_id}_checks.json
    work/subjects/{slug}/reports/{step}/step_consolidated_checks.json

and emits valid Allure 2 raw result files (``*-result.json``) plus attachments
into three scopes:

    individual sub-step : work/subjects/{slug}/reports/allure-results/{step}/{substep_id}/
    consolidated step   : work/subjects/{slug}/reports/allure-results/{step}/consolidated/
    consolidated subject: work/subjects/{slug}/reports/allure-results/consolidated/

Labels are FIXED:

    epic    = the Step label, e.g. "Step 1: TOC and Skeleton"
    feature = the Sub-step label, e.g. "1C: Coverage Map"
    story   = the check category, one of CATEGORIES

``render_allure_reports`` then renders HTML. If the ``allure`` CLI is on PATH it
runs ``allure generate --clean``; otherwise it writes a static, zero-dependency
``index.html`` at the EXACT SAME path so UI Allure links never 404.

Standard library only. Deterministic: repeated runs on identical input produce
byte-identical output. Zero U+2013 and zero U+2014 in this file and in every
artifact it writes; input text carrying those characters is normalised to a
plain ASCII hyphen.
"""

from __future__ import annotations

import hashlib
import html as _html
import json
import os
import re
import shutil
import subprocess
import sys
import uuid
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

__all__ = [
    # label constants
    "STEP_LABELS",
    "SUBSTEP_IDS_BY_STEP",
    "SUBSTEP_TO_STEP",
    "CATEGORIES",
    "CHECK_STATUSES",
    "STATUS_TO_ALLURE",
    "ALLURE_STATUSES",
    "ALLURE_RESULTS_DIRNAME",
    "ALLURE_REPORT_DIRNAME",
    "ALLURE_URL_BASE",
    "ATTACHMENT_FIELDS",
    # label helpers
    "step_label",
    "substep_label",
    "category_label",
    "allure_status",
    "normalise_text",
    # path / url helpers
    "subject_reports_dir",
    "checks_dir",
    "allure_results_dir",
    "allure_report_dir",
    "allure_report_index",
    "allure_report_url",
    "allure_results_url",
    "allure_report_relpath",
    "allure_scopes",
    "list_allure_links",
    # io helpers
    "discover_check_files",
    "load_check_file",
    "collect_records",
    "resolve_evidence_path",
    # emitters
    "emit_allure_results",
    "render_allure_reports",
    "allure_cli_path",
]

# --------------------------------------------------------------------------
# Label constants (FIXED hierarchy)
# --------------------------------------------------------------------------

STEP_LABELS: Dict[str, str] = {
    "0": "Step 0: Intake and Extraction",
    "1": "Step 1: TOC and Skeleton",
    "2": "Step 2: Evidence and Placement",
    "2.5": "Step 2.5: Pilot Calibration",
    "3": "Step 3: Teaching Studio",
    "4": "Step 4: Book and Proof",
    "5": "Step 5: Release Gate",
}

SUBSTEP_IDS_BY_STEP: Dict[str, Tuple[str, ...]] = {
    "0": ("0A", "0B", "0C", "0D"),
    "1": ("1A", "1B", "1C", "1D", "1E", "1F"),
    "2": ("2A", "2B", "2C", "2D"),
    "2.5": ("2.5A", "2.5B", "2.5C"),
    "3": ("3A", "3B", "3C", "3D", "3E"),
    "4": ("4A", "4B", "4C"),
    "5": ("5A", "5B", "5C", "5D"),
}

SUBSTEP_TO_STEP: Dict[str, str] = {
    sub: step for step, subs in SUBSTEP_IDS_BY_STEP.items() for sub in subs
}

CATEGORIES: Tuple[str, ...] = (
    "bugs_errors",
    "coverage",
    "completeness",
    "consistency",
    "quality_improvement",
)

CHECK_STATUSES: Tuple[str, ...] = (
    "PASS",
    "PARTIAL",
    "STALE",
    "FAIL",
    "FIXED_AND_PASS",
)

# PASS and FIXED_AND_PASS -> passed; FAIL -> failed; PARTIAL and STALE -> broken.
# "broken" (not "skipped") is chosen deliberately: a partial or stale check ran
# and produced a real defect signal, so it must stay visible in the Allure
# "broken" bucket rather than disappearing into the skipped bucket.
STATUS_TO_ALLURE: Dict[str, str] = {
    "PASS": "passed",
    "FIXED_AND_PASS": "passed",
    "FAIL": "failed",
    "PARTIAL": "broken",
    "STALE": "broken",
}

ALLURE_STATUSES: Tuple[str, ...] = ("passed", "failed", "broken", "skipped", "unknown")

ATTACHMENT_FIELDS: Tuple[str, ...] = ("found_before", "fix_applied", "state_after")

ALLURE_RESULTS_DIRNAME = "allure-results"
ALLURE_REPORT_DIRNAME = "allure"

#: URL prefix a router can mount the subject reports tree under.
ALLURE_URL_BASE = "/reports"

#: Fixed epoch so repeated runs are byte-identical (no wall clock is read).
BASE_START_MS = 1700000000000
STEP_DURATION_MS = 1000

_UUID_NAMESPACE = uuid.UUID("6f1d1c1e-2a4e-5b6f-8c7d-9e0f1a2b3c4d")

_SAFE_RE = re.compile(r"[^A-Za-z0-9._-]+")

_DASH_REPLACEMENTS = (
    ("\u2013", "-"),  # en dash
    ("\u2014", "-"),  # em dash
    ("\u2015", "-"),  # horizontal bar
    ("\u2212", "-"),  # minus sign
)


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------


def normalise_text(value: Any) -> str:
    """Coerce to str and replace typographic dashes with an ASCII hyphen."""
    if value is None:
        return ""
    if isinstance(value, bool):
        text = "true" if value else "false"
    elif isinstance(value, (int, float)):
        text = str(value)
    else:
        text = str(value)
    for needle, replacement in _DASH_REPLACEMENTS:
        if needle in text:
            text = text.replace(needle, replacement)
    return text


def _safe_token(value: Any, fallback: str = "item") -> str:
    token = _SAFE_RE.sub("_", normalise_text(value)).strip("._-")
    return token or fallback


def _to_int(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _clamp_score(value: Any) -> int:
    score = _to_int(value, 0)
    if score < 0:
        return 0
    if score > 100:
        return 100
    return score


def _md5(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def _stable_uuid(key: str) -> str:
    return str(uuid.uuid5(_UUID_NAMESPACE, key))


def _dumps(payload: Any) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def _write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)


def _read_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


# --------------------------------------------------------------------------
# Labels
# --------------------------------------------------------------------------


def step_label(step: Any) -> str:
    """Return the FIXED epic label for a step id."""
    key = normalise_text(step).strip()
    if key in STEP_LABELS:
        return STEP_LABELS[key]
    return "Step " + key if key else "Step unknown"


def substep_label(substep_id: Any, title: Any = None) -> str:
    """Return the feature label: ``"{id}: {title}"`` or the bare id."""
    ident = normalise_text(substep_id).strip()
    text = normalise_text(title).strip()
    if not ident:
        return text or "unknown substep"
    if not text or text == ident:
        return ident
    return ident + ": " + text


def category_label(category: Any) -> str:
    """Return the story label (the raw category string)."""
    return normalise_text(category).strip() or "uncategorised"


def allure_status(status: Any) -> str:
    """Map a check status onto an Allure status."""
    key = normalise_text(status).strip().upper()
    return STATUS_TO_ALLURE.get(key, "unknown")


# --------------------------------------------------------------------------
# Paths and URLs
# --------------------------------------------------------------------------


def _root(repo_root: Any) -> Path:
    return Path(repo_root)


def subject_reports_dir(repo_root: Any, slug: Any) -> Path:
    """``work/subjects/{slug}/reports``."""
    return _root(repo_root) / "work" / "subjects" / _safe_token(slug, "subject") / "reports"


def checks_dir(repo_root: Any, slug: Any, step: Any) -> Path:
    """``work/subjects/{slug}/reports/{step}``."""
    return subject_reports_dir(repo_root, slug) / _safe_token(step, "step")


def allure_results_dir(
    repo_root: Any,
    slug: Any,
    step: Any = None,
    substep_id: Any = None,
) -> Path:
    """Raw Allure results directory for a scope.

    ``step=None`` gives the full-subject consolidated directory; ``substep_id``
    gives the individual sub-step directory; otherwise the step consolidated one.
    """
    base = subject_reports_dir(repo_root, slug) / ALLURE_RESULTS_DIRNAME
    if step is None or normalise_text(step).strip() == "":
        return base / "consolidated"
    scoped = base / _safe_token(step, "step")
    if substep_id is None or normalise_text(substep_id).strip() == "":
        return scoped / "consolidated"
    return scoped / _safe_token(substep_id, "substep")


def allure_report_dir(
    repo_root: Any,
    slug: Any,
    step: Any = None,
    substep_id: Any = None,
) -> Path:
    """HTML report directory, mirroring :func:`allure_results_dir`."""
    base = subject_reports_dir(repo_root, slug) / ALLURE_REPORT_DIRNAME
    if step is None or normalise_text(step).strip() == "":
        return base / "consolidated"
    scoped = base / _safe_token(step, "step")
    if substep_id is None or normalise_text(substep_id).strip() == "":
        return scoped / "consolidated"
    return scoped / _safe_token(substep_id, "substep")


def allure_report_index(
    repo_root: Any,
    slug: Any,
    step: Any = None,
    substep_id: Any = None,
) -> Path:
    """Absolute path of the ``index.html`` a UI link must resolve to."""
    return allure_report_dir(repo_root, slug, step, substep_id) / "index.html"


def allure_report_relpath(
    repo_root: Any,
    slug: Any,
    step: Any = None,
    substep_id: Any = None,
) -> str:
    """POSIX path of the report index relative to ``repo_root``."""
    root = _root(repo_root)
    index = allure_report_index(repo_root, slug, step, substep_id)
    try:
        rel = index.relative_to(root)
    except ValueError:
        rel = Path(os.path.relpath(str(index), str(root)))
    return rel.as_posix()


def _url_segments(step: Any, substep_id: Any) -> List[str]:
    if step is None or normalise_text(step).strip() == "":
        return ["consolidated"]
    segments = [_safe_token(step, "step")]
    if substep_id is None or normalise_text(substep_id).strip() == "":
        segments.append("consolidated")
    else:
        segments.append(_safe_token(substep_id, "substep"))
    return segments


def allure_report_url(
    slug: Any,
    step: Any = None,
    substep_id: Any = None,
    base_url: str = ALLURE_URL_BASE,
) -> str:
    """URL of the rendered HTML report index for a scope."""
    parts = [base_url.rstrip("/"), _safe_token(slug, "subject"), ALLURE_REPORT_DIRNAME]
    parts.extend(_url_segments(step, substep_id))
    parts.append("index.html")
    return "/".join(part for part in parts if part)


def allure_results_url(
    slug: Any,
    step: Any = None,
    substep_id: Any = None,
    base_url: str = ALLURE_URL_BASE,
) -> str:
    """URL of the raw results directory for a scope (no trailing slash)."""
    parts = [base_url.rstrip("/"), _safe_token(slug, "subject"), ALLURE_RESULTS_DIRNAME]
    parts.extend(_url_segments(step, substep_id))
    return "/".join(part for part in parts if part)


# --------------------------------------------------------------------------
# Discovery and loading
# --------------------------------------------------------------------------


def discover_check_files(
    repo_root: Any,
    slug: Any,
    step: Any = None,
) -> List[Path]:
    """Return the per-sub-step check files, sorted, excluding consolidated ones."""
    steps: Sequence[str]
    if step is None or normalise_text(step).strip() == "":
        steps = sorted(STEP_LABELS.keys())
    else:
        steps = [normalise_text(step).strip()]
    found: List[Path] = []
    for step_key in steps:
        directory = checks_dir(repo_root, slug, step_key)
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("*_checks.json")):
            if path.name == "step_consolidated_checks.json":
                continue
            found.append(path)
    return sorted(found, key=lambda p: (str(p.parent), p.name))


def load_check_file(path: Any) -> Dict[str, Any]:
    """Load one check file and return a normalised envelope.

    Never raises on a missing or malformed file: an unreadable file yields a
    payload with an empty ``checks`` list and an ``errors`` entry.
    """
    file_path = Path(path)
    envelope: Dict[str, Any] = {
        "path": str(file_path),
        "name": file_path.name,
        "step": "",
        "substep_id": "",
        "title": "",
        "summary": {},
        "checks": [],
        "errors": [],
    }
    try:
        payload = _read_json(file_path)
    except FileNotFoundError:
        envelope["errors"].append("missing file")
        return envelope
    except (OSError, ValueError) as exc:
        envelope["errors"].append("unreadable: " + normalise_text(exc))
        return envelope
    if not isinstance(payload, dict):
        envelope["errors"].append("payload is not an object")
        return envelope

    envelope["step"] = normalise_text(payload.get("step") or file_path.parent.name).strip()
    substep = normalise_text(payload.get("substep_id") or payload.get("substep") or "").strip()
    if not substep and file_path.name.endswith("_checks.json"):
        substep = file_path.name[: -len("_checks.json")]
    envelope["substep_id"] = substep
    envelope["title"] = normalise_text(
        payload.get("substep_title") or payload.get("title") or payload.get("name") or ""
    ).strip()
    summary = payload.get("summary")
    envelope["summary"] = summary if isinstance(summary, dict) else {}
    envelope["checks"] = _extract_checks(payload)
    return envelope


def _extract_checks(payload: Dict[str, Any]) -> List[Dict[str, Any]]:
    checks: List[Dict[str, Any]] = []
    raw = payload.get("checks")
    if isinstance(raw, list):
        checks.extend(item for item in raw if isinstance(item, dict))
    substeps = payload.get("substeps")
    if isinstance(substeps, list):
        for block in substeps:
            if not isinstance(block, dict):
                continue
            inner = block.get("checks")
            if not isinstance(inner, list):
                continue
            for item in inner:
                if not isinstance(item, dict):
                    continue
                merged = dict(item)
                merged.setdefault("substep_id", block.get("substep_id"))
                merged.setdefault("substep_title", block.get("title") or block.get("substep_title"))
                checks.append(merged)
    return checks


def _infer_step(substep_id: str, fallback: str) -> str:
    if substep_id in SUBSTEP_TO_STEP:
        return SUBSTEP_TO_STEP[substep_id]
    if fallback:
        return fallback
    match = re.match(r"^([0-9]+(?:\.[0-9]+)?)", substep_id)
    return match.group(1) if match else ""


def collect_records(
    repo_root: Any,
    slug: Any,
    step: Any = None,
    substep_id: Any = None,
) -> List[Dict[str, Any]]:
    """Collect normalised check records for a scope.

    ``step=None`` and ``substep_id=None`` collects the whole subject; the step
    scope adds the step consolidated file; the sub-step scope reads only that
    sub-step file.
    """
    root = _root(repo_root)
    slug_token = _safe_token(slug, "subject")
    want_step = normalise_text(step).strip() if step is not None else ""
    want_sub = normalise_text(substep_id).strip() if substep_id is not None else ""

    envelopes: List[Dict[str, Any]] = []
    if want_sub:
        directory = checks_dir(root, slug_token, want_step or _infer_step(want_sub, ""))
        candidate = directory / (want_sub + "_checks.json")
        if candidate.is_file():
            envelopes.append(load_check_file(candidate))
    else:
        for path in discover_check_files(root, slug_token, want_step or None):
            envelopes.append(load_check_file(path))
        if want_step:
            consolidated = checks_dir(root, slug_token, want_step) / "step_consolidated_checks.json"
            if consolidated.is_file():
                envelopes.append(load_check_file(consolidated))

    records: List[Dict[str, Any]] = []
    for envelope in envelopes:
        default_sub = envelope["substep_id"]
        default_step = envelope["step"]
        default_title = envelope["title"]
        for check in envelope["checks"]:
            sub = normalise_text(check.get("substep_id") or default_sub).strip()
            resolved_step = _infer_step(sub, default_step)
            title = normalise_text(
                check.get("substep_title") or check.get("title") or default_title
            ).strip()
            records.append(
                {
                    "slug": slug_token,
                    "step": resolved_step,
                    "substep_id": sub,
                    "substep_title": title,
                    "check_id": normalise_text(check.get("check_id") or "unnamed_check").strip(),
                    "category": category_label(check.get("category")),
                    "engine": normalise_text(check.get("engine")),
                    "status": normalise_text(check.get("status")).strip().upper(),
                    "stop": normalise_text(check.get("stop")),
                    "found_before": normalise_text(check.get("found_before")),
                    "fix_applied": normalise_text(check.get("fix_applied")),
                    "state_after": normalise_text(check.get("state_after")),
                    "score_before": _clamp_score(check.get("score_before")),
                    "score_after": _clamp_score(check.get("score_after")),
                    "fix_rounds": max(0, min(3, _to_int(check.get("fix_rounds"), 0))),
                    "evidence_files": [
                        normalise_text(item)
                        for item in (check.get("evidence_files") or [])
                        if normalise_text(item)
                    ],
                    "source_file": envelope["path"],
                }
            )
    records.sort(
        key=lambda rec: (
            _step_sort_key(rec["step"]),
            rec["substep_id"],
            rec["category"],
            rec["check_id"],
            rec["source_file"],
        )
    )
    return records


def _step_sort_key(step: str) -> Tuple[int, float, str]:
    try:
        return (0, float(step), step)
    except (TypeError, ValueError):
        return (1, 0.0, step)


# --------------------------------------------------------------------------
# Evidence resolution
# --------------------------------------------------------------------------


def resolve_evidence_path(
    repo_root: Any,
    slug: Any,
    relative: Any,
    source_file: Any = None,
) -> Optional[Path]:
    """Resolve an ``evidence_files`` entry to an existing path, or ``None``."""
    raw = normalise_text(relative).strip()
    if not raw:
        return None
    candidate = Path(raw)
    roots: List[Path] = []
    root = _root(repo_root)
    if candidate.is_absolute():
        roots.append(candidate)
    else:
        roots.append(root / candidate)
        roots.append(root / "work" / "subjects" / _safe_token(slug, "subject") / candidate)
        if source_file:
            roots.append(Path(source_file).parent / candidate)
    for item in roots:
        try:
            if item.is_file():
                return item
        except OSError:
            continue
    return None


# --------------------------------------------------------------------------
# Emitting raw Allure results
# --------------------------------------------------------------------------


def _attachment_source_name(check_token: str, field: str, suffix: str = ".txt") -> str:
    return check_token + "__" + _safe_token(field, "field") + suffix


def _attachment_type(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in (".json",):
        return "application/json"
    if suffix in (".md",):
        return "text/markdown"
    if suffix in (".diff", ".patch"):
        return "text/x-diff"
    if suffix in (".html", ".htm"):
        return "text/html"
    if suffix in (".png",):
        return "image/png"
    if suffix in (".jpg", ".jpeg"):
        return "image/jpeg"
    if suffix in (".svg",):
        return "image/svg+xml"
    if suffix in (".pdf",):
        return "application/pdf"
    return "text/plain"


def _build_result(
    record: Dict[str, Any],
    index: int,
    scope_slug: str,
    attachments: List[Dict[str, str]],
    steps: List[Dict[str, Any]],
    missing_evidence: List[str],
) -> Dict[str, Any]:
    key = "|".join(
        [
            scope_slug,
            record["step"],
            record["substep_id"],
            record["category"],
            record["check_id"],
        ]
    )
    full_name = ".".join(
        [
            record["slug"],
            "step" + (record["step"] or "unknown"),
            record["substep_id"] or "unknown",
            record["category"],
            record["check_id"],
        ]
    )
    delta = record["score_after"] - record["score_before"]
    start = BASE_START_MS + index * STEP_DURATION_MS
    stop = start + STEP_DURATION_MS
    status = allure_status(record["status"])
    message = "{status}: score {before} -> {after} (delta {delta:+d}), fix rounds {rounds}".format(
        status=record["status"] or "UNKNOWN",
        before=record["score_before"],
        after=record["score_after"],
        delta=delta,
        rounds=record["fix_rounds"],
    )
    if missing_evidence:
        message += "; missing evidence: " + ", ".join(missing_evidence)

    result: Dict[str, Any] = {
        "uuid": _stable_uuid(key),
        "historyId": _md5(full_name),
        "testCaseId": _md5(full_name + "|case"),
        "fullName": full_name,
        "name": record["check_id"] + " (" + record["category"] + ")",
        "status": status,
        "statusDetails": {
            "message": message,
            "known": False,
            "muted": False,
            "flaky": False,
        },
        "stage": "finished",
        "start": start,
        "stop": stop,
        "description": _description(record),
        "labels": [
            {"name": "epic", "value": step_label(record["step"])},
            {"name": "feature", "value": substep_label(record["substep_id"], record["substep_title"])},
            {"name": "story", "value": record["category"]},
            {"name": "package", "value": record["slug"]},
            {"name": "suite", "value": record["substep_id"] or "unknown"},
            {"name": "framework", "value": "allure_check_emitter"},
            {"name": "language", "value": "python"},
            {"name": "tag", "value": record["status"] or "UNKNOWN"},
        ],
        "parameters": [
            {"name": "step", "value": record["step"]},
            {"name": "substep_id", "value": record["substep_id"]},
            {"name": "check_id", "value": record["check_id"]},
            {"name": "category", "value": record["category"]},
            {"name": "engine", "value": record["engine"]},
            {"name": "check_status", "value": record["status"]},
            {"name": "stop", "value": record["stop"]},
            {"name": "score_before", "value": str(record["score_before"])},
            {"name": "score_after", "value": str(record["score_after"])},
            {"name": "score_delta", "value": str(delta)},
            {"name": "fix_rounds", "value": str(record["fix_rounds"])},
        ],
        "steps": steps,
        "attachments": attachments,
    }
    return result


def _description(record: Dict[str, Any]) -> str:
    lines = [
        "Check: " + record["check_id"],
        "Epic: " + step_label(record["step"]),
        "Feature: " + substep_label(record["substep_id"], record["substep_title"]),
        "Story: " + record["category"],
        "Engine: " + (record["engine"] or "n/a"),
        "Stop: " + (record["stop"] or "n/a"),
        "Status: " + (record["status"] or "UNKNOWN"),
        "Score: {0} -> {1}".format(record["score_before"], record["score_after"]),
        "Fix rounds: {0}".format(record["fix_rounds"]),
        "",
        "Before: " + (record["found_before"] or "(none recorded)"),
        "Fix: " + (record["fix_applied"] or "(none recorded)"),
        "After: " + (record["state_after"] or "(none recorded)"),
    ]
    return "\n".join(lines)


def _clean_results_dir(directory: Path) -> None:
    if not directory.is_dir():
        return
    for path in sorted(directory.iterdir()):
        if not path.is_file():
            continue
        name = path.name
        if name.endswith("-result.json") or name.endswith("-container.json") or "__" in name:
            try:
                path.unlink()
            except OSError:
                pass


def _emit_scope(
    repo_root: Path,
    slug_token: str,
    scope: Dict[str, Any],
) -> Dict[str, Any]:
    results_dir = scope["results_dir"]
    results_dir.mkdir(parents=True, exist_ok=True)
    _clean_results_dir(results_dir)

    records = collect_records(
        repo_root,
        slug_token,
        scope.get("step"),
        scope.get("substep_id"),
    )
    scope_slug = "{0}|{1}|{2}".format(
        slug_token,
        scope.get("step") or "all",
        scope.get("substep_id") or "all",
    )

    written_files: List[str] = []
    attachments_written: List[str] = []
    attachments_skipped: List[str] = []
    result_files: List[str] = []

    for index, record in enumerate(records):
        token = _safe_token(
            "{0}_{1}_{2}".format(record["substep_id"] or "sub", record["category"], record["check_id"]),
            "check",
        )
        attachments: List[Dict[str, str]] = []
        steps: List[Dict[str, Any]] = []

        step_start = BASE_START_MS + index * STEP_DURATION_MS
        step_stop = step_start + STEP_DURATION_MS

        for offset, field in enumerate(ATTACHMENT_FIELDS):
            text = record[field]
            source_name = _attachment_source_name(token, field)
            _write_text(results_dir / source_name, text + "\n")
            written_files.append(source_name)
            attachments_written.append(source_name)
            attachments.append(
                {"name": field, "source": source_name, "type": "text/plain"}
            )
            steps.append(
                {
                    "name": _STEP_TITLES[field],
                    "status": "passed",
                    "start": step_start + offset,
                    "stop": step_start + offset + 1,
                    "parameters": [
                        {
                            "name": "score",
                            "value": str(
                                record["score_before"] if field == "found_before" else record["score_after"]
                            )
                            if field != "fix_applied"
                            else str(record["fix_rounds"]),
                        }
                    ],
                    "attachments": [
                        {"name": field, "source": source_name, "type": "text/plain"}
                    ],
                }
            )

        missing: List[str] = []
        for order, relative in enumerate(record["evidence_files"]):
            resolved = resolve_evidence_path(
                repo_root, slug_token, relative, record["source_file"]
            )
            if resolved is None:
                missing.append(relative)
                attachments_skipped.append(relative)
                continue
            source_name = "{0}__evidence__{1:02d}__{2}".format(
                token, order, _safe_token(resolved.name, "evidence")
            )
            data = resolved.read_bytes()
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                _write_bytes(results_dir / source_name, data)
            else:
                _write_text(results_dir / source_name, normalise_text(text))
            written_files.append(source_name)
            attachments_written.append(source_name)
            attachments.append(
                {
                    "name": "evidence: " + normalise_text(relative),
                    "source": source_name,
                    "type": _attachment_type(resolved),
                }
            )
            steps.append(
                {
                    "name": "Evidence: " + normalise_text(relative),
                    "status": "passed",
                    "start": step_start,
                    "stop": step_stop,
                    "attachments": [
                        {
                            "name": normalise_text(relative),
                            "source": source_name,
                            "type": _attachment_type(resolved),
                        }
                    ],
                }
            )

        result = _build_result(
            record,
            index,
            scope_slug,
            attachments,
            steps,
            missing,
        )
        result_name = result["uuid"] + "-result.json"
        _write_text(results_dir / result_name, _dumps(result))
        written_files.append(result_name)
        result_files.append(result_name)

    return {
        "scope": scope["scope"],
        "step": scope.get("step"),
        "substep_id": scope.get("substep_id"),
        "results_dir": str(results_dir),
        "report_dir": str(scope["report_dir"]),
        "records": len(records),
        "result_files": sorted(result_files),
        "attachments_written": sorted(attachments_written),
        "attachments_skipped": sorted(set(attachments_skipped)),
        "files_written": len(written_files),
    }


_STEP_TITLES: Dict[str, str] = {
    "found_before": "Before: what was found",
    "fix_applied": "Fix: what was applied",
    "state_after": "After: resulting state",
}


def allure_scopes(repo_root: Any, slug: Any, step: Any = None) -> List[Dict[str, Any]]:
    """Build the ordered list of scopes for a subject (and optional step)."""
    root = _root(repo_root)
    slug_token = _safe_token(slug, "subject")
    want_step = normalise_text(step).strip() if step is not None else ""

    def _scope(name: str, step_value: Optional[str], substep: Optional[str]) -> Dict[str, Any]:
        return {
            "scope": name,
            "step": step_value,
            "substep_id": substep,
            "results_dir": allure_results_dir(root, slug_token, step_value, substep),
            "report_dir": allure_report_dir(root, slug_token, step_value, substep),
            "index_html": allure_report_index(root, slug_token, step_value, substep),
            "url": allure_report_url(slug_token, step_value, substep),
        }

    if want_step:
        steps = [want_step]
    else:
        present = {path.parent.name for path in discover_check_files(root, slug_token, None)}
        steps = sorted(present or STEP_LABELS.keys(), key=_step_sort_key)

    scopes: List[Dict[str, Any]] = []
    if not want_step:
        scopes.append(_scope("subject", None, None))
    for step_key in steps:
        substeps = sorted(
            {
                path.name[: -len("_checks.json")]
                for path in discover_check_files(root, slug_token, step_key)
            },
            key=_step_sort_key,
        )
        for substep in substeps:
            scopes.append(_scope("substep", step_key, substep))
        scopes.append(_scope("step", step_key, None))
    return scopes


def emit_allure_results(repo_root: Any, slug: Any, step: Any = None) -> Dict[str, Any]:
    """Emit raw Allure results and attachments for every scope in range."""
    root = _root(repo_root)
    slug_token = _safe_token(slug, "subject")
    scopes = allure_scopes(root, slug_token, step)
    emitted = [_emit_scope(root, slug_token, scope) for scope in scopes]
    return {
        "slug": slug_token,
        "step": normalise_text(step).strip() if step is not None else "",
        "scopes": emitted,
        "total_results": sum(item["records"] for item in emitted),
        "total_files": sum(item["files_written"] for item in emitted),
        "attachments_skipped": sorted(
            {path for item in emitted for path in item["attachments_skipped"]}
        ),
    }


def list_allure_links(repo_root: Any, slug: Any, step: Any = None) -> List[Dict[str, Any]]:
    """Router helper: scope descriptors with dir, index path and URL."""
    links: List[Dict[str, Any]] = []
    for scope in allure_scopes(repo_root, slug, step):
        links.append(
            {
                "scope": scope["scope"],
                "step": scope["step"],
                "substep_id": scope["substep_id"],
                "results_dir": str(scope["results_dir"]),
                "report_dir": str(scope["report_dir"]),
                "index_html": str(scope["index_html"]),
                "url": scope["url"],
                "exists": bool(Path(scope["index_html"]).is_file()),
            }
        )
    return links


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------


def allure_cli_path() -> Optional[str]:
    """Absolute path of the ``allure`` CLI, or ``None`` when not installed."""
    for name in ("allure", "allure.bat", "allure.cmd", "allure.exe"):
        found = shutil.which(name)
        if found:
            return found
    return None


def _subprocess_flags() -> Dict[str, Any]:
    if os.name == "nt":
        return {"creationflags": getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)}
    return {}


def _summary_of(records: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    total = len(records)
    passed = sum(1 for rec in records if rec["status"] == "PASS")
    fixed = sum(1 for rec in records if rec["status"] == "FIXED_AND_PASS")
    failed = sum(1 for rec in records if rec["status"] == "FAIL")
    partial = sum(1 for rec in records if rec["status"] in ("PARTIAL", "STALE"))
    before = sum(rec["score_before"] for rec in records)
    after = sum(rec["score_after"] for rec in records)
    return {
        "total_checks": total,
        "passed": passed,
        "fixed_and_pass": fixed,
        "failed": failed,
        "partial": partial,
        "avg_score_before": round(before / total, 2) if total else 0,
        "avg_score_after": round(after / total, 2) if total else 0,
    }


_CSS = """
:root{color-scheme:light dark}
*{box-sizing:border-box}
body{margin:0;padding:24px;font-family:ui-sans-serif,system-ui,Segoe UI,Arial,sans-serif;
background:#f6f5f1;color:#1d1c1a;line-height:1.5}
h1{margin:0 0 4px;font-size:24px}
h2{margin:32px 0 8px;font-size:19px;border-bottom:2px solid #d8d4cb;padding-bottom:6px}
h3{margin:20px 0 6px;font-size:16px;color:#3d3a35}
h4{margin:14px 0 6px;font-size:14px;text-transform:uppercase;letter-spacing:.06em;color:#6b665e}
.sub{color:#6b665e;font-size:13px;margin:0 0 18px}
table.sum{border-collapse:collapse;background:#fff;border:1px solid #e2ded6;border-radius:8px;overflow:hidden}
table.sum th,table.sum td{padding:8px 14px;text-align:left;font-size:13px;border-bottom:1px solid #ece8e0}
table.sum th{background:#efece5;font-weight:600}
.card{background:#fff;border:1px solid #e2ded6;border-radius:8px;padding:14px;margin:10px 0}
.card h5{margin:0 0 8px;font-size:14px}
.badge{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700;
text-transform:uppercase;letter-spacing:.05em}
.s-passed{background:#e3f4e6;color:#1d6b2f}
.s-failed{background:#fbe4e2;color:#a1231b}
.s-broken{background:#fdf0dc;color:#8a5a00}
.s-unknown{background:#e9e7e2;color:#5a564f}
.delta-up{color:#1d6b2f;font-weight:700}
.delta-down{color:#a1231b;font-weight:700}
.delta-flat{color:#6b665e;font-weight:700}
.flow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:8px}
.flow div{background:#faf9f6;border:1px solid #ece8e0;border-radius:6px;padding:10px}
.flow b{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:#6b665e;margin-bottom:4px}
.flow p{margin:0;font-size:13px;white-space:pre-wrap;word-break:break-word}
.meta{font-size:12px;color:#6b665e;margin-top:8px}
ul.ev{margin:6px 0 0;padding-left:18px;font-size:12px}
ul.ev li.missing{color:#a1231b}
a{color:#1f5fa8}
.empty{background:#fff;border:1px dashed #d8d4cb;border-radius:8px;padding:18px;color:#6b665e}
"""


def _rel_link(from_dir: Path, target: Path) -> str:
    try:
        return Path(os.path.relpath(str(target), str(from_dir))).as_posix()
    except ValueError:
        return target.as_posix()


def _static_report_html(
    scope: Dict[str, Any],
    records: Sequence[Dict[str, Any]],
    slug_token: str,
    mode_note: str,
) -> str:
    report_dir = Path(scope["report_dir"])
    results_dir = Path(scope["results_dir"])
    summary = _summary_of(records)
    scope_title = _scope_title(scope, slug_token)

    parts: List[str] = []
    parts.append("<!DOCTYPE html>")
    parts.append('<html lang="en"><head><meta charset="utf-8">')
    parts.append('<meta name="viewport" content="width=device-width,initial-scale=1">')
    parts.append("<title>" + _html.escape(scope_title) + "</title>")
    parts.append("<style>" + _CSS + "</style>")
    parts.append("</head><body>")
    parts.append("<h1>" + _html.escape(scope_title) + "</h1>")
    parts.append(
        '<p class="sub">Allure 2 static report for subject <b>'
        + _html.escape(slug_token)
        + "</b>. "
        + _html.escape(mode_note)
        + "</p>"
    )

    parts.append('<table class="sum"><tbody>')
    for label, value in (
        ("Total checks", summary["total_checks"]),
        ("Passed", summary["passed"]),
        ("Fixed and pass", summary["fixed_and_pass"]),
        ("Failed", summary["failed"]),
        ("Partial / stale", summary["partial"]),
        ("Average score before", summary["avg_score_before"]),
        ("Average score after", summary["avg_score_after"]),
        ("Average score delta", round(summary["avg_score_after"] - summary["avg_score_before"], 2)),
    ):
        parts.append(
            "<tr><th>" + _html.escape(str(label)) + "</th><td>" + _html.escape(str(value)) + "</td></tr>"
        )
    parts.append("</tbody></table>")

    if not records:
        parts.append('<p class="empty">No check records were found for this scope.</p>')
        parts.append("</body></html>\n")
        return "\n".join(parts)

    grouped: Dict[str, Dict[str, Dict[str, List[Dict[str, Any]]]]] = {}
    for record in records:
        epic = step_label(record["step"])
        feature = substep_label(record["substep_id"], record["substep_title"])
        grouped.setdefault(epic, {}).setdefault(feature, {}).setdefault(
            record["category"], []
        ).append(record)

    for epic in sorted(grouped):
        parts.append("<h2>Epic: " + _html.escape(epic) + "</h2>")
        for feature in sorted(grouped[epic]):
            parts.append("<h3>Feature: " + _html.escape(feature) + "</h3>")
            for story in sorted(grouped[epic][feature]):
                parts.append("<h4>Story: " + _html.escape(story) + "</h4>")
                for record in grouped[epic][feature][story]:
                    parts.extend(
                        _card_html(record, report_dir, results_dir, slug_token)
                    )

    parts.append("</body></html>\n")
    return "\n".join(parts)


def _scope_title(scope: Dict[str, Any], slug_token: str) -> str:
    if scope["scope"] == "subject":
        return "Allure report: " + slug_token + " (full subject)"
    if scope["scope"] == "step":
        return "Allure report: " + slug_token + " - " + step_label(scope.get("step"))
    return (
        "Allure report: "
        + slug_token
        + " - "
        + substep_label(scope.get("substep_id"), None)
    )


def _card_html(
    record: Dict[str, Any],
    report_dir: Path,
    results_dir: Path,
    slug_token: str,
) -> List[str]:
    status = allure_status(record["status"])
    delta = record["score_after"] - record["score_before"]
    if delta > 0:
        delta_class, delta_text = "delta-up", "+{0}".format(delta)
    elif delta < 0:
        delta_class, delta_text = "delta-down", "{0}".format(delta)
    else:
        delta_class, delta_text = "delta-flat", "0"

    out: List[str] = []
    out.append('<div class="card">')
    out.append(
        "<h5>"
        + _html.escape(record["check_id"])
        + ' <span class="badge s-'
        + _html.escape(status)
        + '">'
        + _html.escape(record["status"] or "UNKNOWN")
        + "</span></h5>"
    )
    out.append(
        '<p class="meta">Score before <b>'
        + _html.escape(str(record["score_before"]))
        + "</b> -&gt; score after <b>"
        + _html.escape(str(record["score_after"]))
        + '</b> <span class="'
        + delta_class
        + '">delta '
        + _html.escape(delta_text)
        + "</span> | fix rounds "
        + _html.escape(str(record["fix_rounds"]))
        + " | engine "
        + _html.escape(record["engine"] or "n/a")
        + " | stop "
        + _html.escape(record["stop"] or "n/a")
        + "</p>"
    )
    out.append('<div class="flow">')
    for field, heading in (
        ("found_before", "Before: found"),
        ("fix_applied", "Fix: applied"),
        ("state_after", "After: state"),
    ):
        out.append(
            "<div><b>"
            + _html.escape(heading)
            + "</b><p>"
            + _html.escape(record[field] or "(none recorded)")
            + "</p></div>"
        )
    out.append("</div>")

    token = _safe_token(
        "{0}_{1}_{2}".format(record["substep_id"] or "sub", record["category"], record["check_id"]),
        "check",
    )
    if record["evidence_files"]:
        out.append('<ul class="ev">')
        for order, relative in enumerate(record["evidence_files"]):
            resolved = resolve_evidence_path(
                results_dir.parents[5] if len(results_dir.parents) > 5 else results_dir,
                slug_token,
                relative,
                record["source_file"],
            )
            if resolved is None:
                out.append(
                    '<li class="missing">'
                    + _html.escape(relative)
                    + " (missing on disk, not attached)</li>"
                )
                continue
            source_name = "{0}__evidence__{1:02d}__{2}".format(
                token, order, _safe_token(Path(relative).name, "evidence")
            )
            target = results_dir / source_name
            if target.is_file():
                link = _rel_link(report_dir, target)
                out.append(
                    '<li><a href="'
                    + _html.escape(link)
                    + '">'
                    + _html.escape(relative)
                    + "</a></li>"
                )
            else:
                out.append("<li>" + _html.escape(relative) + "</li>")
        out.append("</ul>")
    out.append("</div>")
    return out


def _static_render(scope: Dict[str, Any], repo_root: Path, slug_token: str) -> Path:
    records = collect_records(
        repo_root, slug_token, scope.get("step"), scope.get("substep_id")
    )
    note = (
        "Rendered by the built-in static fallback because the allure CLI was not found on PATH. "
        "Raw Allure 2 results are in the matching allure-results directory."
    )
    html_text = _static_report_html(scope, records, slug_token, note)
    index_path = Path(scope["index_html"])
    _write_text(index_path, html_text)
    return index_path


def _cli_render(scope: Dict[str, Any], cli: str) -> Tuple[bool, str]:
    results_dir = Path(scope["results_dir"])
    report_dir = Path(scope["report_dir"])
    report_dir.parent.mkdir(parents=True, exist_ok=True)
    command = [cli, "generate", str(results_dir), "-o", str(report_dir), "--clean"]
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
            **_subprocess_flags(),
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return False, "allure generate failed to start: " + normalise_text(exc)
    if completed.returncode != 0:
        return False, "allure generate exited {0}: {1}".format(
            completed.returncode, normalise_text(completed.stderr or completed.stdout)
        )
    if not (report_dir / "index.html").is_file():
        return False, "allure generate produced no index.html"
    return True, "allure generate --clean"


def render_allure_reports(
    repo_root: Any,
    slug: Any,
    step: Any = None,
    force_static: bool = False,
) -> Dict[str, Any]:
    """Emit results and render HTML for every scope in range.

    Uses the ``allure`` CLI when present (``allure generate --clean``); otherwise
    writes a static ``index.html`` at the exact same path so UI links never 404.
    """
    root = _root(repo_root)
    slug_token = _safe_token(slug, "subject")
    emit_summary = emit_allure_results(root, slug_token, step)
    scopes = allure_scopes(root, slug_token, step)

    cli = None if force_static else allure_cli_path()
    rendered: List[Dict[str, Any]] = []
    for scope in scopes:
        mode = "static_fallback"
        detail = "allure CLI not found on PATH"
        index_path = Path(scope["index_html"])
        if cli:
            ok, detail = _cli_render(scope, cli)
            if ok:
                mode = "allure_cli"
            else:
                detail = detail + "; fell back to static HTML"
                index_path = _static_render(scope, root, slug_token)
        else:
            index_path = _static_render(scope, root, slug_token)
        rendered.append(
            {
                "scope": scope["scope"],
                "step": scope.get("step"),
                "substep_id": scope.get("substep_id"),
                "mode": mode,
                "detail": detail,
                "report_dir": str(scope["report_dir"]),
                "index_html": str(index_path),
                "index_exists": index_path.is_file(),
                "index_bytes": index_path.stat().st_size if index_path.is_file() else 0,
                "url": scope["url"],
            }
        )

    return {
        "slug": slug_token,
        "step": normalise_text(step).strip() if step is not None else "",
        "allure_cli_found": bool(cli),
        "allure_cli_path": cli or "",
        "mode": "allure_cli" if cli and all(item["mode"] == "allure_cli" for item in rendered) else "static_fallback",
        "emit": emit_summary,
        "rendered": rendered,
    }


def _self_check() -> int:
    """Minimal smoke entry point; not used by the pipeline."""
    print("allure_check_emitter: " + str(len(STEP_LABELS)) + " steps, " + str(len(CATEGORIES)) + " categories")
    return 0


if __name__ == "__main__":
    sys.exit(_self_check())

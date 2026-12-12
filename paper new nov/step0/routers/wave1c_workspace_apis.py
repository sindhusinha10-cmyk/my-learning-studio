"""Wave 1C workspace APIs: unified sub-step ledger, Gate C media provenance,
Step 0 OCR health plus quarantine action, and Step 2.5 pilot calibration.

This module is intentionally standard library only at import time. The FastAPI
router is built lazily inside build_wave1c_router so the pure helper functions
can be imported by step0/server.py, CLI diagnostics, and tests without pulling
in a third party web framework.

Every number returned here is read from a real on disk artifact or from the
gate ledger. A missing file is reported as missing and never filled with a
placeholder. Only ASCII hyphens are used in this file. No en dash and no em
dash appears anywhere in it.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPLACEMENT_CHAR = "\ufffd"

SUBJECT_SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_CID_RE = re.compile(r"\(cid:\d+\)")
_DEVA_MARK_RE = re.compile(r"[\u093e-\u094d\u0962\u0963]")
_DEVA_BASE_RE = re.compile(r"[\u0900-\u0939\u0958-\u095f\u0960-\u0961\u0966-\u096f]")
_TOKEN_RE = re.compile(r"\S+")

# Kruti Dev and other legacy ASCII Hindi fonts map Devanagari glyphs onto Latin
# code points, so a broken CMap leaks token shapes that plain English prose and
# plain numbers never produce. The detector below is deterministic and narrow.
_LEGACY_TOKEN_RE = re.compile(r"^[A-Za-z]{2,12}$")
_LEGACY_SINGLE_CAP_RE = re.compile(r"^[A-Z]$")
_LEGACY_VOWELS = frozenset("aeiou")
# Legitimate lowercase-then-uppercase unit and symbol pairs that must never be
# treated as mojibake.
_LEGACY_ALLOWLIST = frozenset({
    "pH", "mV", "dB", "kW", "mW", "kV", "mA", "uA", "nA", "kJ", "mJ", "mL",
    "uL", "pK", "mS", "uS", "kN", "mN", "hP", "gB", "mB", "kB", "eV", "keV",
    "MeV", "kPa", "mHz", "kHz",
})

# Stdlib side routing hints. step0/server.py forwards these paths into the
# mounted FastAPI app so the live server serves them through the same app.
WAVE1C_STEP0_GET_PATHS: Tuple[str, ...] = ("/api/step0/ocr-health",)
WAVE1C_STEP0_POST_PREFIXES: Tuple[str, ...] = ("/api/step0/quarantine/",)

STOP_SPECS: Tuple[Tuple[str, str, Tuple[str, ...]], ...] = (
    ("0", "Step 0: Intake and Extraction", ("0A", "0B", "0C", "0D")),
    ("1", "Step 1: TOC and Skeleton", ("1A", "1B", "1C", "1D", "1E", "1F")),
    ("2", "Step 2: Evidence and Placement", ("2A", "2B", "2C", "2D")),
    ("2.5", "Step 2.5: Pilot Calibration", ("2.5A", "2.5B", "2.5C")),
    ("3-4", "Step 3 and 4: Chapters, Assembly and Proof", ("3A", "3B", "3C", "3D", "3E", "4A", "4B", "4C")),
    ("5", "Step 5: Release Gate", ("5A", "5B", "5C", "5D")),
)

SUBSTEP_LABELS: Dict[str, str] = {
    "0A": "Source intake and book catalog",
    "0B": "Markdown extraction to book.md",
    "0C": "OCR and CMap poison scan",
    "0D": "Step 0 acceptance and artifact validation",
    "1A": "TOC extraction",
    "1B": "Skeleton build",
    "1C": "Coverage map",
    "1D": "Locators and anchors",
    "1E": "Narrative story arc",
    "1F": "Step 1 validation and Owner Accept TOC",
    "2A": "Claim extraction",
    "2B": "Passage retrieval",
    "2C": "Claim placement",
    "2D": "Step 2 validation",
    "2.5A": "Judge calibration benchmark",
    "2.5B": "Pilot chapter run",
    "2.5C": "Blind transfer and pilot calibration gate",
    "3A": "Chapter drafting",
    "3B": "Exam companions",
    "3C": "Visual and SVG twin check",
    "3D": "Chapter checkers",
    "3E": "Step 3 validation",
    "4A": "Book assembly",
    "4B": "Print proof PDF",
    "4C": "Step 4 validation",
    "5A": "Gate A content verdict",
    "5B": "Gate B judge verdict",
    "5C": "Gate C media provenance",
    "5D": "Owner sign-off",
}

# Sub-steps that end a step and are bound to a manually signed Owner gate.
SUBSTEP_OWNER_GATE: Dict[str, str] = {
    "0D": "step0_accept",
    "1F": "step1_accept_toc",
    "2.5C": "pilot_calibration",
    "5D": "step5_signoff",
}

STOP_TO_STEP: Dict[str, str] = {
    "0": "step0",
    "1": "step1",
    "2": "step2",
    "2.5": "step2_5",
    "3-4": "step3",
    "5": "step5",
}

QUARANTINE_ACTION_STATUS: Dict[str, str] = {
    "re_ocr": "RETRY",
    "ignore": "EXCLUDE",
    "mark_unreadable": "RESOLVED",
}

OCR_STATUS = ("CLEAN", "WARN", "POISON")
OCR_WARN_BROKEN_PER_1K = 2.0
OCR_POISON_BROKEN_PER_1K = 20.0
OCR_WARN_UNREADABLE_RATIO = 0.10
OCR_POISON_UNREADABLE_RATIO = 0.30
OCR_MAX_FILES = 40
OCR_MAX_BYTES_PER_FILE = 250_000

BENCHMARK_ID = "JUDGE-CALIBRATION-BENCHMARK-01"
BENCHMARK_FILE = "JUDGE-CALIBRATION-BENCHMARK-01.md"
CALIBRATION_RESULTS_FILE = "judge_calibration_results.json"
RUBRIC_POINTS: Dict[str, int] = {
    "factual_source_grounding": 30,
    "conceptual_causality_s_transfer": 25,
    "exam_utility_mp_india_context": 20,
    "editorial_clarity_zero_leak_hygiene": 15,
    "visual_data_readiness": 10,
}
RUBRIC_TOTAL = sum(RUBRIC_POINTS.values())
PASS_THRESHOLD = 85

_DEFAULT_STORES: Dict[str, Any] = {}


# ---------------------------------------------------------------------------
# Small deterministic helpers
# ---------------------------------------------------------------------------

def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _read_json(path: Any) -> Optional[Any]:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _read_text(path: Any) -> str:
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def _rel(root: Path, path: Any) -> str:
    try:
        return Path(path).resolve().relative_to(Path(root).resolve()).as_posix()
    except (ValueError, OSError):
        return Path(path).as_posix()


def _roots(repo_root: Any) -> Tuple[Path, Path]:
    """Return (repo_root, project_root) tolerant of either being handed over."""
    root = Path(repo_root).resolve()
    project = root / "paper new nov"
    if not (project / "runtime").is_dir():
        if (root / "runtime").is_dir():
            project = root
            root = project.parent
    return root, project


def _validate_slug(slug: Any) -> str:
    text = str(slug or "").strip().lower()
    if not text or ".." in text or "/" in text or "\\" in text:
        raise ValueError("invalid subject slug")
    try:
        from subject_reports import canonical_slug  # type: ignore

        return canonical_slug(text)
    except Exception:
        if not SUBJECT_SLUG_RE.match(text):
            raise ValueError("invalid subject slug")
        return text


def _parse_iso(value: Any) -> Optional[datetime]:
    text = str(value or "").strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def _newest_mtime(paths: List[Any]) -> float:
    best = 0.0
    for item in paths:
        path = Path(item)
        try:
            if path.is_file():
                best = max(best, path.stat().st_mtime)
            elif path.is_dir():
                for child in path.rglob("*"):
                    if child.is_file():
                        try:
                            best = max(best, child.stat().st_mtime)
                        except OSError:
                            continue
        except OSError:
            continue
    return best


def _glob_count(directory: Any, pattern: str) -> int:
    base = Path(directory)
    if not base.is_dir():
        return 0
    return sum(1 for item in base.glob(pattern) if item.is_file())


def _bullets(found: str, passed: str, failed: str, next_step: str) -> Dict[str, str]:
    return {
        "found": str(found),
        "passed": str(passed),
        "failed": str(failed),
        "next": str(next_step),
    }


def _as_int(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _default_store(root: Path) -> Any:
    key = str(Path(root).resolve())
    if key not in _DEFAULT_STORES:
        try:
            from db_store import FactoryDBStore  # type: ignore

            _DEFAULT_STORES[key] = FactoryDBStore(repo_root=key)
        except Exception:
            _DEFAULT_STORES[key] = None
    return _DEFAULT_STORES[key]


def _owner_gates(store: Any, slug: str) -> Dict[str, Dict[str, Any]]:
    out: Dict[str, Dict[str, Any]] = {}
    if store is None:
        return out
    try:
        with store._connect() as conn:  # noqa: SLF001 - same package store
            cur = conn.cursor()
            cur.execute(
                store._sql(  # noqa: SLF001
                    "SELECT gate_name, status, accepted_by, accepted_at, updated_at "
                    "FROM owner_gates WHERE subject_slug = ?"
                ),
                (slug,),
            )
            for row in cur.fetchall():
                values = tuple(row)
                out[str(values[0])] = {
                    "status": str(values[1] or ""),
                    "accepted_by": str(values[2] or ""),
                    "accepted_at": str(values[3] or ""),
                    "updated_at": str(values[4] or ""),
                }
    except Exception:
        return out
    return out


def _running_steps(store: Any, slug: str) -> List[str]:
    if store is None:
        return []
    try:
        with store._connect() as conn:  # noqa: SLF001
            cur = conn.cursor()
            cur.execute(
                store._sql(  # noqa: SLF001
                    "SELECT DISTINCT step FROM jobs WHERE subject_slug = ? AND status = 'RUNNING'"
                ),
                (slug,),
            )
            return sorted({str(tuple(r)[0]) for r in cur.fetchall() if tuple(r)[0]})
    except Exception:
        return []


def _pending_from(body: Dict[str, Any], counts: Dict[str, Any]) -> int:
    pending = 0
    for key in ("c1_checklist", "checklist", "items", "gates_list"):
        seq = body.get(key)
        if not isinstance(seq, list):
            continue
        for item in seq:
            if not isinstance(item, dict):
                continue
            state = str(item.get("status") or item.get("verdict") or "").upper()
            if state in ("PENDING", "NOT_RUN", "SKIPPED", "TODO", "WAITING", "PENDING_M4_REVIEW"):
                pending += 1
    if isinstance(counts, dict):
        for key in ("pending", "not_run", "skipped"):
            pending += _as_int(counts.get(key), 0)
    return pending


def _report_view(
    root: Path,
    project: Path,
    work: Path,
    slug: str,
    step: str,
    kind: str,
    artifact_mtime: float = 0.0,
) -> Dict[str, Any]:
    candidates = [
        work / "subjects" / slug / "reports" / step / (kind + ".json"),
        project / "runtime" / "reports" / "subjects" / slug / step / (kind + ".json"),
    ]
    for cand in candidates:
        raw = _read_json(cand)
        if not isinstance(raw, dict):
            continue
        body = raw.get("report") if isinstance(raw.get("report"), dict) else raw
        counts = body.get("counts") if isinstance(body.get("counts"), dict) else {}
        checks = [c for c in (body.get("checks") or []) if isinstance(c, dict)]
        passed = _as_int(counts.get("passed"), sum(1 for c in checks if c.get("ok")))
        failed = _as_int(counts.get("failed"), sum(1 for c in checks if not c.get("ok")))
        total = _as_int(counts.get("total"), len(checks))
        recorded = str(body.get("generated_at") or raw.get("recorded_at") or "")
        stale = False
        recorded_dt = _parse_iso(recorded)
        if recorded_dt is not None and artifact_mtime:
            stale = recorded_dt.timestamp() < float(artifact_mtime)
        tampered = bool(body.get("tampered"))
        return {
            "present": True,
            "path": _rel(root, cand),
            "status": str(body.get("status") or ""),
            "ok": bool(body.get("ok")) and not tampered,
            "passed": passed,
            "failed": failed,
            "total": total,
            "pending": _pending_from(body, counts),
            "recorded_at": recorded,
            "stale": bool(stale or tampered),
            "tampered": tampered,
        }
    return {
        "present": False,
        "path": None,
        "status": "",
        "ok": False,
        "passed": 0,
        "failed": 0,
        "total": 0,
        "pending": 0,
        "recorded_at": "",
        "stale": False,
        "tampered": False,
    }


def _step_entry(pipeline_state: Dict[str, Any], key: str) -> Dict[str, Any]:
    containers = [pipeline_state.get("steps"), pipeline_state]
    for container in containers:
        if isinstance(container, dict) and isinstance(container.get(key), dict):
            return container[key]
    return {}


def _derive_status(
    *,
    present: bool,
    passed: int,
    failed: int,
    pending: int,
    stale: bool,
    owner_pending: bool,
    live: bool,
) -> str:
    """Honest status ladder. A partial count is never rendered as PASS."""
    if live and not failed:
        return "LIVE"
    if not present:
        return "WAITING_OWNER" if owner_pending else "IDLE"
    if failed > 0:
        return "FAIL"
    if stale:
        return "STALE"
    if pending > 0:
        return "PARTIAL"
    if owner_pending:
        return "WAITING_OWNER"
    if passed > 0:
        return "PASS"
    return "IDLE"


def _make_substep(
    substep_id: str,
    stop: str,
    *,
    present: bool,
    passed: int,
    failed: int,
    pending: int,
    stale: bool,
    owner_pending: bool,
    live: bool,
    found: str,
    passed_text: str,
    failed_text: str,
    next_text: str,
    report_path: Optional[str],
    allure_url: Optional[str],
) -> Dict[str, Any]:
    return {
        "id": substep_id,
        "stop": stop,
        "label": SUBSTEP_LABELS.get(substep_id, substep_id),
        "status": _derive_status(
            present=present,
            passed=passed,
            failed=failed,
            pending=pending,
            stale=stale,
            owner_pending=owner_pending,
            live=live,
        ),
        "is_stale": bool(stale),
        "bullets": _bullets(found, passed_text, failed_text, next_text),
        "report_path": report_path,
        "allure_url": allure_url,
    }


# ---------------------------------------------------------------------------
# Allure / report links
# ---------------------------------------------------------------------------

def _allure_url(
    root: Path,
    work: Path,
    project: Path,
    slug: str,
    step: str,
    substep: Optional[str] = None,
) -> Optional[str]:
    """Direct Allure report URL, or None when nothing has been generated yet.

    With substep set the URL points at that single sub-step report and is only
    returned when a sub-step specific artifact really exists on disk. Without it
    the URL is the consolidated report for the whole step.
    """
    if substep:
        for base in (
            work / "subjects" / slug / "reports" / step,
            project / "runtime" / "reports" / "subjects" / slug / step,
        ):
            if (base / (substep + "_allure.html")).is_file():
                return (
                    "/api/reports/html?subject=" + slug + "&step=" + step
                    + "&substep=" + substep
                )
        return None
    work_dir = work / "subjects" / slug / "reports" / step
    runtime_dir = project / "runtime" / "reports" / "subjects" / slug / step
    if work_dir.is_dir() and any(work_dir.iterdir()):
        return "/api/reports/html?subject=" + slug + "&step=" + step
    if runtime_dir.is_dir() and any(runtime_dir.iterdir()):
        return "/api/reports/html?subject=" + slug + "&step=" + step
    mirror = project / "runtime" / "reports" / ("latest_" + step + ".html")
    if mirror.is_file():
        return "/api/reports/html?step=" + step
    return None


def _subject_allure_url(root: Path, work: Path, project: Path, slug: str) -> Optional[str]:
    """Full book consolidated Allure URL for a subject, or None."""
    for base in (
        work / "subjects" / slug / "reports",
        project / "runtime" / "reports" / "subjects" / slug,
    ):
        if base.is_dir() and any(base.iterdir()):
            return "/api/reports/html?subject=" + slug
    mirror = project / "runtime" / "reports" / "latest_subject.html"
    if mirror.is_file():
        return "/api/reports/html?subject=" + slug
    return None


def _substep_step(substep_id: str) -> str:
    """Map a sub-step id such as 0C or 4B onto its report step directory."""
    sid = str(substep_id or "")
    if sid.startswith("2.5"):
        return "step2_5"
    if sid.startswith("4"):
        return "step4"
    for stop_id, _label, ids in STOP_SPECS:
        if sid in ids:
            return STOP_TO_STEP.get(stop_id, "step0")
    return "step0"


CHECK_RECORD_KEYS: Tuple[str, ...] = (
    "check_id",
    "substep_id",
    "stop",
    "category",
    "engine",
    "status",
    "found_before",
    "fix_applied",
    "state_after",
    "score_before",
    "score_after",
    "fix_rounds",
    "evidence_files",
)

# check_summary key -> source summary key in the produced checks JSON.
CHECK_SUMMARY_KEY_MAP: Tuple[Tuple[str, str], ...] = (
    ("total", "total_checks"),
    ("passed", "passed"),
    ("fixed_and_pass", "fixed_and_pass"),
    ("failed", "failed"),
    ("avg_score_before", "avg_score_before"),
    ("avg_score_after", "avg_score_after"),
)


def _load_substep_checks(
    work: Path,
    slug: str,
    step: str,
    substep_id: str,
) -> Tuple[Optional[List[Dict[str, Any]]], Optional[Dict[str, Any]]]:
    """Load work/subjects/<slug>/reports/<step>/<substep_id>_checks.json.

    Returns (checks, check_summary), or (None, None) when the artifact is absent
    so the caller can simply omit the keys and keep existing behaviour.
    """
    path = work / "subjects" / slug / "reports" / step / (substep_id + "_checks.json")
    raw = _read_json(path)
    if not isinstance(raw, dict):
        return None, None
    body = raw.get("report") if isinstance(raw.get("report"), dict) else raw
    records = body.get("checks")
    checks: List[Dict[str, Any]] = []
    if isinstance(records, list):
        for item in records:
            if not isinstance(item, dict):
                continue
            checks.append({key: item.get(key) for key in CHECK_RECORD_KEYS})
    source = body.get("summary") if isinstance(body.get("summary"), dict) else {}
    check_summary = {dst: source.get(src) for dst, src in CHECK_SUMMARY_KEY_MAP}
    return checks, check_summary


# ---------------------------------------------------------------------------
# Step 0 OCR health
# ---------------------------------------------------------------------------

def _token_unreadable(token: str) -> bool:
    if REPLACEMENT_CHAR in token:
        return True
    core = token.strip("()[]{}<>\"'`.,;:!?*_-+=|/\\~^")
    if not core:
        return False
    readable = sum(1 for ch in core if ch.isalnum() or "\u0900" <= ch <= "\u097f")
    return (readable / len(core)) < 0.5


def _legacy_shape(token: str) -> str:
    """Classify a raw token as a Kruti Dev / legacy ASCII Hindi glyph shape.

    Returns one of "cluster", "pair", "bare_cap", "bare_caps" or "". Tokens
    carrying digits, list markers such as "B." and normal English words return
    "" so plain prose and plain numbers are never flagged.
    """
    if _LEGACY_SINGLE_CAP_RE.match(token) and token not in ("A", "I"):
        return "bare_cap"
    core = token.strip("()[]{}<>\"'`.,;:!?*_-+=|/\\~^")
    if not _LEGACY_TOKEN_RE.match(core) or core in _LEGACY_ALLOWLIST:
        return ""
    upper = sum(1 for ch in core if ch.isupper())
    lower = sum(1 for ch in core if ch.islower())
    vowels = sum(1 for ch in core.lower() if ch in _LEGACY_VOWELS)
    if upper >= 2 and lower >= 1 and vowels <= 1:
        # PDFs, NGOs, URLs and TVs are normal English acronym plurals.
        if core[:-1].isupper() and core[-1].lower() == "s":
            return ""
        return "cluster"
    if (
        len(core) == 2
        and upper == 1
        and lower == 1
        and vowels == 0
        and core[0].islower()
        and core[1].isupper()
    ):
        return "pair"
    if upper == len(core) and 2 <= len(core) <= 4 and vowels == 0:
        return "bare_caps"
    return ""


_LEGACY_NEIGHBOURS = frozenset({"bare_cap", "bare_caps", "cluster", "pair"})


def _legacy_mojibake_count(tokens: List[str]) -> int:
    """Count tokens with a Kruti Dev / legacy ASCII Hindi glyph shape.

    Three deterministic shapes are counted:
      1. mixed case consonant clusters such as HaTRT
      2. lowercase then uppercase vowel free pairs such as kZ
      3. isolated single capital letters such as the T in T TGT T, plus any
         vowel free all caps token of length 2 to 4 sitting next to one

    A shape only counts when it has a legacy neighbour, so a lone capital letter
    in ordinary prose (for example "section T applies") stays unflagged.
    """
    shapes = [_legacy_shape(tok) for tok in tokens]
    count = 0
    for index, shape in enumerate(shapes):
        if not shape:
            continue
        left = shapes[index - 1] if index > 0 else ""
        right = shapes[index + 1] if index + 1 < len(shapes) else ""
        if shape in ("cluster", "pair"):
            if left in _LEGACY_NEIGHBOURS or right in _LEGACY_NEIGHBOURS:
                count += 1
        elif left in _LEGACY_NEIGHBOURS or right in _LEGACY_NEIGHBOURS:
            count += 1
    return count


def _scan_ocr_text(text: str) -> Dict[str, int]:
    total_chars = len(text)
    line_count = text.count("\n")
    if text and not text.endswith("\n"):
        line_count += 1
    replacement = text.count(REPLACEMENT_CHAR)
    cid = len(_CID_RE.findall(text))
    deva_marks = len(_DEVA_MARK_RE.findall(text))
    deva_bases = len(_DEVA_BASE_RE.findall(text))
    broken_deva = max(0, deva_marks - deva_bases)
    tokens = _TOKEN_RE.findall(text)
    unreadable = sum(1 for tok in tokens if _token_unreadable(tok))
    legacy_mojibake = _legacy_mojibake_count(tokens)
    return {
        "line_count": line_count,
        "char_count": total_chars,
        "broken_glyph_count": replacement + cid + broken_deva + legacy_mojibake,
        "legacy_mojibake_count": legacy_mojibake,
        "token_count": len(tokens),
        "unreadable_token_count": unreadable,
    }


def _ocr_status(broken_per_1k: float, unreadable_ratio: float) -> str:
    if broken_per_1k >= OCR_POISON_BROKEN_PER_1K or unreadable_ratio >= OCR_POISON_UNREADABLE_RATIO:
        return "POISON"
    if broken_per_1k >= OCR_WARN_BROKEN_PER_1K or unreadable_ratio >= OCR_WARN_UNREADABLE_RATIO:
        return "WARN"
    return "CLEAN"


def _collect_subject_md_files(root: Path, project: Path, slug: str) -> List[Path]:
    found: List[Path] = []
    seen = set()

    def _add(path: Path) -> None:
        try:
            key = str(path.resolve())
        except OSError:
            key = str(path)
        if key in seen or not path.is_file():
            return
        seen.add(key)
        found.append(path)

    books_dir = root / "work" / "subjects" / slug / "books"
    if books_dir.is_dir():
        for item in sorted(books_dir.rglob("book.md")):
            _add(item)

    index = _read_json(project / "runtime" / "step0" / "book_md_index.json") or {}
    if isinstance(index, dict):
        for entry in index.get("books") or []:
            if not isinstance(entry, dict):
                continue
            if str(entry.get("subject") or "").strip().lower() != slug:
                continue
            rel = str(entry.get("md_path") or entry.get("path") or "").strip()
            if not rel:
                continue
            candidate = Path(rel)
            if not candidate.is_absolute():
                for base in (project, root):
                    probe = base / rel
                    if probe.is_file():
                        candidate = probe
                        break
            _add(candidate)
    return found


def build_ocr_health_payload(repo_root: Any, subject: Any, store: Any = None) -> Dict[str, Any]:
    """Read only Step 0 OCR health. book.md is opened for reading and never written."""
    root, project = _roots(repo_root)
    slug = _validate_slug(subject)
    md_files = _collect_subject_md_files(root, project, slug)

    per_file: List[Dict[str, Any]] = []
    totals = {
        "line_count": 0,
        "char_count": 0,
        "broken_glyph_count": 0,
        "legacy_mojibake_count": 0,
        "token_count": 0,
        "unreadable_token_count": 0,
    }
    for path in md_files[:OCR_MAX_FILES]:
        try:
            raw = path.read_bytes()[:OCR_MAX_BYTES_PER_FILE]
        except OSError:
            continue
        text = raw.decode("utf-8", errors="replace")
        scanned = _scan_ocr_text(text)
        for key in totals:
            totals[key] += scanned[key]
        broken_per_1k = (scanned["broken_glyph_count"] / max(scanned["char_count"], 1)) * 1000.0
        unreadable_ratio = scanned["unreadable_token_count"] / max(scanned["token_count"], 1)
        per_file.append({
            "path": _rel(root, path),
            "line_count": scanned["line_count"],
            "char_count": scanned["char_count"],
            "broken_glyph_count": scanned["broken_glyph_count"],
            "legacy_mojibake_count": scanned["legacy_mojibake_count"],
            "unreadable_token_count": scanned["unreadable_token_count"],
            "broken_glyph_ratio_per_1k": round(broken_per_1k, 4),
            "unreadable_token_ratio": round(unreadable_ratio, 4),
            "status": _ocr_status(broken_per_1k, unreadable_ratio),
        })

    broken_per_1k = (totals["broken_glyph_count"] / max(totals["char_count"], 1)) * 1000.0
    unreadable_ratio = totals["unreadable_token_count"] / max(totals["token_count"], 1)
    # Subject status is WORST FILE escalation, never an average across clean
    # books. One POISON file poisons the whole subject. The aggregate ladder is
    # only ever allowed to raise the result, never to lower it.
    status = _ocr_status(broken_per_1k, unreadable_ratio) if per_file else "CLEAN"
    for item in per_file:
        if OCR_STATUS.index(item["status"]) > OCR_STATUS.index(status):
            status = item["status"]
    note = "" if per_file else "No Step 0 source markdown found for this subject."

    return {
        "ok": True,
        "subject": slug,
        "checked_at": _utc_now_iso(),
        "read_only": True,
        "source": "work/subjects/" + slug + "/books and runtime/step0/book_md_index.json",
        "status": status,
        "status_rule": "worst_file_escalation",
        "files_total": len(md_files),
        "files_scanned": len(per_file),
        "line_count": totals["line_count"],
        "char_count": totals["char_count"],
        "broken_glyph_count": totals["broken_glyph_count"],
        "legacy_mojibake_count": totals["legacy_mojibake_count"],
        "legacy_mojibake_detected": totals["legacy_mojibake_count"] > 0,
        "unreadable_token_count": totals["unreadable_token_count"],
        "broken_glyph_ratio_per_1k": round(broken_per_1k, 4),
        "unreadable_token_ratio": round(unreadable_ratio, 4),
        "thresholds": {
            "warn_broken_glyph_ratio_per_1k": OCR_WARN_BROKEN_PER_1K,
            "poison_broken_glyph_ratio_per_1k": OCR_POISON_BROKEN_PER_1K,
            "warn_unreadable_token_ratio": OCR_WARN_UNREADABLE_RATIO,
            "poison_unreadable_token_ratio": OCR_POISON_UNREADABLE_RATIO,
        },
        "files": per_file,
        "note": note,
    }


# ---------------------------------------------------------------------------
# Step 0 quarantine action
# ---------------------------------------------------------------------------

def _append_jsonl(path: Path, record: Dict[str, Any]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=True, sort_keys=True) + "\n")
    except OSError:
        pass


def apply_quarantine_action(
    repo_root: Any,
    ticket_id: Any,
    action: Any,
    note: Any = "",
    store: Any = None,
) -> Optional[Dict[str, Any]]:
    """Persist a quarantine ticket decision and return the updated ticket.

    Returns None when the ticket does not exist in the active store, so the
    route answers 404. A store failure is raised, never swallowed, so the route
    answers 500 instead of faking success. The JSONL audit trail is only used as
    the persistence path when there is no active store at all.
    """
    root, project = _roots(repo_root)
    tid = str(ticket_id or "").strip()
    if not tid:
        raise ValueError("ticket_id is required")
    act = str(action or "").strip().lower()
    if act not in QUARANTINE_ACTION_STATUS:
        raise ValueError("action must be one of re_ocr, ignore, mark_unreadable")
    new_status = QUARANTINE_ACTION_STATUS[act]
    note_text = str(note or "").strip()
    now = _utc_now_iso()
    resolution = (act + ": " + note_text) if note_text else act
    audit_path = project / "runtime" / "step0" / "quarantine_actions.jsonl"
    audit_record = {
        "ticket_id": tid,
        "action": act,
        "status": new_status,
        "note": note_text,
        "at": now,
    }

    active_store = store if store is not None else _default_store(root)
    if active_store is None:
        # No store at all: the JSONL audit trail is the only persistence we have.
        _append_jsonl(audit_path, audit_record)
        return {
            "ticket_id": tid,
            "status": new_status,
            "resolution_note": resolution,
            "updated_at": now,
            "action": act,
            "persisted": "jsonl",
        }

    try:
        with active_store._connect() as conn:  # noqa: SLF001
            cur = conn.cursor()
            cur.execute(
                active_store._sql("SELECT * FROM quarantine_tickets WHERE ticket_id = ?"),  # noqa: SLF001
                (tid,),
            )
            columns = [d[0] for d in cur.description] if cur.description else []
            rows = [dict(zip(columns, tuple(r))) for r in cur.fetchall()]
            if not rows:
                return None
            cur.execute(
                active_store._sql(  # noqa: SLF001
                    "UPDATE quarantine_tickets SET status = ?, resolution_note = ?, updated_at = ? "
                    "WHERE ticket_id = ?"
                ),
                (new_status, resolution, now, tid),
            )
    except Exception as exc:
        raise RuntimeError(
            "quarantine ticket update failed in the active store: " + str(exc)
        ) from exc

    _append_jsonl(audit_path, audit_record)
    updated = rows[0]
    updated["status"] = new_status
    updated["resolution_note"] = resolution
    updated["updated_at"] = now
    updated["action"] = act
    updated["persisted"] = "db"
    return updated


# ---------------------------------------------------------------------------
# Unified sub-step ledger
# ---------------------------------------------------------------------------

def build_substeps_payload(repo_root: Any, subject: Any, store: Any = None) -> Dict[str, Any]:
    root, project = _roots(repo_root)
    slug = _validate_slug(subject)
    runtime = project / "runtime"
    work = root / "work"
    work_subject = work / "subjects" / slug

    gates = _owner_gates(store, slug)

    def gate_pending(name: str) -> bool:
        entry = gates.get(name)
        if not entry:
            return True
        return str(entry.get("status") or "").upper() != "ACCEPTED"

    running = set(_running_steps(store, slug))

    pipeline_state = _read_json(work_subject / "pipeline-state.json") or {}
    catalog = _read_json(runtime / "step0" / "catalog.json") or {}
    book_index = _read_json(runtime / "step0" / "book_md_index.json") or {}
    verdict = (
        _read_json(runtime / "step5" / "subjects" / slug / "verdict.json")
        or _read_json(runtime / "step5" / "verdict.json")
        or {}
    )
    if not isinstance(verdict, dict):
        verdict = {}
    media_manifest = _read_json(work / "gates" / "MEDIA-PROVENANCE-MANIFEST.json") or {}
    calibration = _read_json(work / "gates" / CALIBRATION_RESULTS_FILE) or {}
    benchmark_file = work / "gates" / BENCHMARK_FILE

    # ---- artifact mtimes per step (used for staleness) ----
    m_step0 = _newest_mtime([
        runtime / "step0" / "catalog.json",
        runtime / "step0" / "book_md_index.json",
        work_subject / "books",
    ])
    step1_dir = runtime / "step1" / slug
    m_step1 = _newest_mtime([
        step1_dir / "toc.json",
        step1_dir / "skeleton.json",
        step1_dir / "coverage.json",
        step1_dir / "locators.json",
        step1_dir / "story.json",
    ])
    m_step2 = _newest_mtime([runtime / "step2" / "books"])
    m_step3 = _newest_mtime([runtime / "step3" / "chapters"])
    m_step4 = _newest_mtime([
        runtime / "step4" / "book.html",
        runtime / "step4" / "book_proof.pdf",
        runtime / "step4" / "subjects" / slug / "book.html",
        runtime / "step4" / "subjects" / slug / "book_proof.pdf",
    ])
    m_step5 = _newest_mtime([
        runtime / "step5" / "subjects" / slug / "verdict.json",
        runtime / "step5" / "verdict.json",
    ])

    r0_val = _report_view(root, project, work, slug, "step0", "validation", m_step0)
    r0_test = _report_view(root, project, work, slug, "step0", "testing", m_step0)
    r1_val = _report_view(root, project, work, slug, "step1", "validation", m_step1)
    r2_val = _report_view(root, project, work, slug, "step2", "validation", m_step2)
    r3_val = _report_view(root, project, work, slug, "step3", "validation", m_step3)
    r4_val = _report_view(root, project, work, slug, "step4", "validation", m_step4)
    r5_val = _report_view(root, project, work, slug, "step5", "validation", m_step5)

    allure = {
        "0": _allure_url(root, work, project, slug, "step0"),
        "1": _allure_url(root, work, project, slug, "step1"),
        "2": _allure_url(root, work, project, slug, "step2"),
        "2.5": None,
        "3-4": _allure_url(root, work, project, slug, "step3") or _allure_url(root, work, project, slug, "step4"),
        "5": _allure_url(root, work, project, slug, "step5"),
    }

    subs: List[Dict[str, Any]] = []

    # ---- Stop 0 ----
    catalog_count = len(catalog) if isinstance(catalog, dict) else 0
    books = book_index.get("books") if isinstance(book_index, dict) else []
    book_count = len(books) if isinstance(books, list) else 0
    ocr = build_ocr_health_payload(root, slug, store)
    ocr_present = ocr["files_scanned"] > 0
    ocr_poison = ocr["status"] == "POISON"
    ocr_warn = ocr["status"] == "WARN"
    step0_ok = all([r0_val["present"], r0_test["present"]])
    step0_pending = r0_val["pending"] + r0_test["pending"]
    step0_owner = gate_pending("step0_accept")

    subs.append(_make_substep(
        "0A", "0",
        present=isinstance(catalog, dict) and catalog_count > 0,
        passed=1 if catalog_count > 0 else 0,
        failed=0,
        pending=0 if catalog_count > 0 else 1,
        stale=False,
        owner_pending=False,
        live="step0" in running,
        found="catalog.json with " + str(catalog_count) + " book record(s)",
        passed_text=str(catalog_count) + " book record(s) catalogued",
        failed_text="0 catalog failures",
        next_text="Ingest sources when the catalog is empty",
        report_path=None,
        allure_url=allure["0"],
    ))
    subs.append(_make_substep(
        "0B", "0",
        present=isinstance(book_index, dict) and book_count > 0,
        passed=1 if book_count > 0 else 0,
        failed=0,
        pending=0 if book_count > 0 else 1,
        stale=False,
        owner_pending=False,
        live="step0" in running,
        found="book_md_index.json with " + str(book_count) + " linked markdown book(s)",
        passed_text=str(book_count) + " book.md file(s) linked",
        failed_text="0 extraction failures",
        next_text="Re run extraction for books with no book.md",
        report_path=None,
        allure_url=allure["0"],
    ))
    subs.append(_make_substep(
        "0C", "0",
        present=ocr_present,
        passed=0 if (ocr_poison or ocr_warn) else 1,
        failed=1 if ocr_poison else 0,
        pending=1 if ocr_warn else 0,
        stale=False,
        owner_pending=False,
        live="step0" in running,
        found=str(ocr["files_scanned"]) + " of " + str(ocr["files_total"]) + " source markdown file(s) scanned",
        passed_text=str(ocr["broken_glyph_count"]) + " broken glyph(s), " + str(ocr["unreadable_token_count"]) + " unreadable token(s)",
        failed_text="OCR status " + ocr["status"],
        next_text="Quarantine poison files and re run OCR",
        report_path=None,
        allure_url=allure["0"],
    ))
    subs.append(_make_substep(
        "0D", "0",
        present=step0_ok,
        passed=1 if (r0_val["ok"] and r0_test["ok"] and not r0_val["stale"] and not r0_test["stale"]) else 0,
        failed=r0_val["failed"] + r0_test["failed"],
        pending=step0_pending,
        stale=bool(r0_val["stale"] or r0_test["stale"]),
        owner_pending=step0_owner,
        live="step0" in running,
        found="validation " + str(r0_val["passed"]) + "/" + str(r0_val["total"]) + ", testing " + str(r0_test["passed"]) + "/" + str(r0_test["total"]),
        passed_text="Step 0 validation and test artifacts present",
        failed_text=str(r0_val["failed"] + r0_test["failed"]) + " failing check(s)",
        next_text="Owner reviews Step 0 acceptance (manual, never auto signed)",
        report_path=r0_val["path"] or r0_test["path"],
        allure_url=allure["0"],
    ))

    # ---- Stop 1 ----
    def _step1_artifact(name: str, label: str, note: str) -> Dict[str, Any]:
        path = step1_dir / name
        present = path.is_file()
        return _make_substep(
            label, "1",
            present=present,
            passed=1 if present else 0,
            failed=0,
            pending=0 if present else 1,
            stale=False,
            owner_pending=False,
            live="step1" in running,
            found=(name + " present") if present else (name + " missing"),
            passed_text=note if present else "not built",
            failed_text="0 failures",
            next_text="Run Step 1 to build " + name,
            report_path=_rel(root, path) if present else None,
            allure_url=allure["1"],
        )

    subs.append(_step1_artifact("toc.json", "1A", "TOC extracted"))
    subs.append(_step1_artifact("skeleton.json", "1B", "Skeleton built"))
    coverage = _read_json(step1_dir / "coverage.json") or {}
    coverage_rows = coverage.get("rows") if isinstance(coverage, dict) else None
    coverage_note = str(len(coverage_rows)) + " coverage row(s)" if isinstance(coverage_rows, list) else "coverage computed"
    subs.append(_step1_artifact("coverage.json", "1C", coverage_note))
    subs.append(_step1_artifact("locators.json", "1D", "locators and anchors built"))
    subs.append(_step1_artifact("story.json", "1E", "narrative story arc built"))
    subs.append(_make_substep(
        "1F", "1",
        present=r1_val["present"],
        passed=1 if (r1_val["ok"] and not r1_val["stale"] and r1_val["failed"] == 0 and r1_val["pending"] == 0) else 0,
        failed=r1_val["failed"],
        pending=r1_val["pending"],
        stale=r1_val["stale"],
        owner_pending=gate_pending("step1_accept_toc"),
        live="step1" in running,
        found="validation " + str(r1_val["passed"]) + "/" + str(r1_val["total"]) + " checks",
        passed_text="Step 1 validation recorded",
        failed_text=str(r1_val["failed"]) + " failing check(s), " + str(r1_val["pending"]) + " pending item(s)",
        next_text="Owner Accept TOC stays PENDING_M4_REVIEW until manually signed",
        report_path=r1_val["path"],
        allure_url=allure["1"],
    ))

    # ---- Stop 2 ----
    step2_books = runtime / "step2" / "books"
    our_data = _glob_count(step2_books, "*/our_data.json")
    passages = _glob_count(step2_books, "*/passages.jsonl")
    placements = _glob_count(step2_books, "*/placement.md")
    subs.append(_make_substep(
        "2A", "2",
        present=our_data > 0,
        passed=1 if our_data > 0 else 0,
        failed=0,
        pending=0 if our_data > 0 else 1,
        stale=False,
        owner_pending=False,
        live="step2" in running,
        found=str(our_data) + " book(s) with our_data.json",
        passed_text=str(our_data) + " claim set(s) extracted",
        failed_text="0 extraction failures",
        next_text="Extract claims for books still missing our_data.json",
        report_path=None,
        allure_url=allure["2"],
    ))
    subs.append(_make_substep(
        "2B", "2",
        present=passages > 0,
        passed=1 if passages > 0 else 0,
        failed=0,
        pending=0 if passages > 0 else 1,
        stale=False,
        owner_pending=False,
        live="step2" in running,
        found=str(passages) + " book(s) with passages.jsonl",
        passed_text=str(passages) + " passage store(s) built",
        failed_text="0 retrieval failures",
        next_text="Build passages for books still missing passages.jsonl",
        report_path=None,
        allure_url=allure["2"],
    ))
    subs.append(_make_substep(
        "2C", "2",
        present=placements > 0,
        passed=r2_val["passed"] if r2_val["present"] else (1 if placements > 0 else 0),
        failed=r2_val["failed"],
        pending=r2_val["pending"],
        stale=r2_val["stale"],
        owner_pending=False,
        live="step2" in running,
        found=str(placements) + " book(s) with placement.md; validation " + str(r2_val["passed"]) + "/" + str(r2_val["total"]),
        passed_text="placement artifacts written",
        failed_text=str(r2_val["failed"]) + " failing check(s)",
        next_text="Raise placement coverage for books below the bar",
        report_path=r2_val["path"],
        allure_url=allure["2"],
    ))
    subs.append(_make_substep(
        "2D", "2",
        present=r2_val["present"],
        passed=1 if (r2_val["ok"] and not r2_val["stale"] and r2_val["failed"] == 0) else 0,
        failed=r2_val["failed"],
        pending=r2_val["pending"],
        stale=r2_val["stale"],
        owner_pending=False,
        live="step2" in running,
        found="validation " + str(r2_val["passed"]) + "/" + str(r2_val["total"]) + " checks",
        passed_text="Step 2 validation recorded",
        failed_text=str(r2_val["failed"]) + " failing check(s)",
        next_text="Re link claims until the placement bar is met",
        report_path=r2_val["path"],
        allure_url=allure["2"],
    ))

    # ---- Stop 2.5 ----
    benchmark_present = benchmark_file.is_file()
    pilot_dir = work_subject / "pilot"
    pilot_files = []
    if pilot_dir.is_dir():
        pilot_files = sorted(p for p in pilot_dir.rglob("*") if p.is_file())
    calibration_summary = calibration.get("summary") if isinstance(calibration, dict) else None
    calibration_present = isinstance(calibration, dict) and bool(calibration)
    calibration_verdict = ""
    if isinstance(calibration_summary, dict):
        calibration_verdict = str(calibration_summary.get("calibration_verdict") or "")

    subs.append(_make_substep(
        "2.5A", "2.5",
        present=benchmark_present,
        passed=1 if benchmark_present else 0,
        failed=0,
        pending=0 if benchmark_present else 1,
        stale=False,
        owner_pending=False,
        live=False,
        found=(BENCHMARK_FILE + " present") if benchmark_present else (BENCHMARK_FILE + " missing"),
        passed_text="gold set and rubric available",
        failed_text="0 failures",
        next_text="Author the calibration benchmark in work/gates/",
        report_path=_rel(root, benchmark_file) if benchmark_present else None,
        allure_url=allure["2.5"],
    ))
    subs.append(_make_substep(
        "2.5B", "2.5",
        present=len(pilot_files) > 0,
        passed=1 if pilot_files else 0,
        failed=0,
        pending=0 if pilot_files else 1,
        stale=False,
        owner_pending=False,
        live=False,
        found=str(len(pilot_files)) + " pilot file(s) under work/subjects/" + slug + "/pilot/",
        passed_text="pilot chapter output present",
        failed_text="0 failures",
        next_text="Run a pilot chapter under work/subjects/" + slug + "/pilot/",
        report_path=None,
        allure_url=allure["2.5"],
    ))
    subs.append(_make_substep(
        "2.5C", "2.5",
        present=calibration_present,
        passed=1 if calibration_verdict.upper() == "PASS" else 0,
        failed=1 if calibration_verdict.upper() in ("FAIL", "FAILED") else 0,
        pending=0 if calibration_present else 1,
        stale=False,
        owner_pending=gate_pending("pilot_calibration"),
        live=False,
        found=(CALIBRATION_RESULTS_FILE + " present") if calibration_present else (CALIBRATION_RESULTS_FILE + " not run"),
        passed_text=("calibration verdict " + calibration_verdict) if calibration_verdict else "awaiting calibration run",
        failed_text="0 failures" if calibration_verdict.upper() not in ("FAIL", "FAILED") else "calibration verdict " + calibration_verdict,
        next_text="Owner signs pilot_calibration (manual, never auto signed)",
        report_path=_rel(root, work / "gates" / CALIBRATION_RESULTS_FILE) if calibration_present else None,
        allure_url=allure["2.5"],
    ))

    # ---- Stop 3-4 ----
    chapters_dir = runtime / "step3" / "chapters"
    chapter_count = _glob_count(chapters_dir, "*.html")
    if chapter_count == 0:
        chapter_count = _glob_count(runtime / "step3" / "subjects" / slug / "chapters", "*.html")
    facts = verdict.get("facts") if isinstance(verdict.get("facts"), dict) else {}
    companions = _as_int(facts.get("exam_companions"), 0)
    svg_blocks = _as_int(facts.get("svg_blocks"), 0)
    svg_without_twin = _as_int(facts.get("svg_without_twin"), 0)
    defects = verdict.get("defects") if isinstance(verdict.get("defects"), list) else []
    visual_svgs = _glob_count(runtime / "step4" / "visuals", "*.svg")
    book3 = runtime / "step3" / "subjects" / slug / "book.html"
    step4_book = runtime / "step4" / "subjects" / slug / "book.html"
    if not step4_book.is_file():
        step4_book = runtime / "step4" / "book.html"
    step4_pdf = runtime / "step4" / "subjects" / slug / "book_proof.pdf"
    if not step4_pdf.is_file():
        step4_pdf = runtime / "step4" / "book_proof.pdf"

    subs.append(_make_substep(
        "3A", "3-4",
        present=chapter_count > 0,
        passed=1 if chapter_count > 0 else 0,
        failed=0,
        pending=0 if chapter_count > 0 else 1,
        stale=False,
        owner_pending=False,
        live="step3" in running,
        found=str(chapter_count) + " chapter html file(s)",
        passed_text=str(chapter_count) + " chapter(s) drafted",
        failed_text="0 failures",
        next_text="Draft chapters for the remaining TOC nodes",
        report_path=_rel(root, book3) if book3.is_file() else None,
        allure_url=allure["3-4"],
    ))
    subs.append(_make_substep(
        "3B", "3-4",
        present=companions > 0,
        passed=1 if companions > 0 else 0,
        failed=0,
        pending=0 if companions > 0 else 1,
        stale=False,
        owner_pending=False,
        live="step3" in running,
        found=str(companions) + " exam companion block(s)",
        passed_text="exam companions rendered",
        failed_text="0 failures",
        next_text="Render exam companions for every chapter",
        report_path=None,
        allure_url=allure["3-4"],
    ))
    subs.append(_make_substep(
        "3C", "3-4",
        present=svg_blocks > 0 or visual_svgs > 0,
        passed=1 if (svg_blocks > 0 and svg_without_twin == 0) else 0,
        failed=0,
        pending=0 if (svg_blocks > 0 and svg_without_twin == 0) else 1,
        stale=False,
        owner_pending=False,
        live="step3" in running,
        found=str(svg_blocks) + " inline svg block(s), " + str(visual_svgs) + " visual asset(s), " + str(svg_without_twin) + " without twin",
        passed_text="svg blocks carry an accessible twin",
        failed_text=str(svg_without_twin) + " svg block(s) without a twin",
        next_text="Add diagrams with sr-only text twins to chapters",
        report_path=None,
        allure_url=allure["3-4"],
    ))
    subs.append(_make_substep(
        "3D", "3-4",
        present=r3_val["present"],
        passed=1 if (r3_val["ok"] and not r3_val["stale"] and r3_val["failed"] == 0) else 0,
        failed=r3_val["failed"] + (0 if r3_val["present"] else len(defects)),
        pending=r3_val["pending"],
        stale=r3_val["stale"],
        owner_pending=False,
        live="step3" in running,
        found="validation " + str(r3_val["passed"]) + "/" + str(r3_val["total"]) + " checks, " + str(len(defects)) + " critique defect(s)",
        passed_text="chapter checkers pass on the sampled chapters",
        failed_text=str(r3_val["failed"]) + " failing checker(s), " + str(len(defects)) + " critique defect(s)",
        next_text="Fix failing checkers before Step 5 can pass",
        report_path=r3_val["path"],
        allure_url=allure["3-4"],
    ))
    subs.append(_make_substep(
        "3E", "3-4",
        present=r3_val["present"],
        passed=1 if (r3_val["ok"] and not r3_val["stale"] and r3_val["failed"] == 0) else 0,
        failed=r3_val["failed"],
        pending=r3_val["pending"],
        stale=r3_val["stale"],
        owner_pending=False,
        live="step3" in running,
        found="validation " + str(r3_val["passed"]) + "/" + str(r3_val["total"]) + " checks",
        passed_text="Step 3 validation recorded",
        failed_text=str(r3_val["failed"]) + " failing check(s)",
        next_text="Re run Step 3 validation after fixes",
        report_path=r3_val["path"],
        allure_url=allure["3-4"],
    ))
    subs.append(_make_substep(
        "4A", "3-4",
        present=step4_book.is_file(),
        passed=1 if step4_book.is_file() else 0,
        failed=0,
        pending=0 if step4_book.is_file() else 1,
        stale=False,
        owner_pending=False,
        live="step4" in running,
        found=(_rel(root, step4_book) if step4_book.is_file() else "book.html missing"),
        passed_text="assembled book html present",
        failed_text="0 failures",
        next_text="Run Step 4 assembly",
        report_path=_rel(root, step4_book) if step4_book.is_file() else None,
        allure_url=allure["3-4"],
    ))
    subs.append(_make_substep(
        "4B", "3-4",
        present=step4_pdf.is_file(),
        passed=1 if step4_pdf.is_file() else 0,
        failed=0,
        pending=0 if step4_pdf.is_file() else 1,
        stale=False,
        owner_pending=False,
        live="step4" in running,
        found=(_rel(root, step4_pdf) if step4_pdf.is_file() else "book_proof.pdf missing"),
        passed_text="print proof pdf present",
        failed_text="0 failures",
        next_text="Render the print proof pdf",
        report_path=_rel(root, step4_pdf) if step4_pdf.is_file() else None,
        allure_url=allure["3-4"],
    ))
    subs.append(_make_substep(
        "4C", "3-4",
        present=r4_val["present"],
        passed=1 if (r4_val["ok"] and not r4_val["stale"] and r4_val["failed"] == 0) else 0,
        failed=r4_val["failed"],
        pending=r4_val["pending"],
        stale=r4_val["stale"],
        owner_pending=False,
        live="step4" in running,
        found="validation " + str(r4_val["passed"]) + "/" + str(r4_val["total"]) + " checks",
        passed_text="Step 4 validation recorded",
        failed_text=str(r4_val["failed"]) + " failing check(s)",
        next_text="Re run Step 4 validation after fixes",
        report_path=r4_val["path"],
        allure_url=allure["3-4"],
    ))

    # ---- Stop 5 ----
    vgates = verdict.get("gates") if isinstance(verdict.get("gates"), dict) else {}
    gate_a_keys = ("step0", "step1", "step2")
    gate_a_present = any(key in vgates for key in gate_a_keys)
    gate_a_failed = sum(1 for key in gate_a_keys if str((vgates.get(key) or {}).get("status") or "").upper() == "FAILED")
    media_counts = media_manifest.get("counts") if isinstance(media_manifest.get("counts"), dict) else {}
    media_blockers = _as_int(media_counts.get("unresolved_publishable_blockers"), 0)
    media_total = _as_int(media_counts.get("total_files"), 0)
    reasons = verdict.get("reasons") if isinstance(verdict.get("reasons"), list) else []
    verdict_text = str(verdict.get("verdict") or "")
    owner_only_reason = bool(reasons) and all(str(r).startswith("OWNER_SIGNOFF_MISSING") for r in reasons)
    step5_signed = not gate_pending("step5_signoff")

    subs.append(_make_substep(
        "5A", "5",
        present=gate_a_present,
        passed=1 if (gate_a_present and gate_a_failed == 0) else 0,
        failed=gate_a_failed,
        pending=0 if gate_a_present else 1,
        stale=False,
        owner_pending=False,
        live="step5" in running,
        found="Gate A inputs from step5 verdict gates: " + ", ".join(sorted(vgates.keys())),
        passed_text="upstream content gates passing",
        failed_text=str(gate_a_failed) + " upstream gate(s) failed",
        next_text="Clear upstream gates before Step 5 can pass",
        report_path=r5_val["path"],
        allure_url=allure["5"],
    ))
    subs.append(_make_substep(
        "5B", "5",
        present=calibration_present,
        passed=1 if calibration_verdict.upper() == "PASS" else 0,
        failed=1 if calibration_verdict.upper() in ("FAIL", "FAILED") else 0,
        pending=0 if calibration_present else 1,
        stale=False,
        owner_pending=False,
        live="step5" in running,
        found=(CALIBRATION_RESULTS_FILE + " present") if calibration_present else "judge calibration not run",
        passed_text=("calibration verdict " + calibration_verdict) if calibration_verdict else "benchmark ready, results pending",
        failed_text="0 failures" if calibration_verdict.upper() not in ("FAIL", "FAILED") else "calibration verdict " + calibration_verdict,
        next_text="Run the Gate B judge calibration benchmark",
        report_path=_rel(root, work / "gates" / CALIBRATION_RESULTS_FILE) if calibration_present else None,
        allure_url=allure["5"],
    ))
    subs.append(_make_substep(
        "5C", "5",
        present=media_total > 0,
        passed=1 if (media_total > 0 and media_blockers == 0) else 0,
        failed=1 if media_blockers > 0 else 0,
        pending=0 if media_total > 0 else 1,
        stale=False,
        owner_pending=False,
        live="step5" in running,
        found=str(media_total) + " media file(s) in the provenance manifest",
        passed_text=str(media_blockers) + " unresolved publishable blocker(s)",
        failed_text=str(media_blockers) + " unresolved publishable blocker(s)",
        next_text="Resolve Gate C media provenance blockers",
        report_path=_rel(root, work / "gates" / "GATE-C-MEDIA-AUDIT-REPORT.md") if (work / "gates" / "GATE-C-MEDIA-AUDIT-REPORT.md").is_file() else None,
        allure_url=allure["5"],
    ))
    subs.append(_make_substep(
        "5D", "5",
        present=bool(verdict),
        passed=1 if verdict_text.upper() == "ACCEPTED" else 0,
        failed=1 if (verdict_text.upper() == "REJECTED" and not owner_only_reason) else 0,
        pending=0 if verdict else 1,
        stale=False,
        owner_pending=(not step5_signed) and owner_only_reason,
        live="step5" in running,
        found=("release verdict " + verdict_text) if verdict_text else "no Step 5 verdict",
        passed_text="release verdict ACCEPTED",
        failed_text=("release verdict " + verdict_text) if verdict_text else "no verdict",
        next_text="Owner signs step5_signoff (manual, never auto signed)",
        report_path=r5_val["path"] or (_rel(root, runtime / "step5" / "subjects" / slug / "verdict.json") if (runtime / "step5" / "subjects" / slug / "verdict.json").is_file() else None),
        allure_url=allure["5"],
    ))

    counts = {"total": len(subs), "PASS": 0, "PARTIAL": 0, "STALE": 0, "FAIL": 0, "LIVE": 0, "WAITING_OWNER": 0, "IDLE": 0}
    for sub in subs:
        counts[sub["status"]] = counts.get(sub["status"], 0) + 1

    # Attach the 5-axis check ledger for every sub-step that has a produced
    # {substep_id}_checks.json artifact. Sub-steps without one keep the existing
    # shape untouched.
    for sub in subs:
        sub_step = _substep_step(sub["id"])
        sub_checks, sub_check_summary = _load_substep_checks(work, slug, sub_step, sub["id"])
        if sub_checks is None:
            continue
        sub["checks"] = sub_checks
        sub["check_summary"] = sub_check_summary
        sub["individual_allure_url"] = _allure_url(
            root, work, project, slug, sub_step, sub["id"]
        )
        sub["consolidated_allure_url"] = _allure_url(root, work, project, slug, sub_step)

    stops: List[Dict[str, Any]] = []
    for stop_id, stop_label, ids in STOP_SPECS:
        by_id = {sub["id"]: sub for sub in subs}
        stops.append({
            "stop": stop_id,
            "label": stop_label,
            "substeps": [by_id[i] for i in ids if i in by_id],
        })

    pipeline_verdicts = {
        key: {
            "verdict": str(_step_entry(pipeline_state, key).get("verdict") or ""),
            "note": str(_step_entry(pipeline_state, key).get("note") or ""),
            "acceptance": str(_step_entry(pipeline_state, key).get("acceptance") or ""),
        }
        for key in ("step0", "step1", "step2", "step3", "step4", "step5")
    }

    return {
        "ok": True,
        "subject": slug,
        "generated_at": _utc_now_iso(),
        "counts": counts,
        "stops": stops,
        "substeps": subs,
        "pipeline_state": pipeline_verdicts,
        "owner_gates": gates,
        "report_base": "work/subjects/" + slug + "/reports",
        "subject_allure_url": _subject_allure_url(root, work, project, slug),
    }


# ---------------------------------------------------------------------------
# Step 5 Gate C media provenance
# ---------------------------------------------------------------------------

_AUDIT_GENERATED_RE = re.compile(r"Generated:\s*([0-9T:\-Z]+)")
_AUDIT_VERDICT_RE = re.compile(r"GATE C:\s*(.+)")


def build_media_provenance_payload(repo_root: Any, subject: Any = None) -> Dict[str, Any]:
    root, project = _roots(repo_root)
    work = root / "work"
    manifest_path = work / "gates" / "MEDIA-PROVENANCE-MANIFEST.json"
    audit_path = work / "gates" / "GATE-C-MEDIA-AUDIT-REPORT.md"
    manifest = _read_json(manifest_path)
    empty_summary = {
        "total": 0,
        "verified": 0,
        "internal_qa": 0,
        "sample_only": 0,
        "publishable_blockers": 0,
        "svg_font_violations": 0,
        "publishable": 0,
        "non_publishable": 0,
        "pending_owner_attestation": 0,
        "svg_xss_not_clean": 0,
        "svg_min_font_unverified": 0,
        "duplicate_sha256_groups": 0,
    }
    if not isinstance(manifest, dict):
        return {
            "ok": True,
            "subject": str(subject or "") or None,
            "manifest_present": False,
            "manifest_path": _rel(root, manifest_path),
            "audit_report_path": _rel(root, audit_path) if audit_path.is_file() else None,
            "audit": None,
            "summary": empty_summary,
            "files": [],
            "note": "MEDIA-PROVENANCE-MANIFEST.json has not been generated yet.",
        }

    counts = manifest.get("counts") if isinstance(manifest.get("counts"), dict) else {}
    by_role = counts.get("by_media_role") if isinstance(counts.get("by_media_role"), dict) else {}
    summary = {
        "total": _as_int(counts.get("total_files"), 0),
        "verified": _as_int(counts.get("verified"), 0),
        "internal_qa": _as_int(by_role.get("INTERNAL_QA_SCREENSHOT"), 0),
        "sample_only": _as_int(by_role.get("SAMPLE_AI_TEST_ONLY"), 0),
        "publishable_blockers": _as_int(counts.get("unresolved_publishable_blockers"), 0),
        "svg_font_violations": _as_int(counts.get("svg_min_font_below_12"), 0),
        "publishable": _as_int(counts.get("publishable"), 0),
        "non_publishable": _as_int(counts.get("non_publishable"), 0),
        "pending_owner_attestation": _as_int(counts.get("pending_owner_attestation"), 0),
        "svg_xss_not_clean": _as_int(counts.get("svg_xss_not_clean"), 0),
    }

    keep = (
        "relative_path",
        "sha256",
        "file_size_bytes",
        "dimensions_or_viewbox",
        "media_role",
        "media_type",
        "origin_classification",
        "publishability",
        "license_status",
        "svg_min_font_px",
        "svg_min_font_px_below_12",
        "svg_xss_clean",
    )
    files: List[Dict[str, Any]] = []
    for entry in manifest.get("files") or []:
        if not isinstance(entry, dict):
            continue
        files.append({key: entry.get(key) for key in keep})

    # Sub-step 5C must not go false green while any SVG font size is unverified,
    # and identical sha256 values mean the same asset was counted more than once.
    svg_min_font_unverified = 0
    sha_groups: Dict[str, int] = {}
    for item in files:
        rel_path = str(item.get("relative_path") or "")
        media_type = str(item.get("media_type") or "").lower()
        is_svg = media_type.find("svg") >= 0 or rel_path.lower().endswith(".svg")
        if is_svg:
            font_px = item.get("svg_min_font_px")
            if font_px is None or str(font_px).strip() == "":
                svg_min_font_unverified += 1
        digest = str(item.get("sha256") or "").strip().lower()
        if digest:
            sha_groups[digest] = sha_groups.get(digest, 0) + 1
    duplicate_sha256_groups = sum(1 for total in sha_groups.values() if total > 1)

    summary["svg_min_font_unverified"] = svg_min_font_unverified
    summary["duplicate_sha256_groups"] = duplicate_sha256_groups

    audit = None
    if audit_path.is_file():
        text = _read_text(audit_path)
        generated = _AUDIT_GENERATED_RE.search(text)
        verdict = _AUDIT_VERDICT_RE.search(text)
        audit = {
            "path": _rel(root, audit_path),
            "generated": generated.group(1) if generated else "",
            "verdict": verdict.group(1).strip() if verdict else "",
        }

    return {
        "ok": True,
        "subject": str(subject or "") or None,
        "manifest_present": True,
        "manifest_path": _rel(root, manifest_path),
        "audit_report_path": _rel(root, audit_path) if audit_path.is_file() else None,
        "audit": audit,
        "branch": str(manifest.get("branch") or ""),
        "summary": summary,
        "files": files,
        "note": "",
    }


# ---------------------------------------------------------------------------
# Step 2.5 pilot calibration
# ---------------------------------------------------------------------------

def _parse_benchmark_metadata(text: str) -> Dict[str, Any]:
    meta: Dict[str, Any] = {
        "benchmark_id": BENCHMARK_ID,
        "gold_pass_count": 0,
        "gold_fail_count": 0,
        "gold_set_count": 0,
        "rubric_total": RUBRIC_TOTAL,
        "rubric_points": dict(RUBRIC_POINTS),
        "pass_threshold": PASS_THRESHOLD,
        "auto_fail_trigger_count": 0,
        "calibration_rule": "",
        "results_file": "",
        "target_gate": "",
    }
    meta["gold_pass_count"] = len(re.findall(r"^###\s+PASS-", text, flags=re.MULTILINE))
    meta["gold_fail_count"] = len(re.findall(r"^###\s+FAIL-", text, flags=re.MULTILINE))
    meta["gold_set_count"] = meta["gold_pass_count"] + meta["gold_fail_count"]

    rule = re.search(r"\|\s*Calibration Rule\s*\|\s*(.+?)\s*\|", text)
    if rule:
        meta["calibration_rule"] = rule.group(1).strip()
    target = re.search(r"\|\s*Target\s*\|\s*(.+?)\s*\|", text)
    if target:
        meta["target_gate"] = target.group(1).strip()
    results = re.search(r"\|\s*Results file\s*\|\s*(.+?)\s*\|", text)
    if results:
        meta["results_file"] = results.group(1).strip()

    triggers: List[str] = []
    collecting = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("### Hard auto-fail triggers"):
            collecting = True
            continue
        if collecting:
            if stripped.startswith("#") and not stripped.startswith("###"):
                collecting = False
                continue
            if stripped.startswith("##"):
                collecting = False
                continue
            if stripped.startswith("- "):
                triggers.append(stripped[2:].strip())
    meta["auto_fail_trigger_count"] = len(triggers)
    meta["auto_fail_triggers"] = triggers
    return meta


def build_pilot_calibration_payload(repo_root: Any, subject: Any, store: Any = None) -> Dict[str, Any]:
    root, project = _roots(repo_root)
    slug = _validate_slug(subject)
    work = root / "work"
    benchmark_path = work / "gates" / BENCHMARK_FILE
    benchmark_text = _read_text(benchmark_path) if benchmark_path.is_file() else ""
    meta = _parse_benchmark_metadata(benchmark_text) if benchmark_text else _parse_benchmark_metadata("")

    results_path = work / "gates" / CALIBRATION_RESULTS_FILE
    results = _read_json(results_path)
    results_present = isinstance(results, dict) and bool(results)

    pilot_dir = work / "subjects" / slug / "pilot"
    pilot_outputs: List[Dict[str, Any]] = []
    if pilot_dir.is_dir():
        for item in sorted(pilot_dir.rglob("*")):
            if item.is_file():
                pilot_outputs.append({
                    "path": _rel(root, item),
                    "bytes": item.stat().st_size,
                })

    summary: Optional[Dict[str, Any]] = None
    if results_present:
        raw_summary = results.get("summary") if isinstance(results.get("summary"), dict) else {}
        summary = {
            "gold_fail_recall": raw_summary.get("gold_fail_recall"),
            "gold_pass_accuracy": raw_summary.get("gold_pass_accuracy"),
            "hard_auto_fail_triggered": raw_summary.get("hard_auto_fail_triggered"),
            "calibration_verdict": str(raw_summary.get("calibration_verdict") or ""),
        }

    gates = _owner_gates(store, slug)
    gate_entry = gates.get("pilot_calibration") or {}
    gate_status = str(gate_entry.get("status") or "PENDING_M4_REVIEW")

    if not benchmark_path.is_file():
        state = "NOT_READY"
    elif summary and summary["calibration_verdict"].upper() == "PASS":
        state = "PASS"
    elif summary and summary["calibration_verdict"].upper() in ("FAIL", "FAILED"):
        state = "FAIL"
    else:
        state = "READY"

    return {
        "ok": True,
        "subject": slug,
        "generated_at": _utc_now_iso(),
        "state": state,
        "benchmark": {
            "present": benchmark_path.is_file(),
            "path": _rel(root, benchmark_path),
            "metadata": meta,
        },
        "results": {
            "present": results_present,
            "path": _rel(root, results_path),
            "run_id": str(results.get("run_id") or "") if results_present else "",
            "judge_model": str(results.get("judge_model") or "") if results_present else "",
            "summary": summary,
        },
        "pilot_outputs": pilot_outputs,
        "owner_gate": {
            "name": "pilot_calibration",
            "status": gate_status,
            "auto_signed": False,
            "accepted_by": str(gate_entry.get("accepted_by") or ""),
        },
    }


def _draft_candidates(project: Path, root: Path, slug: str, limit: int = 2) -> List[Dict[str, Any]]:
    toc = _read_json(project / "runtime" / "step1" / slug / "toc.json") or {}
    rows = toc.get("toc") if isinstance(toc, dict) else None
    candidates: List[Dict[str, Any]] = []
    if isinstance(rows, list):
        for row in rows:
            if not isinstance(row, dict):
                continue
            node_id = str(row.get("id") or "").strip()
            title = str(row.get("title") or "").strip()
            if not node_id and not title:
                continue
            candidates.append({
                "node_id": node_id,
                "title": title,
                "level": row.get("level"),
                "book_id": str(row.get("book_id") or ""),
            })
            if len(candidates) >= limit:
                break
    return candidates


def run_pilot_calibration_dry_run(repo_root: Any, subject: Any, store: Any = None) -> Dict[str, Any]:
    """Deterministic offline readiness check. No paid AI call is made."""
    root, project = _roots(repo_root)
    slug = _validate_slug(subject)
    work = root / "work"
    work_subject = work / "subjects" / slug

    benchmark_path = work / "gates" / BENCHMARK_FILE
    benchmark_ok = benchmark_path.is_file()

    gates = _owner_gates(store, slug)
    gate_entry = gates.get("step1_accept_toc") or {}
    gate_status = str(gate_entry.get("status") or "PENDING_M4_REVIEW")
    toc_path = project / "runtime" / "step1" / slug / "toc.json"
    toc_present = toc_path.is_file()
    toc_locked = gate_status.upper() == "ACCEPTED"
    toc_ok = bool(toc_present and toc_locked)
    if not toc_present:
        toc_detail = "toc.json missing"
    elif not toc_locked:
        toc_detail = "toc.json present but Owner Accept TOC status is " + gate_status
    else:
        toc_detail = "toc.json present and Owner Accept TOC status ACCEPTED"

    candidates = _draft_candidates(project, root, slug, limit=2)
    candidates_ok = len(candidates) >= 2

    checks = [
        {
            "name": "benchmark_file",
            "ok": benchmark_ok,
            "detail": (_rel(root, benchmark_path) + " present") if benchmark_ok else "benchmark file missing",
        },
        {
            "name": "step1_toc_lock",
            "ok": toc_ok,
            "detail": toc_detail,
        },
        {
            "name": "pilot_candidates",
            "ok": candidates_ok,
            "detail": str(len(candidates)) + " candidate chapter(s) selected from the Step 1 TOC",
        },
    ]
    ok = benchmark_ok and toc_ok and candidates_ok

    return {
        "ok": ok,
        "dry_run": True,
        "subject": slug,
        "generated_at": _utc_now_iso(),
        "offline": True,
        "paid_ai_calls": 0,
        "vault_locked": True,
        "ai_off": True,
        "checks": checks,
        "candidates": candidates,
        "benchmark": {
            "present": benchmark_ok,
            "path": _rel(root, benchmark_path),
        },
        "step1": {
            "toc_present": toc_present,
            "toc_path": _rel(root, toc_path),
            "accept_toc_status": gate_status,
            "toc_locked": toc_locked,
            "auto_signed": False,
        },
        "pilot_dir": _rel(root, work_subject / "pilot"),
    }


# ---------------------------------------------------------------------------
# FastAPI router
# ---------------------------------------------------------------------------

def build_wave1c_router(repo_root: Any, store: Any = None):
    """Build the Wave 1C APIRouter covering both /api/v2 and /api/step0 paths.

    Routes are declared with their absolute paths so a single include_router
    call in step0/server.py mounts every Wave 1C endpoint at once.
    """
    from fastapi import APIRouter, Body, HTTPException, Query

    root = Path(repo_root).resolve()
    router = APIRouter(tags=["wave1c"])

    @router.get("/api/v2/subjects/{slug}/substeps")
    async def _substeps(slug: str) -> Dict[str, Any]:
        try:
            return build_substeps_payload(root, slug, store)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @router.get("/api/v2/subjects/{slug}/media-provenance")
    async def _media_provenance(slug: str) -> Dict[str, Any]:
        try:
            return build_media_provenance_payload(root, slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @router.get("/api/v2/subjects/{slug}/pilot-calibration")
    async def _pilot_calibration(slug: str) -> Dict[str, Any]:
        try:
            return build_pilot_calibration_payload(root, slug, store)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @router.post("/api/v2/subjects/{slug}/pilot-calibration/dry-run")
    async def _pilot_calibration_dry_run(
        slug: str,
        payload: Dict[str, Any] = Body(default={}),
    ) -> Dict[str, Any]:
        try:
            return run_pilot_calibration_dry_run(root, slug, store)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @router.get("/api/step0/ocr-health")
    async def _ocr_health(subject: str = Query(default="")) -> Dict[str, Any]:
        try:
            return build_ocr_health_payload(root, subject, store)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @router.post("/api/step0/quarantine/{ticket_id}/action")
    async def _quarantine_action(
        ticket_id: str,
        payload: Dict[str, Any] = Body(default={}),
    ) -> Dict[str, Any]:
        action = str(payload.get("action") or "")
        note = str(payload.get("note") or "")
        try:
            updated = apply_quarantine_action(root, ticket_id, action, note, store)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        except HTTPException:
            raise
        except Exception as exc:
            raise HTTPException(
                status_code=500,
                detail="Quarantine action could not be persisted: " + str(exc),
            )
        if updated is None:
            raise HTTPException(status_code=404, detail="Quarantine ticket not found: " + ticket_id)
        return {"ok": True, "ticket": updated}

    return router

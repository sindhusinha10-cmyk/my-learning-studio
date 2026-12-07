"""Per-subject pipeline state, report ledger, and strict sequential gates.

This module is deliberately file backed and standard library only. It never
invents a passing report. A subject advances to the next step only when the
latest implementation, testing, and validation reports for the current step
all have status PASSED.

Only ASCII hyphens are used in this file. No en dash or em dash appears.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock
from typing import Any

STEPS = ("step0", "step1", "step2", "step3", "step4", "step5")
REPORT_KINDS = ("implementation", "testing", "validation")
REPORT_LABELS = {
    "implementation": "Implementation Report",
    "testing": "Testing Report",
    "validation": "Independent Validation Report",
}
STEP_LABELS = {
    "step0": "Step 0: Intake and Extraction",
    "step1": "Step 1: TOC and Skeleton",
    "step2": "Step 2: Evidence and Placement",
    "step3": "Step 3: Chapters and Checkers",
    "step4": "Step 4: Assembly and Proof",
    "step5": "Step 5: Release Gate",
}
SUBJECT_ID_RE = re.compile(r"^[a-z][a-z0-9-]{1,47}$")

_LOCK = Lock()

DEFAULT_SUBJECTS = (
    ("modern-history", "Modern History", "Modern Indian history and the national movement."),
    ("ancient-history", "Ancient History", "Ancient Indian history and culture."),
    ("medieval-history", "Medieval History", "Medieval Indian history and regional kingdoms."),
    ("polity", "Polity", "Constitution, institutions, and governance."),
    ("economy", "Economy", "Indian economy, public finance, and development."),
    ("geography", "Geography", "Physical, regional, and human geography."),
    ("science", "Science and Technology", "Science, technology, and environment."),
    ("language", "Language", "Hindi and English language and literature."),
    ("exam", "Exam Preparation", "Syllabus, previous year questions, and practice."),
    ("other", "Other", "Material that has not been assigned to a named subject."),
)

ALIASES = {
    "modern": "modern-history",
    "modern history": "modern-history",
    "history": "modern-history",
    "ancient": "ancient-history",
    "ancient history": "ancient-history",
    "medieval": "medieval-history",
    "medieval history": "medieval-history",
    "economy": "economy",
    "economics": "economy",
    "economic": "economy",
    "polity": "polity",
    "political science": "polity",
    "geography": "geography",
    "science": "science",
    "science and technology": "science",
    "language": "language",
    "hindi": "language",
    "english": "language",
    "exam": "exam",
    "exams": "exam",
    "exam preparation": "exam",
    "other": "other",
    "general": "other",
}

PASS_WORDS = {"PASS", "PASSED", "OK", "ACCEPTED", "DONE", "SUCCESS", "COMPLETE"}
FAIL_WORDS = {"FAIL", "FAILED", "ERROR", "REJECTED", "BLOCKED", "CANCELLED"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")


def _sha256(value: Any) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def _atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp-" + str(os.getpid()))
    temp.write_bytes(data)
    os.replace(temp, path)


def _read_json(path: Path, default: Any = None) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def normalize_status(value: Any = None, ok: Any = None) -> str:
    """Return PASSED, FAILED, or MISSING. Never guesses a pass from silence."""
    if ok is not None:
        return "PASSED" if bool(ok) else "FAILED"
    if isinstance(value, bool):
        return "PASSED" if value else "FAILED"
    text = str(value or "").strip().upper()
    if text in PASS_WORDS:
        return "PASSED"
    if text in FAIL_WORDS:
        return "FAILED"
    return "MISSING"


def slugify_subject(value: str) -> str:
    text = str(value or "").strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:48].strip("-")


def _counts_from_report(report: Any) -> dict[str, int]:
    """Normalize pass/fail/skip counts from common report shapes."""
    counts = {"passed": 0, "failed": 0, "skipped": 0, "total": 0}
    if not isinstance(report, dict):
        return counts
    raw = report.get("counts") if isinstance(report.get("counts"), dict) else None
    if raw:
        for key in ("passed", "failed", "skipped", "total"):
            try:
                counts[key] = max(0, int(raw.get(key) or 0))
            except (TypeError, ValueError):
                counts[key] = 0
        if not counts["total"]:
            counts["total"] = counts["passed"] + counts["failed"] + counts["skipped"]
        return counts
    for key in ("results", "tests", "checks", "checkers"):
        items = report.get(key)
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict):
                continue
            counts["total"] += 1
            if item.get("skipped") or item.get("skipped_encrypted"):
                counts["skipped"] += 1
            elif item.get("ok") is False or item.get("status") in FAIL_WORDS:
                counts["failed"] += 1
            elif item.get("ok") is True or item.get("status") in PASS_WORDS:
                counts["passed"] += 1
            else:
                counts["skipped"] += 1
    if not counts["total"]:
        status = normalize_status(report.get("status"), report.get("ok"))
        if status == "PASSED":
            counts["passed"] = 1
            counts["total"] = 1
        elif status == "FAILED":
            counts["failed"] = 1
            counts["total"] = 1
    return counts


def _normalize_check_rows(report: dict[str, Any]) -> dict[str, Any]:
    """Coerce legacy per-check rows to typed booleans at the single write path.

    Historical writers stored per-check ok as the STRING 'True'/'False'; plain
    truthiness treats both as passed, which let a failed check ride through as
    green. This is the adapter named by the Option B contracts: identifier
    aliases (name, id, check_id) normalize to 'check' here only, and an
    unparseable ok value becomes False with an explicit disclosure instead of
    an implicit pass.
    """
    normalized = dict(report)
    checks = normalized.get("checks")
    if not isinstance(checks, list):
        return normalized
    rows: list[Any] = []
    for item in checks:
        if not isinstance(item, dict):
            rows.append(item)
            continue
        row = dict(item)
        raw_ok = row.get("ok")
        if isinstance(raw_ok, bool):
            ok = raw_ok
        elif isinstance(raw_ok, str) and raw_ok.strip().lower() in ("true", "false"):
            ok = raw_ok.strip().lower() == "true"
        else:
            ok = False
            detail = str(row.get("detail") or "")
            note = "invalid_ok_type disclosed (typed fact missing, not passed)"
            row["detail"] = (detail + "; " + note) if detail else note
            row["invalid_ok"] = True
        row["ok"] = ok
        if not row.get("check"):
            for alias in ("name", "id", "check_id"):
                value = row.get(alias)
                if value:
                    row["check"] = str(value)
                    break
        rows.append(row)
    normalized["checks"] = rows
    return normalized


class SubjectRegistry:
    """Persisted subject catalog shared by state, intake, and gate readers."""

    def __init__(self, runtime_dir: Path):
        self.runtime_dir = Path(runtime_dir)
        self.path = self.runtime_dir / "pipeline" / "subjects.json"
        self._cache: list[dict[str, str]] | None = None

    def _defaults(self) -> list[dict[str, str]]:
        return [
            {"subject_id": sid, "label": label, "description": desc}
            for sid, label, desc in DEFAULT_SUBJECTS
        ]

    def _load(self) -> list[dict[str, str]]:
        if self._cache is not None:
            return self._cache
        raw = _read_json(self.path)
        subjects: list[dict[str, str]] = []
        if isinstance(raw, dict) and isinstance(raw.get("subjects"), list):
            raw = raw["subjects"]
        if isinstance(raw, list):
            for item in raw:
                if not isinstance(item, dict):
                    continue
                sid = str(item.get("subject_id") or item.get("id") or "").strip().lower()
                if not SUBJECT_ID_RE.fullmatch(sid):
                    continue
                label = str(item.get("label") or sid).strip() or sid
                desc = str(item.get("description") or "").strip()
                if all(existing["subject_id"] != sid for existing in subjects):
                    subjects.append({"subject_id": sid, "label": label, "description": desc})
        known = {item["subject_id"] for item in subjects}
        for item in self._defaults():
            if item["subject_id"] not in known:
                subjects.append(item)
        self._cache = subjects
        return subjects

    def all(self) -> list[dict[str, str]]:
        return [dict(item) for item in self._load()]

    def by_id(self) -> dict[str, dict[str, str]]:
        return {item["subject_id"]: dict(item) for item in self._load()}

    def get(self, subject_id: str) -> dict[str, str] | None:
        sid = str(subject_id or "").strip().lower()
        return self.by_id().get(sid)

    def resolve(self, value: str | None) -> dict[str, str] | None:
        if value is None:
            return None
        text = str(value).strip()
        if not text:
            return None
        lowered = text.lower()
        direct = self.by_id().get(lowered)
        if direct:
            return direct
        alias = ALIASES.get(lowered) or ALIASES.get(re.sub(r"[-_]+", " ", lowered))
        if alias:
            return self.by_id().get(alias)
        slug = slugify_subject(text)
        direct = self.by_id().get(slug)
        if direct:
            return direct
        for item in self._load():
            if item["label"].strip().lower() == lowered:
                return dict(item)
        return None

    def create(self, subject_id: str, label: str, description: str = "") -> dict[str, str]:
        sid = slugify_subject(subject_id)
        if not SUBJECT_ID_RE.fullmatch(sid):
            raise ValueError("subject id must start with a letter and contain only a-z, 0-9, and hyphens")
        label = str(label or "").strip()
        if not label:
            raise ValueError("subject label is required")
        if len(label) > 80:
            raise ValueError("subject label must be 80 characters or fewer")
        desc = str(description or "").strip()
        if len(desc) > 500:
            raise ValueError("subject description must be 500 characters or fewer")
        existing = self.get(sid)
        if existing:
            if existing["label"] == label and existing["description"] == desc:
                return existing
            raise ValueError("subject already exists with a different label or description")
        item = {"subject_id": sid, "label": label, "description": desc}
        with _LOCK:
            current = self._load()
            current.append(item)
            payload = {"schema_version": 1, "updated_at": _now(), "subjects": current}
            _atomic_write(self.path, json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8"))
            self._cache = current
        return dict(item)


def _path_for_book(book: dict[str, Any]) -> str:
    return str(book.get("relative_path") or book.get("path") or "").replace("\\", "/").lower()


def subject_for_book(book: dict[str, Any], registry: SubjectRegistry) -> str:
    """Classify one catalog book by its path first, then by title keywords."""
    bound = registry.resolve(str(book.get("subject_id") or ""))
    if bound:
        return bound["subject_id"]
    path = _path_for_book(book)
    title = str(book.get("title") or "").lower()
    joined = path + " " + title
    # Paths are authoritative. Check specific history periods before the
    # generic history folder so "ancient" and "medieval" are not collapsed.
    checks = (
        (("ancient",), "ancient-history"),
        (("medieval",), "medieval-history"),
        (("modern",), "modern-history"),
        (("polity", "political science"), "polity"),
        (("economy", "economics", "economic"), "economy"),
        (("geography",), "geography"),
        (("science", "technology"), "science"),
        (("language", "hindi", "english"), "language"),
        (("exam", "pyq", "syllabus"), "exam"),
    )
    for tokens, sid in checks:
        if any(token in path for token in tokens):
            return sid
    # A folder named after a registered custom subject is authoritative too.
    for segment in path.split("/"):
        resolved = registry.resolve(segment)
        if resolved and resolved["subject_id"] not in ("other",):
            return resolved["subject_id"]
    if "/history/" in path or path.startswith("history/") or "history" in path.split("/"):
        return "modern-history"
    for tokens, sid in checks:
        if any(token in title for token in tokens):
            return sid
    return "other"


class GateLedger:
    """Reads the latest implementation, testing, and validation report per step.

    The tree is owned by step0/subject_reports.py. This class never writes a
    report path of its own; it asks that module for the path and for the payload,
    so the gate cannot disagree with the runners that produce the reports.
    """

    def __init__(self, runtime_dir: Path, registry: SubjectRegistry):
        self.runtime_dir = Path(runtime_dir)
        self.registry = registry
        # The project root owns runtime/reports. Tests and the CLI pass that root
        # directly, the server passes PROJECT/runtime, so both resolve to one place.
        self.root = self.runtime_dir.parent if self.runtime_dir.name == "runtime" else self.runtime_dir

    def report_path(self, subject_id: str, step: str, kind: str) -> Path:
        from subject_reports import report_path as canonical_report_path
        return canonical_report_path(self.root, step, kind, subject_id)

    def record(self, subject_id: str, step: str, kind: str, report: dict[str, Any], status: Any = None) -> dict[str, Any]:
        subject = self.registry.get(subject_id)
        if not subject:
            raise ValueError("unknown subject: " + str(subject_id))
        if step not in STEPS:
            raise ValueError("unknown step: " + str(step))
        if kind not in REPORT_KINDS:
            raise ValueError("report kind must be implementation, testing, or validation")
        if not isinstance(report, dict):
            raise ValueError("report must be an object")
        # The ledger is the adapter: legacy string ok values and identifier
        # aliases are normalized once here, at the single write path, before
        # counts and hashes are computed. An unparseable ok never passes.
        report = _normalize_check_rows(report)
        normalized = normalize_status(status)
        if normalized == "MISSING" and "ok" in report:
            normalized = normalize_status(None, report.get("ok"))
        if normalized == "MISSING":
            raise ValueError("report status must be PASSED or FAILED")
        if "ok" in report and not bool(report.get("ok")):
            normalized = "FAILED"
        counts = _counts_from_report(report)
        payload = dict(report)
        payload["status"] = "PASSED" if normalized == "PASSED" else "FAILED"
        payload["ok"] = normalized == "PASSED"
        payload["counts"] = counts
        from subject_reports import write_report as write_subject_report
        written = write_subject_report(self.root, step, kind, subject_id, payload)
        entry = {
            "schema_version": 1,
            "subject_id": subject_id,
            "subject_label": subject["label"],
            "step": step,
            "kind": kind,
            "status": normalized,
            "ok": normalized == "PASSED",
            "counts": counts,
            "report_sha256": _sha256(report),
            "recorded_at": written.get("generated_at") or _now(),
            "report_id": written.get("report_id"),
            "html_report": written.get("html_report"),
            "report": report,
        }
        return self.public_report(entry)

    def public_report(self, entry: dict[str, Any]) -> dict[str, Any]:
        return {
            "kind": entry.get("kind"),
            "label": REPORT_LABELS.get(str(entry.get("kind")), str(entry.get("kind"))),
            "status": entry.get("status"),
            "ok": bool(entry.get("ok")),
            "counts": entry.get("counts") or {"passed": 0, "failed": 0, "skipped": 0, "total": 0},
            "recorded_at": entry.get("recorded_at"),
            "sha256": entry.get("report_sha256"),
            "report_id": entry.get("report_id"),
            "html_report": entry.get("html_report"),
        }

    def _artifact_mtime(self, subject_id: str, step: str):
        """Newest mtime of the artifacts a step's reports claim to describe.

        A report is only credible if it was produced after the artifact it
        describes. Without this, a PASSED report from an older build keeps the
        gate green while the artifact underneath it has been rebuilt and now
        fails. Returns None when no artifact is known for the step.
        """
        try:
            runtime = Path(self.root) / 'runtime'
            if not runtime.is_dir():
                runtime = Path(self.root)
            if step == 'step0':
                # Step 0 artifacts are the subject's extracted Markdown files.
                # runtime/step0/*.json also holds the queue (jobs.json), the
                # catalog and settings, which the server rewrites on every scan
                # or job status change. Reading those as the artifact made every
                # passing report stale seconds after it was written, so a subject
                # that had really passed flipped back to FAILED on its own.
                from subject_reports import subject_book_ids
                raw = _read_json(runtime / 'step0' / 'book_md_index.json', {}) or {}
                index = {}
                for entry in raw.get('books') or []:
                    if isinstance(entry, dict) and entry.get('book_id'):
                        index[str(entry['book_id'])] = entry
                stamps = []
                for book_id in subject_book_ids(self.root, subject_id):
                    md_path = (index.get(str(book_id)) or {}).get('md_path') or ''
                    if md_path and Path(md_path).is_file():
                        stamps.append(Path(md_path).stat().st_mtime)
                return max(stamps) if stamps else None
            step_dir = runtime / step
            if not step_dir.is_dir():
                return None
            candidates = []
            if step == 'step1':
                scoped = step_dir / subject_id
                if scoped.is_dir():
                    candidates = [scoped / 'skeleton.json', scoped / 'toc.json']
                else:
                    candidates = [step_dir / 'skeleton.json', step_dir / 'toc.json']
            else:
                candidates = [p for p in step_dir.glob('*.json') if p.is_file()]
            stamps = [p.stat().st_mtime for p in candidates if p.is_file()]
            return max(stamps) if stamps else None
        except OSError:
            return None

    @staticmethod
    def _parse_iso(value):
        try:
            text = str(value or '').strip()
            if not text:
                return None
            if text.endswith('Z'):
                text = text[:-1] + '+00:00'
            return datetime.fromisoformat(text).timestamp()
        except (ValueError, TypeError):
            return None

    def read(self, subject_id: str, step: str, kind: str) -> dict[str, Any]:
        from subject_reports import read_report as read_subject_report
        payload = read_subject_report(self.root, step, kind, subject_id)
        if not isinstance(payload, dict):
            return {
                "kind": kind,
                "label": REPORT_LABELS[kind],
                "status": "MISSING",
                "ok": False,
                "counts": {"passed": 0, "failed": 0, "skipped": 0, "total": 0},
                "recorded_at": None,
                "sha256": None,
                "report_id": None,
                "html_report": None,
            }
        raw_status = str(payload.get("status") or "").upper()
        status = "PASSED" if raw_status == "PASSED" else "FAILED"
        # A passing report that predates the artifact it describes is stale, not
        # passing. Downgrade it so the gate cannot go green on old evidence.
        stale = False
        if status == "PASSED":
            recorded = self._parse_iso(payload.get("generated_at"))
            artifact = self._artifact_mtime(subject_id, step)
            if recorded is not None and artifact is not None and recorded < artifact:
                stale = True
                status = "FAILED"
        return {
            "kind": kind,
            "label": REPORT_LABELS[kind],
            "status": status,
            "ok": status == "PASSED",
            "counts": payload.get("counts") or _counts_from_report(payload),
            "recorded_at": payload.get("generated_at"),
            "sha256": _sha256(payload.get("checks") or payload),
            "report_id": payload.get("report_id"),
            "html_report": payload.get("html_report"),
            "tampered": bool(payload.get("tampered")),
            "stale": stale,
        }

    def step_view(self, subject_id: str, step: str, previous_status: str | None = None) -> dict[str, Any]:
        reports = {kind: self.read(subject_id, step, kind) for kind in REPORT_KINDS}
        passed = [kind for kind in REPORT_KINDS if reports[kind]["status"] == "PASSED"]
        failed = [kind for kind in REPORT_KINDS if reports[kind]["status"] == "FAILED"]
        missing = [kind for kind in REPORT_KINDS if reports[kind]["status"] == "MISSING"]
        if step == "step0":
            unlocked = True
            blocked_by = None
        else:
            unlocked = previous_status == "PASSED"
            blocked_by = None if unlocked else STEPS[STEPS.index(step) - 1]
        if not unlocked:
            status = "LOCKED"
        elif len(passed) == len(REPORT_KINDS):
            status = "PASSED"
        elif failed:
            status = "FAILED"
        else:
            status = "READY"
        detail = "Complete: all three reports passed" if status == "PASSED" else (
            "Locked until " + str(blocked_by) + " passes" if status == "LOCKED" else (
                "Blocked by failed report: " + ", ".join(failed) if failed else (
                    "Waiting for: " + ", ".join(missing) if missing else "Ready for reports"
                )
            )
        )
        return {
            "step": step,
            "label": STEP_LABELS[step],
            "status": status,
            "detail": detail,
            "locked": not unlocked,
            "accepted": status == "PASSED",
            "blocked_by": blocked_by,
            "reports_required": len(REPORT_KINDS),
            "reports_passed": len(passed),
            "reports_failed": len(failed),
            "reports_missing": len(missing),
            "reports": reports,
        }

    def subject_gate(self, subject_id: str) -> dict[str, Any]:
        steps: list[dict[str, Any]] = []
        previous = None
        for step in STEPS:
            view = self.step_view(subject_id, step, previous)
            steps.append(view)
            previous = view["status"]
        highest = None
        for view in steps:
            if view["status"] != "PASSED":
                break
            highest = view["step"]
        next_view = next((view for view in steps if view["status"] != "PASSED"), None)
        complete = next_view is None
        gate = {
            "highest_passed_step": highest,
            "next_step": None if complete else next_view["step"],
            "next_status": "COMPLETE" if complete else next_view["status"],
            "next_locked": False if complete else bool(next_view["locked"]),
            "complete": complete,
        }
        return {"subject_id": subject_id, "steps": steps, "gate": gate}


class SubjectPipeline:
    """Facade used by the HTTP server and the FastAPI service."""

    def __init__(self, runtime_dir: Path):
        self.runtime_dir = Path(runtime_dir)
        self.registry = SubjectRegistry(self.runtime_dir)
        self.ledger = GateLedger(self.runtime_dir, self.registry)

    def annotate_books(self, books: list[dict[str, Any]]) -> list[dict[str, Any]]:
        annotated: list[dict[str, Any]] = []
        for book in books:
            if not isinstance(book, dict):
                continue
            item = dict(book)
            sid = subject_for_book(item, self.registry)
            subject = self.registry.get(sid) or {"subject_id": sid, "label": sid, "description": ""}
            item["subject_id"] = sid
            item["subject"] = subject["label"]
            item["subject_label"] = subject["label"]
            annotated.append(item)
        return annotated

    def build(self, books: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
        annotated = self.annotate_books(books)
        registry = self.registry.by_id()
        subjects: dict[str, dict[str, Any]] = {
            sid: {
                "subject_id": sid,
                "label": item["label"],
                "description": item["description"],
                "books_total": 0,
                "books_eligible": 0,
                "books_with_md": 0,
                "books_validated": 0,
                "books_tested": 0,
                "running_count": 0,
                "queued_count": 0,
                "encrypted_count": 0,
                "error_count": 0,
                "percent": 0.0,
                "book_ids": [],
            }
            for sid, item in registry.items()
        }
        for book in annotated:
            sid = book["subject_id"]
            entry = subjects.get(sid)
            if entry is None:
                entry = {
                    "subject_id": sid,
                    "label": book.get("subject_label") or sid,
                    "description": "",
                    "books_total": 0,
                    "books_eligible": 0,
                    "books_with_md": 0,
                    "books_validated": 0,
                    "books_tested": 0,
                    "running_count": 0,
                    "queued_count": 0,
                    "encrypted_count": 0,
                    "error_count": 0,
                    "percent": 0.0,
                    "book_ids": [],
                }
                subjects[sid] = entry
            latest = book.get("latest") if isinstance(book.get("latest"), dict) else {}
            latest_status = str(latest.get("status") or "").upper()
            err_text = str(latest.get("error") or "").lower()
            ready = bool(book.get("md") or book.get("linked_md") or latest_status == "COMPLETED")
            encrypted = (not ready) and ("encrypt" in err_text)
            entry["books_total"] += 1
            entry["book_ids"].append(book.get("id"))
            if encrypted:
                entry["encrypted_count"] += 1
            else:
                entry["books_eligible"] += 1
            if ready:
                entry["books_with_md"] += 1
            if isinstance(book.get("validation"), dict) and book["validation"].get("ok"):
                entry["books_validated"] += 1
            if isinstance(book.get("testing"), dict) and book["testing"].get("ok"):
                entry["books_tested"] += 1
            if latest_status == "RUNNING":
                entry["running_count"] += 1
            elif latest_status == "QUEUED":
                entry["queued_count"] += 1
            if latest_status == "ERROR":
                entry["error_count"] += 1
        for sid, entry in subjects.items():
            eligible = entry["books_eligible"]
            entry["percent"] = round((entry["books_with_md"] / eligible) * 100, 1) if eligible else 0.0
            gate = self.ledger.subject_gate(sid)
            entry["steps"] = gate["steps"]
            entry["gate"] = gate["gate"]
            for view in gate["steps"]:
                entry[view["step"]] = view
        return subjects

    def subject(self, books: list[dict[str, Any]], subject_ref: str) -> dict[str, Any] | None:
        resolved = self.registry.resolve(subject_ref)
        if not resolved:
            return None
        return self.build(books).get(resolved["subject_id"])

    def aggregate_steps(self, subjects: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
        active = [item for item in subjects.values() if item.get("books_total", 0) > 0]
        if not active:
            active = list(subjects.values())
        steps: list[dict[str, Any]] = []
        previous_done = True
        for step in STEPS:
            views = [item[step] for item in active if isinstance(item.get(step), dict)]
            passed = sum(1 for view in views if view.get("status") == "PASSED")
            failed = sum(1 for view in views if view.get("status") == "FAILED")
            total = len(views)
            if not previous_done:
                status = "LOCKED"
            elif total and passed == total:
                status = "DONE"
            elif failed:
                status = "FAILED"
            else:
                status = "PENDING"
            steps.append({
                "step": step,
                "label": STEP_LABELS[step],
                "status": status,
                "detail": str(passed) + " of " + str(total) + " subjects passed",
                "subjects_passed": passed,
                "subjects_failed": failed,
                "subjects_total": total,
            })
            previous_done = status == "DONE"
        return steps


def pipeline_status(runtime_dir: Path, books: list[dict[str, Any]], subject_ref: str | None = None) -> dict[str, Any]:
    """Build the per-subject status payload used by both HTTP surfaces."""
    pipe = SubjectPipeline(runtime_dir)
    subjects = pipe.build(books)
    selected = pipe.registry.resolve(subject_ref) if subject_ref else None
    if subject_ref and selected is None:
        raise ValueError('Unknown subject: ' + str(subject_ref))
    if selected:
        sid = selected["subject_id"]
        scoped = {sid: subjects[sid]}
        steps = subjects[sid]["steps"]
        gate = subjects[sid]["gate"]
    else:
        scoped = subjects
        steps = pipe.aggregate_steps(subjects)
        gate = None
    resume = next((view for view in steps if view.get("status") not in ("PASSED", "DONE")), None)
    totals = {
        "books_total": sum(int(item.get("books_total") or 0) for item in scoped.values()),
        "books_with_md": sum(int(item.get("books_with_md") or 0) for item in scoped.values()),
        "running_count": sum(int(item.get("running_count") or 0) for item in scoped.values()),
        "queued_count": sum(int(item.get("queued_count") or 0) for item in scoped.values()),
    }
    return dict({
        "ok": True,
        **totals,
        "subjects": scoped,
        "subject_order": [item["subject_id"] for item in pipe.registry.all() if item["subject_id"] in scoped],
        "selected_subject_id": selected["subject_id"] if selected else None,
        "steps": steps,
        "gate": gate,
        "resume_step": resume.get("step") if resume else None,
        "resume_reason": (
            resume.get("label") if resume else ("All steps complete for this subject" if selected else "All active subjects complete")
        ),
    })


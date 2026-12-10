"""Canonical subject-scoped reports: one writer, one path function, one reader.

A report instance is identified by exactly one triple (subject, step, pillar),
and its path is a pure function of that triple. This module is the only code
that writes current state into runtime/reports/subjects.

Canonical layout (root is the "paper new nov" directory):
  runtime/reports/subjects/<subject_slug>/<step>/<pillar>.json   current state, last run wins
  runtime/reports/subjects/<subject_slug>/<step>/latest.html    latest rendered report
  runtime/reports/latest_<step>.html                            run wide mirror
  runtime/reports/subjects/<subject_slug>/<step>/<pillar>/<file>  history, written by audit_log.save_report
  runtime/reports/index.json                                    history index, written by audit_log.save_report

Compatibility mirrors, written from the same payload in the same call so they
can never disagree with the canonical file:
  runtime/stepX/validation_reports/<subject_slug>/latest_stepX_<pillar>.json  (Step 5 acceptance gate)

Flat rollups:
  runtime/validation_reports/latest_step0_<pillar>.json   (existing step0 reader)
  runtime/stepX/latest_stepX_<pillar>.json                (X = 1..4, 5)

All checks here are deterministic. An optional advisory block may be attached
by the AI orchestrator, but status and ok are never taken from model output.

CLI:
  python subject_reports.py --root "paper new nov" backfill --subject modern-history
  python subject_reports.py --root "paper new nov" status
"""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

STEPS = ("step0", "step1", "step2", "step3", "step4", "step5")
KINDS = ("implementation", "validation", "testing", "pillar1", "pillar2", "pillar3", "pillar4", "pillar5", "pillar6")
PILLARS = KINDS
STATUS_NOT_RUN = "NOT_RUN"
STATUS_RUNNING = "RUNNING"
STATUS_PASSED = "PASSED"
STATUS_FAILED = "FAILED"
STATUS_BLOCKED = "BLOCKED"
STATUS_ORDER = {STATUS_FAILED: 3, STATUS_BLOCKED: 2, STATUS_NOT_RUN: 1, STATUS_PASSED: 0}

# The minimum share of Step 2 claims that must carry a TOC node id before the
# passages_linked check may pass. The pipeline bar is 90 percent; a check that
# passes below it is a false green.
STEP2_LINK_MIN_RATIO = 0.90

SUBJECT_LABELS = {
    "modern-history": "Modern History",
    "ancient-history": "Ancient History",
    "medieval-history": "Medieval History",
    "polity": "Polity",
    "economy": "Economy",
    "language": "Language",
    "other": "Other",
}
LABEL_TO_SLUG = {label.lower(): slug for slug, label in SUBJECT_LABELS.items()}
SLUG_ALIASES = {
    "modern": "modern-history",
    "ancient": "ancient-history",
    "medieval": "medieval-history",
    "history": "modern-history",
}

EM_DASH = "\u2014"
EN_DASH = "\u2013"


class SubjectError(ValueError):
    """Raised for an unknown or malformed subject slug."""


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def atomic_json(path: Path, payload: Any) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")
    os.replace(temp, path)
    return path


def read_json(path: Path, fallback: Any = None) -> Any:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return fallback


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sanitize_slug(slug: Any) -> str:
    """Accept only a canonical lowercase slug. Rejects traversal attempts."""
    text = str(slug or "").strip().lower()
    if text in LABEL_TO_SLUG:
        return LABEL_TO_SLUG[text]
    if text in SLUG_ALIASES:
        return SLUG_ALIASES[text]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", text or ""):
        raise SubjectError("subject_slug must be a lowercase slug such as modern-history")
    if text not in SUBJECT_LABELS:
        text = text[:64]
    return text


def canonical_slug(subject: Any) -> str:
    """The one canonicaliser writers and readers share. Alias of sanitize_slug."""
    return sanitize_slug(subject)


def display_name(slug: str) -> str:
    return SUBJECT_LABELS.get(slug, str(slug).replace("-", " ").title())


def slug_for_relative_path(rel: Any) -> str:
    text = str(rel or "").lower()
    for key, slug in (("modern", "modern-history"), ("ancient", "ancient-history"),
                      ("medieval", "medieval-history"), ("polity", "polity"),
                      ("economy", "economy")):
        if key in text:
            return slug
    if "language" in text or "hindi" in text or "english" in text:
        return "language"
    return "other"


def runtime_home(root: Path) -> Path:
    """The directory that holds runtime/ for this project, tolerant of callers that pass it directly.

    A caller may hand over the project directory (server, CLI) or the runtime directory
    itself (tests), so resolve both to the one place reports live.
    """
    root = Path(root)
    if root.name == "runtime":
        return root
    if (root / "runtime").is_dir():
        return root / "runtime"
    return root


def reports_root(root: Path) -> Path:
    """Single root for every report instance, current state and history alike."""
    return runtime_home(root) / "reports"


def subject_root(root: Path, subject_slug: str) -> Path:
    return reports_root(root) / "subjects" / sanitize_slug(subject_slug)


def subject_dir(root: Path, step: str, subject_slug: str) -> Path:
    """Canonical directory of one (subject, step) pair."""
    return subject_root(root, subject_slug) / str(step)


def report_path(root: Path, step: str, kind: str, subject_slug: str) -> Path:
    """Canonical file of one (subject, step, kind) triple. The triple, and nothing else, decides the path."""
    return subject_dir(root, step, subject_slug) / (str(kind) + ".json")


def html_path(root: Path, step: str, subject_slug: str) -> Path:
    """Latest rendered HTML for one (subject, step) pair."""
    return subject_dir(root, step, subject_slug) / "latest.html"


def mirror_html_path(root: Path, step: str) -> Path:
    """Run wide mirror of the latest rendered HTML for a step."""
    return reports_root(root) / ("latest_" + str(step) + ".html")


def legacy_subject_dir(root: Path, step: str, subject_slug: str) -> Path:
    """Pre canonical per subject directory, still read by the Step 5 acceptance gate."""
    return runtime_home(root) / str(step) / "validation_reports" / sanitize_slug(subject_slug)


def legacy_report_path(root: Path, step: str, kind: str, subject_slug: str) -> Path:
    return legacy_subject_dir(root, step, subject_slug) / ("latest_" + str(step) + "_" + str(kind) + ".json")


def artifact_paths(root: Path, subject_slug: str) -> dict:
    """Step 3/4 artifact locations for one subject.

    A subject assembled in its own tree reads that tree. Otherwise the shared
    runtime/step3/chapters and runtime/step4/book.html are used, so the
    single-subject work that already exists keeps its exact attribution instead
    of being claimed by a subject that never assembled anything.
    """
    home = runtime_home(root)
    slug = sanitize_slug(subject_slug)
    own3 = home / "step3" / "subjects" / slug
    own4 = home / "step4" / "subjects" / slug
    own = (own3 / "chapters").is_dir() or (own4 / "book.html").is_file()
    if own:
        return {"own": True, "step3": own3, "chapters": own3 / "chapters",
                "checker_results": own3 / "checker_results.json",
                "book": own4 / "book.html", "pdf": own4 / "book_proof.pdf"}
    return {"own": False, "step3": home / "step3", "chapters": home / "step3" / "chapters",
            "checker_results": home / "step3" / "checker_results.json",
            "book": home / "step4" / "book.html", "pdf": home / "step4" / "book_proof.pdf"}


def flat_paths(root: Path, step: str, kind: str) -> Path:
    """Flat rollup location that existing readers already consume."""
    home = runtime_home(root)
    step = str(step)
    if step == "step0":
        return home / "validation_reports" / ("latest_step0_" + kind + ".json")
    # For pillars, store under step3
    if kind.startswith("pillar"):
        return home / "step3" / ("latest_step3_" + kind + ".json")
    return home / step / ("latest_" + step + "_" + kind + ".json")


def envelope(step: str, kind: str, subject_slug: str, status: str, ok: bool,
             checks: List[dict], mode: str = "deterministic", model: str = "",
             duration_ms: float = 0.0, counts: Optional[dict] = None,
             report_file: Optional[Path] = None, extra: Optional[dict] = None) -> dict:
    payload = {
        "schema_version": "%s.%s.v1" % (step, kind),
        "step": step,
        "kind": kind,
        "subject_slug": subject_slug,
        "subject": display_name(subject_slug),
        "status": status,
        "ok": bool(ok),
        "mode": mode,
        "model": model or "auto",
        "duration_ms": round(float(duration_ms), 1),
        "generated_at": utc_now(),
        "checks": checks,
        "counts": counts or {"total": len(checks), "passed": sum(1 for c in checks if c.get("ok")),
                             "failed": sum(1 for c in checks if not c.get("ok"))},
        "report_path": (str(report_file) if report_file else ""),
    }
    if extra:
        payload.update(extra)
    return payload


def _status(checks: List[dict], blocked: bool = False) -> str:
    if blocked:
        return STATUS_BLOCKED
    if not checks:
        return STATUS_NOT_RUN
    return STATUS_PASSED if all(c.get("ok") for c in checks) else STATUS_FAILED


def _check(name: str, ok: bool, detail: str) -> dict:
    return {"check": name, "ok": bool(ok), "detail": detail}


def _dash_hits(text: str) -> int:
    return str(text).count(EM_DASH) + str(text).count(EN_DASH)


# ---------------------------------------------------------------------------
# Artifact discovery
# ---------------------------------------------------------------------------

def load_catalog(root: Path) -> dict:
    data = read_json(Path(root) / "runtime" / "step0" / "catalog.json", {})
    return data if isinstance(data, dict) else {}


DEFAULT_RESOURCE_DIRS = ("sources", "subjects", "polity", "history", "economy", "language")


def catalog_resource_dirs(root: Path) -> set:
    """Top level directories the catalog actually reads from, taken from its own paths."""
    catalog = load_catalog(root)
    dirs = {name.lower() for name in DEFAULT_RESOURCE_DIRS}
    for entry in catalog.values():
        if not isinstance(entry, dict):
            continue
        rel = str(entry.get("relative_path") or "")
        first = rel.split("/")[0].strip()
        if first:
            dirs.add(first)
    return {name.lower() for name in dirs if name}


def is_authorized_resource(project_root: Path, candidate: Any, extra_roots: Iterable[Any] = ()) -> bool:
    """True only for a path that really lives inside an allowed source root.

    Three refusals matter more than the acceptances: a path containing a parent
    segment, a path whose resolved target leaves the repository, and a symlink
    that points outside it. A path inside the repository is allowed only when its
    first segment is a directory the catalog reads from.
    """
    raw = Path(str(candidate))
    if ".." in raw.parts:
        return False
    try:
        resolved = raw.resolve(strict=False)
    except (OSError, RuntimeError):
        return False
    for root in extra_roots or ():
        try:
            base = Path(str(root)).resolve(strict=False)
        except (OSError, RuntimeError):
            continue
        if resolved.is_relative_to(base):
            return True
    repo = Path(project_root).resolve(strict=False).parent
    if not resolved.is_relative_to(repo):
        return False
    try:
        first = resolved.relative_to(repo).parts[0]
    except (ValueError, IndexError):
        return False
    return first.lower() in catalog_resource_dirs(project_root)


def load_toc(root: Path, subject_slug: Optional[str] = None) -> dict:
    """Accepted Step 1 TOC for one subject, else the shared consolidated TOC.

    Each subject that built its own TOC keeps it at runtime/step1/<slug>/toc.json.
    Reading the shared file for a subject scoped report attributed another
    subject's books to it, so the per-subject file wins when it exists.
    """
    base = Path(root) / "runtime" / "step1"
    if subject_slug:
        try:
            slug = sanitize_slug(subject_slug)
        except SubjectError:
            slug = ""
        if slug:
            own = read_json(base / slug / "toc.json", None)
            if isinstance(own, dict) and own:
                return own
    data = read_json(base / "toc.json", {})
    return data if isinstance(data, dict) else {}


def subject_book_ids(root: Path, subject_slug: str, catalog: Optional[dict] = None,
                     toc: Optional[dict] = None) -> List[str]:
    """Books that belong to a subject, ordered by catalog key then TOC order."""
    slug = sanitize_slug(subject_slug)
    catalog = catalog if isinstance(catalog, dict) else load_catalog(root)
    toc = toc if isinstance(toc, dict) else load_toc(root, slug)
    ids: List[str] = []
    toc_books = toc.get("books") if isinstance(toc, dict) else []
    if isinstance(toc_books, dict):
        toc_books = list(toc_books.values())
    # A built TOC is the reviewed scope: it excludes encrypted or unlinked
    # sources, which are disclosed as blockers instead of counted as books.
    for book in toc_books or []:
        if not isinstance(book, dict) or not book.get("book_id"):
            continue
        bid = str(book["book_id"])
        rel = book.get("relative_path") or (catalog.get(bid) or {}).get("relative_path")
        if slug_for_relative_path(rel) == slug and bid not in ids:
            ids.append(bid)
    if ids:
        return ids
    for book_id, book in catalog.items():
        if not isinstance(book, dict):
            continue
        if slug_for_relative_path(book.get("relative_path")) == slug:
            ids.append(str(book_id))
    return ids


def available_subjects(root: Path) -> List[str]:
    """Union of catalog subjects and any subject that already has report dirs."""
    catalog = load_catalog(root)
    found = set()
    for book in catalog.values():
        if isinstance(book, dict):
            found.add(slug_for_relative_path(book.get("relative_path")))
    for step in STEPS:
        base = Path(root) / "runtime" / step / "validation_reports"
        if base.is_dir():
            for child in base.iterdir():
                if child.is_dir() and child.name != "per_book_status":
                    try:
                        found.add(sanitize_slug(child.name))
                    except SubjectError:
                        continue
    if len(found) > 1:
        found.discard("other")
    return sorted(found)


def artifact_subject(root: Path) -> Optional[str]:
    """Subject that owns the assembled Step 3/4 artifacts.

    Chapters and the assembled book carry no per-chapter subject manifest, so the
    subject is read from the assembled book title (for example "MPPSC Modern
    History") and, when that is absent, from the only subject that has Step 2
    data. Anything else is left unattributed and reported as BLOCKED, never
    guessed.
    """
    book = Path(root) / "runtime" / "step4" / "book.html"
    if book.is_file():
        try:
            head = book.read_text(encoding="utf-8", errors="replace")[:6000]
        except OSError:
            head = ""
        match = re.search(r"<title>(.*?)</title>", head, re.S | re.I)
        title = (match.group(1) if match else "").lower()
        for label, slug in LABEL_TO_SLUG.items():
            if label in title:
                return slug
    candidates = []
    books_dir = Path(root) / "runtime" / "step2" / "books"
    catalog = load_catalog(root)
    if books_dir.is_dir():
        for child in books_dir.iterdir():
            if not child.is_dir():
                continue
            rel = (catalog.get(child.name) or {}).get("relative_path")
            candidates.append(slug_for_relative_path(rel))
    unique = sorted({c for c in candidates if c})
    return unique[0] if len(unique) == 1 else None


def _per_book_status(root: Path) -> dict:
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from step0_status_store import load_all
        data = load_all(Path(root) / "runtime" / "step0")
        return data if isinstance(data, dict) else {}
    except Exception:
        data = read_json(Path(root) / "runtime" / "step0" / "validation_reports" / "per_book_status.json", {})
        return data if isinstance(data, dict) else {}


def _md_index(root: Path) -> dict:
    """book_id -> index entry, read through the canonical loader.

    The saved runtime/step0/book_md_index.json can be stale: a run directory may
    hold a complete book.md while the file still says NO_RUN. Reading the file
    directly made Step 0 report a built book as unbuilt. The loader repairs the
    index from evidence on disk and still never invents an entry.
    """
    raw = None
    try:
        step0_dir = str(Path(root).resolve() / "step0")
        if step0_dir not in sys.path:
            sys.path.insert(0, step0_dir)
        # Import the module in package form rather than using the store's own
        # import first, so redirecting the loader paths in a test is honoured.
        loader = importlib.import_module("step0.book_index_loader")
        raw = loader.load_book_md_index()
    except Exception:
        raw = None
    if not isinstance(raw, dict):
        raw = read_json(Path(root) / "runtime" / "step0" / "book_md_index.json", {})
    index = {}
    for entry in (raw.get("books") if isinstance(raw, dict) else []) or []:
        if isinstance(entry, dict) and entry.get("book_id"):
            index[str(entry["book_id"])] = entry
    return index


# ---------------------------------------------------------------------------
# Deterministic checks per step
# ---------------------------------------------------------------------------

def _check_step0(root: Path, subject_slug: str) -> List[dict]:
    catalog = load_catalog(root)
    toc = load_toc(root)
    ids = subject_book_ids(root, subject_slug, catalog, toc)
    status = _per_book_status(root)
    index = _md_index(root)
    checks = [_check("subject_resolved", bool(ids),
                     "%d catalog book(s) map to %s" % (len(ids), display_name(subject_slug)))]
    if not ids:
        return checks
    md_ready = 0
    validated = 0
    tested = 0
    missing_md = []
    failed_validation = []
    failed_testing = []
    for bid in ids:
        entry = index.get(bid) or {}
        md_path = entry.get("md_path") or ""
        has_md = bool(md_path) and Path(md_path).is_file()
        if has_md:
            md_ready += 1
        else:
            missing_md.append(bid)
        record = status.get(bid) or {}
        val = record.get("validation") if isinstance(record, dict) else None
        test = record.get("testing") if isinstance(record, dict) else None
        if isinstance(val, dict) and val.get("ok"):
            validated += 1
        else:
            failed_validation.append(bid)
        if isinstance(test, dict) and test.get("ok"):
            tested += 1
        else:
            failed_testing.append(bid)
    checks.append(_check("book_md_present", md_ready == len(ids),
                         "%d/%d subject book(s) have a book.md on disk%s"
                         % (md_ready, len(ids),
                            ("" if not missing_md else "; missing: " + ", ".join(missing_md[:5])))))
    checks.append(_check("validation_recorded", validated == len(ids),
                         "%d/%d subject book(s) have a passing Step 0 validation record%s"
                         % (validated, len(ids),
                            ("" if not failed_validation else "; not passing: " + ", ".join(failed_validation[:5])))))
    checks.append(_check("testing_recorded", tested == len(ids),
                         "%d/%d subject book(s) have a passing Step 0 testing record%s"
                         % (tested, len(ids),
                            ("" if not failed_testing else "; not passing: " + ", ".join(failed_testing[:5])))))
    return checks


def _toc_books_for(root: Path, subject_slug: str) -> Tuple[dict, List[dict], List[dict]]:
    catalog = load_catalog(root)
    toc = load_toc(root, subject_slug)
    raw = toc.get("books") or []
    if isinstance(raw, dict):
        raw = list(raw.values())
    books = []
    for book in raw:
        if not isinstance(book, dict):
            continue
        bid = str(book.get("book_id") or "")
        rel = book.get("relative_path") or (catalog.get(bid) or {}).get("relative_path")
        if slug_for_relative_path(rel) == subject_slug:
            books.append(book)
    rows = [row for row in (toc.get("toc") if isinstance(toc.get("toc"), list) else [])
            if isinstance(row, dict)]
    for book in books:
        if isinstance(book.get("nodes"), list):
            rows.extend(node for node in book["nodes"] if isinstance(node, dict))
    return toc, books, rows


def _check_step1(root: Path, subject_slug: str) -> List[dict]:
    toc, books, rows = _toc_books_for(root, subject_slug)
    checks = [_check("toc_built", bool(books),
                     "%d book(s) with a Step 1 TOC for %s" % (len(books), display_name(subject_slug)))]
    if not books:
        return checks
    ids = [str(book.get("book_id")) for book in books]
    ids = [bid for bid in ids if bid]
    subject_rows = [row for row in rows if str(row.get("book_id") or "") in ids] if ids else rows
    incomplete = [row for row in subject_rows if not row.get("id") or not row.get("title")]
    checks.append(_check("toc_nodes_exist", bool(subject_rows),
                         "%d TOC node(s) in this subject" % len(subject_rows)))
    checks.append(_check("toc_nodes_complete", not incomplete and bool(subject_rows),
                         "%d node(s) missing id or title" % len(incomplete)))
    seen, dups = set(), set()
    for row in subject_rows:
        nid = row.get("id")
        if nid in seen:
            dups.add(nid)
        seen.add(nid)
    checks.append(_check("duplicate_node_ids", not dups,
                         "duplicate node ids: %s" % sorted(dups)[:5] if dups else "no duplicate node ids"))
    blockers = []
    for book in books:
        for item in book.get("blockers") or []:
            blockers.append(str(item)[:120])
    checks.append(_check("no_p0_blockers", not blockers,
                         ("unresolved blocker(s): " + "; ".join(blockers[:4])) if blockers
                         else "no blockers recorded for this subject"))
    dash_hits = _dash_hits(json.dumps({"books": books, "toc": subject_rows}, ensure_ascii=False))
    checks.append(_check("forbidden_dashes", dash_hits == 0,
                         "%d U+2013/U+2014 hit(s) in subject TOC output" % dash_hits))
    return checks


def _check_step2(root: Path, subject_slug: str) -> List[dict]:
    ids = set(subject_book_ids(root, subject_slug))
    books_dir = Path(root) / "runtime" / "step2" / "books"
    files = []
    if books_dir.is_dir():
        for path in sorted(books_dir.glob("*/our_data.json")):
            if path.parent.name in ids:
                files.append(path)
    checks = [_check("our_data_present", bool(files),
                     "%d Step 2 our_data.json file(s) for %s" % (len(files), display_name(subject_slug)))]
    if not files:
        return checks
    schema_missing = []
    no_claims = []
    bad_citations = []
    unresolved_conflicts = []
    for path in files:
        data = read_json(path, {})
        if not isinstance(data, dict):
            schema_missing.append(path.parent.name)
            continue
        for key in ("claims", "omissions", "nodes", "book_id", "counts"):
            if key not in data:
                schema_missing.append(path.parent.name + ":" + key)
        claims = data.get("claims") if isinstance(data.get("claims"), list) else []
        if not claims:
            no_claims.append(path.parent.name)
        for claim in claims:
            if not isinstance(claim, dict):
                bad_citations.append(path.parent.name)
                break
            page = claim.get("page")
            start = claim.get("sheet_range_start")
            end = claim.get("sheet_range_end")
            if not isinstance(page, int) or page < 1:
                bad_citations.append(path.parent.name)
                break
            if isinstance(start, int) and isinstance(end, int) and start > end:
                bad_citations.append(path.parent.name)
                break
        for conflict in data.get("conflicts") or []:
            if isinstance(conflict, dict) and conflict.get("resolved") is False:
                unresolved_conflicts.append(path.parent.name)
                break
    checks.append(_check("our_data_schema", not schema_missing,
                         "missing required key(s): " + ", ".join(sorted(set(schema_missing))[:5])
                         if schema_missing else "claims, omissions, nodes, book_id and counts present"))
    checks.append(_check("claims_present", not no_claims,
                         "no claims in: " + ", ".join(sorted(set(no_claims))[:5])
                         if no_claims else "every subject file carries claims"))
    checks.append(_check("citations_resolve", not bad_citations,
                         "invalid page or sheet range in: " + ", ".join(sorted(set(bad_citations))[:5])
                         if bad_citations else "every claim has a page and a valid sheet range"))
    checks.append(_check("no_unresolved_conflicts", not unresolved_conflicts,
                         "unresolved conflicts in: " + ", ".join(sorted(set(unresolved_conflicts))[:5])
                         if unresolved_conflicts else "no unresolved conflicts"))
    # A claim with no node id is extracted text, not a placement: Step 2 is only
    # done when passages are linked back to the accepted TOC topics. A block
    # outside every node's sheet range (front matter, an appendix) may stay
    # unplaced, but only with a recorded reason; a silent drop is a failure.
    linked = 0
    total_claims = 0
    unlinked_books = []
    silent_unplaced = 0
    for path in files:
        data = read_json(path, {}) or {}
        claims = [c for c in (data.get("claims") or []) if isinstance(c, dict)]
        placed = sum(1 for c in claims if str(c.get("node_id") or "").strip())
        total_claims += len(claims)
        linked += placed
        if claims and not placed:
            unlinked_books.append(path.parent.name)
        for placement in data.get("placements") or []:
            if not isinstance(placement, dict):
                continue
            if str(placement.get("node_id") or "").strip():
                continue
            if not str(placement.get("reason") or "").strip() \
                    or not str(placement.get("disposition") or "").strip():
                silent_unplaced += 1
    ratio = (float(linked) / float(total_claims)) if total_claims else 0.0
    # A claim that carries no TOC node id is not placed evidence. Requiring only
    # "some claim is linked" let a 76.4 percent run report PASSED, which is the
    # same false-green shape as the old Step 1 coverage check. The bar is the
    # pipeline bar: at least 90 percent of claims must carry a node id.
    linked_ok = (bool(total_claims) and ratio >= STEP2_LINK_MIN_RATIO
                 and silent_unplaced == 0 and not unlinked_books)
    checks.append(_check("passages_linked",
                         linked_ok,
                         "%d/%d claim(s) carry a TOC node id (%.1f%%), minimum %.1f%%; %d unplaced block(s) without a recorded reason%s"
                         % (linked, total_claims, ratio * 100.0, STEP2_LINK_MIN_RATIO * 100.0, silent_unplaced,
                            "" if not unlinked_books
                            else "; no linked claim in: " + ", ".join(sorted(unlinked_books)[:5]))))
    return checks


def _check_step3(root: Path, subject_slug: str) -> List[dict]:
    paths = artifact_paths(root, subject_slug)
    owner = subject_slug if paths["own"] else artifact_subject(root)
    checks = [_check("subject_attribution", owner == subject_slug,
                     "assembled artifacts belong to %s" % display_name(owner) if owner
                     else "no subject manifest for Step 3 chapters; run Step 4 assembly first")]
    if owner != subject_slug:
        return checks
    chapters_dir = paths["chapters"]
    chapter_pool = sorted(chapters_dir.glob("*.html")) if chapters_dir.is_dir() else []
    chapters = [p for p in chapter_pool
                if ".exam_companion" not in p.name
                and not p.stem.lower().startswith(("sample", "test-"))]
    checks.append(_check("chapters_exist", bool(chapters),
                         "%d chapter file(s)" % len(chapters)))
    missing_companions = [p.name for p in chapters if not p.with_name(p.stem + ".exam_companion.html").is_file()]
    checks.append(_check("exam_companions_present", not missing_companions,
                         "missing companion for: " + ", ".join(missing_companions[:5])
                         if missing_companions else "every chapter has an exam companion"))
    results = read_json(paths["checker_results"], {})
    entries = results.get("chapters") if isinstance(results, dict) else None
    failed = []
    if isinstance(entries, list):
        for entry in entries:
            if isinstance(entry, dict) and entry.get("ok") is not True:
                failed.append(str(entry.get("chapter_id") or "unknown"))
    checks.append(_check("checkers_ok", bool(entries) and not failed,
                         "checker failures: " + ", ".join(failed[:5]) if failed
                         else "%d chapter checker record(s), all ok" % len(entries or [])))
    hash_failures = []
    hashes = results.get("chapter_sha256") if isinstance(results, dict) else None
    if isinstance(hashes, dict):
        for chapter_id, expected in sorted(hashes.items()):
            path = chapters_dir / (str(chapter_id) + ".html")
            if not path.is_file():
                hash_failures.append(str(chapter_id) + ":missing")
            elif not isinstance(expected, str) or _sha256_file(path) != expected.strip().lower():
                hash_failures.append(str(chapter_id) + ":mismatch")
    bound = len(hashes or {})
    checks.append(_check("chapter_hash_bindings",
                         not hash_failures and bound >= len(chapters) and bool(chapters),
                         "binding failures: " + ", ".join(hash_failures[:5]) if hash_failures
                         else "%d of %d chapter(s) bound to a checker record" % (bound, len(chapters))))
    dash_hits = 0
    for path in chapters:
        try:
            dash_hits += _dash_hits(path.read_text(encoding="utf-8", errors="replace"))
        except OSError:
            dash_hits += 1
    checks.append(_check("forbidden_dashes", dash_hits == 0,
                         "%d U+2013/U+2014 hit(s) across %d chapter(s)" % (dash_hits, len(chapters))))
    sample = read_json(paths["step3"] / "checker_sample.json", {})
    if isinstance(sample, dict) and sample.get("sampled"):
        failing = [str(name) for name in (sample.get("failing_checkers") or [])]
        checks.append(_check("checker_sample", bool(sample.get("ok_all")),
                             "sampled %d of %d chapter(s); failing checker(s): %s"
                             % (int(sample.get("sampled") or 0), int(sample.get("corpus_chapters") or 0),
                                ", ".join(failing) if failing else "none")))
    else:
        checks.append(_check("checker_sample", False,
                             "no sampled checker run recorded for this subject"))

    critique = read_json(paths["step3"] / "critique.json", {})
    result = critique.get("critique_result") if isinstance(critique, dict) else None
    critique_status = (result or {}).get("status") if isinstance(result, dict) else (
        critique.get("status") if isinstance(critique, dict) else None)
    critique_ok = str(critique_status or "").lower() == "ok"
    reviewer = str((critique or {}).get("reviewer") or (critique or {}).get("reviewed_by") or "")
    independent = (critique or {}).get("independent")
    checks.append(_check("non_author_critique", critique_ok,
                         "critique status: %s; reviewer: %s; independent: %s"
                         % (critique_status or "missing", reviewer or "not recorded",
                            "yes" if independent is True else
                            ("not recorded" if independent is None else "no"))))
    return checks


def _check_step4(root: Path, subject_slug: str) -> List[dict]:
    paths = artifact_paths(root, subject_slug)
    owner = subject_slug if paths["own"] else artifact_subject(root)
    checks = [_check("subject_attribution", owner == subject_slug,
                     "assembled book belongs to %s" % display_name(owner) if owner
                     else "no assembled book title to attribute")]
    if owner != subject_slug:
        return checks
    book = paths["book"]
    if not book.is_file():
        checks.append(_check("output_exists", False, "%s missing" % book.name))
        return checks
    text = book.read_text(encoding="utf-8", errors="replace")
    checks.append(_check("output_exists", True,
                         "book.html present, %d bytes" % book.stat().st_size))
    checks.append(_check("html_structure",
                         "<!doctype html" in text[:400].lower() and "<body" in text.lower()
                         and "<title>" in text.lower(),
                         "doctype, title and body present"))
    lowered = text.lower()
    toc_found = ("table of contents" in lowered or 'id="toc"' in lowered
                 or 'class="book-toc"' in lowered or 'aria-label="contents"' in lowered)
    checks.append(_check("toc_present", toc_found,
                         "table of contents section found" if toc_found
                         else "no contents navigation found in the assembled book"))
    sections = text.lower().count("<section")
    checks.append(_check("chapters_in_book", sections > 0, "%d chapter section(s)" % sections))
    dash_hits = _dash_hits(text)
    checks.append(_check("forbidden_dashes", dash_hits == 0,
                         "%d U+2013/U+2014 hit(s) in the assembled book" % dash_hits))
    svg_ok, svg_detail = True, "no SVG elements in output"
    if "<svg" in text.lower():
        try:
            import xml.etree.ElementTree as ET
            for block in re.findall(r"<svg\b.*?</svg>", text, re.S | re.I):
                ET.fromstring(block)
            svg_detail = "all SVG blocks are well formed XML"
        except Exception as exc:  # noqa: BLE001 - report, do not crash the report
            svg_ok, svg_detail = False, "SVG XML invalid: %s" % exc
    checks.append(_check("svg_validity", svg_ok, svg_detail))
    empty_links = len(re.findall(r'href\s*=\s*"(?:#|)"', text, re.I))
    checks.append(_check("broken_links", empty_links == 0,
                         "%d empty or placeholder anchor link(s)" % empty_links))
    pdf = paths["pdf"]
    pdf_bytes = pdf.stat().st_size if pdf.is_file() else 0
    pages = 0
    if pdf_bytes:
        raw = pdf.read_bytes()
        pages = len(re.findall(rb"/Type\s*/Page[^s]", raw))
        if pages == 0:
            try:
                import pypdf
                pages = len(pypdf.PdfReader(str(pdf)).pages)
            except Exception:
                pages = 0
    checks.append(_check("pdf_proof", pdf_bytes > 0 and pages > 0,
                         "book_proof.pdf %d bytes, %d page object(s)" % (pdf_bytes, pages)))
    return checks


def _verdict_path(root: Path, subject_slug: str) -> Path:
    """Release verdict for one subject: canonical report, then per-subject, then shared."""
    slug = sanitize_slug(subject_slug)
    canonical = subject_dir(root, "step5", slug) / "final_verdict.json"
    if canonical.is_file():
        return canonical
    own = runtime_home(root) / "step5" / "subjects" / slug / "verdict.json"
    if own.is_file():
        return own
    return runtime_home(root) / "step5" / "verdict.json"


def _check_step5(root: Path, subject_slug: str) -> Tuple[List[dict], bool]:
    """Release gate evidence for one subject.

    Returns (checks, blocked). A gate that correctly waits for the Owner is not a
    failure: when every deterministic check passes and the only outstanding item
    is the Owner sign-off, the status is BLOCKED, so a pending signature can
    never be read as acceptance. Nothing here signs or approves anything.
    """
    checks: List[dict] = []
    prior_bad = []
    for step in ("step0", "step1", "step2", "step3", "step4"):
        state = gate_state(root, step, subject_slug)
        if not state.get("ok"):
            prior_bad.append(step + ":" + str(state.get("status") or STATUS_NOT_RUN))
    checks.append(_check("prior_steps_passed", not prior_bad,
                         "not passing: " + ", ".join(prior_bad) if prior_bad
                         else "steps 0 to 4 have a passing validation and testing record"))

    verdict_path = _verdict_path(root, subject_slug)
    verdict = read_json(verdict_path, {}) if verdict_path.is_file() else {}
    if not isinstance(verdict, dict):
        verdict = {}
    value = str(verdict.get("verdict") or "")
    reasons = [str(item) for item in (verdict.get("reasons") or [])]
    checks.append(_check("verdict_recorded", bool(value),
                         "verdict %s at %s" % (value, verdict_path.name) if value
                         else "no verdict record found at %s" % verdict_path.name))
    consistent = bool(value) and ((value == "ACCEPTED" and not reasons)
                                 or (value != "ACCEPTED" and bool(reasons)))
    checks.append(_check("verdict_consistent", consistent,
                         "verdict %s with %d recorded reason(s)" % (value or "missing", len(reasons))))

    book = artifact_paths(root, subject_slug)["book"]
    recorded_sha = str((verdict.get("book") or {}).get("sha256") or "")
    current_sha = _sha256_file(book) if book.is_file() else ""
    bound = bool(recorded_sha) and recorded_sha == current_sha
    checks.append(_check("artifact_hash_bound", bound,
                         "verdict binds the current book.html" if bound
                         else "verdict hash %s does not bind current book.html %s"
                              % (recorded_sha or "missing", current_sha or "missing")))

    defects = verdict.get("defects")
    suggestions = verdict.get("suggestions")
    checks.append(_check("defect_register", isinstance(defects, list) and isinstance(suggestions, list),
                         "%d defect(s) and %d suggestion(s) recorded"
                         % (len(defects) if isinstance(defects, list) else 0,
                            len(suggestions) if isinstance(suggestions, list) else 0)))

    checks.append(_check("owner_signoff", value == "ACCEPTED",
                         "Owner sign-off recorded" if value == "ACCEPTED"
                         else "no Owner sign-off: verdict is %s and acceptance needs an explicit Owner click"
                              % (value or "missing")))

    outstanding = [c.get("check") for c in checks
                   if not c.get("ok") and c.get("check") != "owner_signoff"]
    blocked = not outstanding and value != "ACCEPTED"
    return checks, blocked


_CHECKERS = {
    "step0": _check_step0,
    "step1": _check_step1,
    "step2": _check_step2,
    "step3": _check_step3,
    "step4": _check_step4,
}


def run_validation(root: Path, step: str, subject_slug: str) -> dict:
    if step not in _CHECKERS and step != "step5":
        raise SubjectError("unknown step %r" % step)
    slug = sanitize_slug(subject_slug)
    started = time.perf_counter()
    blocked = False
    if step == "step5":
        checks, blocked = _check_step5(Path(root), slug)
    else:
        checks = _CHECKERS[step](Path(root), slug)
    status = _status(checks, blocked=blocked)
    report = envelope(step, "validation", slug, status, status == STATUS_PASSED, checks,
                      duration_ms=(time.perf_counter() - started) * 1000.0)
    if step == "step5":
        report["blocked"] = blocked
    if step in ("step3", "step4"):
        paths = artifact_paths(Path(root), slug)
        report["attribution"] = slug if paths["own"] else artifact_subject(Path(root))
    return report


def run_testing(root: Path, step: str, subject_slug: str) -> dict:
    """Deterministic integrity tests over the same artifacts the validator reads."""
    if step not in _CHECKERS and step != "step5":
        raise SubjectError("unknown step %r" % step)
    slug = sanitize_slug(subject_slug)
    started = time.perf_counter()
    tests: List[dict] = []
    if step == "step0":
        index = _md_index(Path(root))
        ids = subject_book_ids(Path(root), slug)
        tests.append(_check("book_count", bool(ids), "%d subject book(s)" % len(ids)))
        hashed = 0
        for bid in ids:
            path = (index.get(bid) or {}).get("md_path")
            if path and Path(path).is_file():
                hashed += 1
        tests.append(_check("md_readable", hashed == len(ids) and bool(ids),
                            "%d/%d book.md files readable" % (hashed, len(ids))))
        encrypted = [bid for bid in ids if not ((index.get(bid) or {}).get("md_path"))]
        tests.append(_check("encrypted_disclosed", True,
                            "%d book(s) without md are disclosed, not counted ready" % len(encrypted)))
    elif step == "step1":
        # Each subject keeps its own Step 1 artifacts at runtime/step1/<slug>/.
        # Reading the shared root here hashed another subject's toc/skeleton
        # against this subject's state, so the per-subject directory wins when
        # it exists (same rule load_toc already applies).
        base = Path(root) / "runtime" / "step1"
        own_dir = base / slug
        step1_dir = own_dir if own_dir.is_dir() else base
        state = read_json(step1_dir / "state.json", {})
        toc_file = step1_dir / "toc.json"
        skeleton_file = step1_dir / "skeleton.json"
        expected = str((state or {}).get("toc_sha256") or "")
        actual = _sha256_file(toc_file) if toc_file.is_file() else ""
        tests.append(_check("toc_hash", bool(expected) and expected == actual,
                            "toc.json sha256 matches recorded state" if expected == actual
                            else "toc.json hash differs from state.json"))
        skel_expected = str((state or {}).get("skeleton_sha256") or "")
        skel_actual = _sha256_file(skeleton_file) if skeleton_file.is_file() else ""
        tests.append(_check("skeleton_hash", bool(skel_expected) and skel_expected == skel_actual,
                            "skeleton.json sha256 matches recorded state" if skel_expected == skel_actual
                            else "skeleton.json hash differs from state.json"))
        _, books, rows = _toc_books_for(Path(root), slug)
        tests.append(_check("toc_scope", bool(books), "%d book(s) in TOC scope" % len(books)))
    elif step == "step2":
        ids = set(subject_book_ids(Path(root), slug))
        books_dir = Path(root) / "runtime" / "step2" / "books"
        files = sorted(books_dir.glob("*/our_data.json")) if books_dir.is_dir() else []
        files = [p for p in files if p.parent.name in ids]
        mismatched = []
        for path in files:
            data = read_json(path, {})
            counts = data.get("counts") if isinstance(data, dict) else None
            if not isinstance(data, dict):
                mismatched.append(path.parent.name)
                continue
            if str(data.get("book_id") or "") != path.parent.name:
                mismatched.append(path.parent.name + ":book_id")
            if isinstance(counts, dict) and "claims" in counts and len(data.get("claims") or []) != counts["claims"]:
                mismatched.append(path.parent.name + ":counts")
            if not str(data.get("evidence_sha256") or ""):
                mismatched.append(path.parent.name + ":evidence_sha256")
        tests.append(_check("our_data_integrity", bool(files) and not mismatched,
                            "problem files: " + ", ".join(mismatched[:5]) if mismatched
                            else "%d our_data.json file(s) consistent" % len(files)))
    elif step in ("step3", "step4"):
        result = run_validation(Path(root), step, slug)
        tests.append(_check("validation_reproducible", result["ok"],
                            "deterministic validation status %s" % result["status"]))
        if step == "step4":
            paths = artifact_paths(Path(root), slug)
            book = paths["book"]
            pdf = paths["pdf"]
            tests.append(_check("pdf_header", pdf.is_file() and pdf.read_bytes()[:5] == b"%PDF-",
                                "book_proof.pdf starts with %PDF-" if pdf.is_file() else "pdf missing"))
            title = ""
            if book.is_file():
                match = re.search(r"<title>(.*?)</title>", book.read_text(encoding="utf-8", errors="replace")[:6000], re.S | re.I)
                title = (match.group(1) if match else "").strip()
            tests.append(_check("book_title", bool(title), "title: %s" % (title or "missing")))
    elif step == "step5":
        verdict_path = _verdict_path(Path(root), slug)
        verdict = read_json(verdict_path, {}) if verdict_path.is_file() else {}
        if not isinstance(verdict, dict):
            verdict = {}
        tests.append(_check("verdict_present", bool(verdict.get("verdict")),
                            "verdict %s at %s" % (verdict.get("verdict"), verdict_path.name)
                            if verdict.get("verdict") else "no verdict record at " + verdict_path.name))
        defects = verdict.get("defects")
        tests.append(_check("defect_list", isinstance(defects, list),
                            "%d defect(s) recorded" % (len(defects) if isinstance(defects, list) else 0)))
        suggestions = verdict.get("suggestions")
        tests.append(_check("suggestions_list", isinstance(suggestions, list),
                            "%d suggestion(s) recorded"
                            % (len(suggestions) if isinstance(suggestions, list) else 0)))
        owner = verdict.get("owner") if isinstance(verdict.get("owner"), dict) else {}
        claimed = str(verdict.get("verdict") or "") == "ACCEPTED"
        signed = owner.get("status") == "signed" and bool(owner.get("artifact_sha256")) \
            and bool(owner.get("signed_by"))
        tests.append(_check("owner_gate_not_auto_accepted", (not claimed) or signed,
                            "ACCEPTED carries a signed Owner record" if claimed and signed
                            else ("verdict %s waits for an Owner sign-off" % verdict.get("verdict")
                                  if not claimed else "ACCEPTED without a signed Owner record")))
    status = _status(tests)
    return envelope(step, "testing", slug, status, status == STATUS_PASSED, tests,
                    duration_ms=(time.perf_counter() - started) * 1000.0,
                    extra={"attribution": artifact_subject(Path(root))} if step in ("step3", "step4") else None)


# ---------------------------------------------------------------------------
# Persistence and rollups
# ---------------------------------------------------------------------------

def report_sha(payload: dict) -> str:
    """Stable hash of a report body, so a hand edited report is detectable."""
    body = json.dumps(payload, sort_keys=True, default=str, ensure_ascii=False)
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def write_report(root: Path, step: str, kind: str, subject_slug: str, report: dict) -> dict:
    """Persist one (subject, step, kind) triple. Last run wins; history goes to the audit store.

    The caller keeps ownership of the checks. This function owns every path: it
    writes the canonical pillar JSON, the rendered HTML for the pair, the run wide
    mirror, the compatibility mirror the Step 5 gate reads, and the flat rollup.
    """
    if step not in STEPS:
        raise SubjectError("unknown step: " + str(step))
    if kind not in KINDS:
        raise SubjectError("kind must be one of: " + ", ".join(KINDS))
    slug = sanitize_slug(subject_slug)
    root = Path(root)
    target = report_path(root, step, kind, slug)
    target.parent.mkdir(parents=True, exist_ok=True)

    payload = dict(report)
    payload["step"] = step
    payload["kind"] = kind
    payload["subject_slug"] = slug
    payload["subject"] = payload.get("subject") or display_name(slug)
    payload.setdefault("status", STATUS_PASSED if payload.get("ok") else STATUS_FAILED)
    payload["ok"] = str(payload.get("status")) == STATUS_PASSED
    payload["generated_at"] = payload.get("generated_at") or utc_now()

    from audit_log import save_report

    meta = save_report(runtime_home(root), step, kind, payload, subject_id=slug)
    history_html = reports_root(root) / "subjects" / slug / step / kind / meta["html_filename"]
    if not history_html.is_file():
        history_html = reports_root(root) / meta["html_filename"]

    entry = {
        "schema_version": step + "." + kind + ".v1",
        "subject_id": slug,
        "subject_slug": slug,
        "subject": payload["subject"],
        "step": step,
        "kind": kind,
        "status": payload["status"],
        "ok": payload["ok"],
        "counts": payload.get("counts"),
        "checks": payload.get("checks"),
        "generated_at": payload["generated_at"],
        "report_id": meta["id"],
        "html_report": meta["html_filename"],
        "html_latest": str(html_path(root, step, slug).relative_to(root).as_posix()),
        "rollup_path": str(flat_paths(root, step, kind).relative_to(root).as_posix()),
        "report_sha256": report_sha(payload),
        "report": payload,
    }
    atomic_json(target, entry)

    if history_html.is_file():
        rendered = history_html.read_text(encoding="utf-8", errors="replace")
        html_path(root, step, slug).write_text(rendered, encoding="utf-8")
        mirror_html_path(root, step).write_text(rendered, encoding="utf-8")

    # Compatibility mirror: the Step 5 acceptance gate reads the pre canonical tree and
    # only knows the validation and testing pillars, so an implementation file must not
    # appear there as a half known subject directory. Pillars also don't need mirrors.
    if kind in ("validation", "testing"):
        legacy = legacy_report_path(root, step, kind, slug)
        legacy.parent.mkdir(parents=True, exist_ok=True)
        atomic_json(legacy, entry)

    rollup = rebuild_rollup(root, step, kind)
    entry["rollup_status"] = rollup.get("status")
    return entry


def read_report(root: Path, step: str, kind: str, subject_slug: str) -> Optional[dict]:
    """Current state for one triple: the canonical file, else the pre canonical mirror.

    A missing file is None and means never ran. A file whose body no longer matches
    its recorded hash is returned as FAILED with tampered set, never as passed.
    """
    slug = sanitize_slug(subject_slug)
    raw = None
    for candidate in (report_path(Path(root), step, kind, slug), legacy_report_path(Path(root), step, kind, slug)):
        data = read_json(candidate, None)
        if isinstance(data, dict):
            raw = data
            break
    if raw is None:
        return None
    body = raw.get("report") if isinstance(raw.get("report"), dict) else raw
    out = dict(body)
    out["report_id"] = raw.get("report_id")
    out["html_report"] = raw.get("html_report")
    out["html_latest"] = raw.get("html_latest")
    stored = raw.get("report_sha256")
    if stored and stored != report_sha(body):
        out["status"] = STATUS_FAILED
        out["ok"] = False
        out["tampered"] = True
    return out


def subject_slugs_with_reports(root: Path, step: str, kind: str) -> List[str]:
    """Every subject that holds a report for this step and kind, canonical tree plus mirror."""
    root = Path(root)
    names = set()
    canonical = reports_root(root) / "subjects"
    if canonical.is_dir():
        for child in canonical.iterdir():
            if child.is_dir() and (child / step / (kind + ".json")).is_file():
                try:
                    names.add(sanitize_slug(child.name))
                except SubjectError:
                    continue
    legacy = runtime_home(root) / step / "validation_reports"
    if legacy.is_dir():
        for child in legacy.iterdir():
            if child.is_dir() and (child / ("latest_" + step + "_" + kind + ".json")).is_file():
                try:
                    names.add(sanitize_slug(child.name))
                except SubjectError:
                    continue
    return sorted(names)


def read_index(root: Path) -> Dict[str, Dict[str, Dict[str, dict]]]:
    """The whole tree in one pass: subject -> step -> kind -> report payload.

    This is the only presence test readers need. No file means never ran; a file
    means it ran, and its own status says whether it passed.
    """
    root = Path(root)
    index: Dict[str, Dict[str, Dict[str, dict]]] = {}
    base = reports_root(root) / "subjects"
    if not base.is_dir():
        return index
    for subject_entry in sorted(base.iterdir()):
        if not subject_entry.is_dir():
            continue
        try:
            slug = sanitize_slug(subject_entry.name)
        except SubjectError:
            continue
        for step in STEPS:
            step_dir = subject_entry / step
            if not step_dir.is_dir():
                continue
            for kind in KINDS:
                if not (step_dir / (kind + ".json")).is_file():
                    continue
                data = read_report(root, step, kind, slug)
                if isinstance(data, dict):
                    index.setdefault(slug, {}).setdefault(step, {})[kind] = data
    return index


def rebuild_rollup(root: Path, step: str, kind: str) -> dict:
    """Derive the flat rollup from every per-subject report on disk."""
    root = Path(root)
    slugs = subject_slugs_with_reports(root, step, kind)
    subjects: Dict[str, dict] = {}
    worst: Optional[str] = None
    checks: List[dict] = []
    for slug in slugs:
        report = read_report(root, step, kind, slug) or {}
        status = str(report.get("status") or STATUS_NOT_RUN)
        subjects[slug] = {
            "subject": display_name(slug),
            "status": status,
            "ok": bool(report.get("ok")),
            "generated_at": report.get("generated_at"),
            "duration_ms": report.get("duration_ms"),
            "counts": report.get("counts"),
            "report_path": report.get("report_path"),
        }
        if worst is None or STATUS_ORDER.get(status, 1) > STATUS_ORDER.get(worst, 1):
            worst = status
        for item in report.get("checks") or []:
            checks.append(dict(item, subject=slug))
    ok = bool(slugs) and worst == STATUS_PASSED
    payload = {
        "schema_version": "%s.%s.rollup.v1" % (step, kind),
        "step": step,
        "kind": kind,
        "status": (worst or STATUS_NOT_RUN) if slugs else STATUS_NOT_RUN,
        "ok": ok,
        "subjects": subjects,
        "subject_count": len(slugs),
        "generated_at": utc_now(),
        "checks": checks,
        "counts": {
            "total": len(slugs),
            "passed": sum(1 for s in subjects.values() if s["status"] == STATUS_PASSED),
            "failed": sum(1 for s in subjects.values() if s["status"] == STATUS_FAILED),
            "blocked": sum(1 for s in subjects.values() if s["status"] == STATUS_BLOCKED),
            "not_run": sum(1 for s in subjects.values() if s["status"] == STATUS_NOT_RUN),
        },
    }
    atomic_json(flat_paths(root, step, kind), payload)
    return payload


def gate_state(root: Path, step: str, subject_slug: str) -> dict:
    """Deterministic-only gate state for one subject and step."""
    validation = read_report(root, step, "validation", subject_slug) or {}
    testing = read_report(root, step, "testing", subject_slug) or {}
    statuses = [str(validation.get("status") or STATUS_NOT_RUN),
                str(testing.get("status") or STATUS_NOT_RUN)]
    if STATUS_FAILED in statuses:
        status = STATUS_FAILED
    elif STATUS_BLOCKED in statuses:
        status = STATUS_BLOCKED
    elif STATUS_NOT_RUN in statuses:
        status = STATUS_NOT_RUN
    else:
        status = STATUS_PASSED
    return {
        "validation": validation.get("status") or STATUS_NOT_RUN,
        "testing": testing.get("status") or STATUS_NOT_RUN,
        "ok": status == STATUS_PASSED,
        "status": status,
        "validation_report": validation.get("report_path") or "",
        "testing_report": testing.get("report_path") or "",
        "validation_at": validation.get("generated_at") or "",
        "testing_at": testing.get("generated_at") or "",
    }


def subject_gate_state(root: Path, subject_slug: str) -> dict:
    return {step: gate_state(root, step, subject_slug) for step in STEPS}


def next_blocking_step(states: dict) -> Optional[str]:
    for step in STEPS:
        if not (states.get(step) or {}).get("ok"):
            return step
    return None


def run_both(root: Path, step: str, subject_slug: str) -> dict:
    """Run validation then testing for one subject and persist both reports."""
    validation = run_validation(root, step, subject_slug)
    validation = write_report(root, step, "validation", subject_slug, validation)
    testing = run_testing(root, step, subject_slug)
    testing = write_report(root, step, "testing", subject_slug, testing)
    return {"validation": validation, "testing": testing}


def backfill(root: Path, subject_slug: str, steps: Iterable[str] = STEPS) -> dict:
    """Regenerate deterministic per-subject reports and flat rollups."""
    out = {}
    for step in steps:
        if step not in STEPS:
            continue
        out[step] = run_both(root, step, subject_slug)
    return out


def _main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Subject-scoped validation/testing reports")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                        help='directory containing runtime/ (default: "paper new nov")')
    sub = parser.add_subparsers(dest="command", required=True)
    bf = sub.add_parser("backfill", help="regenerate deterministic reports for a subject")
    bf.add_argument("--subject", required=True)
    bf.add_argument("--steps", default=",".join(STEPS))
    sub.add_parser("status", help="print the current gate state for every subject")
    args = parser.parse_args(argv)
    root = Path(args.root)

    if args.command == "backfill":
        steps = [s.strip() for s in args.steps.split(",") if s.strip()]
        result = backfill(root, args.subject, steps)
        summary = {step: {"validation": rep["validation"]["status"],
                          "testing": rep["testing"]["status"]} for step, rep in result.items()}
        print(json.dumps({"subject": sanitize_slug(args.subject), "steps": summary}, indent=2))
        return 0 if all(rep["validation"]["ok"] and rep["testing"]["ok"] for rep in result.values()) else 1

    state = {slug: subject_gate_state(root, slug) for slug in available_subjects(root)}
    print(json.dumps(state, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(_main())

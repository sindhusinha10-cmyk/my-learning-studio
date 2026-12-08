"""Subject-scoped Step 2 orchestration: re-link books, then merge the register.

Each book is re-linked with the deterministic builder against its own Step 1
skeleton, so the register records a TOC node id, the printed locator, the PDF
sheet range and the source block locator for every passage instead of leaving
blocks unplaced. The merge then unions the per-book registers into
runtime/step2/subject/<slug>/our_data.json without dropping provenance.

Nothing here accepts an Owner gate. A built or merged register keeps
acceptance_status PENDING_M4_REVIEW and step3_status HELD_STEP3.

CLI:
  python -m step2.subject_runner --subject economy
  python -m step2.subject_runner --subject economy --merge-only
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

try:
    from . import subject_merge
    from .ourdata_builder import rebuild_from_step0
except ImportError:  # flat import when step2 itself is on sys.path
    import subject_merge
    from ourdata_builder import rebuild_from_step0


class SubjectRunnerError(Exception):
    """The subject cannot be linked or merged without inventing evidence."""


def read_json(path: Any, fallback: Any = None) -> Any:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return fallback


def subject_toc_path(root: Path, slug: str) -> Path:
    return Path(root) / "runtime" / "step1" / str(slug) / "toc.json"


def subject_skeleton_path(root: Path, slug: str) -> Path:
    return Path(root) / "runtime" / "step1" / str(slug) / "skeleton.json"


def subject_register_path(root: Path, slug: str) -> Path:
    return Path(root) / "runtime" / "step2" / "subject" / str(slug) / "our_data.json"


def subject_books(root: Path, slug: str) -> List[str]:
    """Book ids of one subject, taken from its own Step 1 TOC."""
    toc = read_json(subject_toc_path(root, slug), {}) or {}
    books = toc.get("books") or []
    if isinstance(books, dict):
        books = list(books.values())
    ids: List[str] = []
    for book in books:
        if isinstance(book, dict) and book.get("book_id"):
            bid = str(book["book_id"])
            if bid not in ids:
                ids.append(bid)
    return ids


def subject_skeleton(root: Path, slug: str) -> dict:
    data = read_json(subject_skeleton_path(root, slug), None)
    if not isinstance(data, dict) or not isinstance(data.get("nodes"), list):
        raise SubjectRunnerError(
            "Step 1 skeleton missing or unreadable: " + str(subject_skeleton_path(root, slug)))
    return data


def relink_subject(root: Path, slug: str, book_ids: Optional[List[str]] = None) -> Dict[str, Any]:
    """Re-link every subject book against the subject skeleton. Deterministic."""
    root = Path(root)
    skeleton = subject_skeleton(root, slug)
    ids = list(book_ids or subject_books(root, slug))
    if not ids:
        raise SubjectRunnerError("no Step 1 TOC books for subject " + str(slug))
    books_dir = root / "runtime" / "step2" / "books"
    results: List[dict] = []
    for bid in ids:
        book_dir = books_dir / str(bid)
        if not (book_dir / "book.md").is_file() or not (book_dir / "pages.json").is_file():
            results.append({"book_id": str(bid), "status": "SKIPPED",
                            "reason": "book.md or pages.json missing"})
            continue
        try:
            outcome = rebuild_from_step0(book_dir, skeleton)
        except Exception as exc:  # report the failing book, never abort the subject
            results.append({"book_id": str(bid), "status": "FAILED", "reason": str(exc)[:240]})
            continue
        outcome["status"] = "REBUILT"
        results.append(outcome)
    rebuilt = sum(1 for item in results if item.get("status") == "REBUILT")
    failed = sum(1 for item in results if item.get("status") == "FAILED")
    skipped = sum(1 for item in results if item.get("status") == "SKIPPED")
    claims = sum(int(item.get("claims") or 0) for item in results)
    linked = sum(int(item.get("claims_with_node") or 0) for item in results)
    return {
        "subject": str(slug),
        "books": len(ids),
        "rebuilt": rebuilt,
        "failed": failed,
        "skipped": skipped,
        "claims": claims,
        "claims_with_node": linked,
        "linked_ratio": round(float(linked) / float(claims), 4) if claims else 0.0,
        "results": results,
    }


def assemble_subject(root: Path, slug: str, book_ids: Optional[List[str]] = None) -> Dict[str, Any]:
    """Merge the subject's per-book registers into one subject register."""
    root = Path(root)
    skeleton = subject_skeleton(root, slug)
    ids = list(book_ids or subject_books(root, slug))
    books_dir = root / "runtime" / "step2" / "books"
    acceptance: Dict[str, Any] = {}
    for bid in ids:
        data = read_json(books_dir / str(bid) / "our_data.json", {}) or {}
        if isinstance(data.get("step1"), dict) and data["step1"]:
            acceptance = {"step1": data["step1"]}
            break
    payload = subject_merge.merge_books(ids, books_dir, acceptance=acceptance,
                                        nodes=skeleton.get("nodes") or [],
                                        subject=str(slug))
    target = subject_register_path(root, slug)
    subject_merge.write_subject(payload, target)
    return {
        "subject": str(slug),
        "path": str(target),
        "counts": payload.get("counts"),
        "missing_book_ids": payload.get("missing_book_ids"),
        "evidence_sha256": payload.get("evidence_sha256"),
        "acceptance_status": payload.get("acceptance_status"),
        "step3_status": payload.get("step3_status"),
    }


def build_subject(root: Path, slug: str, relink: bool = True,
                  book_ids: Optional[List[str]] = None,
                  ledger_path: Optional[Path] = None) -> Dict[str, Any]:
    """Re-link (optionally) then merge one subject. Writes a rebuild ledger."""
    outcome: Dict[str, Any] = {"subject": str(slug)}
    if relink:
        outcome["relink"] = relink_subject(root, slug, book_ids)
    outcome["register"] = assemble_subject(root, slug, book_ids)
    if ledger_path:
        path = Path(ledger_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(outcome, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return outcome


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Subject-scoped Step 2 re-link and merge")
    parser.add_argument("--subject", required=True)
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--merge-only", action="store_true")
    parser.add_argument("--ledger", default="")
    args = parser.parse_args(argv)
    outcome = build_subject(Path(args.root), args.subject, relink=not args.merge_only,
                            ledger_path=Path(args.ledger) if args.ledger else None)
    print(json.dumps(outcome, indent=2))
    register = outcome.get("register") or {}
    return 0 if register.get("evidence_sha256") else 1


if __name__ == "__main__":
    sys.exit(main())

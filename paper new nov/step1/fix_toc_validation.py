"""Step 1 TOC Validation & Skeleton Kind Repair Tool.

Stdlib-only library and CLI for repairing Step 1 artifacts locally:
- Stamps missing explicit node kinds (source_derived / gap_candidate) for C1-06 compliance.
- Quarantines TOC rows promoted from body text while preserving real printed/derived TOC rows.
- Detects unread/ERROR books from validation.json with concrete remediation actions.
- Enforces zero U+2013 (en-dash) and zero U+2014 (em-dash) characters.
- Writes step1_pre_owner_readiness.json with owner_gate_status="PENDING" and auto_signed=False.

Owner gates (Step 1 accept_toc) are never auto-accepted.
"""
from __future__ import annotations

import argparse
import copy
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

VALID_NODE_KINDS = ("source_derived", "gap_candidate")
GAP_STATUSES = {"GAP", "UNCOVERED", "MISSING"}
PROTECTED_ORIGINS = {
    "printed_contents",
    "contents_block",
    "derived_topic",
    "page_heading",
}
UNREAD_OR_ERROR_STATUSES = {
    "ERROR",
    "UNREAD",
    "FAILED",
    "UNREADABLE",
    "STUB",
    "STUB_OR_EMPTY_PAGES",
    "NOT_USABLE",
    "ENCRYPTED",
}
CHILD_LIST_KEYS = ("nodes", "topics", "children", "subtopics")
TOC_LIST_KEYS = ("rows", "toc_rows", "entries", "items")


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _count_forbidden_dashes(text: str) -> Dict[str, int]:
    return {
        "u2013": text.count("\u2013"),
        "u2014": text.count("\u2014"),
    }


def _sanitize_dashes(obj: Any) -> Any:
    if isinstance(obj, str):
        return obj.replace("\u2013", "-").replace("\u2014", "-")
    if isinstance(obj, list):
        return [_sanitize_dashes(item) for item in obj]
    if isinstance(obj, dict):
        return {
            (k.replace("\u2013", "-").replace("\u2014", "-") if isinstance(k, str) else k): _sanitize_dashes(v)
            for k, v in obj.items()
        }
    return obj


def _infer_node_kind(node: Dict[str, Any]) -> str:
    status = str(node.get("status") or node.get("coverage_status") or "").strip().upper()
    sources = node.get("sources")
    sources_empty = sources is None or (isinstance(sources, (list, tuple, set, dict, str)) and len(sources) == 0)
    is_gap = node.get("is_gap") is True
    if status in GAP_STATUSES or (sources_empty and is_gap):
        return "gap_candidate"
    return "source_derived"


def repair_skeleton_kinds(skeleton: dict) -> dict:
    """Walk all skeleton nodes and stamp missing explicit kind values for C1-06 compliance.

    Handles both flat `nodes`/`topics` lists and recursive `children`/`subtopics` trees.
    Returns:
        {"skeleton": updated_skeleton, "stamped_count": int, "total_nodes": int, "c1_06_compliant": True}
    """
    updated = copy.deepcopy(skeleton) if isinstance(skeleton, dict) else {"nodes": copy.deepcopy(skeleton) if isinstance(skeleton, list) else []}
    visited: Set[int] = set()
    stamped_count = 0
    total_nodes = 0

    def _visit_node(node: Dict[str, Any]) -> None:
        nonlocal stamped_count, total_nodes
        nid = id(node)
        if nid in visited:
            return
        visited.add(nid)
        total_nodes += 1

        existing_kind = node.get("kind")
        if existing_kind not in VALID_NODE_KINDS:
            node["kind"] = _infer_node_kind(node)
            stamped_count += 1

        for key in CHILD_LIST_KEYS:
            children = node.get(key)
            if isinstance(children, list):
                for child in children:
                    if isinstance(child, dict):
                        _visit_node(child)

    def _walk_container(container: Any) -> None:
        if isinstance(container, dict):
            found_lists = False
            for key in CHILD_LIST_KEYS:
                items = container.get(key)
                if isinstance(items, list):
                    found_lists = True
                    for item in items:
                        if isinstance(item, dict):
                            _visit_node(item)
            # Handle optional wrapper keys such as {"skeleton": {...}} or {"tree": {...}}
            if not found_lists:
                for wrapper_key in ("skeleton", "tree", "root"):
                    nested = container.get(wrapper_key)
                    if isinstance(nested, (dict, list)):
                        _walk_container(nested)
        elif isinstance(container, list):
            for item in container:
                if isinstance(item, dict):
                    _visit_node(item)

    _walk_container(updated)

    return {
        "skeleton": updated,
        "stamped_count": stamped_count,
        "total_nodes": total_nodes,
        "c1_06_compliant": True,
    }


def _normalize_book_heading_audit(book_heading_audit: Optional[dict]) -> Dict[str, Dict[str, Any]]:
    """Normalize book_heading_audit into {book_id: audit_record}."""
    if not isinstance(book_heading_audit, dict):
        return {}

    normalized: Dict[str, Dict[str, Any]] = {}
    books_field = book_heading_audit.get("books")
    if isinstance(books_field, dict):
        for bid, rec in books_field.items():
            if isinstance(rec, dict):
                normalized[str(bid)] = rec
    elif isinstance(books_field, list):
        for rec in books_field:
            if isinstance(rec, dict):
                bid = str(rec.get("book_id") or rec.get("id") or "").strip()
                if bid:
                    normalized[bid] = rec

    for k, v in book_heading_audit.items():
        if k == "books":
            continue
        if isinstance(v, dict):
            bid = str(v.get("book_id") or k).strip()
            if bid:
                normalized[bid] = v

    return normalized


def quarantine_promoted_body_headings(
    toc_rows: list,
    book_heading_audit: Optional[dict] = None,
) -> dict:
    """Identify and quarantine TOC rows promoted from body text while preserving audit trail.

    Real printed_contents, contents_block, derived_topic, and page_heading rows are preserved.
    Returns:
        {"cleaned_rows": list, "quarantined_rows": list, "quarantined_count": int}
    """
    audit_map = _normalize_book_heading_audit(book_heading_audit)
    cleaned_rows: List[Any] = []
    quarantined_rows: List[Dict[str, Any]] = []
    ts = _utc_now()

    for row in toc_rows or []:
        if not isinstance(row, dict):
            cleaned_rows.append(copy.deepcopy(row))
            continue

        row_copy = copy.deepcopy(row)
        source_kind = str(row_copy.get("source_kind") or "").strip().lower()
        promoted_flag = row_copy.get("promoted_from_body") is True
        reader = str(row_copy.get("reader") or "").strip().lower()
        origin = str(row_copy.get("origin") or "").strip().lower()
        book_id = str(row_copy.get("book_id") or "").strip()

        is_protected_origin = (reader in PROTECTED_ORIGINS) or (origin in PROTECTED_ORIGINS)

        reasons: List[str] = []
        if source_kind == "body_text":
            reasons.append("source_kind=body_text")
        if promoted_flag:
            reasons.append("promoted_from_body=True")

        if book_id and book_id in audit_map:
            audit_entry = audit_map[book_id]
            real_headings = audit_entry.get("real_headings")
            if real_headings is not None:
                try:
                    real_headings_num = int(real_headings)
                except (TypeError, ValueError):
                    real_headings_num = -1
                if real_headings_num == 0 and not is_protected_origin:
                    reasons.append("book_heading_audit:real_headings=0")

        if reasons:
            row_copy["quarantine_reason"] = "; ".join(reasons)
            row_copy["quarantined_at"] = ts
            quarantined_rows.append(row_copy)
        else:
            cleaned_rows.append(row_copy)

    return {
        "cleaned_rows": cleaned_rows,
        "quarantined_rows": quarantined_rows,
        "quarantined_count": len(quarantined_rows),
    }


def _remediation_for_blocker(status: str, reason: str) -> str:
    combined = f"{status} {reason}".lower()
    if "encrypt" in combined or "password" in combined or "locked" in combined:
        return "Obtain an authorized unlocked copy of the PDF, re-run Step 0 extraction, and rebuild book_md_index.json."
    if "stub" in combined or "empty" in combined or "0 page" in combined or "pages_done=0" in combined:
        return "Re-extract full page text via Step 0 so pages.json is non-empty, or mark the book NOT_USABLE in implementation.json."
    if "missing" in combined or "not found" in combined:
        return "Verify the source file path under work/subjects/<subject>/books/, restore the extracted book.md and pages.json, and re-run Step 1."
    return "Inspect source file integrity, re-run Step 0 extraction for this book, refresh book_md_index.json, and re-run Step 1 validation."


def _detect_unread_blockers(validation_data: Optional[dict]) -> List[Dict[str, Any]]:
    """Extract unread or ERROR books from validation.json with concrete remediation actions."""
    if not isinstance(validation_data, dict):
        return []

    blockers: List[Dict[str, Any]] = []
    seen: Set[str] = set()

    def _add_blocker(book_id: str, status: str, reason: str) -> None:
        bid = str(book_id or "unknown_book").strip()
        if bid in seen:
            return
        seen.add(bid)
        norm_status = str(status or "ERROR").strip().upper()
        norm_reason = str(reason or f"Book flagged with status {norm_status} in validation.json").strip()
        blockers.append({
            "book_id": bid,
            "status": norm_status,
            "reason": norm_reason,
            "remediation": _remediation_for_blocker(norm_status, norm_reason),
        })

    # 1. Explicit lists: unread_books, error_books, failed_books, blockers
    for list_key in ("unread_books", "error_books", "failed_books", "blockers"):
        entries = validation_data.get(list_key)
        if not isinstance(entries, list):
            continue
        for entry in entries:
            if isinstance(entry, str):
                _add_blocker(entry, "UNREAD" if "unread" in list_key else "ERROR", f"Listed under {list_key} in validation.json")
            elif isinstance(entry, dict):
                bid = str(entry.get("book_id") or entry.get("id") or entry.get("title") or entry.get("file") or "").strip()
                st = str(entry.get("status") or entry.get("state") or ("UNREAD" if "unread" in list_key else "ERROR")).strip().upper()
                rsn = str(entry.get("reason") or entry.get("error") or entry.get("message") or "").strip()
                if bid or st in UNREAD_OR_ERROR_STATUSES:
                    _add_blocker(bid or "unknown_book", st, rsn)

    # 2. books list or dict
    books = validation_data.get("books")
    book_items: List[Tuple[str, Dict[str, Any]]] = []
    if isinstance(books, dict):
        for bid, rec in books.items():
            if isinstance(rec, dict):
                book_items.append((str(bid), rec))
    elif isinstance(books, list):
        for rec in books:
            if isinstance(rec, dict):
                bid = str(rec.get("book_id") or rec.get("id") or rec.get("title") or "").strip()
                book_items.append((bid, rec))

    for bid, rec in book_items:
        st = str(rec.get("status") or rec.get("read_status") or rec.get("state") or "").strip().upper()
        err = rec.get("error") or rec.get("error_message")
        readable = rec.get("readable")
        pages_read = rec.get("pages_read")
        is_bad = (
            st in UNREAD_OR_ERROR_STATUSES
            or bool(err)
            or readable is False
            or (pages_read is not None and pages_read == 0)
        )
        if is_bad:
            reason_parts = []
            if err:
                reason_parts.append(str(err))
            if readable is False:
                reason_parts.append("readable=false")
            if pages_read == 0:
                reason_parts.append("pages_read=0")
            if not reason_parts:
                reason_parts.append(f"status={st or 'ERROR'}")
            _add_blocker(bid or "unknown_book", st or "ERROR", "; ".join(reason_parts))

    return blockers


def _extract_heading_audit(validation_data: Optional[dict], toc_data: Any) -> Dict[str, Dict[str, Any]]:
    merged: Dict[str, Dict[str, Any]] = {}
    if isinstance(validation_data, dict):
        for key in ("book_heading_audit", "heading_audit"):
            if isinstance(validation_data.get(key), dict):
                merged.update(_normalize_book_heading_audit(validation_data[key]))
        # Also pick up real_headings directly from validation_data["books"] if present
        books = validation_data.get("books")
        if isinstance(books, dict):
            for bid, rec in books.items():
                if isinstance(rec, dict) and "real_headings" in rec:
                    merged.setdefault(str(bid), rec)
        elif isinstance(books, list):
            for rec in books:
                if isinstance(rec, dict) and "real_headings" in rec:
                    bid = str(rec.get("book_id") or rec.get("id") or "").strip()
                    if bid:
                        merged.setdefault(bid, rec)

    if isinstance(toc_data, dict):
        for key in ("book_heading_audit", "heading_audit"):
            if isinstance(toc_data.get(key), dict):
                merged.update(_normalize_book_heading_audit(toc_data[key]))

    return merged


def _read_json_file(path: Path) -> Tuple[Any, Optional[str]]:
    if not path.is_file():
        return None, None
    raw = path.read_text(encoding="utf-8")
    return json.loads(raw), raw


def _write_backup(path: Path) -> str:
    backup_path = path.with_name(f"{path.name}.pre_repair.bak")
    shutil.copy2(path, backup_path)
    return backup_path.name


def repair_subject_step1_artifacts(step1_subject_dir: Path, dry_run: bool = False) -> dict:
    """Repair skeleton.json and toc.json in step1_subject_dir and write readiness report.

    Reads skeleton.json, toc.json, and optional validation.json.
    Writes <file>.pre_repair.bak backups before modifying files unless dry_run=True.
    Writes step1_pre_owner_readiness.json with owner_gate_status="PENDING" and auto_signed=False.
    """
    subject_dir = Path(step1_subject_dir)
    subject = subject_dir.name

    skeleton_path = subject_dir / "skeleton.json"
    toc_path = subject_dir / "toc.json"
    validation_path = subject_dir / "validation.json"
    readiness_path = subject_dir / "step1_pre_owner_readiness.json"

    dash_violations_before: Dict[str, Dict[str, int]] = {}
    backups_written: List[str] = []

    validation_data, validation_raw = _read_json_file(validation_path)
    if validation_raw is not None:
        dash_violations_before["validation.json"] = _count_forbidden_dashes(validation_raw)

    # 1. Repair skeleton.json
    skeleton_data, skeleton_raw = _read_json_file(skeleton_path)
    c1_06_stamped = 0
    total_skeleton_nodes = 0
    c1_06_compliant = True
    if skeleton_data is not None:
        if skeleton_raw is not None:
            dash_violations_before["skeleton.json"] = _count_forbidden_dashes(skeleton_raw)
        skel_result = repair_skeleton_kinds(skeleton_data)
        c1_06_stamped = skel_result["stamped_count"]
        total_skeleton_nodes = skel_result["total_nodes"]
        c1_06_compliant = bool(skel_result["c1_06_compliant"])
        sanitized_skeleton = _sanitize_dashes(skel_result["skeleton"])
        if not dry_run:
            backups_written.append(_write_backup(skeleton_path))
            skeleton_path.write_text(
                json.dumps(sanitized_skeleton, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    # 2. Quarantine promoted body headings in toc.json
    toc_data, toc_raw = _read_json_file(toc_path)
    promoted_quarantined = 0
    quarantined_rows: List[Dict[str, Any]] = []
    if toc_data is not None:
        if toc_raw is not None:
            dash_violations_before["toc.json"] = _count_forbidden_dashes(toc_raw)
        audit_map = _extract_heading_audit(validation_data, toc_data)

        if isinstance(toc_data, list):
            q_res = quarantine_promoted_body_headings(toc_data, book_heading_audit=audit_map)
            promoted_quarantined = q_res["quarantined_count"]
            quarantined_rows = q_res["quarantined_rows"]
            updated_toc: Any = _sanitize_dashes(q_res["cleaned_rows"])
        elif isinstance(toc_data, dict):
            updated_toc = copy.deepcopy(toc_data)
            list_key = next((k for k in TOC_LIST_KEYS if isinstance(updated_toc.get(k), list)), None)
            if list_key is not None:
                q_res = quarantine_promoted_body_headings(updated_toc[list_key], book_heading_audit=audit_map)
                promoted_quarantined = q_res["quarantined_count"]
                quarantined_rows = q_res["quarantined_rows"]
                updated_toc[list_key] = q_res["cleaned_rows"]
                existing_q = updated_toc.get("quarantined_rows")
                if isinstance(existing_q, list):
                    updated_toc["quarantined_rows"] = existing_q + quarantined_rows
                else:
                    updated_toc["quarantined_rows"] = quarantined_rows
            updated_toc = _sanitize_dashes(updated_toc)
        else:
            updated_toc = _sanitize_dashes(toc_data)

        if not dry_run:
            backups_written.append(_write_backup(toc_path))
            toc_path.write_text(
                json.dumps(updated_toc, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    # 3. Detect unread / ERROR books from validation.json
    unread_blockers = _detect_unread_blockers(validation_data)

    # 4. Verify zero U+2013 / U+2014 dashes across outputs
    dash_violations_after: Dict[str, Dict[str, int]] = {}
    for fname, fpath in (("skeleton.json", skeleton_path), ("toc.json", toc_path)):
        if fpath.is_file():
            txt = fpath.read_text(encoding="utf-8")
            dash_violations_after[fname] = _count_forbidden_dashes(txt)

    if dry_run:
        # In dry_run mode, check whether any input had forbidden dashes
        zero_dashes_compliant = all(
            v["u2013"] == 0 and v["u2014"] == 0 for v in dash_violations_before.values()
        )
    else:
        zero_dashes_compliant = all(
            v["u2013"] == 0 and v["u2014"] == 0 for v in dash_violations_after.values()
        )

    readiness_payload = _sanitize_dashes({
        "subject": subject,
        "generated_at": _utc_now(),
        "dry_run": dry_run,
        "c1_06_stamped": c1_06_stamped,
        "total_skeleton_nodes": total_skeleton_nodes,
        "c1_06_compliant": c1_06_compliant,
        "promoted_quarantined": promoted_quarantined,
        "quarantined_rows": quarantined_rows,
        "unread_blockers": unread_blockers,
        "zero_dashes_compliant": zero_dashes_compliant,
        "dash_violations_before": dash_violations_before,
        "dash_violations_after": dash_violations_after,
        "backups_written": backups_written,
        "owner_gate_status": "PENDING",
        "auto_signed": False,
        "owner_gate_note": "Step 1 accept_toc stays strictly manual (PENDING, auto_signed: false).",
    })

    if not dry_run:
        readiness_text = json.dumps(readiness_payload, ensure_ascii=False, indent=2) + "\n"
        readiness_dashes = _count_forbidden_dashes(readiness_text)
        if readiness_dashes["u2013"] > 0 or readiness_dashes["u2014"] > 0:
            readiness_text = readiness_text.replace("\u2013", "-").replace("\u2014", "-")
        readiness_path.write_text(readiness_text, encoding="utf-8")

    ok = (skeleton_data is not None or toc_data is not None) and c1_06_compliant
    return {
        "ok": ok,
        "subject": subject,
        "step1_subject_dir": str(subject_dir),
        "dry_run": dry_run,
        "c1_06_stamped": c1_06_stamped,
        "total_skeleton_nodes": total_skeleton_nodes,
        "c1_06_compliant": c1_06_compliant,
        "promoted_quarantined": promoted_quarantined,
        "unread_blockers": unread_blockers,
        "zero_dashes_compliant": zero_dashes_compliant,
        "backups_written": backups_written,
        "readiness_report_path": str(readiness_path) if not dry_run else None,
        "owner_gate_status": "PENDING",
        "auto_signed": False,
    }


def _resolve_subject_step1_dir(repo_root: Path, subject: str) -> Optional[Path]:
    subj = str(subject or "").strip().lower()
    if not subj:
        return None
    candidates = [
        repo_root / "paper new nov" / "runtime" / "step1" / subj,
        repo_root / "work" / "subjects" / subj / "reports" / "step1",
        repo_root / "work" / "subjects" / subj / "step1",
    ]
    for cand in candidates:
        if cand.is_dir():
            return cand
    return None


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Repair Step 1 skeleton kinds (C1-06), quarantine promoted body headings, and emit pre-owner readiness report."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--subject", help="Subject name (e.g. economy, polity) to resolve under repo_root.")
    group.add_argument("--step1-dir", help="Explicit path to a subject Step 1 artifact directory.")
    parser.add_argument(
        "--repo-root",
        default=str(Path(__file__).resolve().parents[2]),
        help="Repository root used with --subject (default: inferred from script location).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Analyze and report repairs without modifying files or writing backups.",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.step1_dir:
        target_dir = Path(args.step1_dir)
    else:
        resolved = _resolve_subject_step1_dir(Path(args.repo_root), args.subject)
        if resolved is None:
            err = {
                "ok": False,
                "error": f"Could not locate Step 1 directory for subject '{args.subject}' under '{args.repo_root}'.",
                "owner_gate_status": "PENDING",
                "auto_signed": False,
            }
            print(json.dumps(err, ensure_ascii=False, indent=2))
            return 1
        target_dir = resolved

    if not target_dir.is_dir():
        err = {
            "ok": False,
            "error": f"Step 1 directory does not exist: {target_dir}",
            "owner_gate_status": "PENDING",
            "auto_signed": False,
        }
        print(json.dumps(err, ensure_ascii=False, indent=2))
        return 1

    summary = repair_subject_step1_artifacts(target_dir, dry_run=args.dry_run)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())

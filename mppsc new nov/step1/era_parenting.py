"""
step1/era_parenting.py: deterministic era re-parenting pass for the Step 1
Modern History skeleton (Owner-flagged TOC defects, mail 7ad38af2).

The published skeleton (work/step1-artifacts/avd/skeleton.json, 218 nodes)
carries level-1 era parents with year ranges and level-2 chapter children.
Several children sit under an era that does not match their own content:
for example a 1907 topic under the 1757-1818 Bengal conquest era, or the
Judicature Act of 1781 under the GOI Act 1935 era.

This module re-attaches those children to the correct era parent using two
deterministic signals only:
1. An explicit Owner-decision map for the flagged nodes (mail 7ad38af2).
2. A year-range overlap check: a child whose title carries a year inside a
   parent era range but outside its current parent era range is a
   mis-parent candidate.

Every move is recorded in a parenting_report with node, old parent, new
parent, and reason. Nothing is invented: no titles are rewritten and no
facts are added. The skeleton stays acceptance_status = PENDING_M4_REVIEW.

Deterministic, stdlib-only. Zero U+2013 and U+2014 characters.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SCHEMA_VERSION = "step1.era_parenting.v1"
YEAR_RE = re.compile(r"(1[5-9]\d{2}|20\d{2})")
ERA_RANGE_RE = re.compile(r"\((\d{4})\s*-\s*(\d{4})\)")

# Owner decisions from mail 7ad38af2 (Chief2 to deepai-legion, 2026-12-06):
# exact child title fragment -> target era parent title fragment.
OWNER_DECISIONS: List[Tuple[str, str]] = [
    ("4. An Evaluation of the Early Nationalists",
     "Birth of Indian Nationalism & the Moderate Phase"),
    ("The Partition of Bengal",
     "Militant Nationalism, Swadeshi Movement & Morley-Minto"),
    ("The Surat Split",
     "Militant Nationalism, Swadeshi Movement & Morley-Minto"),
    ("Quit India Movement,Demand for Pakistan,and the INA",
     "World War II, Cripps Mission, Quit India 1942 & Parallel Governments"),
    ("Making of the Constitution for India",
     "Post-War Transfers, Cabinet Mission, Partition, Independence & Integration"),
    ("2. The Judicature Act of 1781",
     "Evolution of Indian Press, Education, Civil Services & Judiciary"),
    ("4. Charter act of 1793",
     "Evolution of Indian Press, Education, Civil Services & Judiciary"),
    ("5. Charter Act of 1813",
     "Evolution of Indian Press, Education, Civil Services & Judiciary"),
    ("6. Charter act of 1833",
     "Evolution of Indian Press, Education, Civil Services & Judiciary"),
]


def _now() -> str:
    return datetime.now(tz=timezone.utc).isoformat().replace("+00:00", "Z")


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip().lower()


def _years_in(text: str) -> List[int]:
    return [int(m) for m in YEAR_RE.findall(str(text or ""))]


def era_range(node: Dict[str, Any]) -> Optional[Tuple[int, int]]:
    match = ERA_RANGE_RE.search(str(node.get("title") or ""))
    if not match:
        return None
    return int(match.group(1)), int(match.group(2))


def find_parent(nodes: List[Dict[str, Any]], title_fragment: str) -> Optional[Dict[str, Any]]:
    frag = _norm(title_fragment)
    for node in nodes:
        if node.get("level") == 1 and frag in _norm(node.get("title")):
            return node
    return None


def _child_years(node: Dict[str, Any]) -> List[int]:
    years = _years_in(node.get("title"))
    for src in node.get("source_map") or []:
        years.extend(_years_in(src.get("section_title", "")))
    return years


def year_misparent(node: Dict[str, Any], nodes_by_id: Dict[str, Any]) -> bool:
    """True when the child's own years sit outside its current parent era but
    inside some other era parent's range."""
    parent = nodes_by_id.get(node.get("parent_id"))
    if parent is None or parent.get("level") != 1:
        return False
    parent_range = era_range(parent)
    child_years = _child_years(node)
    if not child_years or parent_range is None:
        return False
    inside_current = any(parent_range[0] <= y <= parent_range[1] for y in child_years)
    if inside_current:
        return False
    return True


def _renumber(children: List[Dict[str, Any]]) -> None:
    for index, child in enumerate(sorted(children, key=lambda c: c.get("order", 0)), start=1):
        child["order"] = index


def reparent(skeleton: Dict[str, Any]) -> Dict[str, Any]:
    """Apply Owner decisions plus year-overlap candidates in place and return
    a report. Caller decides whether to persist."""
    nodes = skeleton.get("nodes") or []
    nodes_by_id = {n.get("id"): n for n in nodes}
    children_of: Dict[Optional[str], List[Dict[str, Any]]] = {}
    for node in nodes:
        children_of.setdefault(node.get("parent_id"), []).append(node)

    moves: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []

    # Pass 1: explicit Owner decisions.
    for child_frag, parent_frag in OWNER_DECISIONS:
        child = next((n for n in nodes
                      if n.get("level") == 2 and _norm(child_frag) in _norm(n.get("title"))), None)
        parent = find_parent(nodes, parent_frag)
        if child is None or parent is None:
            skipped.append({"child": child_frag, "reason": "child or parent not found"})
            continue
        old_parent_id = child.get("parent_id")
        if old_parent_id == parent.get("id"):
            continue
        children_of.get(old_parent_id, []).remove(child)
        child["parent_id"] = parent.get("id")
        children_of.setdefault(parent.get("id"), []).append(child)
        moves.append({
            "node": child.get("title"),
            "old_parent": (nodes_by_id.get(old_parent_id) or {}).get("title"),
            "new_parent": parent.get("title"),
            "reason": "Owner decision (mail 7ad38af2)",
        })

    # Pass 2: year-overlap candidates. REPORT ONLY: no move happens without an
    # explicit Owner decision, so these stay in the report for review.
    decided_ids = {m["node"] for m in moves}
    review_only: List[Dict[str, Any]] = []
    for node in nodes:
        if node.get("level") != 2 or node.get("title") in decided_ids:
            continue
        if year_misparent(node, nodes_by_id):
            parent_range = era_range(nodes_by_id.get(node.get("parent_id")) or {})
            child_years = _child_years(node)
            outside = [y for y in child_years
                       if parent_range is None or not (parent_range[0] <= y <= parent_range[1])]
            target = None
            for candidate in nodes:
                if candidate.get("level") != 1 or candidate.get("id") == node.get("parent_id"):
                    continue
                rng = era_range(candidate)
                if rng and any(rng[0] <= y <= rng[1] for y in outside):
                    target = candidate
                    break
            review_only.append({
                "node": node.get("title"),
                "old_parent": (nodes_by_id.get(node.get("parent_id")) or {}).get("title"),
                "suggested_parent": (target or {}).get("title") if target else None,
                "reason": "year overlap outside parent era %s, child years %s" % (parent_range, sorted(set(outside))),
            })

    # Renumber orders within every touched parent.
    touched = {m.get("new_parent") for m in moves if m.get("new_parent")}
    for node in nodes:
        if node.get("level") == 1 and node.get("title") in touched:
            _renumber(children_of.get(node.get("id"), []))
    for move in moves:
        old = move.get("old_parent")
        if old:
            parent = find_parent(nodes, old)
            if parent:
                _renumber(children_of.get(parent.get("id"), []))

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": _now(),
        "moves": moves,
        "review_only": review_only,
        "skipped": skipped,
        "moves_applied": len([m for m in moves if m.get("new_parent")]),
    }


def apply_to_file(skeleton_path: Path, report_path: Path) -> Dict[str, Any]:
    skeleton = json.loads(skeleton_path.read_text(encoding="utf-8"))
    report = reparent(skeleton)
    skeleton_path.write_text(json.dumps(skeleton, ensure_ascii=False, indent=2), encoding="utf-8")
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report

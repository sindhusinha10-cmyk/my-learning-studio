#!/usr/bin/env python3
"""Validate the English SpecKit story ledger and companion TSV boards.

The checker is deliberately small and evidence oriented. It proves that every
story has an owner, measurable acceptance criteria, a negative test, an
executable test command and resolvable dependencies. It does not prove that a
station is accurate or accepted. Human source proof remains an Auditor duty.

Usage:
    python3 language/english/work/speckit_ledger_check.py
    python3 language/english/work/speckit_ledger_check.py --selftest
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Tuple

HERE = Path(__file__).resolve().parent
ENGLISH_ROOT = HERE.parent
DEFAULT_STORIES = ENGLISH_ROOT / "speckit" / "USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv"
DEFAULT_BOARD = HERE / "COMPLETION-BOARD-01.tsv"
DEFAULT_CROSSWALK = HERE / "COVERAGE-CROSSWALK-01.tsv"

STORY_HEADERS = [
    "story_id",
    "level",
    "lane",
    "owner",
    "scope",
    "persona",
    "user_story",
    "benefit",
    "acceptance_criteria",
    "negative_test",
    "test_command",
    "dependencies",
    "dev_status",
    "auditor_status",
    "notes",
]

BOARD_HEADERS = [
    "work_id",
    "lane",
    "owner",
    "scope",
    "depends_on",
    "primary_files",
    "exit_gate",
    "implementor_status",
    "auditor_status",
    "notes",
]

CROSSWALK_HEADERS = [
    "crosswalk_id",
    "operating_unit",
    "teaching_gear",
    "proposed_home",
    "assessment_home",
    "sc_gupta_locator",
    "second_source_locator",
    "question_form_locator",
    "official_mppsc_evidence",
    "proposed_disposition",
    "auditor_disposition",
    "status",
    "notes",
]

STORY_ID = re.compile(r"^EUS-\d{3}$")
CROSSWALK_ID = re.compile(r"^ENG-X\d{2}$")

OWNERS = {"CLINE_A", "CLINE_B", "CLINE_A_AND_B", "AUDITOR_2"}
STORY_LANES = {
    "CONTROL",
    "SOURCE",
    "OFFICIAL",
    "VISUAL",
    "PRODUCTION",
    "ASSESSMENT",
    "AUDIT",
}
DEV_STATUSES = {
    "NOT_STARTED",
    "READY",
    "IN_PROGRESS",
    "DEV_DONE",
    "BLOCKED",
    "ISSUED",
    "WAITING_SOURCE_GATE",
    "WAITING_OFFICIAL_GATE",
}
AUDITOR_STATUSES = {
    "PENDING",
    "PASS",
    "PATCH_REQUIRED",
    "ACCEPTED",
    "NOT_APPLICABLE",
    "WAITING_RETURN",
}
CROSSWALK_STATUSES = {
    "PENDING_CLINE_EVIDENCE",
    "EVIDENCE_SUBMITTED",
    "AUDITOR_REVIEW",
    "DISPOSITION_APPROVED",
    "BLOCKED_NAMED_GAP",
}


def read_tsv(path: Path) -> Tuple[List[str], List[Dict[str, str]], List[str]]:
    errors: List[str] = []
    if not path.exists():
        return [], [], [f"missing file: {path}"]
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        headers = reader.fieldnames or []
        rows: List[Dict[str, str]] = []
        for line_no, row in enumerate(reader, start=2):
            if None in row:
                errors.append(f"{path.name}:{line_no}: row has more fields than the header")
            clean: Dict[str, str] = {}
            for key in headers:
                value = row.get(key)
                clean[key] = "" if value is None else value.strip()
            rows.append(clean)
    return headers, rows, errors


def require_headers(name: str, actual: Sequence[str], expected: Sequence[str]) -> List[str]:
    if list(actual) != list(expected):
        return [f"{name}: header mismatch; expected {list(expected)}; found {list(actual)}"]
    return []


def split_list(value: str) -> List[str]:
    if not value or value == "NONE":
        return []
    return [part.strip() for part in value.split(";") if part.strip()]


def find_cycles(graph: Dict[str, List[str]]) -> List[str]:
    errors: List[str] = []
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str, trail: List[str]) -> None:
        if node in visited:
            return
        if node in visiting:
            cycle = trail[trail.index(node) :] + [node]
            errors.append("dependency cycle: " + " -> ".join(cycle))
            return
        visiting.add(node)
        for dep in graph.get(node, []):
            if dep in graph:
                visit(dep, trail + [node])
        visiting.remove(node)
        visited.add(node)

    for item in graph:
        visit(item, [])
    return errors


def check_stories(path: Path) -> Tuple[int, List[str]]:
    headers, rows, errors = read_tsv(path)
    errors.extend(require_headers(path.name, headers, STORY_HEADERS))
    if errors:
        return len(rows), errors

    ids = [row["story_id"] for row in rows]
    seen: set[str] = set()
    graph: Dict[str, List[str]] = {}

    for index, row in enumerate(rows, start=2):
        sid = row["story_id"]
        where = f"{path.name}:{index}:{sid or 'blank id'}"
        if not STORY_ID.match(sid):
            errors.append(f"{where}: story_id must match EUS-NNN")
        if sid in seen:
            errors.append(f"{where}: duplicate story_id")
        seen.add(sid)

        if row["lane"] not in STORY_LANES:
            errors.append(f"{where}: unknown lane {row['lane']}")
        if row["owner"] not in OWNERS:
            errors.append(f"{where}: unknown owner {row['owner']}")
        if not row["scope"]:
            errors.append(f"{where}: scope is blank")
        if not row["persona"]:
            errors.append(f"{where}: persona is blank")
        if not row["user_story"].startswith("As "):
            errors.append(f"{where}: user_story must start with 'As '")
        if len(row["user_story"].split()) < 10:
            errors.append(f"{where}: user_story is too short to carry a testable outcome")
        if not row["benefit"]:
            errors.append(f"{where}: benefit is blank")
        criteria = split_list(row["acceptance_criteria"])
        if len(criteria) < 3:
            errors.append(f"{where}: at least three acceptance criteria are required")
        if not row["negative_test"]:
            errors.append(f"{where}: negative_test is blank")
        if "python3" not in row["test_command"]:
            errors.append(f"{where}: test_command must name an executable python3 command")
        if row["dev_status"] not in DEV_STATUSES:
            errors.append(f"{where}: unknown dev_status {row['dev_status']}")
        if row["auditor_status"] not in AUDITOR_STATUSES:
            errors.append(f"{where}: unknown auditor_status {row['auditor_status']}")
        if "\u2014" in " ".join(row.values()) or "\u2013" in " ".join(row.values()):
            errors.append(f"{where}: forbidden em dash or en dash")

        deps = split_list(row["dependencies"])
        for dep in deps:
            if dep != "NONE" and not STORY_ID.match(dep):
                errors.append(f"{where}: dependency is not a story id: {dep}")
            if dep == sid:
                errors.append(f"{where}: story depends on itself")
        graph[sid] = [dep for dep in deps if STORY_ID.match(dep)]

    known = set(ids)
    for sid, deps in graph.items():
        for dep in deps:
            if dep not in known:
                errors.append(f"{path.name}:{sid}: unknown dependency {dep}")
    errors.extend(find_cycles(graph))
    return len(rows), errors


def check_board(path: Path) -> Tuple[int, List[str]]:
    headers, rows, errors = read_tsv(path)
    errors.extend(require_headers(path.name, headers, BOARD_HEADERS))
    if errors:
        return len(rows), errors
    seen: set[str] = set()
    for index, row in enumerate(rows, start=2):
        wid = row["work_id"]
        where = f"{path.name}:{index}:{wid or 'blank id'}"
        if not wid:
            errors.append(f"{where}: work_id is blank")
        if wid in seen:
            errors.append(f"{where}: duplicate work_id")
        seen.add(wid)
        if row["owner"] not in OWNERS:
            errors.append(f"{where}: unknown owner {row['owner']}")
        for field in ("lane", "scope", "depends_on", "primary_files", "exit_gate"):
            if not row[field]:
                errors.append(f"{where}: {field} is blank")
        if "\u2014" in " ".join(row.values()) or "\u2013" in " ".join(row.values()):
            errors.append(f"{where}: forbidden em dash or en dash")
    return len(rows), errors


def check_crosswalk(path: Path) -> Tuple[int, List[str]]:
    headers, rows, errors = read_tsv(path)
    errors.extend(require_headers(path.name, headers, CROSSWALK_HEADERS))
    if errors:
        return len(rows), errors
    seen: set[str] = set()
    for index, row in enumerate(rows, start=2):
        wid = row["crosswalk_id"]
        where = f"{path.name}:{index}:{wid or 'blank id'}"
        if not CROSSWALK_ID.match(wid):
            errors.append(f"{where}: crosswalk_id must match ENG-XNN")
        if wid in seen:
            errors.append(f"{where}: duplicate crosswalk_id")
        seen.add(wid)
        if row["status"] not in CROSSWALK_STATUSES:
            errors.append(f"{where}: unknown status {row['status']}")
        for field in ("operating_unit", "teaching_gear", "proposed_home", "assessment_home"):
            if not row[field]:
                errors.append(f"{where}: {field} is blank")
        if "\u2014" in " ".join(row.values()) or "\u2013" in " ".join(row.values()):
            errors.append(f"{where}: forbidden em dash or en dash")
    return len(rows), errors


def write_tsv(path: Path, headers: Sequence[str], rows: Iterable[Dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(headers), delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in headers})


def selftest() -> int:
    import tempfile

    good = {
        "story_id": "EUS-001",
        "level": "EPIC",
        "lane": "CONTROL",
        "owner": "AUDITOR_2",
        "scope": "programme",
        "persona": "Auditor",
        "user_story": "As an auditor, I can validate the complete story ledger before implementation begins.",
        "benefit": "No ownerless or untestable story enters production.",
        "acceptance_criteria": "IDs are unique; every story has an owner; every dependency resolves",
        "negative_test": "Duplicate one ID in a fixture and require a non zero exit.",
        "test_command": "python3 language/english/work/speckit_ledger_check.py --selftest",
        "dependencies": "NONE",
        "dev_status": "ISSUED",
        "auditor_status": "PENDING",
        "notes": "Control fixture.",
    }
    failures: List[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        story_path = root / "stories.tsv"
        write_tsv(story_path, STORY_HEADERS, [good])
        _count, errors = check_stories(story_path)
        if errors:
            failures.append("clean story fixture failed: " + "; ".join(errors))

        duplicate = dict(good)
        write_tsv(story_path, STORY_HEADERS, [good, duplicate])
        _count, errors = check_stories(story_path)
        if not any("duplicate story_id" in item for item in errors):
            failures.append("duplicate story seed was not caught")

        weak = dict(good)
        weak["story_id"] = "EUS-002"
        weak["acceptance_criteria"] = "Only one criterion"
        weak["dependencies"] = "EUS-999"
        write_tsv(story_path, STORY_HEADERS, [good, weak])
        _count, errors = check_stories(story_path)
        joined = "; ".join(errors)
        if "at least three acceptance criteria" not in joined:
            failures.append("weak acceptance criteria seed was not caught")
        if "unknown dependency" not in joined:
            failures.append("unknown dependency seed was not caught")

    if failures:
        for failure in failures:
            print(f"SELFTEST FAILURE: {failure}")
        return 1
    print("SELFTEST PASS: clean story fixture passed and seeded defects were caught")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate English SpecKit TSV ledgers")
    parser.add_argument("--stories", type=Path, default=DEFAULT_STORIES)
    parser.add_argument("--board", type=Path, default=DEFAULT_BOARD)
    parser.add_argument("--crosswalk", type=Path, default=DEFAULT_CROSSWALK)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)

    if args.selftest:
        return selftest()

    all_errors: List[str] = []
    story_count, errors = check_stories(args.stories)
    all_errors.extend(errors)
    board_count, errors = check_board(args.board)
    all_errors.extend(errors)
    crosswalk_count, errors = check_crosswalk(args.crosswalk)
    all_errors.extend(errors)

    print(f"stories={story_count} board_rows={board_count} crosswalk_rows={crosswalk_count}")
    if all_errors:
        for error in all_errors:
            print(f"FAIL: {error}")
        print(f"speckit_ledger_check.py: {len(all_errors)} finding(s)")
        return 1
    print("speckit_ledger_check.py: 0 finding(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

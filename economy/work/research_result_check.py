#!/usr/bin/env python3
"""Validate and optionally split numbered Economy research results.

A valid result is not accepted evidence. This checker only proves that the
Markdown return can be routed safely: the RR identity is known, all nine
required sections are present and nonempty, station and subtopic IDs are
well formed, and evidence table rows either resolve to a teaching home or
use an explicit whole book scope marker.

Combined returns are split only when --split-to is supplied. Existing
files are not overwritten unless --force is supplied.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Sequence


REQUIRED_SECTIONS = [
    "Result summary",
    "Evidence rows",
    "Calculations and derivations",
    "Current and dated changes",
    "Fact check and candidate myths",
    "Visual and representation implications",
    "Examination implications",
    "Conflicts and unresolved items",
    "GAPS",
]

EXPECTED_REGISTER_HEADERS = [
    "request_id", "title", "request_file", "expected_result_file",
    "scope_ids", "suggested_owner", "priority", "dependencies",
    "request_status", "result_status", "ingestion_status",
    "auditor_status", "notes",
]

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
REQUEST_HEADING_RE = re.compile(r"^(RR-\d{2})\b")
REQUEST_ID_RE = re.compile(r"\bRR-\d{2}\b")
STATION_TOKEN_RE = re.compile(r"\bE(\d{2})-S(\d)\b")
SUBTOPIC_TOKEN_RE = re.compile(r"\bE(\d{2})-S(\d)\.(\d)\b")
GLOBAL_SCOPE_RE = re.compile(
    r"\b(?:ALL_DISPLAYS|ALL_156_STATIONS|ALL_624_SUBTOPICS|WHOLE_BOOK|"
    r"all displays|all 156 stations|all 624 subtopics|whole book)\b",
    re.IGNORECASE,
)


@dataclass
class Finding:
    severity: str
    code: str
    request_id: str
    message: str


@dataclass
class ResultBlock:
    request_id: str
    heading_line: int
    lines: list[str] = field(default_factory=list)

    @property
    def text(self) -> str:
        return "\n".join(self.lines).strip() + "\n"


@dataclass
class FileReport:
    path: str
    request_ids: list[str]
    findings: list[Finding]

    @property
    def errors(self) -> int:
        return sum(finding.severity == "ERROR" for finding in self.findings)

    @property
    def warnings(self) -> int:
        return sum(finding.severity == "WARNING" for finding in self.findings)

    def to_dict(self) -> dict:
        return {
            "path": self.path,
            "request_ids": self.request_ids,
            "errors": self.errors,
            "warnings": self.warnings,
            "findings": [
                {
                    "severity": finding.severity,
                    "code": finding.code,
                    "request_id": finding.request_id,
                    "message": finding.message,
                }
                for finding in self.findings
            ],
        }


def load_register(path: Path) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames != EXPECTED_REGISTER_HEADERS:
            raise ValueError("research register headers do not match the frozen schema")
        return {row["request_id"]: dict(row) for row in reader}


def _infer_request_id_from_name(path: Path) -> str:
    match = REQUEST_ID_RE.search(path.name)
    return match.group(0) if match else ""


def split_result_blocks(text: str, fallback_request_id: str = "") -> list[ResultBlock]:
    lines = text.splitlines()
    starts: list[tuple[int, str]] = []
    for index, line in enumerate(lines):
        heading = HEADING_RE.match(line)
        if not heading:
            continue
        request = REQUEST_HEADING_RE.match(heading.group(2).strip())
        if request:
            starts.append((index, request.group(1)))

    if not starts:
        if fallback_request_id:
            return [ResultBlock(fallback_request_id, 1, lines)]
        return []

    blocks: list[ResultBlock] = []
    for position, (start, request_id) in enumerate(starts):
        end = starts[position + 1][0] if position + 1 < len(starts) else len(lines)
        blocks.append(ResultBlock(request_id, start + 1, lines[start:end]))
    return blocks


def parse_sections(block: ResultBlock) -> dict[str, str]:
    sections: dict[str, list[str]] = {}
    current: str | None = None
    required_by_lower = {section.lower(): section for section in REQUIRED_SECTIONS}
    for line in block.lines:
        heading = HEADING_RE.match(line)
        if heading:
            title = heading.group(2).strip()
            canonical = required_by_lower.get(title.lower())
            if canonical:
                current = canonical
                sections.setdefault(current, [])
                continue
            if REQUEST_HEADING_RE.match(title):
                current = None
                continue
        if current:
            sections[current].append(line)
    return {name: "\n".join(body).strip() for name, body in sections.items()}


def _table_rows(markdown: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for raw_line in markdown.splitlines():
        line = raw_line.strip()
        if not line.startswith("|") or not line.endswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        rows.append(cells)
    return rows


def _evidence_data_rows(section: str) -> list[list[str]]:
    rows = _table_rows(section)
    if not rows:
        return []
    header_index = None
    for index, row in enumerate(rows):
        joined = " ".join(row).lower()
        if "claim" in joined or "data object" in joined or "station" in joined:
            header_index = index
            break
    data = rows[header_index + 1 :] if header_index is not None else rows[1:]
    return [row for row in data if any(cell for cell in row)]


def _validate_ids(block_text: str, request_id: str, findings: list[Finding]) -> None:
    for token, display_raw, station_raw in (
        (m.group(0), m.group(1), m.group(2)) for m in STATION_TOKEN_RE.finditer(block_text)
    ):
        display = int(display_raw)
        station = int(station_raw)
        if not (1 <= display <= 26 and 1 <= station <= 6):
            findings.append(
                Finding(
                    "ERROR",
                    "INVALID_STATION_ID",
                    request_id,
                    f"station ID does not exist in the 156 station spine: {token}",
                )
            )
    for match in SUBTOPIC_TOKEN_RE.finditer(block_text):
        display = int(match.group(1))
        station = int(match.group(2))
        subtopic = int(match.group(3))
        if not (1 <= display <= 26 and 1 <= station <= 6 and 1 <= subtopic <= 4):
            findings.append(
                Finding(
                    "ERROR",
                    "INVALID_SUBTOPIC_ID",
                    request_id,
                    f"subtopic ID does not exist in the 624 subtopic spine: {match.group(0)}",
                )
            )


def validate_file(
    path: Path,
    register: dict[str, dict[str, str]],
) -> tuple[FileReport, list[ResultBlock]]:
    text = path.read_text(encoding="utf-8")
    inferred = _infer_request_id_from_name(path)
    blocks = split_result_blocks(text, inferred)
    findings: list[Finding] = []
    request_ids = [block.request_id for block in blocks]

    if not blocks:
        findings.append(
            Finding(
                "ERROR",
                "REQUEST_ID_NOT_FOUND",
                "",
                "no RR heading and no RR number in the file name",
            )
        )
        return FileReport(str(path), [], findings), []

    duplicates = sorted({item for item in request_ids if request_ids.count(item) > 1})
    for request_id in duplicates:
        findings.append(
            Finding(
                "ERROR",
                "DUPLICATE_REQUEST_BLOCK",
                request_id,
                "the file contains more than one result block for this request",
            )
        )

    is_combined = len(blocks) > 1 or "COMBINED" in path.name.upper()
    for block in blocks:
        request_id = block.request_id
        register_row = register.get(request_id)
        if not register_row:
            findings.append(
                Finding(
                    "ERROR",
                    "UNKNOWN_REQUEST_ID",
                    request_id,
                    "request ID is not present in RESEARCH-REGISTER-01.tsv",
                )
            )
            continue

        expected_name = Path(register_row["expected_result_file"]).name
        if not is_combined and path.name != expected_name:
            findings.append(
                Finding(
                    "WARNING",
                    "RESULT_FILENAME_DIFFERS",
                    request_id,
                    f"expected result file name is {expected_name}",
                )
            )

        sections = parse_sections(block)
        for section in REQUIRED_SECTIONS:
            if section not in sections:
                findings.append(
                    Finding(
                        "ERROR",
                        "MISSING_SECTION",
                        request_id,
                        f"missing required section: {section}",
                    )
                )
            elif not sections[section].strip():
                findings.append(
                    Finding(
                        "ERROR",
                        "EMPTY_SECTION",
                        request_id,
                        f"required section is empty: {section}",
                    )
                )

        _validate_ids(block.text, request_id, findings)

        evidence = sections.get("Evidence rows", "")
        evidence_rows = _evidence_data_rows(evidence)
        if not evidence_rows and "no evidence rows" not in evidence.lower():
            findings.append(
                Finding(
                    "WARNING",
                    "NO_EVIDENCE_TABLE_ROWS",
                    request_id,
                    "Evidence rows has no markdown data rows and does not state that no evidence rows were found",
                )
            )
        for row_number, row in enumerate(evidence_rows, start=1):
            joined = " | ".join(row)
            if not (
                STATION_TOKEN_RE.search(joined)
                or SUBTOPIC_TOKEN_RE.search(joined)
                or GLOBAL_SCOPE_RE.search(joined)
            ):
                findings.append(
                    Finding(
                        "ERROR",
                        "UNMAPPED_EVIDENCE_ROW",
                        request_id,
                        f"evidence table row {row_number} has no station, subtopic or explicit whole book home",
                    )
                )

    return FileReport(str(path), request_ids, findings), blocks


def write_split_blocks(
    blocks: Sequence[ResultBlock],
    register: dict[str, dict[str, str]],
    destination: Path,
    source_name: str,
    force: bool = False,
) -> list[Path]:
    destination.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for block in blocks:
        row = register.get(block.request_id)
        if not row:
            continue
        output = destination / Path(row["expected_result_file"]).name
        if output.exists() and not force:
            raise FileExistsError(f"refusing to overwrite existing result file: {output}")
        lines = list(block.lines)
        if lines and HEADING_RE.match(lines[0]):
            lines[0] = f"# {block.request_id} Research Result"
        else:
            lines.insert(0, f"# {block.request_id} Research Result")
        body = "\n".join(lines).rstrip() + "\n"
        body += f"\n<!-- Split from combined research return: {source_name} -->\n"
        output.write_text(body, encoding="utf-8")
        written.append(output)
    return written


def main(argv: Sequence[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", nargs="+", type=Path)
    parser.add_argument(
        "--register",
        type=Path,
        default=default_root / "economy/research/RESEARCH-REGISTER-01.tsv",
    )
    parser.add_argument("--split-to", type=Path)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    try:
        register = load_register(args.register.resolve())
    except (OSError, ValueError) as exc:
        print(f"RESEARCH CHECK ERROR: {exc}", file=sys.stderr)
        return 2

    reports: list[FileReport] = []
    split_outputs: list[str] = []
    try:
        for result_path in args.results:
            report, blocks = validate_file(result_path.resolve(), register)
            reports.append(report)
            if args.split_to and blocks:
                written = write_split_blocks(
                    blocks,
                    register,
                    args.split_to.resolve(),
                    result_path.name,
                    force=args.force,
                )
                split_outputs.extend(str(path) for path in written)
    except (OSError, UnicodeError) as exc:
        print(f"RESEARCH CHECK ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json_output:
        print(
            json.dumps(
                {
                    "files": [report.to_dict() for report in reports],
                    "split_outputs": split_outputs,
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        for report in reports:
            print(
                f"{report.path}: requests={','.join(report.request_ids) or 'NONE'} "
                f"errors={report.errors} warnings={report.warnings}"
            )
            for finding in report.findings:
                request = finding.request_id or "NO_REQUEST"
                print(f"  {finding.severity} {finding.code} {request}: {finding.message}")
        for output in split_outputs:
            print(f"SPLIT WROTE: {output}")

    return 1 if any(report.errors for report in reports) else 0


if __name__ == "__main__":
    raise SystemExit(main())

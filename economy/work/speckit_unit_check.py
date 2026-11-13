#!/usr/bin/env python3
"""Scoped strict checker for Volume 4 Economy SpecKit units.

Design mode proves that a unit package is complete and internally
traceable. Implementation mode is intentionally strict at unit scope:
it fails while the unit evidence, ledger state or reader output is
absent. The global Economy audit remains the regression harness and
the final freeze gate.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Iterable

try:
    from number_census import census_html, load_number_ledger
except ImportError:  # pragma: no cover
    census_html = None
    load_number_ledger = None

UNIT_HEADERS = [
    "unit_id", "unit_title", "unit_class", "gsd_phase", "display_no",
    "station_scope", "owner_lane", "dependencies", "parallel_safe_with",
    "unit_file", "input_files", "output_files", "product_story_ids",
    "unit_story_ids", "research_request_ids", "positive_test_command",
    "negative_fixture", "human_proof", "exit_gate", "dev_status",
    "auditor_status", "notes",
]

UNIT_STORY_HEADERS = [
    "unit_story_id", "unit_id", "display_no", "station_scope", "persona",
    "user_story", "benefit", "acceptance_criteria", "implementation_tasks",
    "test_command", "negative_test", "human_proof", "dependencies",
    "dev_status", "auditor_status", "notes",
]

PRODUCT_STORY_HEADERS = [
    "story_id", "level", "display_no", "station_id", "scope", "persona",
    "user_story", "benefit", "acceptance_criteria", "negative_test",
    "test_command", "dependencies", "dev_status", "auditor_status",
    "notes",
]

# Mediation ruling, Book Only Update 03: 18 is the controlled source shelf.
EXPECTED_RESOURCE_ROWS = 18

# Architecture 06 Amendment 03 ratified homes for the first two displays.
CANONICAL_CHAPTER_HOMES = {
    "01": "economy/book/src/01-national-income-aggregates.html",
    "02": "economy/book/src/02-price-indices-and-macro-stability.html",
}

OFFICIAL_EXAM_AUTHORITIES = {
    "UPSC": {"upsc", "union public service commission"},
    "MPPSC": {"mppsc", "madhya pradesh public service commission"},
}

OFFICIAL_EXAM_DOMAINS = {
    "UPSC": {"upsc.gov.in", "upsconline.nic.in"},
    "MPPSC": {"mppsc.mp.gov.in"},
}

COACHING_EXAM_MARKERS = (
    "coaching",
    "z-library",
    "mrunal",
    "distilled ias",
    "pattern_reference_only",
    "solved_papers",
    "pyq_notes",
)

REQUIRED_HEADINGS = [
    "## 1. Purpose",
    "## 2. Scope and IDs",
    "## 3. Inputs",
    "## 4. Outputs",
    "## 5. Kilo user stories",
    "## 6. Implementation tasks",
    "## 7. Acceptance criteria",
    "## 8. Test, rework and retest loop",
    "## 9. Negative fixtures",
    "## 10. Human proof",
    "## 11. Doubt escalation",
    "## 12. Return report",
]


def load_tsv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return list(reader.fieldnames or []), list(reader)


def split_ids(value: str | None) -> list[str]:
    return [
        item.strip()
        for item in re.split(r"[;,\s]+", value or "")
        if item.strip()
    ]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def repo_path(root: Path, value: str | None) -> Path:
    """Resolve a ledger path written with POSIX or Windows separators."""
    cleaned = (value or "").strip().replace("\\", "/")
    if not cleaned:
        return root / "__missing_path__"
    candidate = Path(cleaned)
    return candidate if candidate.is_absolute() else root / candidate


def parse_date(value: str | None) -> date | None:
    try:
        return date.fromisoformat((value or "").strip())
    except ValueError:
        return None


def exam_document_kind(row: dict[str, str]) -> str:
    document_type = (row.get("document_type") or "").strip().lower()
    if "syllabus" in document_type:
        return "syllabus"
    if "notification" in document_type or "advertisement" in document_type:
        return "notification"
    if "key" in document_type:
        return "key"
    if "paper" in document_type:
        return "paper"
    return "other"


def official_exam_row_issues(root: Path, row: dict[str, str]) -> list[str]:
    issues: list[str] = []
    track = (row.get("exam_track") or "").strip().upper()
    if track not in OFFICIAL_EXAM_AUTHORITIES:
        issues.append("exam track is not UPSC or MPPSC")
        return issues
    authority = " ".join(
        re.findall(r"[a-z]+", (row.get("issuing_authority") or "").lower())
    )
    authority_tokens = set(authority.split())
    authority_allowed = any(
        allowed in authority_tokens
        if " " not in allowed
        else allowed in authority
        for allowed in OFFICIAL_EXAM_AUTHORITIES[track]
    )
    if not authority_allowed:
        issues.append("issuing authority is not the official commission")
    combined = " ".join(
        (row.get(field) or "")
        for field in [
            "document_type", "paper_or_notification", "title",
            "issuing_authority", "syllabus_or_pattern_status", "notes",
        ]
    ).lower()
    if any(marker in combined for marker in COACHING_EXAM_MARKERS):
        issues.append("coaching or pattern reference material cannot count as official")
    locator = (row.get("official_locator") or "").strip().lower()
    if not any(domain in locator for domain in OFFICIAL_EXAM_DOMAINS[track]):
        issues.append("official locator is absent or is not on the commission domain")
    deposited = (row.get("deposited_file_path") or "").strip()
    if not deposited:
        issues.append("deposited file path is absent")
    else:
        path = repo_path(root, deposited)
        if not path.exists():
            issues.append("deposited file is absent")
        else:
            digest = (row.get("file_sha256") or "").strip().lower()
            if not re.fullmatch(r"[0-9a-f]{64}", digest):
                issues.append("SHA-256 is absent or malformed")
            elif sha256_file(path) != digest:
                issues.append("SHA-256 does not match the deposited file")
    if parse_date(row.get("source_opened_date")) is None:
        issues.append("source opened date is absent or invalid")
    if not re.fullmatch(r"\d{4}", (row.get("exam_year") or "").strip()):
        issues.append("exact four digit exam year is absent")
    if not (row.get("paper_or_notification") or "").strip() or not (
        row.get("title") or ""
    ).strip():
        issues.append("document title is absent")
    kind = exam_document_kind(row)
    if kind in {"paper", "key"} and (row.get("stage") or "").strip().lower() not in {
        "prelims",
        "mains",
    }:
        issues.append("examination stage is absent or invalid")
    if deposited:
        path = repo_path(root, deposited)
        recorded_bytes = (row.get("file_bytes") or "").strip()
        if recorded_bytes.isdigit() and path.exists():
            if int(recorded_bytes) != path.stat().st_size:
                issues.append("recorded file bytes do not match the deposited file")
    return issues


def counted_official_exam_rows(
    root: Path, rows: list[dict[str, str]]
) -> list[dict[str, str]]:
    counted = []
    for row in rows:
        if exam_document_kind(row) == "other":
            continue
        if official_exam_row_issues(root, row):
            continue
        counted.append(row)
    return counted


def required_exam_lock_categories() -> list[tuple[str, str, str, str]]:
    categories: list[tuple[str, str, str, str]] = []
    for track in ["UPSC", "MPPSC"]:
        categories.extend(
            [
                (track, "", "syllabus", f"{track} syllabus"),
                (track, "", "notification", f"{track} notification"),
                (track, "Prelims", "paper", f"{track} Prelims paper"),
                (track, "Mains", "paper", f"{track} Mains paper"),
                (track, "Prelims", "key", f"{track} Prelims answer key"),
            ]
        )
    return categories


def missing_exam_lock_categories(
    root: Path, rows: list[dict[str, str]]
) -> list[str]:
    counted = counted_official_exam_rows(root, rows)
    missing = []
    for track, stage, kind, label in required_exam_lock_categories():
        found = any(
            (row.get("exam_track") or "").strip().upper() == track
            and exam_document_kind(row) == kind
            and (not stage or (row.get("stage") or "").strip().lower() == stage.lower())
            for row in counted
        )
        if not found:
            missing.append(label)
    return missing


def station_source_sections(
    source: str, station_ids: list[str]
) -> dict[str, str]:
    located: list[tuple[int, str]] = []
    for station_id in station_ids:
        position = source.find(f'id="{station_id.lower()}"')
        if position >= 0:
            located.append((position, station_id))
    located.sort()
    sections: dict[str, str] = {}
    for index, (position, station_id) in enumerate(located):
        end = located[index + 1][0] if index + 1 < len(located) else len(source)
        sections[station_id] = source[position:end]
    return sections


def source_locator_findings(
    display: str, source: str, station_ids: list[str]
) -> list[str]:
    if display not in CANONICAL_CHAPTER_HOMES:
        return []
    locator_pattern = re.compile(
        r"\bTable\s+[A-Za-z0-9]|\bpage\s+\d|\bpp\.\s*\d|\bparagraph\s+\d|"
        r"\bSection\s+\d|\bAnnex(?:ure)?\s+[A-Za-z0-9]|\bPRID\s*\d|"
        r"\bRelease\s+(?:dated|ID|No\.?)\b|\bResolution\s+dated\b|"
        r"\bAct\b[^\n<]{0,80}\bsection\s+\d",
        re.IGNORECASE,
    )
    findings = []
    sections = station_source_sections(source, station_ids)
    for station_id in station_ids:
        section = sections.get(station_id)
        if section is None:
            continue
        notes = re.findall(
            r"<p[^>]*class=[\"'][^\"']*\bsource\b[^\"']*[\"'][^>]*>(.*?)</p>",
            section,
            flags=re.IGNORECASE | re.DOTALL,
        )
        plain_notes = [
            re.sub(r"<[^>]+>", " ", note) for note in notes
        ]
        if not any(locator_pattern.search(note) for note in plain_notes):
            findings.append(
                f"Display {display} station {station_id}: source locator is generic or missing"
            )
    return findings


def stale_base_findings(display: str, source: str) -> list[str]:
    findings = []
    lowered = source.lower()
    if display == "01":
        if "2022-23" not in source:
            findings.append(
                "Display 01: current National Accounts base 2022-23 is absent"
            )
        if re.search(
            r"2011-12\s*\(current\)|current[^\n<]{0,80}2011-12|"
            r"base\s+year\s*(?:=|is)\s*2011-12",
            lowered,
        ):
            findings.append(
                "Display 01: stale base year claim presents 2011-12 as current"
            )
    if display == "02":
        if not re.search(
            r"\bCPI\b[^<]{0,160}2024\s*=\s*100|CPI\s+base\s+2024",
            source,
            flags=re.IGNORECASE,
        ):
            findings.append("Display 02: current CPI base 2024 = 100 is absent")
        if not re.search(
            r"\b(?:IIP|WPI|PPI)\b[^<]{0,180}2022-23|2022-23[^<]{0,180}\b(?:IIP|WPI|PPI)\b",
            source,
            flags=re.IGNORECASE,
        ):
            findings.append(
                "Display 02: current IIP, WPI and PPI base 2022-23 treatment is absent"
            )
        stale_patterns = [
            (
                r"\b(?:IIP|WPI|PPI)\b[^<]{0,120}2011-12\s*\(current\)|"
                r"\b(?:IIP|WPI|PPI)\b[^<]{0,80}base\s+year\s*=\s*2011-12",
                "Display 02: stale base year claim presents 2011-12 as current for IIP, WPI or PPI",
            ),
            (
                r"\bCPI\b[^<]{0,100}2012\s*=\s*100\s*\(current\)|"
                r"\bCPI\b[^<]{0,80}base\s+year\s*=\s*2012\b",
                "Display 02: stale base year claim presents CPI 2012 as current",
            ),
        ]
        for pattern, message in stale_patterns:
            if re.search(pattern, source, flags=re.IGNORECASE):
                findings.append(message)
    return findings


class Checker:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.findings: list[str] = []
        self.structural: list[str] = []
        self.units: dict[str, dict[str, str]] = {}
        self.unit_stories: dict[str, dict[str, str]] = {}
        self.product_stories: dict[str, dict[str, str]] = {}

    def fail(self, message: str) -> None:
        self.findings.append(message)

    def bad(self, message: str) -> None:
        self.structural.append(message)

    def load(self) -> None:
        unit_path = self.root / "economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv"
        unit_story_path = self.root / "economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv"
        product_path = self.root / "economy/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv"
        for path in [unit_path, unit_story_path, product_path]:
            if not path.exists():
                self.bad(f"missing required SpecKit file: {path.relative_to(self.root)}")
        if self.structural:
            return
        headers, rows = load_tsv(unit_path)
        if headers != UNIT_HEADERS:
            self.bad("SpecKit unit ledger headers do not match the frozen schema")
        self.units = {row.get("unit_id", ""): row for row in rows}
        if len(self.units) != len(rows) or "" in self.units:
            self.bad("SpecKit unit ledger contains duplicate or blank unit_id values")
        headers, rows = load_tsv(unit_story_path)
        if headers != UNIT_STORY_HEADERS:
            self.bad("SpecKit unit story ledger headers do not match the frozen schema")
        self.unit_stories = {row.get("unit_story_id", ""): row for row in rows}
        if len(self.unit_stories) != len(rows) or "" in self.unit_stories:
            self.bad("SpecKit unit story ledger contains duplicate or blank IDs")
        headers, rows = load_tsv(product_path)
        if headers != PRODUCT_STORY_HEADERS:
            self.bad("product user story ledger headers do not match the frozen schema")
        self.product_stories = {row.get("story_id", ""): row for row in rows}

    def rows(self, relative: str) -> list[dict[str, str]]:
        _headers, rows = load_tsv(self.root / relative)
        return rows

    def check_design(self, unit_id: str | None = None) -> None:
        selected = [unit_id] if unit_id else sorted(self.units)
        for current_id in selected:
            unit = self.units.get(current_id or "")
            if unit is None:
                self.bad(f"unknown SpecKit unit: {current_id}")
                continue
            unit_file = self.root / unit.get("unit_file", "")
            if not unit_file.exists():
                self.bad(f"{current_id}: unit file is absent: {unit.get('unit_file')}")
                continue
            text = unit_file.read_text(encoding="utf-8")
            for heading in REQUIRED_HEADINGS:
                if heading not in text:
                    self.bad(f"{current_id}: unit file lacks heading {heading}")
            if "\u2014" in text or "\u2013" in text:
                self.bad(f"{current_id}: unit file contains a forbidden dash")
            for dependency in split_ids(unit.get("dependencies")):
                if dependency not in self.units:
                    self.bad(f"{current_id}: dependency does not resolve: {dependency}")
            for parallel in split_ids(unit.get("parallel_safe_with")):
                if parallel not in self.units:
                    self.bad(f"{current_id}: parallel unit does not resolve: {parallel}")
            for story_id in split_ids(unit.get("product_story_ids")):
                if story_id not in self.product_stories:
                    self.bad(f"{current_id}: product story does not resolve: {story_id}")
            unit_story_ids = split_ids(unit.get("unit_story_ids"))
            if not unit_story_ids:
                self.bad(f"{current_id}: unit has no Kilo unit stories")
            for story_id in unit_story_ids:
                story = self.unit_stories.get(story_id)
                if story is None:
                    self.bad(f"{current_id}: unit story does not resolve: {story_id}")
                    continue
                if story.get("unit_id") != current_id:
                    self.bad(f"{story_id}: story unit_id does not match {current_id}")
                if "speckit_unit_check.py" not in story.get("test_command", ""):
                    self.bad(f"{story_id}: story is not bound to the scoped checker")
                if "--mode implementation" not in story.get("test_command", ""):
                    self.bad(f"{story_id}: story does not bind implementation mode")
                if "must exit non zero" not in story.get("negative_test", ""):
                    self.bad(f"{story_id}: negative test does not require non zero exit")
                if story_id not in text:
                    self.bad(f"{current_id}: unit file does not name story {story_id}")
            if "must exit non zero" not in unit.get("negative_fixture", ""):
                self.bad(f"{current_id}: unit negative fixture does not require non zero exit")
            if "speckit_unit_check.py" not in unit.get("positive_test_command", ""):
                self.bad(f"{current_id}: unit is not bound to its scoped checker")

    def require_counts(self, label: str, actual: int, expected: int) -> None:
        if actual != expected:
            self.fail(f"{label}: {actual} of {expected}")

    def check_chapter(self, unit: dict[str, str], station_id: str | None) -> None:
        display = unit.get("display_no", "")
        stations = [
            row for row in self.rows("economy/work/STATION-COVERAGE-LEDGER-01.tsv")
            if row.get("display_no") == display
        ]
        if station_id:
            stations = [row for row in stations if row.get("station_id") == station_id]
        station_ids = [row.get("station_id", "") for row in stations]
        expected_stations = 1 if station_id else 6
        self.require_counts(f"Display {display} scoped stations", len(stations), expected_stations)
        if not stations:
            return
        canonical_home = CANONICAL_CHAPTER_HOMES.get(display)
        required_homes = {row.get("required_home", "") for row in stations}
        if canonical_home and required_homes != {canonical_home}:
            found = ", ".join(sorted(required_homes)) or "none"
            self.fail(
                f"Display {display}: canonical chapter home mismatch: "
                f"expected {canonical_home}, found {found}"
            )
        source_home = canonical_home or stations[0].get("required_home", "")
        source_path = self.root / source_home
        if not source_path.exists():
            self.fail(f"Display {display}: chapter source is absent: {source_home}")
            source = ""
        else:
            source = source_path.read_text(encoding="utf-8")
            for current_station in station_ids:
                if f'id="{current_station.lower()}"' not in source:
                    self.fail(f"Display {display}: missing station anchor {current_station.lower()}")
            for message in stale_base_findings(display, source):
                self.fail(message)
            for message in source_locator_findings(display, source, station_ids):
                self.fail(message)
            if census_html is None or load_number_ledger is None:
                self.bad("number census module is unavailable beside speckit_unit_check.py")
            else:
                ledger = load_number_ledger(
                    self.root / "economy/research/ECONOMY-NUMBER-LEDGER-01.tsv"
                )
                findings, _refs = census_html(source, ledger, require_verified=True)
                for finding in findings:
                    detail = finding.number_id or finding.value
                    self.fail(
                        f"Display {display}: line {finding.line} {finding.code}: "
                        f"{finding.message} [{detail}]"
                    )
        representation = [
            row for row in self.rows("economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv")
            if row.get("station_id") in station_ids
        ]
        built_rep = sum(
            row.get("build_status") == "BUILT"
            and row.get("d2_lock_status") in {"D2_LOCKED", "D2_AMENDED"}
            for row in representation
        )
        self.require_counts(
            f"Display {display} built representations",
            built_rep,
            4 * len(station_ids),
        )
        assets = [
            row for row in self.rows("economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv")
            if row.get("station_id") in station_ids
        ]
        built_assets = sum(
            row.get("build_status") in {"BUILT", "SERVED"} for row in assets
        )
        self.require_counts(
            f"Display {display} built assets", built_assets, 6 * len(station_ids)
        )
        maths = [
            row for row in self.rows("economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv")
            if row.get("station_id") in station_ids
        ]
        self.require_counts(
            f"Display {display} researched mathematics rows",
            sum(row.get("research_status") == "RESEARCHED" for row in maths),
            len(station_ids),
        )
        facts = [
            row for row in self.rows("economy/research/FACT-MYTH-COVERAGE-01.tsv")
            if row.get("station_id") in station_ids
        ]
        self.require_counts(
            f"Display {display} researched fact rows",
            sum(row.get("coverage_status") == "RESEARCHED" for row in facts),
            len(station_ids),
        )
        current = [
            row for row in self.rows("economy/research/CURRENT-COVERAGE-MATRIX-01.tsv")
            if row.get("station_id") in station_ids
        ]
        self.require_counts(
            f"Display {display} closed current duties",
            sum(row.get("coverage_status") == "CLOSED" for row in current),
            len(station_ids),
        )
        for story_id in split_ids(unit.get("product_story_ids")):
            story = self.product_stories.get(story_id, {})
            if station_id and story.get("level") == "STATION" and story.get("station_id") != station_id:
                continue
            if station_id and story.get("level") == "CHAPTER":
                continue
            if story.get("dev_status") != "DEV_DONE":
                self.fail(f"{story_id}: product story is not DEV_DONE")

    def check_control(self) -> None:
        maths_headers, _rows = load_tsv(
            self.root / "economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv"
        )
        for field in ["formula_text", "symbol_table", "unit_of_result"]:
            if field not in maths_headers:
                self.fail(f"mathematics ledger lacks {field}")
        fact_headers, _rows = load_tsv(
            self.root / "economy/research/FACT-CHECK-LEDGER-01.tsv"
        )
        if "source_page_or_table" not in fact_headers:
            self.fail("fact ledger lacks source_page_or_table")
        current_headers, _rows = load_tsv(
            self.root / "economy/research/CURRENT-EVIDENCE-LEDGER-01.tsv"
        )
        for field in [
            "indicator_or_series", "base_year_or_price_basis", "series_vintage",
            "release_status", "release_date", "source_page_or_table",
        ]:
            if field not in current_headers:
                self.fail(f"current evidence ledger lacks {field}")
        for relative in [
            "economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv",
            "economy/research/BUILD-PROVENANCE-LEDGER-01.tsv",
            "economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv",
            "economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv",
            "economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv",
            "economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv",
        ]:
            if not (self.root / relative).exists():
                self.fail(f"control carrier is absent: {relative}")
        for story_id, story in self.product_stories.items():
            command = story.get("test_command", "")
            if "speckit_unit_check.py" not in command or "--mode implementation" not in command:
                self.fail(f"{story_id}: product story lacks scoped strict command")

    def check_platform(self, unit: dict[str, str]) -> None:
        unit_id = unit.get("unit_id", "")
        if unit_id == "SKU-CTRL-01":
            self.check_control()
            return
        if unit_id == "SKU-SRC-01":
            rows = self.rows("economy/research/RESOURCE-MANIFEST-01.tsv")
            if len(rows) != EXPECTED_RESOURCE_ROWS:
                self.fail(
                    f"resource manifest rows: {len(rows)} of "
                    f"{EXPECTED_RESOURCE_ROWS} authorised baseline"
                )
            deposited = 0
            for row in rows:
                if row.get("deposit_status") != "DEPOSITED":
                    continue
                deposited += 1
                path = repo_path(self.root, row.get("file_path", ""))
                if not path.exists():
                    self.fail(f"{row.get('resource_id')}: deposited file is absent")
                elif sha256_file(path) != row.get("file_sha256"):
                    self.fail(f"{row.get('resource_id')}: SHA-256 does not match")
                if row.get("ocr_status") in {"", "NOT_ASSESSED"}:
                    self.fail(f"{row.get('resource_id')}: OCR status is not assessed")
                if row.get("chapter_map_status") in {"", "NOT_STARTED"}:
                    self.fail(f"{row.get('resource_id')}: chapter map is not started")
            self.require_counts(
                "deposited resource manifest rows", deposited, EXPECTED_RESOURCE_ROWS
            )
            return
        if unit_id == "SKU-EXAM-01":
            rows = self.rows("economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv")
            counted = counted_official_exam_rows(self.root, rows)
            if not counted:
                self.fail(
                    "official examination source lock has zero counted official deposits"
                )
            for label in missing_exam_lock_categories(self.root, rows):
                self.fail(f"official examination source missing: {label}")
            return
        if unit_id == "SKU-RES-01":
            wanted = set(split_ids(unit.get("research_request_ids")))
            rows = [
                row for row in self.rows("economy/research/RESEARCH-REGISTER-01.tsv")
                if row.get("request_id") in wanted
            ]
            self.require_counts(
                "completed cross cutting research ingestions",
                sum(row.get("ingestion_status") == "COMPLETED" for row in rows),
                len(wanted),
            )
            return
        if unit_id == "SKU-DATA-01":
            numbers = self.rows("economy/research/ECONOMY-NUMBER-LEDGER-01.tsv")
            verified = [
                row for row in numbers if row.get("verification_status") == "VERIFIED"
            ]
            if not verified:
                self.fail("number ledger has zero VERIFIED rows")
            for row in verified:
                review = parse_date(row.get("next_review_date"))
                if review is None or review < date.today():
                    self.fail(f"{row.get('number_id')}: verified number is expired")
            official = self.rows("economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv")
            if not any(row.get("verification_status") == "VERIFIED" for row in official):
                self.fail("official source inventory has zero VERIFIED rows")
            return
        if unit_id == "SKU-MATH-01":
            rows = self.rows("economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv")
            complete = sum(
                row.get("research_status") == "RESEARCHED"
                and bool(row.get("formula_text") or row.get("derivation_requirement") == "NO_DERIVATION_WITH_REASON")
                for row in rows
            )
            self.require_counts("researched mathematics rows", complete, 156)
            return
        if unit_id == "SKU-TERM-01":
            rows = [
                row for row in self.rows("economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv")
                if row.get("verification_status") == "VERIFIED"
            ]
            self.require_counts(
                "stations with verified terminology",
                len({row.get("station_id") for row in rows}),
                156,
            )
            return
        if unit_id == "SKU-FACT-01":
            coverage = self.rows("economy/research/FACT-MYTH-COVERAGE-01.tsv")
            self.require_counts(
                "researched fact coverage rows",
                sum(row.get("coverage_status") == "RESEARCHED" for row in coverage),
                156,
            )
            claims = self.rows("economy/research/FACT-CHECK-LEDGER-01.tsv")
            if not claims:
                self.fail("fact check ledger has zero claim rows")
            return
        if unit_id == "SKU-CURR-01":
            coverage = self.rows("economy/research/CURRENT-COVERAGE-MATRIX-01.tsv")
            self.require_counts(
                "closed current coverage rows",
                sum(row.get("coverage_status") == "CLOSED" for row in coverage),
                156,
            )
            evidence = self.rows("economy/research/CURRENT-EVIDENCE-LEDGER-01.tsv")
            if not any(row.get("verification_status") == "VERIFIED" for row in evidence):
                self.fail("current evidence ledger has zero VERIFIED rows")
            return
        if unit_id == "SKU-SCHEME-01":
            rows = self.rows("economy/research/SCHEMES-LEDGER-01.tsv")
            included = sum(row.get("generation_status") == "included" for row in rows)
            if included == 0:
                self.fail("schemes ledger has zero included rows")
            return
        if unit_id == "SKU-VIS-01":
            reps = self.rows("economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv")
            self.require_counts(
                "built representations",
                sum(row.get("build_status") == "BUILT" for row in reps),
                624,
            )
            assets = self.rows("economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv")
            self.require_counts(
                "built assets",
                sum(row.get("build_status") in {"BUILT", "SERVED"} for row in assets),
                936,
            )
            return
        if unit_id == "SKU-PRELIMS-01":
            questions = self.rows("economy/research/QUESTION-LEDGER-01.tsv")
            exam_rows = self.rows(
                "economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv"
            )
            counted_papers = {
                (row.get("deposited_file_path") or "").replace("\\", "/"): row
                for row in counted_official_exam_rows(self.root, exam_rows)
                if exam_document_kind(row) == "paper"
            }
            for row in questions:
                if row.get("question_class") != "PYQ_OFFICIAL":
                    continue
                question_id = row.get("question_id") or "unnamed question"
                source_path = (
                    row.get("source_paper_path_or_url") or ""
                ).replace("\\", "/")
                paper = counted_papers.get(source_path)
                if paper is None:
                    self.fail(
                        f"{question_id}: PYQ_OFFICIAL source does not resolve "
                        "to a counted official paper deposit"
                    )
                else:
                    if (
                        (row.get("exam_track") or "").strip().upper()
                        != (paper.get("exam_track") or "").strip().upper()
                    ):
                        self.fail(
                            f"{question_id}: PYQ_OFFICIAL track does not match its paper"
                        )
                    if (
                        (row.get("stage") or "").strip().lower()
                        != (paper.get("stage") or "").strip().lower()
                    ):
                        self.fail(
                            f"{question_id}: PYQ_OFFICIAL stage does not match its paper"
                        )
                if not row.get("question_text_or_locator") or not row.get("source_page"):
                    self.fail(
                        f"{question_id}: PYQ_OFFICIAL question locator is incomplete"
                    )
                if (row.get("stage") or "").strip().upper() == "PRELIMS" and (
                    not row.get("official_key") or not row.get("key_source_locator")
                ):
                    self.fail(
                        f"{question_id}: PYQ_OFFICIAL key locator is incomplete"
                    )
                if parse_date(row.get("source_opened_date")) is None:
                    self.fail(
                        f"{question_id}: PYQ_OFFICIAL source opened date is invalid"
                    )
            models = sum(
                row.get("question_class") in {"MODEL", "CURRENT_MODEL"}
                and row.get("stage") == "PRELIMS"
                for row in questions
            )
            self.require_counts("authored Prelims model questions", models, 936)
            return
        if unit_id == "SKU-MAINS-01":
            rows = self.rows("economy/research/MAINS-ANSWER-LEDGER-01.tsv")
            self.require_counts(
                "completed Tier A answers",
                sum(
                    row.get("tier") == "TIER_A_HANDWRITTEN"
                    and row.get("production_status") == "COMPLETED"
                    for row in rows
                ),
                104,
            )
            self.require_counts(
                "completed Tier B blueprints",
                sum(
                    row.get("tier") == "TIER_B_BLUEPRINT"
                    and row.get("production_status") == "COMPLETED"
                    for row in rows
                ),
                156,
            )
            return
        if unit_id in {"SKU-GEN27-01", "SKU-GEN28-01", "SKU-BACK-01", "SKU-BUILD-01"}:
            builds = self.rows("economy/research/BUILD-PROVENANCE-LEDGER-01.tsv")
            marker = {
                "SKU-GEN27-01": "prelims",
                "SKU-GEN28-01": "mains",
                "SKU-BACK-01": "registers",
                "SKU-BUILD-01": "reader",
            }[unit_id]
            if not any(marker in row.get("output_path", "").lower() for row in builds):
                self.fail(f"build provenance has no {marker} output")
            if unit_id == "SKU-BUILD-01" and not (
                self.root / "economy/book/reader/index.html"
            ).exists():
                self.fail("reader index is absent")
            return
        if unit_id == "SKU-FREEZE-01":
            result = subprocess.run(
                [
                    sys.executable,
                    str(self.root / "economy/work/audit_economy.py"),
                    "--root",
                    str(self.root),
                ],
                text=True,
                capture_output=True,
                check=False,
            )
            if result.returncode != 0:
                self.fail(f"strict global audit exits {result.returncode}")
            return
        self.fail(f"{unit_id}: no scoped implementation validator is registered")

    def check_implementation(
        self, unit_id: str, station_id: str | None = None
    ) -> None:
        unit = self.units.get(unit_id)
        if unit is None:
            self.bad(f"unknown SpecKit unit: {unit_id}")
            return
        self.check_design(unit_id)
        if unit.get("unit_class") == "CHAPTER":
            self.check_chapter(unit, station_id)
        else:
            if station_id:
                self.bad("--station is valid only for a chapter unit")
            self.check_platform(unit)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
    )
    parser.add_argument("--unit", default="")
    parser.add_argument("--station", default="")
    parser.add_argument(
        "--mode", choices=["design", "implementation"], default="design"
    )
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    checker = Checker(args.root)
    checker.load()
    if not checker.structural:
        if args.mode == "design":
            checker.check_design(args.unit or None)
        else:
            if not args.unit:
                checker.bad("--unit is required in implementation mode")
            else:
                checker.check_implementation(args.unit, args.station or None)

    report = {
        "root": str(checker.root),
        "unit": args.unit or "ALL",
        "station": args.station or "",
        "mode": args.mode,
        "units": len(checker.units),
        "unit_stories": len(checker.unit_stories),
        "structural_findings": checker.structural,
        "findings": checker.findings,
    }
    if args.json_output:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(
            f"speckit units={report['units']} unit_stories={report['unit_stories']} "
            f"mode={args.mode} unit={report['unit']}"
        )
        for message in checker.structural:
            print(f"STRUCTURAL FAILURE: {message}")
        for message in checker.findings:
            print(f"UNIT FAILURE: {message}")
        total = len(checker.structural) + len(checker.findings)
        print(f"speckit_unit_check.py: {total} finding(s)")
    if checker.structural:
        return 2
    return 1 if checker.findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Census numerical claims in Economy HTML against the number ledger.

The production contract is explicit. A numerical data value in chapter
HTML must be inside an element carrying data-number-id or
data-number-ids, unless the surrounding element carries a reasoned
data-number-exempt attribute. Years, station labels and ordinary
navigation counters are not data values and are ignored by this first
census. Decimals, grouped numbers, percentages, currency values and
numbers followed by common economic units are treated as data values.

This tool does not decide whether a value is true. The Economy audit
harness validates the ledger fields, and Auditor 2 opens the source.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Sequence


NUMBER_LEDGER_HEADERS = [
    "number_id", "display_no", "station_id", "subtopic_ids", "claim_id",
    "current_id", "indicator_name", "value_text", "numeric_value",
    "numerator_label", "numerator_value", "denominator_label",
    "denominator_value", "period_label", "period_start", "period_end",
    "geography", "unit", "scale_or_multiplier",
    "base_year_or_price_basis", "definition_or_series", "series_vintage",
    "series_break_status", "release_status", "release_date",
    "source_title", "source_publisher", "source_locator",
    "source_page_or_table", "source_opened_date", "quoted_or_computed",
    "calculation_formula", "input_number_ids", "rounding_rule",
    "comparison_group_id", "comparability_note", "page_home",
    "component_id", "data_twin_locator", "next_review_date",
    "verification_status", "auditor_status", "notes",
]

VOID_ELEMENTS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
}
IGNORED_ELEMENTS = {"head", "script", "style", "template", "title"}
DATA_UNITS = {
    "billion", "crore", "crores", "dollars", "hectare", "hectares",
    "household", "households", "index", "kg", "kilogram", "kilograms",
    "kilometre", "kilometres", "km", "lakh", "lakhs", "litre", "litres",
    "million", "percent", "persons", "ratio", "rupee", "rupees",
    "times", "tonne", "tonnes", "trillion", "workers",
}
NUMBER_RE = re.compile(
    r"(?P<prefix>₹|Rs\.?|USD|\$)?\s*"
    r"(?P<number>\d{1,3}(?:,\d{2,3})+(?:\.\d+)?|\d+\.\d+|\d+)"
    r"(?P<suffix>\s*(?:%|per\s+cent|[A-Za-z]+))?",
    re.IGNORECASE,
)
REFERENCE_PREFIX_RE = re.compile(
    r"(?:display|station|chapter|figure|table|page|question|article|section|"
    r"part|unit|paper|step|display\s+no\.?)\s*$",
    re.IGNORECASE,
)
MONTH_RE = re.compile(
    r"(?:january|february|march|april|may|june|july|august|september|october|"
    r"november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec)\s*$",
    re.IGNORECASE,
)


@dataclass
class CensusFinding:
    code: str
    message: str
    line: int = 0
    value: str = ""
    number_id: str = ""

    def to_dict(self) -> dict:
        return {
            "code": self.code,
            "line": self.line,
            "message": self.message,
            "number_id": self.number_id,
            "value": self.value,
        }


@dataclass
class ElementFrame:
    tag: str
    number_ids: tuple[str, ...] = ()
    exempt_reason: str = ""


def load_number_ledger(path: Path) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames != NUMBER_LEDGER_HEADERS:
            raise ValueError("number ledger headers do not match the frozen schema")
        rows: dict[str, dict[str, str]] = {}
        for row in reader:
            number_id = row.get("number_id", "")
            if number_id in rows:
                raise ValueError(f"duplicate number_id in number ledger: {number_id}")
            rows[number_id] = dict(row)
        return rows


def _split_ids(value: str | None) -> tuple[str, ...]:
    if not value:
        return ()
    return tuple(item.strip() for item in re.split(r"[;,\s]+", value) if item.strip())


def _is_data_number(match: re.Match[str], text: str) -> bool:
    number = match.group("number")
    plain = number.replace(",", "")
    prefix = (match.group("prefix") or "").strip()
    suffix = (match.group("suffix") or "").strip().lower()
    before = text[max(0, match.start() - 24) : match.start()]

    if REFERENCE_PREFIX_RE.search(before):
        return False
    if before.rstrip().endswith(("E", "S", "Q", "B.")):
        return False
    if MONTH_RE.search(before):
        return False

    if prefix:
        return True
    if suffix == "%" or suffix.startswith("per cent"):
        return True
    if suffix in DATA_UNITS:
        return True
    if "," in number or "." in number:
        return True
    if plain.isdigit():
        value = int(plain)
        if 1000 <= value <= 2099:
            return False
        if value >= 1000:
            return True
    return False


class NumberCensusParser(HTMLParser):
    def __init__(
        self,
        ledger: dict[str, dict[str, str]],
        require_verified: bool = True,
    ) -> None:
        super().__init__(convert_charrefs=True)
        self.ledger = ledger
        self.require_verified = require_verified
        self.stack: list[ElementFrame] = []
        self.ignored_depth = 0
        self.findings: list[CensusFinding] = []
        self.referenced_ids: set[str] = set()

    def _frame(self, tag: str, attrs: list[tuple[str, str | None]]) -> ElementFrame:
        values = {name.lower(): value or "" for name, value in attrs}
        ids = _split_ids(values.get("data-number-ids")) + _split_ids(
            values.get("data-number-id")
        )
        exempt = values.get("data-number-exempt", "").strip()
        line = self.getpos()[0]
        for number_id in ids:
            self.referenced_ids.add(number_id)
            row = self.ledger.get(number_id)
            if row is None:
                self.findings.append(
                    CensusFinding(
                        "UNKNOWN_NUMBER_ID",
                        "HTML references a number ID that is not in the ledger",
                        line,
                        number_id=number_id,
                    )
                )
            elif self.require_verified and row.get("verification_status") != "VERIFIED":
                self.findings.append(
                    CensusFinding(
                        "UNVERIFIED_NUMBER_ID",
                        "HTML references a number row that is not VERIFIED",
                        line,
                        number_id=number_id,
                    )
                )
            elif not row.get("unit", "").strip():
                self.findings.append(
                    CensusFinding(
                        "NUMBER_WITHOUT_UNIT",
                        "referenced number row has no unit",
                        line,
                        number_id=number_id,
                    )
                )
        if "data-number-exempt" in values and not exempt:
            self.findings.append(
                CensusFinding(
                    "EMPTY_NUMBER_EXEMPTION",
                    "data-number-exempt must state why the number is not a data value",
                    line,
                )
            )
        return ElementFrame(tag, ids, exempt)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in IGNORED_ELEMENTS:
            self.ignored_depth += 1
            return
        if tag not in VOID_ELEMENTS:
            self.stack.append(self._frame(tag, attrs))
        else:
            self._frame(tag, attrs)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() not in IGNORED_ELEMENTS:
            self._frame(tag.lower(), attrs)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in IGNORED_ELEMENTS:
            self.ignored_depth = max(0, self.ignored_depth - 1)
            return
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data: str) -> None:
        if self.ignored_depth or not data.strip():
            return
        covered = any(frame.number_ids for frame in self.stack)
        exempt = any(frame.exempt_reason for frame in self.stack)
        if covered or exempt:
            return
        line = self.getpos()[0]
        for match in NUMBER_RE.finditer(data):
            if not _is_data_number(match, data):
                continue
            value = match.group(0).strip()
            self.findings.append(
                CensusFinding(
                    "UNREGISTERED_NUMBER",
                    "visible data number has no data-number-id ancestor",
                    line,
                    value=value,
                )
            )


def census_html(
    source: str,
    ledger: dict[str, dict[str, str]],
    require_verified: bool = True,
) -> tuple[list[CensusFinding], set[str]]:
    parser = NumberCensusParser(ledger, require_verified=require_verified)
    parser.feed(source)
    parser.close()
    return parser.findings, parser.referenced_ids


def main(argv: Sequence[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html_files", nargs="+", type=Path)
    parser.add_argument(
        "--ledger",
        type=Path,
        default=default_root / "economy/research/ECONOMY-NUMBER-LEDGER-01.tsv",
    )
    parser.add_argument("--allow-unverified", action="store_true")
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    try:
        ledger = load_number_ledger(args.ledger.resolve())
    except (OSError, ValueError) as exc:
        print(f"NUMBER CENSUS ERROR: {exc}", file=sys.stderr)
        return 2

    reports = []
    total_findings = 0
    for html_file in args.html_files:
        try:
            source = html_file.resolve().read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            print(f"NUMBER CENSUS ERROR: {exc}", file=sys.stderr)
            return 2
        findings, referenced = census_html(
            source,
            ledger,
            require_verified=not args.allow_unverified,
        )
        total_findings += len(findings)
        reports.append(
            {
                "path": str(html_file),
                "findings": [finding.to_dict() for finding in findings],
                "referenced_number_ids": sorted(referenced),
            }
        )

    if args.json_output:
        print(json.dumps({"files": reports}, indent=2, sort_keys=True))
    else:
        for report in reports:
            print(
                f"{report['path']}: findings={len(report['findings'])} "
                f"referenced={len(report['referenced_number_ids'])}"
            )
            for finding in report["findings"]:
                detail = finding["number_id"] or finding["value"]
                print(
                    f"  line {finding['line']} {finding['code']}: "
                    f"{finding['message']} [{detail}]"
                )
    return 1 if total_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Census numerical claims in Economy HTML against the number ledger.

The production contract is explicit. A numerical data value in chapter
HTML must be inside an element carrying data-number-id or
data-number-ids. The number of visible data values in that covered
element may not exceed the number of distinct IDs declared on the
covering element. A reasoned data-number-exempt attribute applies only
to the direct text of the element carrying it, never to descendants.
Years, station labels and ordinary navigation counters are not data
values. Decimals, grouped numbers, percentages, currency values,
small counts followed by controlled count nouns, number words followed
by controlled units, and numbers followed by common economic units are
treated as data values. Accessible attribute text in alt, aria-label,
title, data-value and data-label is also scanned.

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
COUNT_NOUNS = {
    "airports", "banks", "beneficiaries", "branches", "companies",
    "crops", "districts", "enterprises", "factories", "farms",
    "firms", "hospitals", "households", "markets", "persons",
    "plants", "ports", "projects", "schemes", "schools", "seats",
    "units", "villages", "workers", "zones",
}
NUMBER_WORD_TOKENS = (
    "zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|"
    "twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|"
    "nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|"
    "hundred|thousand|lakh|lakhs|crore|crores|million|billion|trillion"
)
NUMBER_WORD_RE = re.compile(
    rf"\b(?P<words>(?:{NUMBER_WORD_TOKENS})(?:[-\s]+(?:{NUMBER_WORD_TOKENS}))* )"
    r"(?P<unit>percent|per\s+cent|%|crore|crores|lakh|lakhs|million|"
    r"billion|trillion|tonne|tonnes|hectare|hectares|kilogram|"
    r"kilograms|kg|kilometre|kilometres|km|litre|litres|rupee|rupees|"
    r"household|households|person|persons|worker|workers|village|"
    r"villages|district|districts|school|schools|hospital|hospitals|"
    r"bank|banks|branch|branches|seat|seats|zone|zones|crop|crops|"
    r"factory|factories|enterprise|enterprises|firm|firms|company|"
    r"companies|project|projects|scheme|schemes|beneficiary|"
    r"beneficiaries|farm|farms|market|markets|port|ports|airport|"
    r"airports|plant|plants|unit|units|times)?\b",
    re.IGNORECASE,
)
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
    line: int = 0
    data_value_count: int = 0
    evaluated: bool = False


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
    if suffix in DATA_UNITS or suffix in COUNT_NOUNS:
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


def _find_data_values(text: str) -> list[str]:
    values: list[tuple[int, str]] = []
    digit_spans: list[tuple[int, int]] = []
    for match in NUMBER_RE.finditer(text):
        if _is_data_number(match, text):
            values.append((match.start(), match.group(0).strip()))
            digit_spans.append(match.span())
    scale_words = {"lakh", "lakhs", "crore", "crores", "million", "billion", "trillion"}
    for match in NUMBER_WORD_RE.finditer(text):
        if any(start <= match.start() < end for start, end in digit_spans):
            continue
        before = text[max(0, match.start() - 24) : match.start()]
        if REFERENCE_PREFIX_RE.search(before) or MONTH_RE.search(before):
            continue
        words = {
            token.lower()
            for token in re.split(r"[-\s]+", match.group("words"))
            if token
        }
        unit = (match.group("unit") or "").strip().lower()
        if unit or words.intersection(scale_words):
            value = match.group(0).strip()
            if value:
                values.append((match.start(), value))
    return [value for _start, value in sorted(values)]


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
        return ElementFrame(tag, ids, exempt, line)

    def _evaluate_frame(self, frame: ElementFrame) -> None:
        if frame.evaluated:
            return
        frame.evaluated = True
        distinct_ids = set(frame.number_ids)
        if distinct_ids and frame.data_value_count > len(distinct_ids):
            self.findings.append(
                CensusFinding(
                    "NUMBER_ID_COVERAGE_EXCEEDED",
                    (
                        f"element declares {len(distinct_ids)} distinct number IDs "
                        f"for {frame.data_value_count} visible data values"
                    ),
                    frame.line,
                    value=str(frame.data_value_count),
                    number_id=sorted(distinct_ids)[0],
                )
            )

    def _process_text(
        self,
        data: str,
        line: int,
        stack: list[ElementFrame] | None = None,
    ) -> None:
        active_stack = self.stack if stack is None else stack
        values = _find_data_values(data)
        if not values:
            return
        if active_stack:
            top = active_stack[-1]
            if top.exempt_reason and not top.number_ids:
                return
        covering = next(
            (frame for frame in reversed(active_stack) if frame.number_ids),
            None,
        )
        if covering is not None:
            covering.data_value_count += len(values)
            return
        for value in values:
            self.findings.append(
                CensusFinding(
                    "UNREGISTERED_NUMBER",
                    "visible data number has no data-number-id ancestor",
                    line,
                    value=value,
                )
            )

    def _process_attributes(
        self,
        frame: ElementFrame,
        attrs: list[tuple[str, str | None]],
        stack: list[ElementFrame],
    ) -> None:
        values = {name.lower(): value or "" for name, value in attrs}
        for attribute in ["alt", "aria-label", "title", "data-value", "data-label"]:
            text = values.get(attribute, "").strip()
            if text:
                self._process_text(text, frame.line, stack=stack)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in IGNORED_ELEMENTS:
            self.ignored_depth += 1
            return
        frame = self._frame(tag, attrs)
        if tag not in VOID_ELEMENTS:
            self.stack.append(frame)
            self._process_attributes(frame, attrs, self.stack)
        else:
            self._process_attributes(frame, attrs, self.stack + [frame])
            self._evaluate_frame(frame)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in IGNORED_ELEMENTS:
            return
        frame = self._frame(tag, attrs)
        self._process_attributes(frame, attrs, self.stack + [frame])
        self._evaluate_frame(frame)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in IGNORED_ELEMENTS:
            self.ignored_depth = max(0, self.ignored_depth - 1)
            return
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index].tag == tag:
                closing = self.stack[index:]
                del self.stack[index:]
                for frame in reversed(closing):
                    self._evaluate_frame(frame)
                break

    def handle_data(self, data: str) -> None:
        if self.ignored_depth or not data.strip():
            return
        self._process_text(data, self.getpos()[0])

    def close(self) -> None:
        super().close()
        for frame in reversed(self.stack):
            self._evaluate_frame(frame)
        self.stack.clear()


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

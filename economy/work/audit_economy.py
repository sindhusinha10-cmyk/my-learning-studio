#!/usr/bin/env python3
"""Auditor harness for Volume 4, Indian and Madhya Pradesh Economy.

Run from the repository root:

    python3 economy/work/audit_economy.py
    python3 economy/work/audit_economy.py --allow-incomplete

The harness checks the resource manifest, the 156 station ledger, the
58 column schemes ledger and any authored HTML under economy/book/src.

Exit codes: 0 pass, 1 audit gate failure, 2 structural input error.
"""

import argparse
import csv
import hashlib
import html
import os
import re
import sys
from collections import Counter
from pathlib import Path

EXPECTED_SCHEME_HEADERS = [
    "scheme_id", "slot_status", "generation_status", "exclusion_reason",
    "target_jurisdiction", "jurisdiction", "scheme_name_en", "scheme_name_hi",
    "short_name", "ministry_or_department", "launch_date", "launch_locator",
    "legal_or_administrative_basis", "scheme_type", "sector", "sub_sector",
    "objective", "target_beneficiary", "eligibility", "benefit_or_service",
    "funding_pattern", "budget_head_or_outlay", "implementing_agency",
    "delivery_channel", "geography_scope", "mp_coverage",
    "mp_district_coverage", "current_status", "status_as_on",
    "predecessor_scheme", "successor_scheme", "outcome_indicator_1",
    "outcome_value_1", "outcome_year_1", "outcome_indicator_2",
    "outcome_value_2", "outcome_year_2", "evaluation_source",
    "teaching_display", "teaching_station_ids", "capstone_card",
    "prelims_angle", "mains_angle", "mp_angle", "source_1_title",
    "source_1_publisher", "source_1_locator", "source_1_date",
    "source_2_title", "source_2_publisher", "source_2_locator",
    "source_2_date", "source_class", "data_vintage", "last_verified",
    "reviewer", "verification_status", "notes",
]

EXPECTED_RESOURCE_HEADERS = [
    "resource_id", "deposit_status", "file_path", "file_sha256", "title",
    "author", "publisher", "edition", "publication_year", "isbn",
    "page_count", "ocr_status", "ocr_sample_pages", "chapter_map_status",
    "permitted_use", "primary_display_range", "source_class", "reviewer",
    "last_verified", "notes",
]

REGISTER_MARKERS = [
    ("em dash", 2.0, r"[\u2014\u2013]"),
    ("second person", 3.0, r"\b(?:you|your|yours|yourself|we|our|ours|us|let us)\b"),
    (
        "instruction to reader",
        3.0,
        r"\b(?:remember that|note that|notice (?:that|how|what)|look at|think about|ask yourself|"
        r"start with|hold on to|keep in mind|picture this|"
        r"read (?:the|this) (?:page|chapter|table|figure|paragraph|list|section|rule|column|diagram))\b",
    ),
    (
        "coaching vocabulary",
        3.0,
        r"\b(?:exam lens|trap|traps|trick|earns? (?:a )?marks?|cost marks?|memorise|memorize|"
        r"revise|revision|in \d+ seconds|self-test|test yourself|mnemonic)\b",
    ),
    (
        "metaphor",
        2.0,
        r"\b(?:seesaw|hinge|toothless|leash|high-water|paradox|warning label|envelope|"
        r"arithmetic of|quietly|neat illustration|blunt|stark|sheer)\b",
    ),
    (
        "rhetorical link",
        1.5,
        r"\b(?:which is why|this is why|that is the whole|the whole point|the point is|"
        r"it is worth|worth quoting|worth noting|the reason .{0,30} is)\b",
    ),
    ("contrast turn", 1.0, r"\bnot\b[^.;]{2,60}\bbut\b"),
    ("question in prose", 1.5, r"\?"),
    ("filler", 0.5, r"\b(?:arguably|of course|in fact|precisely|actually|really)\b"),
    ("exclamation", 2.0, r"!"),
]

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['/-][A-Za-z0-9]+)*")


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_tsv(path):
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return reader.fieldnames or [], list(reader)


def visible_text(fragment, remove_svg=True):
    text = fragment
    text = re.sub(r"<script[^>]*>.*?</script>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.S | re.I)
    if remove_svg:
        text = re.sub(r"<svg[^>]*>.*?</svg>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<details[^>]*>.*?</details>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<blockquote[^>]*>.*?</blockquote>", " QUOTED ", text, flags=re.S | re.I)
    text = re.sub(r'"[^"]{0,400}"', " QUOTED ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def words(text):
    return WORD_RE.findall(text)


def register_rate(text):
    count = max(len(words(text)), 1)
    hits = {}
    total = 0.0
    for label, weight, pattern in REGISTER_MARKERS:
        found = len(re.findall(pattern, text, flags=re.I))
        if found:
            hits[label] = found
            total += found * weight
    return total / count * 1000, hits, count


def sentences(text):
    clean = text.replace("B.1", "B1").replace("B.2", "B2")
    clean = clean.replace("B.3", "B3").replace("B.4", "B4")
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", clean) if part.strip()]


def extract_architecture_stations(path):
    source = Path(path).read_text(encoding="utf-8")
    result = {}
    pattern = re.compile(
        r'<span class="display">(\d{2})</span><br><code>([^<]+\.html)</code>'
        r'.*?<td><ol>(.*?)</ol></td>',
        flags=re.S,
    )
    for match in pattern.finditer(source):
        display = match.group(1)
        slug = match.group(2)
        titles = [
            html.unescape(re.sub(r"<[^>]+>", "", item)).strip()
            for item in re.findall(r"<li>(.*?)</li>", match.group(3), flags=re.S)
        ]
        for number, title in enumerate(titles, start=1):
            result[f"E{display}-S{number}"] = (slug, title)
    return result


def css_font_sizes(source):
    sizes = {}
    for selector, body in re.findall(r"([.#][A-Za-z0-9_-]+)\s*\{([^}]*)\}", source):
        match = re.search(r"font-size\s*:\s*([0-9]+(?:\.[0-9]+)?)\s*(px|pt|em|rem|%)?", body)
        if match:
            sizes[selector.lstrip(".#")] = (float(match.group(1)), match.group(2) or "")
    return sizes


def font_size_for_tag(attrs, class_sizes):
    values = dict(re.findall(r'([A-Za-z_:][-A-Za-z0-9_:.]*)="([^"]*)"', attrs))
    style = values.get("style", "")
    match = re.search(r"font-size\s*:\s*([0-9]+(?:\.[0-9]+)?)\s*(px|pt|em|rem|%)?", style)
    if match:
        return float(match.group(1)), match.group(2) or ""
    if values.get("font-size"):
        match = re.match(r"([0-9]+(?:\.[0-9]+)?)\s*(px|pt|em|rem|%)?", values["font-size"])
        if match:
            return float(match.group(1)), match.group(2) or ""
    for class_name in values.get("class", "").split():
        if class_name in class_sizes:
            return class_sizes[class_name]
    return None, ""


def svg_font_failures(path, rendered_width):
    source = Path(path).read_text(encoding="utf-8")
    class_sizes = css_font_sizes(source)
    failures = []
    total_text = 0
    for svg_number, svg_match in enumerate(
        re.finditer(r"<svg\b([^>]*)>(.*?)</svg>", source, flags=re.S | re.I), start=1
    ):
        attrs = svg_match.group(1)
        body = svg_match.group(2)
        viewbox = re.search(
            r'viewBox="([0-9.+-]+)\s+([0-9.+-]+)\s+([0-9.+-]+)\s+([0-9.+-]+)"', attrs
        )
        if not viewbox:
            failures.append(f"{path}: svg {svg_number} has no viewBox, rendered font size unmeasured")
            continue
        view_width = float(viewbox.group(3))
        scale = rendered_width / view_width if view_width else 0
        for text_number, text_match in enumerate(
            re.finditer(r"<text\b([^>]*)>(.*?)</text>", body, flags=re.S | re.I), start=1
        ):
            total_text += 1
            size, unit = font_size_for_tag(text_match.group(1), class_sizes)
            label = visible_text(text_match.group(2), remove_svg=False)[:45]
            if size is None:
                failures.append(
                    f"{path}: svg {svg_number} text {text_number} has no resolvable font size: {label!r}"
                )
                continue
            if unit in {"em", "rem"}:
                raw_px = size * 16.0
            elif unit == "pt":
                raw_px = size * 96.0 / 72.0
            elif unit == "%":
                failures.append(
                    f"{path}: svg {svg_number} text {text_number} uses percentage font size: {label!r}"
                )
                continue
            else:
                raw_px = size
            rendered = raw_px * scale
            if raw_px < 11.0 or rendered < 11.0:
                failures.append(
                    f"{path}: svg {svg_number} text {text_number} renders at {rendered:.2f}px "
                    f"from {raw_px:.2f} units at width {rendered_width}: {label!r}"
                )
    return failures, total_text


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parents[2]),
        help="repository root",
    )
    parser.add_argument(
        "--allow-incomplete",
        action="store_true",
        help="report incomplete gates but exit 0 when file structures are valid",
    )
    parser.add_argument(
        "--width",
        type=float,
        default=739.0,
        help="desktop rendered width used for SVG font floor measurement",
    )
    args = parser.parse_args(argv)
    root = Path(args.root)
    failures = []
    structural = []

    def fail(message):
        failures.append(message)

    def bad(message):
        structural.append(message)

    architecture_path = root / "economy/blueprints/ARCHITECTURE-MAP-01.html"
    station_path = root / "economy/work/STATION-COVERAGE-LEDGER-01.tsv"
    schemes_path = root / "economy/research/SCHEMES-LEDGER-01.tsv"
    resource_path = root / "economy/research/RESOURCE-MANIFEST-01.tsv"
    for path in [architecture_path, station_path, schemes_path, resource_path]:
        if not path.exists():
            bad(f"missing required file: {path.relative_to(root)}")
    if structural:
        for message in structural:
            print(f"STRUCTURAL FAILURE: {message}")
        return 2

    architecture = extract_architecture_stations(architecture_path)
    if len(architecture) != 156:
        bad(f"architecture map exposes {len(architecture)} stations, expected 156")

    station_headers, station_rows = load_tsv(station_path)
    station_ids = [row.get("station_id", "") for row in station_rows]
    if len(station_rows) != 156:
        bad(f"station ledger has {len(station_rows)} rows, expected 156")
    if len(set(station_ids)) != len(station_ids):
        bad("station ledger contains duplicate station_id values")
    for row in station_rows:
        station_id = row.get("station_id", "")
        expected = architecture.get(station_id)
        if not expected:
            bad(f"station ledger row {station_id} is absent from architecture map")
            continue
        if row.get("file_slug") != expected[0] or row.get("station_title") != expected[1]:
            bad(f"station ledger row {station_id} does not match architecture map")

    resource_headers, resource_rows = load_tsv(resource_path)
    if resource_headers != EXPECTED_RESOURCE_HEADERS:
        bad("resource manifest headers do not match the frozen schema")
    if len(resource_rows) != 14:
        bad(f"resource manifest has {len(resource_rows)} rows, expected 14")
    deposited = 0
    for row in resource_rows:
        if row.get("deposit_status") == "DEPOSITED":
            deposited += 1
            relative = row.get("file_path", "")
            resource_file = root / relative if relative else None
            if not relative or not resource_file.exists():
                fail(f"{row.get('resource_id')}: deposited file does not exist: {relative}")
                continue
            if row.get("file_sha256") and row["file_sha256"] != sha256_file(resource_file):
                fail(f"{row.get('resource_id')}: file_sha256 does not match deposited file")
            for field in ["title", "author", "edition", "source_class", "permitted_use"]:
                if not row.get(field):
                    fail(f"{row.get('resource_id')}: deposited row lacks {field}")
    if deposited != 14:
        fail(f"resource intake incomplete: {deposited} of 14 rows are DEPOSITED")

    scheme_headers, scheme_rows = load_tsv(schemes_path)
    if scheme_headers != EXPECTED_SCHEME_HEADERS:
        bad(
            "schemes ledger headers do not match the frozen 58 column schema: "
            f"found {len(scheme_headers)} columns"
        )
    if len(scheme_rows) != 100:
        bad(f"schemes ledger has {len(scheme_rows)} rows, expected 100")
    scheme_ids = [row.get("scheme_id", "") for row in scheme_rows]
    if scheme_ids != [f"SCH-{number:03d}" for number in range(1, 101)]:
        bad("schemes ledger IDs are not SCH-001 to SCH-100 in order")
    quota = Counter(row.get("target_jurisdiction", "") for row in scheme_rows)
    if quota != Counter({"Centre": 55, "Madhya Pradesh": 35, "Joint": 10}):
        bad(f"schemes jurisdiction quota differs from architecture: {dict(quota)}")
    included = 0
    required_included = [
        "jurisdiction", "scheme_name_en", "ministry_or_department",
        "legal_or_administrative_basis", "sector", "objective",
        "target_beneficiary", "eligibility", "benefit_or_service",
        "funding_pattern", "implementing_agency", "delivery_channel",
        "geography_scope", "current_status", "status_as_on",
        "teaching_display", "teaching_station_ids", "source_1_title",
        "source_1_publisher", "source_1_locator", "source_class",
    ]
    valid_stations = set(architecture)
    for row in scheme_rows:
        scheme_id = row.get("scheme_id")
        status = row.get("generation_status")
        if status == "excluded":
            if not row.get("exclusion_reason"):
                bad(f"{scheme_id}: excluded row has no exclusion_reason")
            continue
        if status != "included":
            bad(f"{scheme_id}: unknown generation_status {status!r}")
            continue
        included += 1
        for field in required_included:
            if not row.get(field):
                fail(f"{scheme_id}: included row lacks {field}")
        if row.get("verification_status") != "VERIFIED":
            fail(f"{scheme_id}: included row is not VERIFIED")
        for station_id in re.split(r"[;,]", row.get("teaching_station_ids", "")):
            station_id = station_id.strip()
            if station_id and station_id not in valid_stations:
                fail(f"{scheme_id}: teaching station does not resolve: {station_id}")
    if included == 0:
        fail("schemes ledger has zero included rows; B.1 cannot generate")

    draft_dir = root / "economy/book/src"
    expected_slugs = []
    seen = set()
    for slug, _title in architecture.values():
        if slug not in seen:
            seen.add(slug)
            expected_slugs.append(slug)
    present_drafts = []
    station_found = 0
    for slug in expected_slugs:
        path = draft_dir / slug
        if path.exists():
            present_drafts.append(path)
    if not present_drafts:
        fail("no Economy chapter drafts exist under economy/book/src")

    for path in present_drafts:
        source = path.read_text(encoding="utf-8")
        relative = path.relative_to(root)
        dash_count = source.count("\u2014") + source.count("\u2013")
        if dash_count:
            fail(f"{relative}: {dash_count} forbidden dash codepoint(s)")
        rate, hits, word_count = register_rate(visible_text(source))
        if rate >= 3.0:
            fail(f"{relative}: register rate {rate:.2f} per 1000, hits {hits}")
        prose = re.sub(r"<figure[^>]*>.*?</figure>", " ", source, flags=re.S | re.I)
        prose = re.sub(r"<table[^>]*>.*?</table>", " ", prose, flags=re.S | re.I)
        for paragraph in re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", prose, flags=re.S | re.I):
            text = visible_text(paragraph)
            for sentence in sentences(text):
                count = len(words(sentence))
                if count > 45:
                    fail(f"{relative}: sentence has {count} words: {sentence[:90]!r}")
        expected_for_file = [
            station_id for station_id, (file_slug, _title) in architecture.items()
            if file_slug == path.name
        ]
        positions = []
        for station_id in expected_for_file:
            match = re.search(rf'id="{re.escape(station_id.lower())}"', source)
            if not match:
                fail(f"{relative}: missing station anchor {station_id.lower()}")
            else:
                station_found += 1
                positions.append((match.start(), station_id))
        positions.sort()
        for index, (start, station_id) in enumerate(positions):
            end = positions[index + 1][0] if index + 1 < len(positions) else len(source)
            count = len(words(visible_text(source[start:end])))
            if count > 650:
                fail(f"{relative}: station {station_id} has {count} words, ceiling 650")
        font_failures, _text_count = svg_font_failures(path, args.width)
        failures.extend(font_failures)

    print(f"root={root}")
    print(f"architecture_stations={len(architecture)}")
    print(f"resource_rows={len(resource_rows)} deposited={deposited}")
    print(f"scheme_rows={len(scheme_rows)} included={included} quota={dict(quota)}")
    print(f"draft_files_present={len(present_drafts)} of {len(expected_slugs)}")
    print(f"station_anchors_found={station_found} of 156")
    for message in structural:
        print(f"STRUCTURAL FAILURE: {message}")
    for message in failures:
        print(f"AUDIT FAILURE: {message}")
    if structural:
        print(f"audit_economy.py: {len(structural)} structural failure(s), exit 2")
        return 2
    if failures:
        print(f"audit_economy.py: {len(failures)} gate failure(s), exit {0 if args.allow_incomplete else 1}")
        return 0 if args.allow_incomplete else 1
    print("audit_economy.py: 0 failures, exit 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())

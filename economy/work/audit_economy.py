#!/usr/bin/env python3
"""Auditor harness for Volume 4, Indian and Madhya Pradesh Economy.

Run from the repository root:

    python3 economy/work/audit_economy.py
    python3 economy/work/audit_economy.py --allow-incomplete

The harness checks the resource manifest, the 156 station ledger, the
58 column schemes ledger, the current, question, Mains answer and
visual density ledgers, and any authored HTML under economy/book/src.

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
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

try:
    from number_census import NUMBER_LEDGER_HEADERS as EXPECTED_NUMBER_HEADERS
    from number_census import census_html
except ImportError:  # pragma: no cover: the tools are versioned together
    EXPECTED_NUMBER_HEADERS = []
    census_html = None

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

# Mediation ruling, Book Only Update 03: the controlled Economy source
# shelf is the 18 row manifest, not the superseded 14 row planning shelf.
EXPECTED_RESOURCE_ROWS = 18

EXPECTED_QUESTION_COVERAGE_HEADERS = [
    "subtopic_id", "display_no", "station_id", "station_title",
    "subtopic_title", "topic_data_form", "upsc_prelims_pyq_search",
    "mppsc_prelims_pyq_search", "upsc_mains_pyq_search",
    "mppsc_mains_pyq_search", "upsc_prelims_model_target",
    "mppsc_prelims_model_target", "prelims_item_form",
    "mains_value_addition_target", "mains_role", "tier_a_candidate",
    "hand_diagram_candidate", "current_route", "official_paper_status",
    "question_coverage_status", "auditor_status", "notes",
]

EXPECTED_QUESTION_HEADERS = [
    "question_id", "question_class", "exam_track", "stage", "exam_year",
    "paper", "question_no", "marks", "word_limit", "language",
    "question_text_or_locator", "options_text", "official_key",
    "key_source_locator", "source_paper_path_or_url", "source_page",
    "source_opened_date", "syllabus_unit", "display_no", "station_id",
    "subtopic_ids", "demand_limbs", "answer_status",
    "prelims_solution_status", "mains_tier", "handwriting_status",
    "diagram_status", "transcript_status", "examiner_review_status",
    "current_affairs_ids", "trend_basis", "auditor_status", "notes",
]

EXPECTED_MAINS_HEADERS = [
    "answer_slot_id", "tier", "display_no", "primary_station_id",
    "primary_station_title", "linked_subtopic_ids", "exam_track",
    "marks_pattern", "word_band_rule", "language_requirement",
    "question_id", "question_class_rule", "demand_focus",
    "required_hand_diagram", "required_data_or_case", "mp_angle_rule",
    "handwriting_mode", "transcript_requirement",
    "examiner_rubric_requirement", "production_status", "auditor_status",
    "notes",
]

EXPECTED_CURRENT_EVIDENCE_HEADERS = [
    "current_id", "stream", "window", "event_date", "title",
    "jurisdiction", "geography", "affected_variable_or_rule",
    "indicator_or_series", "base_year_or_price_basis", "series_vintage",
    "release_status", "release_date", "old_position", "new_position",
    "why_it_matters", "display_no", "station_id", "subtopic_ids",
    "data_table_locator", "chart_or_visual_update", "scheme_id",
    "question_ids", "official_source_title", "official_source_locator",
    "source_page_or_table", "source_opened_date", "verification_status",
    "next_review_date", "freeze_status", "auditor_status", "notes",
]

EXPECTED_CURRENT_COVERAGE_HEADERS = [
    "station_id", "display_no", "station_title", "primary_stream",
    "secondary_streams", "structural_2020_2024_requirement",
    "current_2024_freeze_requirement", "official_release_watch",
    "update_trigger", "station_home", "display_26_output", "prelims_use",
    "mains_use", "coverage_status", "auditor_status", "notes",
]

EXPECTED_VISUAL_DENSITY_HEADERS = [
    "station_id", "display_no", "station_title",
    "master_visual_from_matrix", "minimum_visual_load",
    "scene_requirement", "raster_requirement", "data_twin_requirement",
    "hand_redraw_requirement", "image_register_requirement",
    "source_surface_figure_count", "built_surface_figure_count",
    "built_surface_raster_count", "human_proof_status", "visual_status",
    "auditor_status", "notes",
]

EXPECTED_MATHEMATICS_HEADERS = [
    "station_id", "display_no", "station_title", "topic_data_form",
    "math_class", "formula_family", "formula_text",
    "symbols_and_terms_to_define", "symbol_table",
    "derivation_requirement", "worked_example_requirement",
    "unit_of_result", "graph_or_table_link", "practical_use_requirement",
    "common_error_to_test", "research_status", "auditor_status", "notes",
]

EXPECTED_FACT_COVERAGE_HEADERS = [
    "station_id", "display_no", "station_title",
    "claim_classes_to_verify", "candidate_myth_or_trap",
    "fact_check_card_requirement", "myth_section_requirement",
    "calculation_check", "source_rule", "coverage_status",
    "auditor_status", "notes",
]

EXPECTED_FACT_LEDGER_HEADERS = [
    "claim_id", "display_no", "station_id", "subtopic_ids", "claim_text",
    "claim_type", "verdict", "evidence_summary", "official_source_title",
    "official_source_locator", "source_page_or_table",
    "source_opened_date", "calculation_record", "myth_or_trap_text",
    "correct_statement", "page_treatment", "current_id", "question_ids",
    "reviewer", "auditor_status", "notes",
]

EXPECTED_REPRESENTATION_HEADERS = [
    "subtopic_id", "display_no", "station_id", "station_title",
    "subtopic_title", "topic_data_form", "primary_representation",
    "secondary_representation", "smart_diagram_type",
    "table_requirement", "categorized_bullet_requirement", "math_class",
    "math_requirement", "fact_check_requirement", "myth_candidate_rule",
    "image_or_scene_requirement", "svg_component_id", "page_home",
    "evidence_needed_before_build", "subtopic_specific_difference",
    "scene_override_reason", "d2_lock_status", "build_status",
    "auditor_status", "notes",
]

EXPECTED_TERM_HEADERS = [
    "term_id", "display_no", "station_id", "subtopic_ids", "term_en",
    "term_hi_devanagari", "term_hi_transliteration", "hindi_term_status",
    "devanagari_proof_status", "symbol_or_abbreviation", "definition_en",
    "definition_hi", "false_friend_or_confusion", "formula_or_number_link",
    "example_context", "source_title", "source_locator",
    "source_page_or_table", "source_opened_date", "verification_status",
    "auditor_status", "notes",
]

EXPECTED_BUILD_PROVENANCE_HEADERS = [
    "build_id", "build_datetime_utc", "source_commit", "builder_name",
    "builder_version_or_commit", "build_command", "exit_code",
    "input_files_and_sha256", "output_path", "output_sha256", "display_no",
    "station_ids", "story_ids", "unit_ids", "output_bytes",
    "auditor_status", "notes",
]

EXPECTED_OFFICIAL_SOURCE_HEADERS = [
    "source_id", "source_family", "title", "publisher", "jurisdiction",
    "release_date", "series_or_base", "release_status", "official_locator",
    "deposited_file_path", "file_sha256", "file_bytes", "page_count",
    "source_opened_date", "primary_display_range", "station_ids",
    "permitted_use", "verification_status", "auditor_status", "notes",
]

EXPECTED_EXAMINATION_SOURCE_HEADERS = [
    "exam_source_id", "exam_track", "stage", "document_type", "exam_year",
    "paper_or_notification", "title", "issuing_authority",
    "official_locator", "deposited_file_path", "file_sha256", "file_bytes",
    "page_count", "source_opened_date", "syllabus_or_pattern_status",
    "key_status", "extraction_status", "auditor_status", "notes",
]

EXPECTED_RESEARCH_REGISTER_HEADERS = [
    "request_id", "title", "request_file", "expected_result_file",
    "scope_ids", "suggested_owner", "priority", "dependencies",
    "request_status", "result_status", "ingestion_status",
    "auditor_status", "notes",
]

EXPECTED_ASSET_HEADERS = [
    "asset_id", "display_no", "station_id", "subtopic_id", "chapter_file",
    "station_anchor", "asset_title", "representation", "creation_route",
    "aspect_ratio", "canvas_or_pixel_target", "facts_must_carry",
    "prompt_or_spec_status", "source_status",
    "licence_or_ownership_status", "typography_rule", "alt_text_status",
    "build_status", "auditor_status", "chief_architect_amendment",
    "auditor2_amendment", "notes",
]

EXPECTED_OMNI_QUEUE_HEADERS = [
    "omni_queue_id", "asset_id", "display_no", "station_id",
    "subtopic_id", "chapter_file", "station_anchor", "subject_seed",
    "representation", "aspect_ratio", "required_dimensions",
    "decision_required", "facts_to_lock_before_prompt",
    "prohibited_content", "prompt_status", "auditor_status", "notes",
]

EXPECTED_STORY_HEADERS = [
    "story_id", "level", "display_no", "station_id", "scope", "persona",
    "user_story", "benefit", "acceptance_criteria", "negative_test",
    "test_command", "dependencies", "dev_status", "auditor_status",
    "notes",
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


def repo_path(root, value):
    """Resolve a ledger path on POSIX and Windows authored trees.

    Ledger authors may have written a backslash separator on Windows. The
    audit normalises separators at read time so the same pushed tree gives
    the same result in Linux CI and on a Windows workstation. Canonical
    ledgers should still store forward slashes.
    """
    cleaned = (value or "").strip().replace("\\", "/")
    if not cleaned:
        return Path(root) / "__missing_path__"
    candidate = Path(cleaned)
    return candidate if candidate.is_absolute() else Path(root) / candidate


def load_tsv(path):
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return reader.fieldnames or [], list(reader)


def parse_iso_date(value):
    try:
        return date.fromisoformat((value or "").strip())
    except ValueError:
        return None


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
    subtopic_path = root / "economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv"
    question_coverage_path = root / "economy/research/QUESTION-COVERAGE-LEDGER-01.tsv"
    question_path = root / "economy/research/QUESTION-LEDGER-01.tsv"
    mains_path = root / "economy/research/MAINS-ANSWER-LEDGER-01.tsv"
    current_evidence_path = root / "economy/research/CURRENT-EVIDENCE-LEDGER-01.tsv"
    current_coverage_path = root / "economy/research/CURRENT-COVERAGE-MATRIX-01.tsv"
    visual_density_path = root / "economy/research/VISUAL-DENSITY-LEDGER-01.tsv"
    mathematics_path = root / "economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv"
    fact_coverage_path = root / "economy/research/FACT-MYTH-COVERAGE-01.tsv"
    fact_ledger_path = root / "economy/research/FACT-CHECK-LEDGER-01.tsv"
    number_ledger_path = root / "economy/research/ECONOMY-NUMBER-LEDGER-01.tsv"
    representation_path = root / "economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv"
    term_ledger_path = root / "economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv"
    build_provenance_path = root / "economy/research/BUILD-PROVENANCE-LEDGER-01.tsv"
    official_source_path = root / "economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv"
    examination_source_path = root / "economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv"
    research_register_path = root / "economy/research/RESEARCH-REGISTER-01.tsv"
    asset_ledger_path = root / "economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv"
    omni_queue_path = root / "economy/assets/OMNI-IMAGE-PROMPT-QUEUE-01.tsv"
    story_ledger_path = root / "economy/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv"
    for path in [
        architecture_path, station_path, schemes_path, resource_path,
        subtopic_path, question_coverage_path, question_path, mains_path,
        current_evidence_path, current_coverage_path, visual_density_path,
        mathematics_path, fact_coverage_path, fact_ledger_path,
        number_ledger_path, representation_path, term_ledger_path,
        build_provenance_path, official_source_path, examination_source_path,
        research_register_path, asset_ledger_path, omni_queue_path,
        story_ledger_path,
    ]:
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
    if len(resource_rows) != EXPECTED_RESOURCE_ROWS:
        bad(
            f"resource manifest has {len(resource_rows)} rows, "
            f"expected {EXPECTED_RESOURCE_ROWS}"
        )
    deposited = 0
    for row in resource_rows:
        if row.get("deposit_status") == "DEPOSITED":
            deposited += 1
            relative = row.get("file_path", "")
            resource_file = repo_path(root, relative)
            if not relative or not resource_file.exists():
                fail(f"{row.get('resource_id')}: deposited file does not exist: {relative}")
                continue
            if row.get("file_sha256") and row["file_sha256"] != sha256_file(resource_file):
                fail(f"{row.get('resource_id')}: file_sha256 does not match deposited file")
            for field in ["title", "author", "edition", "source_class", "permitted_use"]:
                if not row.get(field):
                    fail(f"{row.get('resource_id')}: deposited row lacks {field}")
    if deposited != EXPECTED_RESOURCE_ROWS:
        fail(
            f"resource intake incomplete: {deposited} of "
            f"{EXPECTED_RESOURCE_ROWS} rows are DEPOSITED"
        )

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

    _subtopic_headers, subtopic_rows = load_tsv(subtopic_path)
    expected_subtopic_ids = []
    for station_id in architecture:
        expected_subtopic_ids.extend(
            f"{station_id}.{number}" for number in range(1, 5)
        )
    subtopic_ids = [row.get("subtopic_id", "") for row in subtopic_rows]
    if subtopic_ids != expected_subtopic_ids:
        bad("subtopic blueprint IDs are not the 624 station subtopics in order")
    valid_subtopics = set(expected_subtopic_ids)

    def split_ids(value):
        return [
            item.strip() for item in re.split(r"[;,]", value or "")
            if item.strip()
        ]

    question_coverage_headers, question_coverage_rows = load_tsv(
        question_coverage_path
    )
    if question_coverage_headers != EXPECTED_QUESTION_COVERAGE_HEADERS:
        bad("question coverage ledger headers do not match the frozen schema")
    if [row.get("subtopic_id", "") for row in question_coverage_rows] != expected_subtopic_ids:
        bad("question coverage ledger does not contain the 624 subtopics in order")
    prelims_model_targets = 0
    tier_a_candidates = 0
    tier_b_primary = 0
    for row in question_coverage_rows:
        for field in ["upsc_prelims_model_target", "mppsc_prelims_model_target"]:
            try:
                prelims_model_targets += int(row.get(field) or 0)
            except ValueError:
                bad(f"{row.get('subtopic_id')}: non integer {field}")
        if row.get("tier_a_candidate") == "YES":
            tier_a_candidates += 1
        if row.get("mains_role") == "TIER_B_BLUEPRINT_PRIMARY":
            tier_b_primary += 1
        if row.get("station_id") not in valid_stations:
            bad(f"{row.get('subtopic_id')}: question coverage station does not resolve")
    if prelims_model_targets != 936:
        bad(f"question coverage Prelims model targets total {prelims_model_targets}, expected 936")
    if tier_a_candidates != 104:
        bad(f"question coverage Tier A candidates total {tier_a_candidates}, expected 104")
    if tier_b_primary != 156:
        bad(f"question coverage Tier B primary rows total {tier_b_primary}, expected 156")

    question_headers, question_rows = load_tsv(question_path)
    if question_headers != EXPECTED_QUESTION_HEADERS:
        bad("question ledger headers do not match the frozen schema")
    question_ids = [row.get("question_id", "") for row in question_rows]
    if len(set(question_ids)) != len(question_ids):
        bad("question ledger contains duplicate question_id values")
    question_classes = Counter()
    allowed_classes = {"PYQ_OFFICIAL", "PYQ_REGISTER_ONLY", "MODEL", "CURRENT_MODEL"}
    for row in question_rows:
        question_id = row.get("question_id", "")
        question_class = row.get("question_class", "")
        question_classes[question_class] += 1
        if question_class not in allowed_classes:
            bad(f"{question_id}: unknown question_class {question_class!r}")
            continue
        if row.get("station_id") not in valid_stations:
            fail(f"{question_id}: station does not resolve")
        for subtopic_id in split_ids(row.get("subtopic_ids")):
            if subtopic_id not in valid_subtopics:
                fail(f"{question_id}: subtopic does not resolve: {subtopic_id}")
        if question_class == "PYQ_OFFICIAL":
            for field in [
                "exam_year", "paper", "question_text_or_locator",
                "source_paper_path_or_url", "source_opened_date",
            ]:
                if not row.get(field):
                    fail(f"{question_id}: PYQ_OFFICIAL row lacks {field}")
            if row.get("stage") == "PRELIMS":
                if not row.get("options_text"):
                    fail(f"{question_id}: PYQ_OFFICIAL Prelims row lacks options_text")
                if not row.get("key_source_locator") and "NO_OFFICIAL_KEY_PUBLISHED" not in row.get("notes", ""):
                    fail(f"{question_id}: PYQ_OFFICIAL Prelims row lacks an official key locator")
        if question_class == "PYQ_REGISTER_ONLY" and row.get("answer_status") == "PUBLISHED":
            fail(f"{question_id}: PYQ_REGISTER_ONLY row is marked PUBLISHED")
        if question_class in {"MODEL", "CURRENT_MODEL"}:
            if "MOD" not in question_id:
                fail(f"{question_id}: model question ID does not contain MOD")
            if not row.get("trend_basis"):
                fail(f"{question_id}: model question lacks trend_basis")
            if question_class == "CURRENT_MODEL" and not row.get("current_affairs_ids"):
                fail(f"{question_id}: CURRENT_MODEL row lacks current_affairs_ids")
        if row.get("mains_tier") == "TIER_A_HANDWRITTEN" and row.get("answer_status") in {"COMPLETED", "PUBLISHED"}:
            if row.get("handwriting_status") != "GENUINE_INK_VERIFIED":
                fail(f"{question_id}: completed Tier A answer lacks GENUINE_INK_VERIFIED")
            for field in ["diagram_status", "transcript_status", "examiner_review_status"]:
                if not row.get(field, "").startswith("PASS"):
                    fail(f"{question_id}: completed Tier A answer lacks PASS in {field}")
    if not question_rows:
        fail("question ledger has zero actual question rows; Displays 27 and 28 cannot generate")

    mains_headers, mains_rows = load_tsv(mains_path)
    if mains_headers != EXPECTED_MAINS_HEADERS:
        bad("Mains answer ledger headers do not match the frozen schema")
    mains_ids = [row.get("answer_slot_id", "") for row in mains_rows]
    if len(set(mains_ids)) != len(mains_ids):
        bad("Mains answer ledger contains duplicate answer_slot_id values")
    mains_tiers = Counter(row.get("tier", "") for row in mains_rows)
    if mains_tiers != Counter({"TIER_A_HANDWRITTEN": 104, "TIER_B_BLUEPRINT": 156}):
        bad(f"Mains answer tier counts differ from Architecture 05: {dict(mains_tiers)}")
    hindi_tier_a = 0
    tier_a_completed = 0
    for row in mains_rows:
        slot_id = row.get("answer_slot_id", "")
        if row.get("primary_station_id") not in valid_stations:
            bad(f"{slot_id}: primary station does not resolve")
        for subtopic_id in split_ids(row.get("linked_subtopic_ids")):
            if subtopic_id not in valid_subtopics:
                bad(f"{slot_id}: linked subtopic does not resolve: {subtopic_id}")
        if row.get("tier") == "TIER_A_HANDWRITTEN":
            if row.get("language_requirement") == "HINDI_REQUIRED":
                hindi_tier_a += 1
            if row.get("production_status") == "COMPLETED":
                tier_a_completed += 1
                if row.get("handwriting_mode") != "GENUINE_INK_LAYER_PLUS_TYPED_TRANSCRIPT":
                    fail(f"{slot_id}: completed Tier A slot does not use the genuine ink standard")
                if not row.get("question_id"):
                    fail(f"{slot_id}: completed Tier A slot lacks question_id")
    if hindi_tier_a != 26:
        bad(f"Mains answer ledger Hindi Tier A slots total {hindi_tier_a}, expected 26")
    if tier_a_completed == 0:
        fail("Mains Tier A production incomplete: 0 of 104 handwritten slots are COMPLETED")

    current_evidence_headers, current_evidence_rows = load_tsv(
        current_evidence_path
    )
    if current_evidence_headers != EXPECTED_CURRENT_EVIDENCE_HEADERS:
        bad("current evidence ledger headers do not match the frozen schema")
    current_verified = 0
    for row in current_evidence_rows:
        current_id = row.get("current_id", "")
        if row.get("station_id") not in valid_stations:
            fail(f"{current_id}: station does not resolve")
        for subtopic_id in split_ids(row.get("subtopic_ids")):
            if subtopic_id not in valid_subtopics:
                fail(f"{current_id}: subtopic does not resolve: {subtopic_id}")
        if row.get("verification_status") == "VERIFIED":
            current_verified += 1
            for field in [
                "event_date", "indicator_or_series",
                "base_year_or_price_basis", "series_vintage",
                "release_status", "release_date",
                "official_source_title", "official_source_locator",
                "source_page_or_table", "source_opened_date",
                "next_review_date",
            ]:
                if not row.get(field):
                    fail(f"{current_id}: VERIFIED current row lacks {field}")
            not_applicable_fields = [
                field for field in [
                    "indicator_or_series", "base_year_or_price_basis",
                    "series_vintage", "release_status", "release_date",
                    "source_page_or_table",
                ]
                if row.get(field) == "NOT_APPLICABLE"
            ]
            if not_applicable_fields and not row.get("notes"):
                fail(
                    f"{current_id}: NOT_APPLICABLE current fields require an explanatory note: "
                    + ", ".join(not_applicable_fields)
                )
            next_review = parse_iso_date(row.get("next_review_date"))
            if next_review is None:
                fail(f"{current_id}: VERIFIED current row has invalid next_review_date")
            elif next_review < date.today():
                fail(
                    f"{current_id}: VERIFIED current row is past next_review_date "
                    f"{row.get('next_review_date')}"
                )
    current_rows_by_id = {
        row.get("current_id", ""): row
        for row in current_evidence_rows
        if row.get("current_id")
    }
    for row in question_rows:
        if row.get("question_class") != "CURRENT_MODEL":
            continue
        question_id = row.get("question_id", "")
        for current_id in split_ids(row.get("current_affairs_ids")):
            linked = current_rows_by_id.get(current_id)
            if linked is None:
                fail(f"{question_id}: linked current row does not resolve: {current_id}")
                continue
            linked_review = parse_iso_date(linked.get("next_review_date"))
            if linked_review is not None and linked_review < date.today():
                fail(
                    f"{question_id}: CURRENT_MODEL question is past linked current "
                    f"review date {linked.get('next_review_date')}"
                )
    if current_verified == 0:
        fail("current evidence ledger has zero VERIFIED rows")

    current_coverage_headers, current_coverage_rows = load_tsv(
        current_coverage_path
    )
    if current_coverage_headers != EXPECTED_CURRENT_COVERAGE_HEADERS:
        bad("current coverage matrix headers do not match the frozen schema")
    if [row.get("station_id", "") for row in current_coverage_rows] != list(architecture):
        bad("current coverage matrix does not contain the 156 stations in order")
    current_closed = sum(
        row.get("coverage_status") == "CLOSED" for row in current_coverage_rows
    )

    visual_headers, visual_rows = load_tsv(visual_density_path)
    if visual_headers != EXPECTED_VISUAL_DENSITY_HEADERS:
        bad("visual density ledger headers do not match the frozen schema")
    if [row.get("station_id", "") for row in visual_rows] != list(architecture):
        bad("visual density ledger does not contain the 156 stations in order")
    visual_proofed = 0
    for row in visual_rows:
        if row.get("human_proof_status") == "PASS":
            visual_proofed += 1
            for field in ["built_surface_figure_count", "built_surface_raster_count"]:
                try:
                    int(row.get(field) or "")
                except ValueError:
                    fail(f"{row.get('station_id')}: proofed visual row lacks integer {field}")
    if visual_proofed == 0:
        fail("visual density ledger has zero stations proofed on the built surface")

    mathematics_headers, mathematics_rows = load_tsv(mathematics_path)
    if mathematics_headers != EXPECTED_MATHEMATICS_HEADERS:
        bad("mathematics coverage ledger headers do not match the frozen schema")
    if [row.get("station_id", "") for row in mathematics_rows] != list(architecture):
        bad("mathematics coverage ledger does not contain the 156 stations in order")
    mathematics_researched = 0
    for row in mathematics_rows:
        if row.get("research_status") == "RESEARCHED":
            mathematics_researched += 1
            for field in [
                "formula_family", "symbols_and_terms_to_define",
                "worked_example_requirement", "practical_use_requirement",
            ]:
                if not row.get(field):
                    fail(f"{row.get('station_id')}: researched mathematics row lacks {field}")
            if row.get("derivation_requirement") == "NO_DERIVATION_WITH_REASON":
                if not (row.get("formula_text") or "").startswith("NO_FORMULA:"):
                    fail(
                        f"{row.get('station_id')}: no derivation mathematics row lacks "
                        "a NO_FORMULA reason in formula_text"
                    )
                for field in ["symbol_table", "unit_of_result"]:
                    if row.get(field) == "NOT_APPLICABLE" and not row.get("notes"):
                        fail(
                            f"{row.get('station_id')}: NOT_APPLICABLE mathematics field "
                            f"{field} requires an explanatory note"
                        )
            else:
                for field in ["formula_text", "symbol_table", "unit_of_result"]:
                    if not row.get(field) or row.get(field) == "NOT_APPLICABLE":
                        fail(
                            f"{row.get('station_id')}: researched mathematics row lacks {field}"
                        )

    fact_coverage_headers, fact_coverage_rows = load_tsv(fact_coverage_path)
    if fact_coverage_headers != EXPECTED_FACT_COVERAGE_HEADERS:
        bad("fact and myth coverage ledger headers do not match the frozen schema")
    if [row.get("station_id", "") for row in fact_coverage_rows] != list(architecture):
        bad("fact and myth coverage ledger does not contain the 156 stations in order")
    fact_coverage_researched = sum(
        row.get("coverage_status") == "RESEARCHED" for row in fact_coverage_rows
    )

    fact_headers, fact_rows = load_tsv(fact_ledger_path)
    if fact_headers != EXPECTED_FACT_LEDGER_HEADERS:
        bad("fact check ledger headers do not match the frozen schema")
    fact_claim_ids = [row.get("claim_id", "") for row in fact_rows]
    if len(set(fact_claim_ids)) != len(fact_claim_ids):
        bad("fact check ledger contains duplicate claim_id values")
    fact_verdicts = Counter()
    for row in fact_rows:
        claim_id = row.get("claim_id", "")
        fact_verdicts[row.get("verdict", "")] += 1
        if row.get("station_id") not in valid_stations:
            fail(f"{claim_id}: fact claim station does not resolve")
        for subtopic_id in split_ids(row.get("subtopic_ids")):
            if subtopic_id not in valid_subtopics:
                fail(f"{claim_id}: fact claim subtopic does not resolve: {subtopic_id}")
        if row.get("verdict") not in {"", "UNVERIFIED"}:
            for field in [
                "evidence_summary", "official_source_title",
                "official_source_locator", "source_page_or_table",
                "source_opened_date", "correct_statement",
            ]:
                if not row.get(field):
                    fail(f"{claim_id}: verified fact claim lacks {field}")
        if row.get("page_treatment") == "MYTH_CARD" and not row.get("myth_or_trap_text"):
            fail(f"{claim_id}: MYTH_CARD row lacks documented myth_or_trap_text")
    if mathematics_researched == 0 and not fact_rows:
        fail(
            "mathematics and fact research incomplete: mathematics researched "
            f"{mathematics_researched} of 156; fact claims {len(fact_rows)}"
        )

    number_headers, number_rows = load_tsv(number_ledger_path)
    if number_headers != EXPECTED_NUMBER_HEADERS:
        bad("economy number ledger headers do not match the frozen schema")
    number_ids = [row.get("number_id", "") for row in number_rows]
    if len(set(number_ids)) != len(number_ids):
        bad("economy number ledger contains duplicate number_id values")
    number_rows_by_id = {
        row.get("number_id", ""): row for row in number_rows if row.get("number_id")
    }
    valid_claim_ids = set(fact_claim_ids)
    valid_current_ids = {
        row.get("current_id", "") for row in current_evidence_rows if row.get("current_id")
    }
    number_verified = 0
    number_required_verified = [
        "indicator_name", "value_text", "period_label", "geography", "unit",
        "base_year_or_price_basis", "definition_or_series", "series_vintage",
        "series_break_status", "release_status", "source_title",
        "source_publisher", "source_locator", "source_page_or_table",
        "source_opened_date", "quoted_or_computed", "rounding_rule",
        "page_home", "data_twin_locator", "next_review_date",
    ]
    allowed_series_breaks = {
        "CURRENT_SERIES",
        "OFFICIAL_LINKED_BACK_SERIES",
        "BACK_SERIES_PENDING_DECEMBER_2026",
        "SUPERSEDED_SERIES_HISTORICAL_ONLY",
        "NOT_APPLICABLE",
    }
    denominator_markers = (
        "%", "percent", "per cent", "percentage", "ratio", "index", "rate",
        "share", "per capita", "per 1000", "per lakh", "per 100000",
    )
    for row in number_rows:
        number_id = row.get("number_id", "")
        station_id = row.get("station_id", "")
        id_match = re.fullmatch(r"NUM-(E\d{2}-S[1-6])-\d{3,}", number_id)
        if not id_match:
            bad(f"{number_id or 'BLANK'}: number_id does not follow NUM-STATION-NNN")
        elif id_match.group(1) != station_id:
            bad(f"{number_id}: number_id station does not match station_id {station_id}")
        if station_id not in valid_stations:
            fail(f"{number_id}: number station does not resolve")
        for subtopic_id in split_ids(row.get("subtopic_ids")):
            if subtopic_id not in valid_subtopics:
                fail(f"{number_id}: number subtopic does not resolve: {subtopic_id}")
        if row.get("claim_id") and row.get("claim_id") not in valid_claim_ids:
            fail(f"{number_id}: linked fact claim does not resolve: {row.get('claim_id')}")
        if row.get("current_id") and row.get("current_id") not in valid_current_ids:
            fail(f"{number_id}: linked current row does not resolve: {row.get('current_id')}")
        if not row.get("value_text") and not row.get("numeric_value"):
            fail(f"{number_id}: number row has neither value_text nor numeric_value")
        if row.get("numeric_value"):
            try:
                Decimal(row["numeric_value"].replace(",", ""))
            except (InvalidOperation, ValueError):
                bad(f"{number_id}: numeric_value is not machine parseable")
        if row.get("quoted_or_computed") == "COMPUTED":
            if not row.get("calculation_formula"):
                fail(f"{number_id}: COMPUTED number lacks calculation_formula")
            input_ids = split_ids(row.get("input_number_ids"))
            if not input_ids:
                fail(f"{number_id}: COMPUTED number lacks input_number_ids")
            for input_id in input_ids:
                if input_id not in number_rows_by_id:
                    fail(f"{number_id}: computed input does not resolve: {input_id}")
            input_geographies = {
                number_rows_by_id[input_id].get("geography", "").strip()
                for input_id in input_ids
                if input_id in number_rows_by_id
                and number_rows_by_id[input_id].get("geography", "").strip()
            }
            row_geography = (row.get("geography") or "").strip()
            explicit_comparison_basis = bool(
                row.get("comparison_group_id")
                and row.get("comparability_note")
                and row_geography
                and all(
                    geography.lower() in row_geography.lower()
                    for geography in input_geographies
                )
            )
            if len(input_geographies) > 1 and not explicit_comparison_basis:
                fail(
                    f"{number_id}: computed inputs disagree on geography without "
                    "an explicit comparison basis"
                )
            if (
                len(input_geographies) == 1
                and row_geography
                and row_geography not in input_geographies
                and not explicit_comparison_basis
            ):
                fail(
                    f"{number_id}: computed row geography does not match input geography"
                )
        if row.get("verification_status") == "VERIFIED":
            number_verified += 1
            for field in number_required_verified:
                if not row.get(field):
                    fail(f"{number_id}: VERIFIED number lacks {field}")
            not_applicable_fields = [
                field for field in number_required_verified
                if row.get(field) == "NOT_APPLICABLE"
            ]
            if not_applicable_fields and not row.get("notes"):
                fail(
                    f"{number_id}: NOT_APPLICABLE number fields require an explanatory note: "
                    + ", ".join(not_applicable_fields)
                )
            unit_and_indicator = (
                f"{row.get('unit', '')} {row.get('indicator_name', '')}".lower()
            )
            if any(marker in unit_and_indicator for marker in denominator_markers):
                if not row.get("denominator_label"):
                    fail(f"{number_id}: rate, ratio, share or index number lacks denominator_label")
            if row.get("series_break_status") not in allowed_series_breaks:
                fail(
                    f"{number_id}: unknown series_break_status "
                    f"{row.get('series_break_status')!r}"
                )
            if row.get("series_break_status") in {
                "OFFICIAL_LINKED_BACK_SERIES",
                "BACK_SERIES_PENDING_DECEMBER_2026",
                "SUPERSEDED_SERIES_HISTORICAL_ONLY",
            } and not row.get("comparability_note"):
                fail(f"{number_id}: linked or superseded series number lacks comparability_note")
            next_review = parse_iso_date(row.get("next_review_date"))
            if next_review is None:
                fail(f"{number_id}: VERIFIED number has invalid next_review_date")
            elif next_review < date.today():
                fail(
                    f"{number_id}: VERIFIED number is past next_review_date "
                    f"{row.get('next_review_date')}"
                )
            national_accounts_text = (
                f"{row.get('indicator_name', '')} "
                f"{row.get('definition_or_series', '')} "
                f"{row.get('series_vintage', '')}"
            ).lower()
            national_accounts_markers = (
                "national accounts", "gdp", "gva", "gsdp", "nsdp",
                "gross domestic product", "gross state domestic product",
            )
            if (
                row.get("series_break_status") == "OFFICIAL_LINKED_BACK_SERIES"
                and any(marker in national_accounts_text for marker in national_accounts_markers)
            ):
                opened = parse_iso_date(row.get("source_opened_date"))
                if (
                    "back series" not in (row.get("source_title") or "").lower()
                    or opened is None
                    or opened < date(2026, 12, 1)
                ):
                    fail(
                        f"{number_id}: national accounts linked back series is not "
                        "available before December 2026"
                    )
    if number_verified == 0:
        fail("economy number ledger has zero VERIFIED data values")

    asset_headers, asset_rows = load_tsv(asset_ledger_path)
    if asset_headers != EXPECTED_ASSET_HEADERS:
        bad("SVG and image asset ledger headers do not match the frozen schema")
    asset_ids = [row.get("asset_id", "") for row in asset_rows]
    if len(asset_rows) != 936 or len(set(asset_ids)) != 936:
        bad(f"asset ledger has {len(asset_rows)} rows and {len(set(asset_ids))} unique IDs, expected 936")
    asset_master = sum(asset_id.endswith("-MASTER") for asset_id in asset_ids)
    asset_hand = sum(asset_id.endswith("-HAND") for asset_id in asset_ids)
    asset_components = sum(asset_id.endswith("-COMP") for asset_id in asset_ids)
    if (asset_master, asset_hand, asset_components) != (156, 156, 624):
        bad(
            "asset ledger composition differs from Architecture 06: "
            f"master={asset_master} hand={asset_hand} components={asset_components}"
        )
    valid_assets = set(asset_ids)
    assets_built = 0
    for row in asset_rows:
        asset_id = row.get("asset_id", "")
        if row.get("station_id") not in valid_stations:
            bad(f"{asset_id}: asset station does not resolve")
        subtopic_id = row.get("subtopic_id", "")
        if subtopic_id not in {"STATION_LEVEL", "ALL_FOUR"} and subtopic_id not in valid_subtopics:
            bad(f"{asset_id}: asset subtopic does not resolve: {subtopic_id}")
        if row.get("build_status") in {"BUILT", "SERVED"}:
            assets_built += 1
            if row.get("alt_text_status") == "NOT_WRITTEN":
                fail(f"{asset_id}: built asset lacks alt text")

    representation_headers, representation_rows = load_tsv(representation_path)
    if representation_headers != EXPECTED_REPRESENTATION_HEADERS:
        bad("subtopic representation ledger headers do not match the frozen schema")
    if [row.get("subtopic_id", "") for row in representation_rows] != expected_subtopic_ids:
        bad("subtopic representation ledger does not contain the 624 subtopics in order")
    representations_built = 0
    locked_differences = {}
    for row in representation_rows:
        if row.get("svg_component_id") not in valid_assets:
            bad(
                f"{row.get('subtopic_id')}: representation component does not resolve: "
                f"{row.get('svg_component_id')}"
            )
        d2_locked = row.get("d2_lock_status") in {"D2_LOCKED", "D2_AMENDED"}
        if d2_locked or row.get("build_status") == "BUILT":
            if not row.get("subtopic_specific_difference"):
                fail(
                    f"{row.get('subtopic_id')}: D2 locked representation lacks "
                    "subtopic_specific_difference"
                )
            else:
                locked_differences.setdefault(row.get("station_id"), []).append(
                    row.get("subtopic_specific_difference")
                )
            representation_text = " ".join(
                row.get(field, "")
                for field in [
                    "primary_representation", "secondary_representation",
                    "smart_diagram_type",
                ]
            )
            scene_requested = "SCENE" in row.get("image_or_scene_requirement", "")
            account_stamp = any(
                marker in representation_text
                for marker in ["ACCOUNT_FLOW", "ACCOUNT_LEDGER_TABLE"]
            )
            if scene_requested and account_stamp and not row.get("scene_override_reason"):
                fail(
                    f"{row.get('subtopic_id')}: scene requirement uses an account "
                    "carrier without scene_override_reason"
                )
        if row.get("build_status") == "BUILT":
            representations_built += 1
            if not d2_locked:
                fail(
                    f"{row.get('subtopic_id')}: built representation is not D2 locked"
                )
    for station_id, differences in locked_differences.items():
        if len(differences) == 4 and len(set(differences)) < 4:
            fail(
                f"{station_id}: D2 locked subtopic representations do not state "
                "four distinct subtopic differences"
            )
    if representations_built == 0 and assets_built == 0:
        fail(
            "representation and asset build incomplete: representations built "
            f"{representations_built} of 624; assets built {assets_built} of 936"
        )

    omni_headers, omni_rows = load_tsv(omni_queue_path)
    if omni_headers != EXPECTED_OMNI_QUEUE_HEADERS:
        bad("Omni image prompt queue headers do not match the frozen schema")
    for row in omni_rows:
        if row.get("asset_id") not in valid_assets:
            bad(f"{row.get('omni_queue_id')}: Omni asset does not resolve")
    omni_released = sum(row.get("prompt_status") == "RELEASED" for row in omni_rows)

    research_headers, research_rows = load_tsv(research_register_path)
    if research_headers != EXPECTED_RESEARCH_REGISTER_HEADERS:
        bad("research register headers do not match the frozen schema")
    expected_request_ids = [f"RR-{number:02d}" for number in range(1, 43)]
    if [row.get("request_id", "") for row in research_rows] != expected_request_ids:
        bad("research register does not contain RR-01 to RR-42 in order")
    research_results_received = 0
    research_ingested = 0
    for row in research_rows:
        request_id = row.get("request_id", "")
        request_file = repo_path(root, row.get("request_file", ""))
        expected_result = repo_path(root, row.get("expected_result_file", ""))
        if not request_file.exists():
            bad(f"{request_id}: request file does not exist: {row.get('request_file')}")
        if request_file.name != expected_result.name:
            bad(f"{request_id}: request and expected result base names differ")
        if row.get("result_status") != "NOT_RECEIVED":
            research_results_received += 1
            if not expected_result.exists() and row.get("result_status") != "RECEIVED_COMBINED_FILE":
                fail(f"{request_id}: result marked received but expected result file is absent")
        if row.get("ingestion_status") == "COMPLETED":
            research_ingested += 1
    if research_ingested == 0:
        fail("research ingestion incomplete: 0 of 42 numbered requests are COMPLETED")

    term_headers, term_rows = load_tsv(term_ledger_path)
    if term_headers != EXPECTED_TERM_HEADERS:
        bad("term and glossary ledger headers do not match the frozen schema")
    term_ids = [row.get("term_id", "") for row in term_rows]
    if len(set(term_ids)) != len(term_ids):
        bad("term and glossary ledger contains duplicate term_id values")
    term_verified = 0
    for row in term_rows:
        term_id = row.get("term_id", "")
        if row.get("station_id") not in valid_stations:
            fail(f"{term_id}: term station does not resolve")
        for subtopic_id in split_ids(row.get("subtopic_ids")):
            if subtopic_id not in valid_subtopics:
                fail(f"{term_id}: term subtopic does not resolve: {subtopic_id}")
        if row.get("verification_status") == "VERIFIED":
            term_verified += 1
            for field in [
                "term_en", "definition_en", "source_title", "source_locator",
                "source_page_or_table", "source_opened_date",
            ]:
                if not row.get(field):
                    fail(f"{term_id}: VERIFIED term lacks {field}")
            if row.get("hindi_term_status") == "VERIFIED":
                for field in [
                    "term_hi_devanagari", "definition_hi",
                    "devanagari_proof_status",
                ]:
                    if not row.get(field):
                        fail(f"{term_id}: verified Hindi term lacks {field}")
                if row.get("devanagari_proof_status") != "PASS":
                    fail(f"{term_id}: verified Hindi term lacks Devanagari PASS")
            elif row.get("hindi_term_status") != "NOT_APPLICABLE" or not row.get("notes"):
                fail(
                    f"{term_id}: VERIFIED term lacks a verified Hindi term or a "
                    "reasoned NOT_APPLICABLE Hindi status"
                )
    if term_verified == 0:
        fail("term and Hindi glossary has zero VERIFIED rows")

    build_headers, build_rows = load_tsv(build_provenance_path)
    if build_headers != EXPECTED_BUILD_PROVENANCE_HEADERS:
        bad("build provenance ledger headers do not match the frozen schema")
    build_ids = [row.get("build_id", "") for row in build_rows]
    if len(set(build_ids)) != len(build_ids):
        bad("build provenance ledger contains duplicate build_id values")
    for row in build_rows:
        build_id = row.get("build_id", "")
        for field in [
            "build_datetime_utc", "source_commit", "builder_name",
            "build_command", "exit_code", "input_files_and_sha256",
            "output_path", "output_sha256", "output_bytes",
        ]:
            if not row.get(field):
                fail(f"{build_id}: build provenance row lacks {field}")
        if row.get("exit_code") not in {"", "0"}:
            fail(f"{build_id}: build provenance row records a failed build")

    official_headers, official_rows = load_tsv(official_source_path)
    if official_headers != EXPECTED_OFFICIAL_SOURCE_HEADERS:
        bad("official source inventory headers do not match the frozen schema")
    official_ids = [row.get("source_id", "") for row in official_rows]
    if len(set(official_ids)) != len(official_ids):
        bad("official source inventory contains duplicate source_id values")
    official_verified = 0
    for row in official_rows:
        source_id = row.get("source_id", "")
        for station_id in split_ids(row.get("station_ids")):
            if station_id not in valid_stations:
                fail(f"{source_id}: official source station does not resolve: {station_id}")
        if row.get("verification_status") == "VERIFIED":
            official_verified += 1
            for field in [
                "title", "publisher", "release_date", "official_locator",
                "deposited_file_path", "file_sha256", "source_opened_date",
                "permitted_use",
            ]:
                if not row.get(field):
                    fail(f"{source_id}: VERIFIED official source lacks {field}")
            official_file = repo_path(root, row.get("deposited_file_path", ""))
            if not official_file.exists():
                fail(f"{source_id}: verified official source file is absent")
            elif sha256_file(official_file) != row.get("file_sha256"):
                fail(f"{source_id}: verified official source SHA-256 does not match")

    examination_headers, examination_rows = load_tsv(examination_source_path)
    if examination_headers != EXPECTED_EXAMINATION_SOURCE_HEADERS:
        bad("examination source inventory headers do not match the frozen schema")
    examination_ids = [row.get("exam_source_id", "") for row in examination_rows]
    if len(set(examination_ids)) != len(examination_ids):
        bad("examination source inventory contains duplicate exam_source_id values")
    examination_deposited = 0
    for row in examination_rows:
        exam_source_id = row.get("exam_source_id", "")
        if row.get("deposited_file_path"):
            examination_deposited += 1
            examination_file = repo_path(root, row.get("deposited_file_path", ""))
            if not examination_file.exists():
                fail(f"{exam_source_id}: deposited examination source file is absent")
            elif row.get("file_sha256") and sha256_file(examination_file) != row.get("file_sha256"):
                fail(f"{exam_source_id}: examination source SHA-256 does not match")

    story_headers, story_rows = load_tsv(story_ledger_path)
    if story_headers != EXPECTED_STORY_HEADERS:
        bad("user story ledger headers do not match the frozen schema")
    story_ids = [row.get("story_id", "") for row in story_rows]
    if len(story_rows) != 182 or len(set(story_ids)) != 182:
        bad(f"user story ledger has {len(story_rows)} rows and {len(set(story_ids))} unique IDs, expected 182")
    story_levels = Counter(row.get("level", "") for row in story_rows)
    if story_levels != Counter({"CHAPTER": 26, "STATION": 156}):
        bad(f"user story level counts differ from Architecture 06: {dict(story_levels)}")
    for row in story_rows:
        if not row.get("acceptance_criteria") or not row.get("negative_test"):
            bad(f"{row.get('story_id')}: story lacks acceptance criteria or negative test")
        test_command = row.get("test_command", "")
        if (
            "speckit_unit_check.py" not in test_command
            or "--mode implementation" not in test_command
            or test_command.strip() == "python3 economy/work/audit_economy.py --allow-incomplete"
        ):
            bad(
                f"{row.get('story_id')}: story acceptance command is not bound to "
                "a scoped strict SpecKit implementation check"
            )
        if "must exit non zero" not in row.get("negative_test", ""):
            bad(
                f"{row.get('story_id')}: story negative test does not require a "
                "non zero fixture exit"
            )
        if row.get("level") == "STATION" and row.get("station_id") not in valid_stations:
            bad(f"{row.get('story_id')}: station story does not resolve")
    stories_accepted = sum(row.get("auditor_status") == "ACCEPTED" for row in story_rows)
    if stories_accepted == 0:
        fail("user story acceptance incomplete: 0 of 182 stories are ACCEPTED")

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
        if census_html is None:
            bad("number census module is unavailable beside audit_economy.py")
        else:
            number_findings, _referenced_numbers = census_html(
                source, number_rows_by_id, require_verified=True
            )
            for finding in number_findings:
                detail = finding.number_id or finding.value
                fail(
                    f"{relative}: line {finding.line} {finding.code}: "
                    f"{finding.message} [{detail}]"
                )

    print(f"root={root}")
    print(f"architecture_stations={len(architecture)}")
    print(f"resource_rows={len(resource_rows)} deposited={deposited}")
    print(f"scheme_rows={len(scheme_rows)} included={included} quota={dict(quota)}")
    print(
        f"question_coverage_rows={len(question_coverage_rows)} "
        f"prelims_model_targets={prelims_model_targets}"
    )
    print(f"question_rows={len(question_rows)} by_class={dict(question_classes)}")
    print(
        f"mains_slots={len(mains_rows)} tier_a={mains_tiers.get('TIER_A_HANDWRITTEN', 0)} "
        f"tier_b={mains_tiers.get('TIER_B_BLUEPRINT', 0)} "
        f"tier_a_completed={tier_a_completed} hindi_tier_a={hindi_tier_a}"
    )
    print(
        f"current_coverage_rows={len(current_coverage_rows)} closed={current_closed} "
        f"current_evidence_rows={len(current_evidence_rows)} verified={current_verified}"
    )
    print(f"visual_density_rows={len(visual_rows)} proofed={visual_proofed}")
    print(
        f"mathematics_rows={len(mathematics_rows)} researched={mathematics_researched} "
        f"fact_coverage_rows={len(fact_coverage_rows)} researched={fact_coverage_researched} "
        f"fact_claim_rows={len(fact_rows)} verdicts={dict(fact_verdicts)}"
    )
    print(f"number_rows={len(number_rows)} verified={number_verified}")
    print(
        f"term_rows={len(term_rows)} verified={term_verified} "
        f"official_source_rows={len(official_rows)} verified={official_verified} "
        f"examination_source_rows={len(examination_rows)} deposited={examination_deposited} "
        f"build_provenance_rows={len(build_rows)}"
    )
    print(
        f"representation_rows={len(representation_rows)} built={representations_built} "
        f"asset_requests={len(asset_rows)} master={asset_master} hand={asset_hand} "
        f"components={asset_components} assets_built={assets_built} "
        f"omni_queue={len(omni_rows)} omni_released={omni_released}"
    )
    print(
        f"research_requests={len(research_rows)} results_received={research_results_received} "
        f"ingested={research_ingested} user_stories={len(story_rows)} "
        f"stories_accepted={stories_accepted}"
    )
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

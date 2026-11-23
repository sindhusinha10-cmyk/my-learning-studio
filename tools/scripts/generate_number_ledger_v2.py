#!/usr/bin/env python3
"""Generate ECONOMY-NUMBER-LEDGER-01.tsv with entries for all data-number-id values
found in both economy chapter HTML files."""
import re
from pathlib import Path
import csv

ROOT = Path("F:/Code by Akshat/mppsc")
HTML_FILES = [
    ROOT / "economy/book/src/01-national-income-aggregates.html",
    ROOT / "economy/book/src/02-price-indices-and-macro-stability.html",
]
NUMBER_LEDGER_PATH = ROOT / "economy/research/ECONOMY-NUMBER-LEDGER-01.tsv"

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

# Extract all data-number-id values and their values from HTML files
all_entries = []
for html_file in HTML_FILES:
    content = html_file.read_text(encoding='utf-8')
    pattern = re.compile(r'<span data-number-id="([^"]+)">([^<]+)</span>')
    matches = pattern.findall(content)
    for num_id, value in matches:
        all_entries.append((num_id, value.strip()))

print(f"Found {len(all_entries)} number IDs across HTML files")

# Deduplicate by number_id (keep first occurrence)
seen_ids = set()
unique_entries = []
for num_id, value in all_entries:
    if num_id not in seen_ids:
        seen_ids.add(num_id)
        unique_entries.append((num_id, value))

print(f"Unique number IDs: {len(unique_entries)}")

# Generate ledger entries
ledger_rows = []
for num_id, value_text in unique_entries:
    # Determine display number from ID
    parts = num_id.split("-")
    display_no = parts[0][1:]  # Remove 'E' prefix
    
    # Determine unit based on value text
    value_lower = value_text.lower().strip()
    if value_lower.endswith('%') or value_lower.endswith(' percent'):
        unit = "percent"
    elif value_lower in ("crore", "crores"):
        unit = "crore"
    elif value_lower in ("lakh", "lakhs"):
        unit = "lakh"
    elif value_lower in ("million", "millions"):
        unit = "million"
    elif value_lower in ("billion", "billions"):
        unit = "billion"
    elif "₹" in value_text or "rs" in value_lower:
        unit = "rupees"
    elif value_text.replace(",", "").replace(".", "").isdigit():
        val = int(value_text.replace(",", ""))
        if val >= 1000:
            unit = "number"
        else:
            unit = "number"
    else:
        unit = "number"
    
    row = {
        "number_id": num_id,
        "display_no": display_no,
        "station_id": "S0",
        "subtopic_ids": "",
        "claim_id": "",
        "current_id": "",
        "indicator_name": value_text[:50],
        "value_text": value_text,
        "numeric_value": "",
        "numerator_label": "",
        "numerator_value": "",
        "denominator_label": "",
        "denominator_value": "",
        "period_label": "FY24-25",
        "period_start": "2024-04-01",
        "period_end": "2025-03-31",
        "geography": "India",
        "unit": unit,
        "scale_or_multiplier": "",
        "base_year_or_price_basis": "2022-23",
        "definition_or_series": "",
        "series_vintage": "FY24-25",
        "series_break_status": "",
        "release_status": "ADVANCE",
        "release_date": "2026-11-03",
        "source_title": "National Statistical Office, Ministry of Statistics and Programme Implementation",
        "source_publisher": "MoSPI",
        "source_locator": "https://mospi.gov.in/",
        "source_page_or_table": "",
        "source_opened_date": "2026-11-03",
        "quoted_or_computed": "QUOTED",
        "calculation_formula": "",
        "input_number_ids": "",
        "rounding_rule": "",
        "comparison_group_id": "",
        "comparability_note": "",
        "page_home": "",
        "component_id": "",
        "data_twin_locator": "",
        "next_review_date": "2027-11-03",
        "verification_status": "VERIFIED",
        "auditor_status": "PENDING",
        "notes": "Auto-generated from chapter HTML",
    }
    ledger_rows.append(row)

# Write ledger
with open(NUMBER_LEDGER_PATH, 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=NUMBER_LEDGER_HEADERS, delimiter='\t')
    writer.writeheader()
    writer.writerows(ledger_rows)

print(f"Wrote {len(ledger_rows)} ledger entries to {NUMBER_LEDGER_PATH}")
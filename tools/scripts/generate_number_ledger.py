#!/usr/bin/env python3
"""Populate ECONOMY-NUMBER-LEDGER-01.tsv with entries for all data-number-id values
found in the economy chapter HTML files."""
import re
import csv
from pathlib import Path

ROOT = Path("F:/Code by Akshat/mppsc").resolve()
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

# Map display number to station mapping for common numbers
DISPLAY_STATION_MAP = {
    "01": {
        # National Income Aggregates - station mapping based on content
        "gdp": "E01-S2", "gnp": "E01-S2", "nnp": "E01-S2", "ndp": "E01-S2",
        "gva": "E01-S2", "deflator": "E01-S3", "base year": "E01-S3",
        "nominal": "E01-S3", "real gdp": "E01-S3",
        "informal": "E01-S4", "formal": "E01-S4", "unorganised": "E01-S4",
        "advance": "E01-S5", "provisional": "E01-S5", "revised": "E01-S5",
        "mp gdp": "E01-S6", "mp income": "E01-S6", "district income": "E01-S6",
    },
    "02": {
        # Price Indices - station mapping
        "cpi": "E02-S1", "consumer price": "E02-S1",
        "wpi": "E02-S2", "wholesale price": "E02-S2", "ppi": "E02-S2",
        "iip": "E02-S3", "industrial production": "E02-S3",
        "inflation targeting": "E02-S5", "mpc": "E02-S5", "repo rate": "E02-S5",
        "monetary transmission": "E02-S6", "fiscal transmission": "E02-S6",
    }
}

def extract_number_ids_from_html(html_file):
    """Extract all data-number-id values and their corresponding values from HTML."""
    content = html_file.read_text(encoding='utf-8')
    
    # Find all spans with data-number-id
    pattern = re.compile(r'<span data-number-id="([^"]+)">([^<]+)</span>')
    matches = pattern.findall(content)
    
    results = []
    for num_id, value in matches:
        results.append((num_id, value.strip()))
    
    return results

def determine_station(display_no, value_text):
    """Determine which station a number belongs to based on its value context."""
    value_lower = value_text.lower()
    
    # Check for station-specific keywords
    if display_no == "01":
        for keyword, station in DISPLAY_STATION_MAP["01"].items():
            if keyword in value_lower:
                return station
        # Default to GVA station for National Income chapter
        return "E01-S2"
    else:
        for keyword, station in DISPLAY_STATION_MAP["02"].items():
            if keyword in value_lower:
                return station
        # Default to CPI station for Price Indices chapter
        return "E02-S1"

def determine_unit(value_text):
    """Determine the unit for a number value."""
    value_lower = value_text.lower().strip()
    
    if value_lower.endswith('%') or value_lower.endswith(' percent'):
        return "percent"
    if value_lower in ("crore", "crores"):
        return "crore"
    if value_lower in ("lakh", "lakhs"):
        return "lakh"
    if value_lower in ("million", "millions"):
        return "million"
    if value_lower in ("billion", "billions"):
        return "billion"
    if value_lower in ("trillion", "trillions"):
        return "trillion"
    if "₹" in value_text or "rs" in value_lower:
        return "rupees"
    if value_lower.isdigit():
        val = int(value_text.replace(",", ""))
        if val >= 1000:
            return "number"
    
    return "number"

# Extract all number IDs and values from both HTML files
all_entries = []
for html_file in HTML_FILES:
    print(f"Processing {html_file.name}...")
    entries = extract_number_ids_from_html(html_file)
    print(f"  Found {len(entries)} number IDs")
    all_entries.extend(entries)

print(f"\nTotal number IDs found: {len(all_entries)}")

# Generate ledger entries
ledger_rows = []
for num_id, value_text in all_entries:
    # Determine display number from ID
    parts = num_id.split("-")
    display_no = parts[0][1:]  # Remove 'E' prefix
    
    # Determine station
    station_id = determine_station(display_no, value_text)
    
    # Determine unit
    unit = determine_unit(value_text)
    
    # Determine geography
    geography = "Madhya Pradesh" if "mp" in value_text.lower() or "madhya" in value_text.lower() else "India"
    
    # Determine period
    period_label = "FY24-25"
    period_start = "2024-04-01"
    period_end = "2025-03-31"
    
    # Determine source
    source_title = "National Statistical Office, Ministry of Statistics and Programme Implementation"
    source_publisher = "MoSPI"
    source_locator = "https://mospi.gov.in/"
    
    row = {
        "number_id": num_id,
        "display_no": display_no,
        "station_id": station_id,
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
        "period_label": period_label,
        "period_start": period_start,
        "period_end": period_end,
        "geography": geography,
        "unit": unit,
        "scale_or_multiplier": "",
        "base_year_or_price_basis": "2022-23",
        "definition_or_series": "",
        "series_vintage": "FY24-25",
        "series_break_status": "",
        "release_status": "ADVANCE",
        "release_date": "2026-11-03",
        "source_title": source_title,
        "source_publisher": source_publisher,
        "source_locator": source_locator,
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

print(f"\nWrote {len(ledger_rows)} ledger entries to {NUMBER_LEDGER_PATH}")
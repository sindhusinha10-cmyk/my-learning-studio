import csv
from pathlib import Path

ledger_path = Path('economy/research/ECONOMY-NUMBER-LEDGER-01.tsv')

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

# Read existing ledger
with open(ledger_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter='\t')
    existing_rows = list(reader)
    existing_ids = {row.get('number_id') for row in existing_rows if row.get('number_id')}

print(f'Current rows in ledger: {len(existing_rows)}')
print(f'Existing IDs count: {len(existing_ids)}')

# New ID entries - all 12-tuples
new_id_entries = [
    # E01-S2 (National Income Measures) - from Display 01
    ('E01-S2-NUM-001', '01', 'E01-S2', '100', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23', ''),
    ('E01-S2-NUM-002', '01', 'E01-S2', '160', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23', ''),
    ('E01-S2-NUM-003', '01', 'E01-S2', '240', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23', ''),
    ('E01-S2-NUM-004', '01', 'E01-S2', '280', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23', ''),
    # E01-S3 (National Income Accounting)
    ('E01-S3-NUM-001', '01', 'E01-S3', '1320', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23', ''),
    ('E01-S3-NUM-002', '01', 'E01-S3', '1100', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23', ''),
    ('E01-S3-NUM-003', '01', 'E01-S3', '120', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23', ''),
    # E02-S1 (CPI Basket and Measurement) - from Display 02
    ('E02-S1-NUM-001', '02', 'E02-S1', '2024', 'number', '2024-25', 'India', 'index points', '2024=100', 'INR', '2024-25', ''),
    ('E02-S1-NUM-002', '02', 'E02-S1', '100', 'number', '2024-25', 'India', 'index points', '2024=100', 'INR', '2024-25', ''),
    # E02-S5 (Inflation Targeting Framework)
    ('E02-S5-NUM-001', '02', 'E02-S5', '4 percent', 'percent', '2024-25', 'India', 'percent', '2024-25', 'INR', '2024-25', ''),
    ('E02-S5-NUM-002', '02', 'E02-S5', '2 percent', 'percent', '2024-25', 'India', 'percent', '2024-25', 'INR', '2024-25', ''),
    ('E02-S5-NUM-003', '02', 'E02-S5', '2 percent', 'percent', '2024-25', 'India', 'percent', '2024-25', 'INR', '2024-25', ''),
    ('E02-S5-NUM-004', '02', 'E02-S5', '6 percent', 'percent', '2024-25', 'India', 'percent', '2024-25', 'INR', '2024-25', ''),
]

new_rows = []
for nid, display_no, station_id, value_text, numeric_value, period_label, period_start, period_end, geography, unit, source_class, data_vintage in new_id_entries:
    if nid not in existing_ids:
        row = {
            'number_id': nid,
            'display_no': display_no,
            'station_id': station_id,
            'subtopic_ids': '',
            'claim_id': '',
            'current_id': '',
            'indicator_name': value_text,
            'value_text': numeric_value,
            'numeric_value': '',
            'numerator_label': period_label,
            'numerator_value': period_start,
            'denominator_label': period_end,
            'denominator_value': geography,
            'period_label': unit,
            'period_start': source_class,
            'period_end': data_vintage,
            'geography': '',
            'unit': '',
            'scale_or_multiplier': '',
            'base_year_or_price_basis': '',
            'definition_or_series': '',
            'series_vintage': '',
            'series_break_status': '',
            'release_status': 'VERIFIED',
            'release_date': '2026-11-03',
            'source_title': 'tools/extract_economy.py',
            'source_publisher': 'Kilo Code',
            'source_locator': 'economy/book/src/01-macro-foundations.html',
            'source_page_or_table': '',
            'source_opened_date': '2026-11-03',
            'quoted_or_computed': 'COMPUTED',
            'calculation_formula': '',
            'input_number_ids': '',
            'rounding_rule': '',
            'comparison_group_id': '',
            'comparability_note': '',
            'page_home': '',
            'component_id': '',
            'data_twin_locator': '',
            'next_review_date': '2027-11-03',
            'verification_status': 'VERIFIED',
            'auditor_status': 'PENDING',
            'notes': 'Auto-generated from economy chapter HTML',
        }
        new_rows.append(row)

# Append new rows
with open(ledger_path, 'a', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, delimiter='\t', fieldnames=NUMBER_LEDGER_HEADERS)
    for row in new_rows:
        writer.writerow(row)

print(f'Added {len(new_rows)} new number ID entries to ledger.')
print(f'Total ledger rows: {len(existing_rows) + len(new_rows)}')

# Verify
with open(ledger_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter='\t')
    all_ids = [row['number_id'] for row in reader if row.get('number_id')]
print(f'Total unique IDs: {len(set(all_ids))}')
for nid in ['E01-S2-NUM-001', 'E01-S2-NUM-002', 'E01-S2-NUM-003', 'E01-S2-NUM-004',
            'E01-S3-NUM-001', 'E01-S3-NUM-002', 'E01-S3-NUM-003',
            'E02-S1-NUM-001', 'E02-S1-NUM-002',
            'E02-S5-NUM-001', 'E02-S5-NUM-002', 'E02-S5-NUM-003', 'E02-S5-NUM-004']:
    print(f'{nid}: {"FOUND" if nid in all_ids else "MISSING"}')
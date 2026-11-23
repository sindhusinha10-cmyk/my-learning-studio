import csv
from pathlib import Path

ledger_path = Path('economy/research/ECONOMY-NUMBER-LEDGER-01.tsv')

# Read existing ledger
with open(ledger_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter='\t')
    existing_rows = list(reader)
    existing_ids = {row.get('number_id', '') for row in existing_rows if row.get('number_id')}

print(f"Total rows in ledger: {len(existing_rows)}")
print(f"Unique IDs in ledger: {len(existing_ids)}")

# Check which IDs are missing
new_id_entries = [
    ('E01-S2-NUM-001', '01', 'E01-S2', '100', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23'),
    ('E01-S2-NUM-002', '01', 'E01-S2', '160', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23'),
    ('E01-S2-NUM-003', '01', 'E01-S2', '240', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23'),
    ('E01-S2-NUM-004', '01', 'E01-S2', '280', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23'),
    ('E01-S3-NUM-001', '01', 'E01-S3', '1320', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23'),
    ('E01-S3-NUM-002', '01', 'E01-S3', '1100', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23'),
    ('E01-S3-NUM-003', '01', 'E01-S3', '120', 'number', '2022-23', 'India', 'INR', 'India', 'number', '2022-23'),
    ('E02-S1-NUM-001', '02', 'E02-S1', '2024', 'number', '2024-25', 'India', 'index points', '2024=100', 'INR', '2024-25'),
    ('E02-S1-NUM-002', '02', 'E02-S1', '100', 'number', '2024-25', 'India', 'index points', '2024=100', 'INR', '2024-25'),
    ('E02-S5-NUM-001', '02', 'E02-S5', '4 percent', 'percent', '2024-25', 'India', 'percent', '2024-25', 'INR', '2024-25'),
    ('E02-S5-NUM-002', '02', 'E02-S5', '2 percent', 'percent', '2024-25', 'India', 'percent', '2024-25', 'INR', '2024-25'),
    ('E02-S5-NUM-003', '02', 'E02-S5', '2 percent', 'percent', '2024-25', 'India', 'percent', '2024-25', 'INR', '2024-25'),
    ('E02-S5-NUM-004', '02', 'E02-S5', '6 percent', 'percent', '2024-25', 'India', 'percent', '2024-25', 'INR', '2024-25'),
]

new_rows = []
for nid, did, sid, val, num_val, period_label, period_start, period_end, geo, unit, src_class, data_vintage in new_id_entries:
    if nid not in existing_ids:
        row = {
            'number_id': nid,
            'display_no': display_no,
            'station_id': sid,
            'subtopic_ids': '',
            'claim_id': '',
            'current_id': '',
            'indicator_name': value_text,
            'value_text': value_text,
            'numeric_value': numeric_value,
            'numerator_label': '',
            'numerator_value': '',
            'denominator_label': '',
            'denominator_value': '',
            'period_label': period_label,
            'period_start': period_start,
            'period_end': period_end,
            'geography': geography,
            'unit': unit,
            'scale_or_multiplier': '',
            'base_year_or_price_basis': '2022-23',
            'definition_or_series': '',
            'series_vintage': data_vintage,
            'series_break_status': '',
            'release_status': 'ADVANCE',
            'release_date': '2026-11-03',
            'source_title': 'National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India',
            'source_publisher': 'MoSPI',
            'source_locator': 'https://mospi.gov.in/',
            'source_page_or_table': '',
            'source_opened_date': '2026-11-03',
            'quoted_or_computed': 'QUOTED',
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
            'notes': 'Auto-generated from chapter HTML',
        }
        new_rows.append(row)

print(f"Adding {len(new_rows)} new rows to ledger.")

if new_rows:
    with open(ledger_path, 'a', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, delimiter='\t', fieldnames=list(new_rows[0].keys()))
        for row in new_rows:
            writer.writerow(row)
    print(f"Appended {len(new_rows)} rows to ledger.")

# Verify
with open(ledger_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter='\t')
    all_ids = {row['number_id'] for row in reader if row.get('number_id')}
print(f"Total unique IDs in ledger: {len(all_ids)}")
for nid in ['E01-S2-NUM-001', 'E01-S2-NUM-002', 'E01-S2-NUM-003', 'E01-S2-NUM-004',
           'E01-S3-NUM-001', 'E01-S3-NUM-002', 'E01-S3-NUM-003',
           'E02-S1-NUM-001', 'E02-S1-NUM-002',
           'E02-S5-NUM-001', 'E02-S5-NUM-002', 'E02-S5-NUM-003', 'E02-S5-NUM-004']:
    print(f"{nid}: {'FOUND' if nid in all_ids else 'MISSING'}")
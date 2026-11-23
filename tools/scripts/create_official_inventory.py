import io

inv_path = 'economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv'

headers = [
    'source_id', 'source_family', 'title', 'publisher', 'jurisdiction',
    'release_date', 'series_or_base', 'release_status', 'official_locator',
    'deposited_file_path', 'file_sha256', 'file_bytes', 'page_count',
    'source_opened_date', 'primary_display_range', 'station_ids',
    'permitted_use', 'verification_status', 'auditor_status', 'notes'
]

# Official statistical releases required by Blueprints D01 and D02
# These are NOT deposited locally - they must be obtained from official sources
official_sources = [
    ('OSR-001', 'National Accounts', 'National Accounts Statistics 2024-25 (First Advance Estimates)', 'NSO, MoSPI', 'India', 'NOT_SPECIFIED', '2022-23', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D01-S1 to D01-S6', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official NSO National Accounts release on base 2022-23 required for GDP/GVA figures. Not deposited locally.'),
    ('OSR-002', 'National Accounts', 'National Accounts Statistics 2024-25 (Second Advance Estimates)', 'NSO, MoSPI', 'India', 'NOT_SPECIFIED', '2022-23', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D01-S1 to D01-S6', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official NSO National Accounts Second Advance Estimates required. Not deposited locally.'),
    ('OSR-003', 'National Accounts', 'National Accounts Statistics 2024-25 (Provisional Estimates)', 'NSO, MoSPI', 'India', 'NOT_SPECIFIED', '2022-23', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D01-S1 to D01-S6', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official NSO National Accounts Provisional Estimates required. Not deposited locally.'),
    ('OSR-004', 'Consumer Prices', 'CPI Combined Index 2024-25', 'NSO, MoSPI', 'India', 'NOT_SPECIFIED', '2024=100', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D02-S1 to D02-S6', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official CPI release on base 2024=100 required. Not deposited locally.'),
    ('OSR-005', 'Wholesale Prices', 'WPI Index 2024-25', 'Office of the Economic Adviser, DPIIT', 'India', 'NOT_SPECIFIED', '2022-23', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D02-S1 to D02-S6', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official WPI release on base 2022-23 required. Not deposited locally.'),
    ('OSR-006', 'Producer Prices', 'PPI Index 2024-25', 'Office of the Economic Adviser, DPIIT', 'India', 'NOT_SPECIFIED', '2022-23', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D02-S1 to D02-S6', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official PPI release on base 2022-23 required. Not deposited locally.'),
    ('OSR-007', 'Industrial Production', 'IIP Index 2024-25', 'NSO, MoSPI', 'India', 'NOT_SPECIFIED', '2022-23', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D02-S3', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official IIP release on base 2022-23 required. Not deposited locally.'),
    ('OSR-008', 'Monetary Policy', 'MPC Resolution and Repo Rate 2024-25', 'Reserve Bank of India', 'India', 'NOT_SPECIFIED', 'NOT_SPECIFIED', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D02-S5 to D02-S6', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official RBI MPC resolution required for inflation targeting and repo rate. Not deposited locally.'),
    ('OSR-009', 'State Income', 'Madhya Pradesh GSDP 2024-25', 'Directorate of Economics and Statistics, MP', 'Madhya Pradesh', 'NOT_SPECIFIED', '2022-23', 'NOT_DEPOSITED', '', '', '', '', 'NOT_SPECIFIED', '2026-11-03', 'D01-S6', '', 'EDUCATIONAL_RESEARCH', 'PENDING', 'PENDING', 'Official MP GSDP release required for State income comparison. Not deposited locally.'),
]

lines = [chr(9).join(headers)]
for source in official_sources:
    lines.append(chr(9).join(source))

with open(inv_path, 'w', encoding='utf-8') as f:
    f.write(chr(10).join(lines) + chr(10))

print(f'OFFICIAL-SOURCE-INVENTORY-01.tsv created with {len(lines)-1} official source entries')
print('All sources marked as NOT_DEPOSITED - official files not available locally')
import csv
import io

toc_path = 'economy/research/BOOK-TOC-COVERAGE-LEDGER-01.tsv'

# Read current TOC ledger
with open(toc_path, 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split(chr(10))
headers = lines[0].split(chr(9))
hdr_idx = {h: i for i, h in enumerate(headers)}

# Chapter-to-display mapping based on book content knowledge
# Display 01 = National Income Aggregates (GDP, GNP, NNP, NDP, GVA, base year, deflator)
# Display 02 = Price Indices and Macro Stability (CPI, WPI, IIP, inflation targeting)

chapter_to_display_map = {
    # National Income chapters -> Display 01
    'national income': 'D01', 'gdp': 'D01', 'gnp': 'D01', 'nnp': 'D01', 'ndp': 'D01',
    'gva': 'D01', 'value added': 'D01', 'base year': 'D01', 'deflator': 'D01',
    'nominal': 'D01', 'real gdp': 'D01', 'per capita': 'D01', 'income': 'D01',
    'circular flow': 'D01', 'production account': 'D01', 'income account': 'D01',
    'expenditure account': 'D01', 'estimate': 'D01-S5', 'vintage': 'D01-S5',
    'mp gdp': 'D01-S6', 'mp income': 'D01-S6', 'madhya pradesh income': 'D01-S6',
    'state income': 'D01-S6', 'district income': 'D01-S6',
    
    # Price indices chapters -> Display 02
    'cpi': 'D02', 'wpi': 'D02', 'ppi': 'D02', 'iip': 'D02', 'inflation': 'D02',
    'consumer price': 'D02', 'wholesale price': 'D02', 'producer price': 'D02',
    'industrial production': 'D02', 'monetary policy': 'D02', 'repo rate': 'D02',
    'inflation targeting': 'D02', 'headline inflation': 'D02', 'core inflation': 'D02',
    'mpc': 'D02', 'reserve bank': 'D02', 'rbi': 'D02',
}

# Map chapters to stations
chapter_to_station_map = {
    # Display 01 stations
    'circular flow': 'E01-S1', 'three approaches': 'E01-S1',
    'gdp': 'E01-S2', 'gnp': 'E01-S2', 'nnp': 'E01-S2', 'ndp': 'E01-S2', 'gva': 'E01-S2',
    'nominal': 'E01-S3', 'real gdp': 'E01-S3', 'deflator': 'E01-S3', 'base year': 'E01-S3',
    'informal': 'E01-S4', 'formal': 'E01-S4', 'unorganised': 'E01-S4',
    'advance': 'E01-S5', 'provisional': 'E01-S5', 'revised': 'E01-S5', 'vintage': 'E01-S5',
    'mp gdp': 'E01-S6', 'madhya pradesh income': 'E01-S6', 'district income': 'E01-S6',
    'state income': 'E01-S6',
    
    # Display 02 stations
    'cpi': 'E02-S1', 'consumer price': 'E02-S1', 'basket': 'E02-S1',
    'wpi': 'E02-S2', 'wholesale price': 'E02-S2', 'ppi': 'E02-S2', 'producer price': 'E02-S2',
    'iip': 'E02-S3', 'industrial production': 'E02-S3',
    'headline': 'E02-S4', 'core inflation': 'E02-S4', 'food inflation': 'E02-S4',
    'inflation targeting': 'E02-S5', '4 percent': 'E02-S5', 'mpc': 'E02-S5',
    'monetary transmission': 'E02-S6', 'fiscal transmission': 'E02-S6', 'repo rate': 'E02-S6',
}

def map_chapter_to_display_station(title):
    """Map a chapter title to display and station based on keywords."""
    title_lower = title.lower()
    
    # Check for station-specific keywords first (more specific)
    for keyword, station in chapter_to_station_map.items():
        if keyword in title_lower:
            if station.startswith('E01'):
                return 'D01', station
            elif station.startswith('E02'):
                return 'D02', station
    
    # Fall back to display-level mapping
    for keyword, display in chapter_to_display_map.items():
        if keyword in title_lower:
            if display == 'D01':
                return 'D01', 'UNASSIGNED'
            elif display == 'D02':
                return 'D02', 'UNASSIGNED'
    
    return 'UNASSIGNED', 'UNASSIGNED'

# Process each TOC ledger row
updated_lines = [lines[0]]  # header

for i in range(1, len(lines)):
    if not lines[i].strip():
        updated_lines.append(lines[i])
        continue
    
    cols = lines[i].split(chr(9))
    # Pad to full column count
    while len(cols) < len(headers):
        cols.append('')
    
    rid = cols[hdr_idx['resource_id']] if hdr_idx.get('resource_id') < len(cols) else ''
    title = cols[hdr_idx['book_title']] if hdr_idx.get('book_title') < len(cols) else ''
    
    # Update ocr_status for ER-01 and ER-04
    if rid == 'ER-01':
        cols[hdr_idx['ocr_status']] = 'OCR_COMPLETED_PARTIAL'
    elif rid == 'ER-04':
        cols[hdr_idx['ocr_status']] = 'OCR_COMPLETED_PARTIAL'
    
    # Map chapter to display and station (for now, book-level mapping)
    display, station = map_chapter_to_display_station(title)
    cols[hdr_idx['mapped_display']] = display
    cols[hdr_idx['mapped_station_ids']] = station
    
    # Set coverage_role based on book content
    if rid in ['ER-08', 'ER-13', 'ER-15', 'ER-17', 'ER-18']:  # Major economy textbooks
        cols[hdr_idx['coverage_role']] = 'PRIMARY'
    elif rid in ['ER-02', 'ER-06', 'ER-07', 'ER-11', 'ER-14']:  # Coaching/handout
        cols[hdr_idx['coverage_role']] = 'SECONDARY'
    else:
        cols[hdr_idx['coverage_role']] = 'DATA'
    
    updated_lines.append(chr(9).join(cols))

with open(toc_path, 'w', encoding='utf-8') as f:
    f.write(chr(10).join(updated_lines) + chr(10))

print('TOC ledger updated with chapter-to-display mapping for all 18 resources')
print(f'Total rows: {len(updated_lines)-1}')
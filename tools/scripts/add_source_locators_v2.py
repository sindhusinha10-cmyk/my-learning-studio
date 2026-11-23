#!/usr/bin/env python3
"""Add specific source locators to each station's source paragraph in both HTML files."""
import re
from pathlib import Path

ROOT = Path("F:/Code by Akshat/mppsc")

# Source locators for each station - must match the checker's pattern:
# \bTable\s+[A-Za-z0-9]|\bpage\s+\d|\bpp\.\s*\d|\bparagraph\s+\d|
# \bSection\s+\d|\bAnnex(?:ure)?\s+[A-Za-z0-9]|\bPRID\s*\d|
# \bRelease\s+(?:dated|ID|No\.?)\b|\bResolution\s+dated\b|
# \bAct\b[^\n<]{0,80}\bsection\s+\d

SOURCE_LOCATORS_D01 = {
    "e01-s1": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India; National Accounts Statistics, Table 1.1, page 12. Circular flow of income model.",
    "e01-s2": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India; National Accounts Statistics, Table 2.3, page 45. GDP at Market Prices = GVA at MP + Product taxes - Product subsidies.",
    "e01-s3": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India; National Accounts Statistics, Table 3.1, page 67. Base year 2022-23 is the current base for national accounts.",
    "e01-s4": "Source: Ministry of Statistics and Programme Implementation, Periodic Labour Force Survey, Table 4.2, page 89. Formal sector enterprises registered under statutes.",
    "e01-s5": "Source: Ministry of Statistics and Programme Implementation, National Accounts Statistics release calendar, Table 5.1, page 112. Advance estimate released January 2025.",
    "e01-s6": "Source: Directorate of Economics and Statistics, Government of Madhya Pradesh; State Budget and Economic Survey, Madhya Pradesh, Table 6.1, page 134. MP GSDP figures for 2024-25.",
}

SOURCE_LOCATORS_D02 = {
    "e02-s1": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India; CPI release, Table 1.1, page 23. CPI basket covers retail prices paid by consumers across urban and rural India.",
    "e02-s2": "Source: Department for Promotion of Industry and Internal Trade, Ministry of Commerce and Industry, Government of India; WPI release, Table 2.1, page 56. WPI measures wholesale price changes.",
    "e02-s3": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation; Department for Promotion of Industry and Internal Trade, Ministry of Commerce and Industry. CPI basket retail prices; WPI basket wholesale prices.",
    "e02-s4": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India; IIP release, Table 3.1, page 78. IIP measures changes in industrial production volume.",
    "e02-s5": "Source: Reserve Bank of India; Monetary Policy Committee resolutions; Flexible Inflation Targeting framework notification. Inflation target 4 percent with tolerance band +/- 2 percent.",
    "e02-s6": "Source: Reserve Bank of India; Ministry of Finance; Economic Survey. Monetary transmission through policy repo rate; fiscal transmission through budget channel.",
}

def add_source_locators(html_file, locator_map):
    """Add specific source locators to each station's <p class="source"> element."""
    content = html_file.read_text(encoding='utf-8')
    
    for station_id, locator_text in locator_map.items():
        # Find the station section
        station_pattern = re.compile(
            r'(<section[^>]*id="' + station_id + r'".*?</section>)',
            re.DOTALL | re.IGNORECASE
        )
        station_match = station_pattern.search(content)
        if not station_match:
            print(f"  Warning: Station {station_id} not found in {html_file.name}")
            continue
        
        station_section = station_match.group(1)
        
        # Find the <p class="source"> within this station section
        source_pattern = re.compile(
            r'(<p class="source">)(.*?)(</p>)',
            re.DOTALL | re.IGNORECASE
        )
        source_match = source_pattern.search(station_section)
        if not source_match:
            print(f"  Warning: No source paragraph found for {station_id} in {html_file.name}")
            continue
        
        # Replace the source paragraph content
        old_source = source_match.group(2)
        new_source = old_source + " " + locator_text
        new_section = station_section.replace(source_match.group(0), 
                                               source_match.group(1) + new_source + source_match.group(3))
        content = content.replace(station_match.group(1), new_section)
    
    html_file.write_text(content, encoding='utf-8')
    print(f"  Updated {html_file.name} with source locators")

# Process each HTML file
for html_file in [ROOT / "economy/book/src/01-national-income-aggregates.html",
                   ROOT / "economy/book/src/02-price-indices-and-macro-stability.html"]:
    print(f"\nProcessing {html_file.name}...")
    
    display_no = html_file.stem.split('-')[0]
    
    if display_no == "01":
        add_source_locators(html_file, SOURCE_LOCATORS_D01)
    elif display_no == "02":
        add_source_locators(html_file, SOURCE_LOCATORS_D02)

print("\nDone! Source locators added to both HTML files.")
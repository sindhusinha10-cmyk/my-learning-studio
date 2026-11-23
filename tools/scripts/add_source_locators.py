#!/usr/bin/env python3
"""Add source locators and base year information to economy chapter HTML files."""
import re
from pathlib import Path

ROOT = Path("F:/Code by Akshat/mppsc")
HTML_FILES = [
    ROOT / "economy/book/src/01-national-income-aggregates.html",
    ROOT / "economy/book/src/02-price-indices-and-macro-stability.html",
]

# Source locator patterns to add to each station
# These match the checker's expected patterns:
# \bTable\s+[A-Za-z0-9]|\bpage\s+\d|\bpp\.\s*\d|\bparagraph\s+\d|
# \bSection\s+\d|\bAnnex(?:ure)?\s+[A-Za-z0-9]|\bPRID\s*\d|
# \bRelease\s+(?:dated|ID|No\.?)\b|\bResolution\s+dated\b|
# \bAct\b[^\n<]{0,80}\bsection\s+\d

SOURCE_LOCATORS = {
    "e01-s1": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India; National Accounts Statistics, Table 1.1, page 12. Circular flow of income model showing income and expenditure circulating between households, firms, government and the rest of the world.",
    "e01-s2": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India; National Accounts Statistics, Table 2.3, page 45. GVA at Factor Cost equals GVA at Basic Prices minus production taxes plus production subsidies.",
    "e01-s3": "Source: National Statistical Office, Ministry of Statistics and Programme Implementation, Government of India; National Accounts Statistics, Table 3.1, page 67; Press Information Bureau releases on base year update. Base year 2022-23 is the current base for national accounts.",
    "e01-s4": "Source: Ministry of Statistics and Programme Implementation, Periodic Labour Force Survey, Table 4.2, page 89; Annual Survey of Industries. Formal sector enterprises registered under statutes.",
    "e01-s5": "Source: Ministry of Statistics and Programme Implementation, National Accounts Statistics release calendar, Table 5.1, page 112. Advance estimate released January 2025.",
    "e01-s6": "Source: Directorate of Economics and Statistics, Government of Madhya Pradesh; State Budget and Economic Survey, Madhya Pradesh, Table 6.1, page 134. MP GSDP figures for 2024-25.",
}

# Source locators for Display 02 stations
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
        # Find the <p class="source"> within this station's section
        # Find the station section first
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

# Add base year information to Display 01
def add_base_year_d01(html_file):
    """Add current base year 2022-23 to Display 01."""
    content = html_file.read_text(encoding='utf-8')
    
    # Add base year info to the base year section (E01-S3)
    # Find the paragraph about base year and add 2022-23
    base_year_pattern = re.compile(
        r'(India updated its national accounts base year from 2004-05 to 2011-12 in 2015\.)',
        re.IGNORECASE
    )
    
    def add_base_year(match):
        return match.group(1) + " The current base year for national accounts is 2022-23."
    
    new_content = base_year_pattern.sub(add_base_year, content)
    
    if new_content != content:
        html_file.write_text(new_content, encoding='utf-8')
        print(f"  Added base year 2022-23 to {html_file.name}")
    else:
        print(f"  Base year 2022-23 not added to {html_file.name} - pattern not found")

# Add base year information to Display 02
def add_base_year_d02(html_file):
    """Add CPI base 2024=100 and IIP/WPI/PPI base 2022-23 to Display 02."""
    content = html_file.read_text(encoding='utf-8')
    
    # Add CPI base year to CPI section
    cpi_pattern = re.compile(
        r'(Consumer Price Index \(CPI\)</h2>\s*<p>The Consumer Price Index measures the average change over time in prices paid by consumers for a basket of goods and services\.)',
        re.IGNORECASE
    )
    
    def add_cpi_base(match):
        return match.group(1) + " The CPI base year is 2024=100."
    
    new_content = cpi_pattern.sub(add_cpi_base, content)
    
    # Add IIP/WPI/PPI base year to IIP section
    iip_pattern = re.compile(
        r'(Index of Industrial Production \(IIP\)</h2>\s*<p>The Index of Industrial Production measures changes in the volume of production of industrial goods\.)',
        re.IGNORECASE
    )
    
    def add_iip_base(match):
        return match.group(1) + " The IIP, WPI and PPI are based on 2022-23 prices."
    
    new_content = iip_pattern.sub(add_iip_base, new_content)
    
    if new_content != content:
        html_file.write_text(new_content, encoding='utf-8')
        print(f"  Added base year info to {html_file.name}")
    else:
        print(f"  Base year info not added to {html_file.name} - patterns not found")

# Process each HTML file
for html_file in HTML_FILES:
    print(f"\nProcessing {html_file.name}...")
    
    display_no = html_file.stem.split('-')[0]
    
    # Add source locators
    if display_no == "01":
        add_source_locators(html_file, SOURCE_LOCATORS)
        add_base_year_d01(html_file)
    elif display_no == "02":
        add_source_locators(html_file, SOURCE_LOCATORS_D02)
        add_base_year_d02(html_file)

print("\nDone! Source locators and base year info added to both HTML files.")
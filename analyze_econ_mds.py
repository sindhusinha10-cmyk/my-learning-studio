import os
import re
from pathlib import Path

economy_dir = Path('economy/research')
md_files = sorted(economy_dir.glob('*.md'))

print("Economy MD Files:")
print("=" * 80)

for md_file in sorted(md_files):
    name = md_file.name
    # Check if it's one of the 01-14 numbered files
    match = re.match(r'^(\d+)-', name)
    if match:
        num = int(match.group(1))
        if 1 <= num <= 14:
            content = md_file.read_text(encoding='utf-8', errors='replace')
            # Extract PDF filename
            file_match = re.search(r'\*\*File:\*\*\s*`([^`]+\.pdf)`', content)
            pdf_name = file_match.group(1) if file_match else 'NOT FOUND'
            # Extract page count
            pages_match = re.search(r'\*\*Pages:\*\*\s*(\d+)', content)
            pages = pages_match.group(1) if pages_match else 'unknown'
            # Extract PDF title
            pdf_title_match = re.search(r'\*\*PDF title:\*\*\s*(.+)', content)
            pdf_title = pdf_title_match.group(1).strip() if pdf_title_match else 'unknown'
            
            print(f"{name}:")
            print(f"  PDF: {pdf_name}")
            print(f"  Pages: {pages}")
            print(f"  PDF Title: {pdf_title[:80]}")
            print()
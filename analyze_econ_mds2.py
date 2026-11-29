import os
from pathlib import Path

economy_dir = Path('economy/research')

print("Economy MD Files - PDF References:")
print("=" * 90)

for md_file in sorted(economy_dir.glob('*.md')):
    name = md_file.name
    match = __import__('re').match(r'^(\d+)-', name)
    if match:
        num = int(match.group(1))
        if 1 <= num <= 14:
            content = md_file.read_text(encoding='utf-8', errors='replace')
            # Find .pdf references
            import re
            pdf_matches = re.findall(r'`([^`]*\.pdf)`', content)
            pdf_name = pdf_matches[0] if pdf_matches else 'NOT FOUND'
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
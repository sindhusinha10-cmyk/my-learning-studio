import json
import os

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

with open(os.path.join(base, "toc.json"), 'r', encoding='utf-8') as f:
    toc = json.load(f)

print("TOC entries:", len(toc.get('toc', [])))

# Check for garbled entries
import re
garbled = []
clean = []

for entry in toc.get('toc', []):
    title = entry.get('title', '')
    # Check for garbled text indicators
    garbled = False
    if '�' in title:
        garbled = True
    elif any(c in title for c in ['◆', '□', '©', '®', '◆', '□', 'π', '¢', '«', '»', '¿', '¡', '°', '±', '×', '÷', 'µ']):
        garbled = True
    elif len(re.findall(r'[^\x00-\x7F]', title)) > len(title) * 0.3:
        garbled = True
    
    if garbled:
        garbled.append(entry)
    else:
        clean.append(entry)

print(f"Clean entries: {len(clean)}")
print(f"Garbled entries: {len(garbled)}")

if garbled:
    print("\nFirst 5 garbled entries:")
    for entry in garbled[:5]:
        print(f"  Title: {entry.get('title', '')[:80]}")
        print(f"  Book: {entry.get('book_id', 'N/A')}")

# Save cleaned version
toc['toc'] = clean
output_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'runtime', 'step1', 'polity', 'toc_cleaned.json')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(toc, f, ensure_ascii=False, indent=2)

print(f"\nCleaned TOC saved to {output_path}")
print(f"Cleaned entries: {len(clean)}")
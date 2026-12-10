import json
import re
import os

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

with open(os.path.join(base, "toc.json"), 'r', encoding='utf-8') as f:
    toc = json.load(f)

print("TOC entries:", len(toc.get('toc', [])))

def is_garbled(text):
    if not text or len(text) < 3:
        return False
    garbled_chars = sum(1 for c in text if ord(c) > 127 and c not in '।॥')
    total_chars = len(text)
    if total_chars == 0:
        return False
    # High ratio of non-ASCII printable chars
    non_ascii = sum(1 for c in text if ord(c) > 127 and c not in '।॥')
    ratio = non_ascii / len(text)
    # Check for specific garbled patterns
    garbled_indicators = ['◆', '□', '©', '®', 'π', '¢', '«', '»', '¿', '¡', '°', '±', '×', '÷', 'µ', '�']
    for indicator in garbled_indicators:
        if indicator in text:
            return True
    # High ratio of non-ASCII
    if non_ascii > len(text) * 0.3:
        return True
    return False

with open(os.path.join(base, "toc.json"), 'r', encoding='utf-8') as f:
    toc = json.load(f)

print("TOC entries:", len(toc.get('toc', [])))

clean = []
garbled = []

for entry in toc.get('toc', []):
    title = entry.get('title', '')
    if title and (any(c in title for c in ['◆', '□', '©', '®', 'π', '¢', '«', '»', '¿', '¡', '°', '±', '×', '÷', 'µ', '�']) 
                  or '�' in title
                  or sum(1 for c in title if ord(c) > 127 and c not in '।॥') / max(len(title), 1) > 0.3):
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
toc['toc'] = [entry for entry in toc.get('toc', []) if entry not in garbled]

output_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'runtime', 'step1', 'polity', 'toc_cleaned.json')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(toc, f, ensure_ascii=False, indent=2)

print(f"\nCleaned TOC saved to {output_path}")
print(f"Cleaned entries: {len(clean)}")
print(f"Removed: {len(garbled)}")
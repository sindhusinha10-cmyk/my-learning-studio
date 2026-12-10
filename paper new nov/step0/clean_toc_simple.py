import json
import sys
import os

print("Starting TOC cleanup...")

def is_garbled(text):
    if not text or len(text) < 3:
        return False
    garbled_chars = ['◆', '□', '©', '®', 'π', '¢', '«', '»', '¿', '¡', '°', '±', '×', '÷', 'µ', '�']
    for ch in garbled_chars:
        if ch in text:
            return True
    if '�' in text:
        return True
    non_ascii = sum(1 for c in text if ord(c) > 127 and c not in '।॥')
    if len(text) > 0 and non_ascii / len(text) > 0.3:
        return True
    return False

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

print("Loading TOC...")
with open(os.path.join(base, "toc.json"), 'r', encoding='utf-8') as f:
    toc = json.load(f)

original_count = len(toc.get('toc', []))
print(f"Original TOC entries: {original_count}")

cleaned_toc = [entry for entry in toc.get('toc', []) if not is_garbled(entry.get('title', ''))]

removed = original_count - len(toc.get('toc', []))
print(f"Original entries: {original_count}")
print(f"Cleaned entries: {len(toc.get('toc', []))}")
print(f"Removed: {original_count - len(toc.get('toc', []))}")

toc['toc'] = [entry for entry in toc.get('toc', []) if not is_garbled(entry.get('title', ''))]

output_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'runtime', 'step1', 'polity', 'toc_cleaned.json')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(toc, f, ensure_ascii=False, indent=2)

print(f"Cleaned TOC saved. Original: {original_count}, Cleaned: {len(toc.get('toc', []))}, Removed: {original_count - len(toc.get('toc', []))}")
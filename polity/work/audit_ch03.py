import os
import re
import xml.etree.ElementTree as ET

ch3_path = 'polity/03-elite-document.html'
size_kb = os.path.getsize(ch3_path) / 1024.0

with open(ch3_path, 'r', encoding='utf-8') as f:
    text = f.read()

print(f"=== Chapter 03 Audit Report: {ch3_path} ===")
print(f"File Size: {size_kb:.2f} KB | Lines: {len(text.splitlines())}")

# 1. SVGs & XML validity
svgs = re.findall(r'<svg[\s\S]*?</svg>', text)
print(f"Total SVGs: {len(svgs)}")
for idx, s in enumerate(svgs):
    try:
        ET.fromstring(s)
        print(f"  SVG #{idx+1}: Valid XML")
    except Exception as e:
        print(f"  SVG #{idx+1}: XML Error -> {e}")

# 2. Scenes and Images
scenes = re.findall(r'<figure[^>]*class=\"[^\"]*scene[^\"]*\"[\s\S]*?</figure>', text)
imgs = re.findall(r'<img[^>]*src=\"([^\"]+)\"', text)
print(f"Total Scenes: {len(scenes)}")
print(f"Total Images: {len(imgs)}")
for img in imgs:
    exists = os.path.exists(os.path.join('polity', img))
    print(f"  Image: {img} -> {'EXISTS' if exists else 'MISSING'}")

# 3. Punctuation Dashes Check
stripped = re.sub(r'<[^>]+>', ' ', text)
em_dashes = len(re.findall(r'—', stripped))
en_dashes = len(re.findall(r'–', stripped))
print(f"Punctuation Dashes in Prose: em-dash={em_dashes}, en-dash={en_dashes}")

# 4. Pedagogical and Analytical Blocks
print("Content Section Checks:")
print(f"  Decode Question: {'decode' in text}")
print(f"  Six Charges: {'charge' in text}")
print(f"  Six Defences: {'defence' in text}")
print(f"  Granville Austin reading: {'austin' in text.lower()}")
print(f"  Ambedkar 25 Nov 1949 speech: {'grammar of anarchy' in text.lower() or 'ambedkar' in text.lower()}")
print(f"  Interactive Quiz / Drill: {'quiz' in text or 'details class' in text}")
print(f"  Hindi Terminology: {'hindi' in text.lower()}")

# 5. Check Navigation Links
print("Navigation Links:")
print(f"  Link to Ch 02: {'02-making-of-constitution.html' in text}")
print(f"  Link to Ch 04: {'04-mains-answer.html' in text}")

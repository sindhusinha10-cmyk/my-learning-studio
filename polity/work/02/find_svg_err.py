import xml.etree.ElementTree as ET
import re

with open('polity/02-making-of-constitution.html', 'r', encoding='utf-8') as f:
    content = f.read()

svgs = re.findall(r'<svg[\s\S]*?</svg>', content)
print(f"Total SVGs found: {len(svgs)}")

for idx, svg in enumerate(svgs):
    try:
        ET.fromstring(svg)
        print(f"SVG #{idx+1}: VALID")
    except Exception as e:
        print(f"SVG #{idx+1}: ERROR - {e}")
        lines = svg.split('\n')
        for l_num, line in enumerate(lines[:60]):
            if '&' in line:
                print(f"  Line {l_num+1}: {line.strip()}")

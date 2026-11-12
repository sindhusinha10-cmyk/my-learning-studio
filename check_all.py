import os
import re

src_dir = 'language/english/book/src'
files = sorted(os.listdir(src_dir))

for f in files:
    path = os.path.join(src_dir, f)
    with open(path, 'r', encoding='utf-8', errors='replace') as fh:
        c = fh.read()
    
    stations = re.findall(r'data-station="([^"]+)"', c)
    parts = re.findall(r'data-part="([^"]+)"', c)
    has_svg = '<svg' in c
    has_table = '<table' in c
    em_dash = c.count('\u2014')
    en_dash = c.count('\u2013')
    
    print(f"\n=== {f} ===")
    print(f"  Stations: {stations}")
    print(f"  Parts: {parts}")
    print(f"  Has SVG: {has_svg}, Has Table: {has_table}")
    print(f"  Em-dashes: {em_dash}, En-dashes: {en_dash}")
    print(f"  Size: {len(c)} chars")
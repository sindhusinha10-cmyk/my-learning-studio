#!/usr/bin/env python3
"""Check em-dashes/en-dashes and station structure in assigned HTML files."""
import re
import os

BASE = r'c:\Users\AkshatSinha\Documents\avd\mppsc avd'
BAD = {'\u2014': 'em dash', '\u2013': 'en dash'}
PAT = re.compile('[\u2014\u2013]')

files = [
    'history/book/src/16-advent-europeans-expansion-v2.html',
    'history/book/src/17-great-revolt-1857.html',
]

print("=" * 60)
print("ZERO-DASH AUDIT (assigned files only)")
print("=" * 60)
total_dash = 0
for f in files:
    path = os.path.join(BASE, f)
    text = open(path, encoding='utf-8').read()
    hits = [(BAD[m.group(0)], text[max(0,m.start()-60):min(len(text),m.end()+40)].strip()) for m in PAT.finditer(text)]
    total_dash += len(hits)
    print(f"\n{f}: {len(hits)} dash(es)")
    for kind, ctx in hits:
        print(f"  {kind} near \"{ctx}\"")
    if not hits:
        print("  clean")
print(f"\nTotal dash problems: {total_dash}")

print("\n" + "=" * 60)
print("HTML STRUCTURE AUDIT: section.station -> figure.svg-wrap")
print("=" * 60)

for f in files:
    path = os.path.join(BASE, f)
    text = open(path, encoding='utf-8').read()
    
    # Find all section.station tags with their positions
    station_pattern = re.compile(r'<section class="station"[^>]*>')
    svg_pattern = re.compile(r'<figure class="svg-wrap"[^>]*>')
    section_close = re.compile(r'</section>')
    
    # Get positions of all station opens and closes
    station_opens = [(m.start(), m.group()) for m in station_pattern.finditer(text)]
    section_closes = [m.start() for m in section_close.finditer(text)]
    svg_opens = [(m.start(), m.group()) for m in svg_pattern.finditer(text)]
    
    print(f"\n{f}:")
    print(f"  <section class='station'> count: {len(station_opens)}")
    print(f"  <figure class='svg-wrap'> count: {len(svg_opens)}")
    
    # For each station section, check if there's a svg-wrap inside it before its closing </section>
    for i, (pos, tag) in enumerate(station_opens):
        # Find the next </section> after this open
        next_close = None
        for c in section_closes:
            if c > pos:
                next_close = c
                break
        if next_close is None:
            print(f"  Station {i+1} at char {pos}: NO closing </section> found!")
            continue
        
        # Check if there's a svg-wrap between this station open and its close
        has_svg = any(pos < sp < next_close for sp, _ in svg_opens)
        status = "HAS svg-wrap" if has_svg else "MISSING svg-wrap"
        print(f"  Station {i+1} at char {pos}: {status} (section ends at char {next_close})")

print("\n" + "=" * 60)
print("PAGE-BREAK-INSIDE CSS RULES")
print("=" * 60)
for f in files:
    path = os.path.join(BASE, f)
    text = open(path, encoding='utf-8').read()
    # Check for page-break-inside in CSS
    pbi_station = 'page-break-inside: avoid' in text
    pbi_print = '@media print' in text and 'page-break-inside: avoid' in text
    print(f"\n{f}:")
    print(f"  page-break-inside: avoid in CSS: {pbi_station}")
    print(f"  @media print with page-break-inside: avoid: {pbi_print}")
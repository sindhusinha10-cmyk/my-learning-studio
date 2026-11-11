#!/usr/bin/env python3
"""
embed_imperial_svgs.py
Embeds visual SVG flowcharts into History modules.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "history", "book", "src")
SVG_DIR = os.path.join(ROOT, "history", "assets", "svg")

def embed_svg(html_file, svg_file, marker, position="after"):
    html_path = os.path.join(SRC, html_file)
    svg_path = os.path.join(SVG_DIR, svg_file)
    
    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()
    with open(svg_path, "r", encoding="utf-8") as f:
        svg = f.read().strip()
        
    svg_block = f'\n<div class="svg-wrap">\n{svg}\n</div>\n'
    
    # Avoid duplicate embedding
    if svg[:40] in html or svg_file in html:
        print(f"Skipping {html_file}: already contains {svg_file}")
        return
        
    if marker in html:
        if position == "after":
            html = html.replace(marker, marker + svg_block, 1)
        else:
            html = html.replace(marker, svg_block + marker, 1)
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Embedded {svg_file} into {html_file}")
    else:
        print(f"Marker '{marker}' not found in {html_file}")

def main():
    # 1. H07 Gupta: Navratnas
    embed_svg("07-gupta-empire-classical-age.html", "svg-navratnas-gupta.svg", "</header>")
    
    # 2. H11 Mughal: Navratnas
    embed_svg("11-mughal-empire.html", "svg-navratnas-akbar.svg", "</header>")
    
    # 3. H13 Maratha: Ashtapradhan
    embed_svg("13-maratha-empire.html", "svg-ashtapradhan-maratha.svg", "</header>")
    
    # 4. H10 Vijayanagara: Ashta Diggajas
    embed_svg("10-vijayanagara-bahmani.html", "svg-ashtadiggajas-vijayanagara.svg", "</header>")
    
    # 5. H09 Delhi Sultanate: Administration
    embed_svg("09-delhi-sultanate.html", "svg-sultanate-administration.svg", "</header>")
    
    # 6. H05 Maurya: Administration
    embed_svg("05-mauryan-empire-ashoka-dhamma.html", "svg-mauryan-administration.svg", '<div class="svg-wrap">', position="before")

if __name__ == "__main__":
    main()


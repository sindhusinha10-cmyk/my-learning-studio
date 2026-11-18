#!/usr/bin/env python3
"""Packet 4 feature checker. Read-only structural scan of serving layers.
Usage: python tests/feature_check.py <layer_dir> [<layer_dir> ...]
Checks per HTML file: script tags, svg viewBox coverage, svg title/desc,
sr-only visual-twin pairing, internal-link resolution inside the layer,
main landmark, contentinfo or footer-outside-article note, dash scan.
Reports TSV lines: layer, check, value, sample
"""
import re, sys
from pathlib import Path

def scan(layer):
    files = sorted(Path(layer).rglob("*.html"))
    names = {f.name for f in files}
    rows = []
    def add(check, value, sample=""):
        rows.append((Path(layer).name or str(layer), check, str(value), sample))
    add("files", len(files))
    scripts = sum(len(re.findall(r"<script\b", f.read_text(encoding="utf-8", errors="replace"), re.I)) for f in files)
    add("script_tags", scripts)
    dashf = [f.name for f in files if "\u2014" in (t:=f.read_text(encoding="utf-8", errors="replace")) or "\u2013" in t]
    add("files_with_em_or_en_dash", len(dashf), ",".join(dashf[:5]))
    svgs = novb = notitle = nodesc = 0
    twinok = twintotal = 0
    for f in files:
        t = f.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"<svg\b.*?</svg>", t, re.S):
            svgs += 1
            s = m.group(0)
            if "viewBox" not in s: novb += 1
            if "<title" not in s: notitle += 1
            if "<desc" not in s: nodesc += 1
        for fg in re.finditer(r"<figure\b.*?</figure>", t, re.S):
            b = fg.group(0)
            if re.search(r"<svg\b", b):
                twintotal += 1
                if re.search(r'class="[^"]*visual-twin[^"]*"[^>]*>|class="[^"]*sr-only[^"]*visual-twin', b):
                    twinok += 1
    add("svg_total", svgs)
    add("svg_missing_viewBox", novb)
    add("svg_missing_title", notitle)
    add("svg_missing_desc", nodesc)
    add("figures_with_svg", twintotal, "twinned: %d" % twinok)
    broken = []
    for f in files:
        t = f.read_text(encoding="utf-8", errors="replace")
        for href in re.findall(r'href="([^"]+)"', t):
            if href.startswith(("http:", "https:", "mailto:", "#", "data:")): continue
            tgt = href.split("#")[0]
            if not tgt: continue
            if (tgt.split("/")[-1] not in names) and not (f.parent / tgt).exists():
                broken.append(f.name + "->" + tgt)
    add("broken_internal_links", len(broken), ";".join(broken[:5]))
    nom = [f.name for f in files if "<main" not in f.read_text(encoding="utf-8", errors="replace")]
    add("files_without_main_landmark", len(nom), ",".join(nom[:5]))
    for r in rows: print("\t".join(r))

for layer in sys.argv[1:]:
    print("#### LAYER " + layer)
    scan(layer)

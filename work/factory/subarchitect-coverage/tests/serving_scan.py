#!/usr/bin/env python3
"""B: narrowed Polity serving-layer scan. Layers are separated: canonical
book/src, polity/book recursive, older polity/src, broad recursive polity.
Serving set is defined by inventory rows plus href targets of the
top-level index files. Twin pairing uses the canonical adjacency
contract. Broken link targets are classified canonical, legacy, archive,
or phantom. Read-only."""
import re, sys, csv
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from coverage_check import TWIN_CLASS_RE

ROOT = Path("F:/Code by Akshat/mppsc deepai")

def svg_pairs(text):
    total = paired = 0
    for m in re.finditer(r"<svg\b.*?</svg>", text, re.S | re.I):
        total += 1
        fig_open = text.rfind("<figure", 0, m.start())
        fig_close = text.find("</figure>", m.end())
        ok = False
        if fig_open != -1 and fig_close != -1 and re.search(TWIN_CLASS_RE, text[fig_open:fig_close]):
            ok = True
        if not ok:
            tail = text[m.end():m.end() + 800]
            ok = bool(re.search(r"\s*(</figure>\s*)?<[^>]*?" + TWIN_CLASS_RE, tail))
        if ok:
            paired += 1
    return total, paired

def scan(name, files, allnames_by_layer):
    scripts = dashes = svgs = paired = notitle = nodesc = nomain = 0
    broken = []
    for f in files:
        t = f.read_text(encoding="utf-8", errors="replace")
        scripts += len(re.findall(r"<script\b", t, re.I))
        if "\u2014" in t or "\u2013" in t:
            dashes += 1
        for m in re.finditer(r"<svg\b.*?</svg>", t, re.S | re.I):
            svgs += 1
            if "<title" not in m.group(0): notitle += 1
            if "<desc" not in m.group(0): nodesc += 1
        s, p = svg_pairs(t)
        paired += p
        if "<main" not in t:
            nomain += 1
        for href in re.findall(r'href="([^"]+)"', t):
            if href.startswith(("http:", "https:", "mailto:", "#", "data:")):
                continue
            tgt = href.split("#")[0]
            if not tgt:
                continue
            base = tgt.split("/")[-1]
            if not (f.parent / tgt).exists() and base not in allnames_by_layer:
                broken.append((f, base))
    print("#### LAYER", name, "files", len(files))
    print("scripts", scripts, "dash_files", dashes, "svg", svgs,
          "twinned_adjacency", paired, "unpaired", svgs - paired,
          "svg_missing_title", notitle, "svg_missing_desc", nodesc,
          "files_without_main", nomain, "broken_links", len(broken))
    return broken

# inventory canonical names
inv = list(csv.DictReader((ROOT / "book/CHAPTER-INVENTORY-01.tsv").open(encoding="utf-8"), delimiter="\t"))
canon_names = set()
for r in inv:
    if r["inventory_id"].startswith("INV-POL"):
        canon_names.update(re.findall(r"polity/[\w/ .-]*?([\w.-]+\.html)", r["canonical_or_evidence_surface"]))
# index link targets define the serving set at each entry point
serving_from_index = set()
for idx in [ROOT / "polity/index.html", ROOT / "polity/book/index.html", ROOT / "polity/book/read.html"]:
    if idx.exists():
        t = idx.read_text(encoding="utf-8", errors="replace")
        serving_from_index.update(h.split("#")[0].split("/")[-1] for h in re.findall(r'href="([^"]+)"', t) if h.endswith(".html"))

layers = {
    "canonical polity/book/src": sorted((ROOT / "polity/book/src").glob("*.html")),
    "polity/book recursive": sorted((ROOT / "polity/book").rglob("*.html")),
    "older polity/src": sorted((ROOT / "polity/src").glob("*.html")),
    "polity root top-level only": sorted((ROOT / "polity").glob("*.html")),
    "broad polity recursive": sorted((ROOT / "polity").rglob("*.html")),
}
disk_names = {f.name for files in layers.values() for f in files}
legacy = {f.name for f in layers["older polity/src"]} | {f.name for f in layers["polity root top-level only"]}
archive_dirs = ("archive", "proto", "work", "research", "speckit", "audit", "prompts", "figures")
broken_all = {}
for name, files in layers.items():
    broken_all[name] = scan(name, files, disk_names)

print("#### SERVING SET DEFINITION")
print("inventory canonical names:", len(canon_names))
print("index-linked names:", len(serving_from_index))
serving = canon_names | serving_from_index
print("serving union:", len(serving))
print("serving files present in canonical layer:", len([n for n in serving if n in {f.name for f in layers['canonical polity/book/src']}]))

print("#### BROKEN LINK CLASSIFICATION (broad layer)")
for f, base in sorted(broken_all["broad polity recursive"]):
    if base in canon_names:
        cls = "CANONICAL_TARGET_MISSING_IN_THIS_LAYER"
    elif base in serving:
        cls = "INDEX_LINKED_BUT_PRESENT_ON_DISK_ELSEWHERE" if base in disk_names else "PHANTOM_INDEX_TARGET"
    elif any(seg in f.parts for seg in archive_dirs):
        cls = "ARCHIVE_ORIGIN"
    elif base in legacy:
        cls = "LEGACY_NAME_STILL_LINKED"
    else:
        cls = "PHANTOM"
    print(cls + "\t" + str(f.relative_to(ROOT)).replace("\\", "/") + "\t-> " + base)

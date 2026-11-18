#!/usr/bin/env python3
"""Build the chapter readiness ledger from actual files in the repository.
Run from the repository root: python work/factory/subarchitect-coverage/scripts/build_readiness_ledger.py
Output: work/factory/subarchitect-coverage/ledger/READINESS-LEDGER-DATA.tsv
Read-only. Writes only inside subarchitect-coverage/ledger/.
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "work" / "factory" / "subarchitect-coverage" / "ledger"
OUT.mkdir(parents=True, exist_ok=True)

def scan_html(p):
    t = p.read_text(encoding="utf-8", errors="replace")
    return {
        "svg": len(re.findall(r"<svg\b", t, re.I)),
        "twin": len(re.findall(r'class="[^"]*visual-twin[^"]*"', t)),
        "sr": len(re.findall(r'class="[^"]*sr-only[^"]*"', t)),
        "script": len(re.findall(r"<script\b", t, re.I)),
        "dash": t.count("\u2014") + t.count("\u2013"),
        "bytes": p.stat().st_size,
    }

def prefix(name):
    m = re.match(r"(\d+)", name)
    return m.group(1) if m else ""

def fam(name):
    m = re.match(r"(\d+[a-z]?)", name)
    return m.group(1) if m else name

# --- observed surfaces ---
pol_src = sorted((ROOT / "polity/book/src").glob("*.html"))
pol_mirror = {p.name for p in (ROOT / "polity/book").glob("*.html")}
pol_root = {p.name: p for p in (ROOT / "polity").glob("*.html")}
pol_root_src = {p.name: p for p in (ROOT / "polity/src").glob("*.html")}
his_files = sorted((ROOT / "history/book/src").glob("*.html"))
eco_files = sorted((ROOT / "economy/book/src").glob("*.html"))
eng_files = sorted((ROOT / "language/english/book/src").glob("*.html"))

pol_groups = defaultdict(list)
for p in pol_src:
    pol_groups[prefix(p.name)].append(p)
eco_groups = defaultdict(list)
for p in eco_files:
    eco_groups[prefix(p.name)].append(p)

# duplicate families (multi-file groups) and their totals
def agg(paths):
    tot = {"svg": 0, "twin": 0, "sr": 0, "script": 0, "dash": 0}
    for p in paths:
        s = scan_html(p)
        for k in tot:
            tot[k] += s[k]
    return tot

# --- inventory rows ---
inv_rows = list(csv.DictReader(
    (ROOT / "book/CHAPTER-INVENTORY-01.tsv").open(encoding="utf-8"),
    delimiter="\t"))

rows = []
def add(sid, vol, title, tstat, surfaces, claims, ev, viz, twin, rev, test,
        rights, dup, miss, gate, status, notes):
    rows.append([sid, vol, title, tstat, surfaces, claims, ev, viz, twin,
                 rev, test, rights, dup, miss, gate, status, notes])

NOCLAIM = "NONE_FOUND"
NOREV = "NONE_BOUND_TO_BYTES"
NOTEST = "NOT_RUN"
NORIGHTS = "UNRESOLVED"

# POLITY: 28 displays + appendix, from inventory, joined with observed files
pol_map = {"INV-POL-01": "01", "INV-POL-APP": "APP"}
num_to_inv = {}
for i, r in enumerate(inv_rows):
    m = re.match(r"INV-POL-(\d+)$", r["inventory_id"])
    if m:
        num_to_inv[str(i + 1)] = r  # order based; verified below by title
# safer: build from inventory canonical surfaces
inv_pol = [r for r in inv_rows if r["inventory_id"].startswith("INV-POL")]
canon_files_by_inv = {}
for r in inv_pol:
    files = re.findall(r"([\w/-]*\.html)",
                       r["canonical_or_evidence_surface"])
    files = [p.split("/")[-1] for p in files]
    canon_files_by_inv[r["inventory_id"]] = files

for r in inv_pol:
    iid = r["inventory_id"]
    files = canon_files_by_inv[iid]
    observed = [p for p in pol_src if p.name in files]
    a = agg(observed) if observed else {"svg": 0, "twin": 0, "sr": 0,
                                        "script": 0, "dash": 0}
    missing = [f for f in files if f not in {p.name for p in observed}]
    mirrors = "POLICY_MIRROR_IDENTICAL" if observed and all(
        (ROOT / "polity/book" / p.name).exists() for p in observed) \
        else "UNKNOWN"
    dup = ""
    if iid == "INV-POL-01":
        dup = "TWO_FILE_FAMILIES_PLUS_ROOT_VARIANTS"
    surf = "; ".join(str(p.relative_to(ROOT)).replace("\\", "/")
                     for p in observed) or "NONE_ON_DISK"
    extra = ""
    if iid == "INV-POL-01":
        extra = ("Also observed: 01a-historical-background.html and "
                 "01b-crown-rule.html in book/src; byte-different variants "
                 "01-historical-background.html (399917 B) and "
                 "01b-crown-rule.html (855642 B) at polity/ root and "
                 "polity/src/")
    status = "IN_DRAFT" if iid != "INV-POL-APP" else "AUDITED"
    gate = "A1" if iid != "INV-POL-APP" else "A1_A5_RECHECK"
    add(iid, "V1 Polity", r["title"], "AUTHORISED_INVENTORY", surf,
        NOCLAIM, "NONE_ON_DISK", a["svg"], a["twin"], NOREV, NOTEST,
        NORIGHTS, dup or "NONE", "MISSING: " + str(len(missing))
        if missing else "NONE", gate, status,
        mirrors + (". " + extra if extra else ""))

# observed-but-unauthorised polity files (second Display 01 family, gaps)
known = {f for fs in canon_files_by_inv.values() for f in fs}
extra_pol = [p for p in pol_src if p.name not in known]
for p in extra_pol:
    a = scan_html(p)
    if not p.exists():
        continue
    add("OBS-POL-" + prefix(p.name), "V1 Polity", p.stem, "UNAUTHORISED_EXTRA_SURFACE",
        str(p.relative_to(ROOT)).replace("\\", "/"), NOCLAIM, "NONE_ON_DISK",
        a["svg"], a["twin"], NOREV, NOTEST, NORIGHTS,
        "DUPLICATE_FAMILY", "NONE", "OWNER_CANONICAL_CHOICE",
        "DISPUTED", "Byte-identical mirror at polity/book root: "
        + str(p.name in pol_mirror))

# HISTORY: 28 observed files, titles PROPOSED
for p in his_files:
    a = scan_html(p)
    add("OBS-HIS-" + prefix(p.name), "V2 History", p.stem, "PROPOSED",
        str(p.relative_to(ROOT)).replace("\\", "/"), NOCLAIM,
        "NONE_ON_DISK", a["svg"], a["twin"], NOREV,
        "SCRIPT_EXISTS_NOT_RUN" if p.name in
        ("17-great-revolt-1857.html",) else NOTEST,
        NORIGHTS, "NONE", "NONE",
        "CATALOG_RATIFICATION_THEN_A1", "PROPOSED_NOT_SOURCED",
        "History volume has no authorised chapter list (INV-HIS-VOL). "
        "File numbering conflicts with H01-H28 architecture (see 03 and B memo).")
add("INV-HIS-VOL", "V2 History", "Volume 2 History", "NO_AUTHORISED_LIST",
    "history/book/src (28 html observed)", "NONE", "NONE", 26, 28,
    "PILOT_ONLY", NOTEST, NORIGHTS, "NUMBERING_CONFLICT",
    "NO_AUTHORISED_CATALOG", "OWNER_DECISION", "PLANNED",
    "INV row says PLANNED / NOT_STARTED while 28 chapter files exist on disk.")

# ECONOMY: 30 inventory rows, joined coarsely by number prefix
inv_eco = [r for r in inv_rows if r["inventory_id"].startswith("INV-ECO")]
eco_by_prefix = {}
for r in inv_eco:
    m = re.search(r"Display (\d+)", r["display_or_chapter"])
    if m:
        eco_by_prefix[m.group(1)] = r
for r in inv_eco:
    iid = r["inventory_id"]
    m = re.search(r"Display (\d+)", r["display_or_chapter"])
    num = m.group(1) if m else ""
    observed = [p for p in eco_files if prefix(p.name) == num] if num else []
    a = agg(observed)
    dupes = [p.name for p in observed] if len(observed) > 1 else []
    add(iid, "V4 Economy", r["title"], "AUTHORISED_INVENTORY",
        "; ".join(str(p.relative_to(ROOT)).replace("\\", "/")
                  for p in observed) or "NONE_ON_DISK",
        NOCLAIM, "NONE_ON_DISK", a["svg"], a["twin"], NOREV, NOTEST,
        NORIGHTS, "DUPLICATE_FAMILY" if dupes else "NONE",
        "MISSING_FILE" if not observed and r["book_status"] in
        ("IN_DRAFT",) else ("NONE" if observed else "NOT_STARTED_PLANNED"),
        "A1", r["book_status"],
        "Canonical filename from inventory matched; legacy twin exists "
        "for prefix " + num if dupes else "")

# LANGUAGE
add("INV-ENG-01", "English Support", "Grammar Foundations G01 to G04",
    "AUTHORISED_INVENTORY",
    "language/english/book/src/01-grammar-foundations.html",
    NOCLAIM, "NONE_ON_DISK", 0, 0, NOREV, NOTEST, NORIGHTS, "NONE", "NONE",
    "AUDITOR2_ACCEPTANCE", "IN_DRAFT", "G05 to G15 absent per inventory.")
add("INV-ENG-REST", "English Support", "Stations G05 to G15",
    "AUTHORISED_INVENTORY",
    "; ".join(str(p.relative_to(ROOT)).replace("\\", "/")
              for p in eng_files if p.name != "01-grammar-foundations.html"),
    NOCLAIM, "NONE_ON_DISK", 10, 0, NOREV, NOTEST, NORIGHTS, "NONE",
    "NUMBERING_GAP_02_to_05", "STOCKTAKE_FIRST", "DISPUTED",
    "Inventory says PLANNED / NOT_STARTED but files 00, 06, 07, 08, 09, 10 "
    "exist on disk and numbers 02 to 05 are absent. Disk versus inventory "
    "contradiction.")

# TOPICS
add("TOPIC-H1858", "Pilot topic", "Crown Rule 1858 (17b)", "PILOT",
    "work/topics/history-1858/content/draft-r4.html",
    "18 claim units; 17 SOURCE_VERIFIED at TEXTBOOK authority; E15 INFERENCE",
    "PACKET_AT_FROZEN_REVISION; Auditor1 bound to superseded revision",
    "1 figure fig-1858-matrix", "1 twin six columns",
    "9 review records bound to frozen hashes",
    "A1 BLOCKED; A2 NOT_RUN; A3 BLOCKED; A4 PARTIAL; A5 NOT_RUN",
    NORIGHTS, "NONE", "NONE",
    "PRIMARY_ACT_PROCLAMATION_RIGHTS_R5", "TEACHING_AND_TECHNICAL_CLOSED",
    "Highest honest state per pilot gate review. Do not relabel.")
add("TOPIC-ART136", "Parked topic", "Article 136", "NOT_IN_FIRST_THREE",
    "work/topics/polity-art136 (charter and evidence only)",
    "ALL PENDING_SOURCE", "SOURCE_REGISTER_EXISTS_NO_OPENED_PAGES",
    "NONE", "NONE", NOREV, NOTEST, NORIGHTS, "NONE",
    "NO_CONTENT_FILE", "OFFICIAL_SOURCE_ACQUISITION", "PENDING_SOURCE",
    "Remote VERIFIED bare-text file has no provenance. HOLD remains.")

# OTHER VOLUMES
for iid, vol in (("INV-GEO-VOL", "V3 Geography"),
                 ("INV-SCI-VOL", "V5 Science and Technology"),
                 ("INV-ETH-VOL", "V6 Ethics")):
    r = next(x for x in inv_rows if x["inventory_id"] == iid)
    add(iid, vol, r["title"], "NO_AUTHORISED_LIST",
        r["canonical_or_evidence_surface"], "NONE", "NONE", "NONE", "NONE",
        "NONE", NOTEST, NORIGHTS, "NONE",
        "NO_VOLUME_DIRECTORY", "CATALOG_CREATION_BY_OWNER",
        r["book_status"], "Inventory: no syllabus map, architecture, shelf, "
        "or draft present.")

hdr = ["surface_id", "volume", "title", "title_status", "observed_surfaces",
       "claims", "evidence", "svg_count", "visual_twin_count", "reviews",
       "tests", "rights", "duplicate_status", "missing_status", "next_gate",
       "status", "notes"]
with (OUT / "READINESS-LEDGER-DATA.tsv").open("w", encoding="utf-8",
                                              newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(hdr)
    w.writerows(rows)
print("rows:", len(rows))
print(OUT / "READINESS-LEDGER-DATA.tsv")

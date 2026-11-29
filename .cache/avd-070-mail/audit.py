import json, os, glob
d = json.load(open("data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json", encoding="utf-8"))
chs = d["chapters"]
print("squads", sorted({str(c.get("squad")) for c in chs}))
print("progress_status", sorted({str(c.get("progress_status")) for c in chs}))
our = {os.path.basename(p)[:-5] for p in glob.glob("data/modern-history/our-data/*.json")}
print("our-data", sorted(our))
svgs = {os.path.basename(p) for p in glob.glob("subjects/history/assets/svg/mh-*.svg")}
print("svg files", sorted(svgs))
missing_svg = []; legacy_used = set(); rows = []
for c in chs:
    leg = c.get("legacy_id_crosswalk") or []
    if isinstance(leg, str): leg = [leg]
    for x in leg: legacy_used.add(str(x))
    sv = c.get("svg_draft_crosswalk") or []
    if isinstance(sv, str): sv = [sv]
    for s in sv:
        if str(s) not in svgs: missing_svg.append((c["id"], str(s)))
    gap = c.get("proposed_gap_candidates") or []
    blk = c.get("ocr_or_corpus_blockers") or []
    rows.append((c["id"], str(c.get("squad")), str(c.get("progress_status")), len(leg), str(leg[:3]), len(sv), len(gap), len(blk)))
print()
print("id | squad | progress | n_legacy | legacy sample | n_svg | n_gap | n_blocker")
for r in rows: print(" | ".join(str(x) for x in r))
print()
print("legacy ids referenced", sorted(legacy_used))
print("legacy ids with our-data file", sorted(x for x in legacy_used if x in our))
print("legacy ids WITHOUT our-data file", sorted(x for x in legacy_used if x not in our))
print("our-data files not referenced by skeleton", sorted(our - legacy_used))
print("svg crosswalk entries missing on disk", missing_svg)
print("chapters with zero svg crosswalk", [c["id"] for c in chs if not (c.get("svg_draft_crosswalk") or [])])
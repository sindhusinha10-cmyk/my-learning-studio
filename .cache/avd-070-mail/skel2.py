import json
d = json.load(open("data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json", encoding="utf-8"))
for k in ["schema_version","status","is_accepted_toc","generated_by","generated_date_utc","source_corpus_note","out_of_scope_exclusions"]:
    v = d.get(k)
    print("==", k, "==")
    print(json.dumps(v, ensure_ascii=False)[:700] if not isinstance(v, str) else v[:700])
    print()
chs = d["chapters"]
tot_blk = sum(len(c.get("ocr_or_corpus_blockers") or []) for c in chs)
tot_gap = sum(len(c.get("proposed_gap_candidates") or []) for c in chs)
tot_src = sum(len(c.get("source_derived_topics") or []) for c in chs)
print("totals: source_derived", tot_src, "gap", tot_gap, "blockers", tot_blk)
print("chapters with 0 gap", [c["id"] for c in chs if not (c.get("proposed_gap_candidates") or [])])
print("blockers sample", json.dumps(chs[0].get("ocr_or_corpus_blockers"), ensure_ascii=False)[:300])
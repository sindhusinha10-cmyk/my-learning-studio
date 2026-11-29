import json, os, glob, re
p = "data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json"
d = json.load(open(p, encoding="utf-8"))
print("top keys", list(d)[:20])
print("is_accepted_toc", d.get("is_accepted_toc"))
chs = d.get("chapters") or d.get("step1_skeleton", {}).get("chapters") or []
print("chapter count", len(chs))
for c in chs[:3]:
    print("  sample keys", list(c)[:12])
ids = [c.get("id") for c in chs]
print("ids", ids)
if chs:
    k0 = chs[0]
    print("first id/title", k0.get("id"), "|", str(k0.get("title"))[:70])
    print("statuses", sorted({str(c.get("status")) for c in chs}))
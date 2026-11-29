import json, glob
hits = []
for p in glob.glob("work/coordination-v1/data/events/*.json"):
    try: d = json.load(open(p, encoding="utf-8"))
    except Exception: continue
    s = json.dumps(d)
    if "425325c4" in s or "de2929e8" in s:
        hits.append((d.get("kind"), d.get("actor"), d.get("id","")[:8]))
print("events referencing new mails", hits)

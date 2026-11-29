import json, glob, subprocess
ids = {"425325c461d543fb83978269d81005e7","de2929e8962545b1ba848779e0a5003b"}
evs = []
for p in glob.glob("work/coordination-v1/data/events/*.json"):
    try: d = json.load(open(p, encoding="utf-8"))
    except Exception: continue
    data = d.get("data") or {}
    if d.get("actor") == "deepai-avd" and str(data.get("message","")) in ids:
        evs.append(p)
print("events", len(evs))
subprocess.run(["git","add","--"] + evs, check=True)

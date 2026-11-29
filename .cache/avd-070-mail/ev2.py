import json, glob, subprocess
targets = {"425325c461d543fb83978269d81005e7","de2929e8962545b1ba848779e0a5003b"}
add = []
for p in glob.glob("work/coordination-v1/data/events/*.json"):
    try: d = json.load(open(p, encoding="utf-8"))
    except Exception: continue
    if d.get("actor") == "deepai-avd" and d.get("id") in targets:
        add.append(p)
print("event files to add", len(add), add)
if add:
    r = subprocess.run(["git","add","--"] + add, capture_output=True, text=True)
    print("add rc", r.returncode, r.stderr.strip()[:120])

import json,glob,collections
c=collections.Counter()
for p in glob.glob(r"work/coordination-v1/data/mail/*/*.json"):
    try: d=json.load(open(p,encoding="utf-8"))
    except Exception: continue
    c[d.get("sender")]+=1
print(c)
for p in glob.glob(r"work/coordination-v1/data/mail/*/*.json"):
    try: d=json.load(open(p,encoding="utf-8"))
    except Exception: continue
    if d.get("sender") in ("squad5","lane5","deepai-legion") and "MH-1" in (d.get("subject","")+d.get("body","")):
        print(d.get("time","")[:19],"|",d.get("sender"),"->",d.get("to"),"|",d.get("subject","")[:100])
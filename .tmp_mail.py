import json,glob,os
rows=[]
for p in glob.glob(r"work/coordination-v1/data/mail/*/*.json"):
    try: d=json.load(open(p,encoding="utf-8"))
    except Exception: continue
    rows.append((d.get("time",""),d.get("from"),d.get("to"),d.get("subject","")[:90],p))
for r in sorted(rows)[-20:]: print(r[0][:19],"|",r[1],"->",r[2],"|",r[3])
print("total",len(rows))
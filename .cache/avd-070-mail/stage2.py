import json, glob, subprocess
files = sorted(glob.glob("work/coordination-v1/data/mail/deepai-avd/*.json"))
sel = []
for p in files:
    d = json.load(open(p, encoding="utf-8"))
    if d["id"][:8] in {"cfe6fe4a","8066b64e","6ddd68d7","752b4d3a","b454cb92","c255e2a8","e7bdab9b","24e059a4","103aa58d","65f0c893","2e66521d","5efd3fba","0857a245","6935222d"}:
        sel.append(p)
print("mail files", len(sel))
evs = []
for p in sorted(glob.glob("work/coordination-v1/data/events/*.json")):
    try: d = json.load(open(p, encoding="utf-8"))
    except Exception: continue
    if d.get("actor") == "deepai-avd": evs.append(p)
print("events", len(evs))
r = subprocess.run(["git","add","--"] + sel + evs, capture_output=True, text=True)
print("add", r.returncode, r.stderr.strip()[:200])
r = subprocess.run(["git","status","--porcelain"], capture_output=True, text=True)
staged = [l for l in r.stdout.splitlines() if l[:2].strip() in ("M","A")]
print("staged", len(staged))
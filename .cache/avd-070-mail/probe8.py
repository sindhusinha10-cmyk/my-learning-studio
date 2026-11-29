import json, glob, subprocess
out = subprocess.run(["git","status","--porcelain","--","work/coordination-v1/data/events"],capture_output=True,text=True).stdout
for line in out.splitlines():
    p = line[3:].strip()
    d = json.load(open(p, encoding="utf-8"))
    print(d.get("actor"), d.get("kind"), p.split("/")[-1][:8], (d.get("data") or d).get("message",""))

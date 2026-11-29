import json, subprocess, glob
files = ["work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md"]
files += sorted(glob.glob("work/coordination-v1/data/mail/deepai-avd/*.json"))
for p in sorted(glob.glob("work/coordination-v1/data/events/*.json")):
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception:
        continue
    if d.get("actor") == "deepai-avd":
        files.append(p)
print("staging", len(files))
r = subprocess.run(["git","add","--"]+files, capture_output=True, text=True)
print("add rc", r.returncode, r.stderr.strip()[:300])
r = subprocess.run(["git","status","--porcelain","--cached"], capture_output=True, text=True)
print(r.stdout)
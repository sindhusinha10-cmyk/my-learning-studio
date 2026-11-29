import json, glob
raw = open(".cache/avd-070-mail/remote.json", encoding="utf-8-sig").read()
u = json.loads(raw)["unread"]
for m in sorted(u, key=lambda x: x["mail"]["time"]):
    mid = m["mail"]["id"]
    hits = glob.glob("work/coordination-v1/data/mail/deepai-avd/" + mid + "*.json")
    if hits:
        d = json.load(open(hits[0], encoding="utf-8"))
        a = d.get("ack")
        print(m["mail"]["time"][:19], mid[:8], "LOCAL ack=", (a or {}).get("id","")[:8] if a else "NONE")
    else:
        print(m["mail"]["time"][:19], mid[:8], "NOT IN LOCAL STORE")

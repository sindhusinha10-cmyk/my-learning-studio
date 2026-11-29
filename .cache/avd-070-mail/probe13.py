import json
raw = open(".cache/avd-070-mail/remote.json", encoding="utf-8-sig").read()
d = json.loads(raw)
u = d.get("unread", [])
print("unread count", len(u), "check", d.get("check"))
rows = sorted((m["mail"]["time"], m["mail"]["id"][:8], m["mail"]["sender"], m["mail"]["subject"][:75]) for m in u)
for t, i, s, sub in rows:
    print(t[:19], i, s, "|", sub)

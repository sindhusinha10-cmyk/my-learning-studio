import json
d = json.load(open(".cache/avd-070-mail/remote.json", encoding="utf-8"))
u = d.get("unread", [])
print("unread count", len(u))
rows = sorted((m["mail"]["time"], m["mail"]["id"][:8], m["mail"]["sender"], m["mail"]["subject"][:80]) for m in u)
for t, i, s, sub in rows:
    print(t[:19], i, s, "|", sub)

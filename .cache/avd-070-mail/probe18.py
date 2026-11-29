import json
d = json.loads(open(".cache/avd-070-mail/remote2.json", encoding="utf-8-sig").read())
u = d.get("unread", [])
print("remote unread", len(u))
for m in u:
    print(m["mail"]["time"][:19], m["mail"]["id"][:8], m["mail"]["subject"][:60])

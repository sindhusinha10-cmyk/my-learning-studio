import json
raw = open(".cache/avd-070-mail/remote.json", encoding="utf-8-sig").read()
u = json.loads(raw)["unread"]
for m in u:
    mm = m["mail"]
    print(mm["time"][:19], mm["id"][:8], "to=", mm["to"], "sender=", mm["sender"], "|", mm["subject"][:55])

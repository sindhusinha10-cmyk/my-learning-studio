import json, subprocess, os
raw = open(".cache/avd-070-mail/remote.json", encoding="utf-8-sig").read()
u = json.loads(raw)["unread"]
os.makedirs(".cache/avd-070-mail/remote", exist_ok=True)
for m in u:
    mid = m["mail"]["id"]
    body = m["mail"]["body"]
    open(".cache/avd-070-mail/remote/" + mid[:8] + ".md", "w", encoding="utf-8", newline="\n").write(body)
    print(mid[:8], len(body), m["mail"]["subject"][:60])

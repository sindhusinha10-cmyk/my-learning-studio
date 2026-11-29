import glob, json, os
for mid in ["479299bb","9f387b6b"]:
    hits = glob.glob("work/coordination-v1/data/mail/*/"+mid+"*.json")
    print(mid, "files:", hits)
    for p in hits:
        d = json.load(open(p, encoding="utf-8"))
        a = d.get("ack") or {}
        print("   to=", d.get("to"), "ack_actor_event=", a.get("id","")[:8], "actor=", a.get("actor"), "input_ref=", (a.get("input_ref") or "")[:120])

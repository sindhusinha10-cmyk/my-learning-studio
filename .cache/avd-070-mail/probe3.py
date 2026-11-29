import json, glob
ids = ["64493396","a5304684","7ca55292","6e4a32a5","2cba85ab","7aeb3bcd","96ddccd5","3e133b8e"]
for i in ids:
    for p in glob.glob("work/coordination-v1/data/mail/deepai-avd/"+i+"*.json"):
        d = json.load(open(p, encoding="utf-8"))
        a = d.get("ack") or {}
        print(i, "|", a.get("time","")[:19], "|", (a.get("data") or {}).get("input_ref","")[:170])

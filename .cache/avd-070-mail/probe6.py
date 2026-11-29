import json, glob
ids = ["64493396","a5304684","7ca55292","6e4a32a5","2cba85ab","7aeb3bcd","96ddccd5","3e133b8e"]
for i in ids:
    p = glob.glob("work/coordination-v1/data/mail/deepai-avd/"+i+"*.json")[0]
    d = json.load(open(p, encoding="utf-8"))
    a = d["ack"]
    print(i, a["id"][:8], a["kind"], len(a["input_ref"]))

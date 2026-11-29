import json
d = json.load(open("data/modern-history/v2/mh-01/step1-validation.json", encoding="utf-8"))
print("v2 mh-01 validation keys", list(d)[:10])
print(json.dumps(d, ensure_ascii=False)[:400])

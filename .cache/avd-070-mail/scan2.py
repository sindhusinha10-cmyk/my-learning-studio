import hashlib, os
for p in ["work/factory/evidence/CHIEF2-MH01-20-CONSISTENCY-AUDIT-01.md","work/factory/evidence/CHIEF2-MH01-20-CONSISTENCY-AUDIT-01.json"]:
    t = open(p, encoding="utf-8", newline="").read()
    em = t.count("\u2014"); en = t.count("\u2013")
    bad = [(i,ch) for i,ch in enumerate(t) if ord(ch) > 126]
    b = open(p,"rb").read()
    print(p.split("/")[-1], "bytes", len(b), "em", em, "en", en, "nonascii", len(bad), "lines", t.count("\n"))
    print("  sha256", hashlib.sha256(b).hexdigest())

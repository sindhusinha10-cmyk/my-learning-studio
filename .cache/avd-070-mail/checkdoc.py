import re, os, unicodedata
p = "work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md"
t = open(p, encoding="utf-8").read()
print("lines", t.count("\n"), "chars", len(t))
print("em", t.count("\u2014"), "en", t.count("\u2013"))
non = sorted({c for c in t if ord(c) > 127})
print("non-ascii", [(c, hex(ord(c)), unicodedata.name(c, "?")) for c in non])
paths = sorted(set(re.findall(r"`([A-Za-z0-9_./\[\]-]+\.(?:md|json|html|svg|pdf|tsx|ts))`", t)))
for q in paths:
    print(("OK   " if os.path.exists(q) else "MISS "), q)
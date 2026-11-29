p = "work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md"
d = open(p, "rb").read()
d = d.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
open(p, "wb").write(d)
print("crlf", d.count(b"\r\n"), "lf_total", d.count(b"\n"), "bytes", len(d))
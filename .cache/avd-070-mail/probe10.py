d=open("work/factory/coordination/to-lead/R2-071-OWNER-NEEDS-LIVE-APPLICATION-AND-ACTUAL-STAGE-RESULTS.md","rb").read()
print("crlf", d.count(b"\r\n"), "lf", d.count(b"\n"))
m=open("work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md","rb").read()
print("mine crlf", m.count(b"\r\n"), "lf", m.count(b"\n"))

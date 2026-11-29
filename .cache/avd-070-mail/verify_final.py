import subprocess, hashlib
for p in ["work/factory/evidence/CHIEF2-MH01-20-CONSISTENCY-AUDIT-01.md","work/factory/evidence/CHIEF2-MH01-20-CONSISTENCY-AUDIT-01.json","work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md"]:
    b = subprocess.run(["git","show","origin/arena/deepai-master-factory:"+p],capture_output=True).stdout
    t = b.decode("utf-8")
    print(p.split("/")[-1], "remote_bytes", len(b), "em", t.count(chr(8212)), "en", t.count(chr(8211)), "sha", hashlib.sha256(b).hexdigest()[:16])

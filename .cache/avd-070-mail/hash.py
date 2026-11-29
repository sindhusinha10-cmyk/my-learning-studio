import hashlib, subprocess
p = "work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md"
w = open(p, "rb").read()
blob = subprocess.run(["git","show","HEAD:"+p],capture_output=True).stdout
print("workfile_bytes", len(w))
print("workfile_sha256", hashlib.sha256(w).hexdigest())
print("blob_bytes", len(blob))
print("blob_sha256", hashlib.sha256(blob).hexdigest())
print("lines", w.count(b"\n"))

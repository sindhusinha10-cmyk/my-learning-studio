import hashlib, subprocess
for p in ["work/reports/F-STUDIO-REVIEW-RECON.md","work/reports/F-STUDIO-REVIEW-CHECKPOINT.md","work/reports/F-STUDIO-REVIEW-SLICE.patch"]:
    b = open(p,"rb").read()
    tr = subprocess.run(["git","ls-files","--error-unmatch",p],capture_output=True,text=True).returncode == 0
    print("tracked" if tr else "UNTRACKED", len(b), hashlib.sha256(b).hexdigest()[:16], p)

import os
for p in ["work/reports/F-STUDIO-REVIEW-RECON.md","work/reports/F-STUDIO-REVIEW-CHECKPOINT.md","work/reports/F-STUDIO-REVIEW-SLICE.patch"]:
    print("EXISTS" if os.path.exists(p) else "ABSENT", p)

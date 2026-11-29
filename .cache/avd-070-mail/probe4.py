import hashlib, os, glob
for p in ["work/clones/deepai-clone-01/STAGING-H20-SEC1.html",
          "work/clones/deepai-clone-01/STAGING-H20-SEC2.html",
          "work/topics/history-modern/legion/staging-h20/h20-staging.html",
          "work/topics/history-modern/blueprints/H17-DETAILED-TEACHING-BLUEPRINT.md",
          "work/topics/history-modern/blueprints/H20-DETAILED-TEACHING-BLUEPRINT.md"]:
    if os.path.isfile(p):
        b = open(p,"rb").read()
        print(len(b), hashlib.sha256(b).hexdigest()[:16], p)
    else:
        print("ABSENT", p)
print("legion/staging-h20 dir:", os.path.isdir("legion/staging-h20"))

import hashlib, subprocess, json
ref = "origin/arena/deepai-master-factory"
p = "work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md"
blob = subprocess.run(["git","show",ref+":"+p],capture_output=True).stdout
print("origin blob bytes", len(blob), "sha256", hashlib.sha256(blob).hexdigest())
t = blob.decode("utf-8")
print("em", t.count("\u2014"), "en", t.count("\u2013"), "lines", t.count("\n"))
print("introduced in", subprocess.run(["git","log","-1","--format=%h %s",ref,"--",p],capture_output=True,text=True).stdout.strip())
for m in ["work/coordination-v1/data/mail/researcher2/858aea3f5dcc4f92a2433b98b634312c.json",
          "work/coordination-v1/data/mail/chief/3d613e4702f4437f82c64d4bbfcfca04.json"]:
    d = json.loads(subprocess.run(["git","show",ref+":"+m],capture_output=True,text=True).stdout)
    print("mail", d["id"][:8], "to", d["to"], "subject", d["subject"][:70])

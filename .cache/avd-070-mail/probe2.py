import subprocess, json, glob, os
ids = ["64493396","a5304684","7ca55292","6e4a32a5","2cba85ab","7aeb3bcd","96ddccd5","3e133b8e"]
def show(ref, i):
    out = subprocess.run(["git","ls-tree","-r","--name-only",ref,"--","work/coordination-v1/data/mail/deepai-avd"],capture_output=True,text=True).stdout
    for line in out.splitlines():
        if i in line:
            blob = subprocess.run(["git","show",ref+":"+line],capture_output=True,text=True).stdout
            d = json.loads(blob)
            return bool(d.get("ack")), (d.get("ack") or {}).get("id","")
    return None, ""
for ref in ["HEAD","origin/arena/deepai-master-factory"]:
    print("==", ref)
    for i in ids:
        a, eid = show(ref, i)
        print("  ", i, "ack=",a, "event=", eid[:8])

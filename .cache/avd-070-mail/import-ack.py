import json, os, subprocess, sys
REF = "3995da3da948d45355d2353d08a7f765b5412b42"
IDS = ["cfe6fe4a","8066b64e","6ddd68d7","752b4d3a","b454cb92","c255e2a8","e7bdab9b","24e059a4","103aa58d","65f0c893","2e66521d","5efd3fba","0857a245","6935222d"]
EV = {
 "cfe6fe4a": "Read full body on 2026-11-27. R2-042 backlog catalogue treated as design input only; no story or feature claimed or executed. Later rulings R2-062 to R2-071 govern, and this session return is the canonical discussion document at commit cf4c724f.",
 "8066b64e": "Read full body. R2-043 story recipes and image prompt plan read as design input; no canonical stories or image jobs created. Visual slot rules are recorded in canonical document section 7.",
 "6ddd68d7": "Read full body. F-EVIDENCE feature lead request acknowledged as a request, not accepted as a claim; no feature ownership assumed and no manuscript work started under it.",
 "752b4d3a": "Read full body. H20 lead route remains a Chief decision; deepai-aniket is not impersonated, no new manuscript writes, read only reconciliation only.",
 "b454cb92": "Read full body. Studio child identity boundaries preserved; no Kilo lead acknowledgement claimed and no app write or blanket READY authority assumed.",
 "c255e2a8": "Read full body. F1 to F4 remain open and no patch was applied. The three cited files were absent at the ref R2 inspected; they now exist and are committed as unaccepted drafts at 396537f1 for byte inspection.",
 "e7bdab9b": "Read full body. R2-053 execution request noted; the Article 136 template repair was not performed in this turn and is not claimed. Source and design gates remain as recorded.",
 "24e059a4": "Read full body. R2-054 consolidation is the subject of the delivered document at commit cf4c724f, with draft inventory, reuse map, taxonomy and open decisions. Researcher validation pair recorded; no double counting.",
 "103aa58d": "Read full body. R2-055 128 activity plan read as design input and mapped into the canonical document stage framing without creating a competing canonical pool.",
 "65f0c893": "Read full body. The ten step Owner sequence is consistent with the five stage flow in canonical document section 2. Model route capability returns remain NOT_RUN in this session.",
 "2e66521d": "Read full body. All eight R2-068 followups addressed: identity and non claim of Chief1 work, prompt branch rule noted, canonical discussion published at cf4c724f, safety limits recorded, Owner decisions listed.",
 "5efd3fba": "Read full body. Direct R2-071 answer sent as mail 858aea3f with actor, branch, result path, commit cf4c724f, file hashes, and app NOT_RUNNING because this session started no server.",
 "0857a245": "Read full body. Answered in mail 858aea3f: no RUNNING_URL is asserted, the canonical document is published, and Step 1 remains the only stage.",
 "6935222d": "Read full body. Verified in source: webapp/src/app/subject/history/modern/page.tsx exists and fetches /api/modern-history, that API route reads repo files dynamically, and webapp/src/app/page.tsx line 305 carries the Modern History banner linking to that route at line 309 while SUBJECTS progress stays hardcoded at lines 72, 93, 105 and 118. Live HTTP is NOT_RUN here.",
}
paths = {m["mail"]["id"][:8]: m for m in json.load(open(".cache/avd-070-mail/remote.json", encoding="utf-8-sig"))["unread"]}
co = [sys.executable, "tools/coordination/coordination.py", "--actor", "deepai-avd"]
for short in IDS:
    m = paths[short]["mail"]
    mid = m["id"]
    dest = "work/coordination-v1/data/mail/deepai-avd/" + mid + ".json"
    assert not os.path.exists(dest), dest
    rec = {"id": mid, "time": m["time"], "sender": m["sender"], "to": m["to"], "subject": m["subject"], "body": m["body"], "reply_to": m.get("reply_to"), "ack": None}
    open(dest, "w", encoding="utf-8", newline="\n").write(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
    r = subprocess.run(co + ["ack", mid, "--evidence", EV[short]], capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL", short, r.stderr.strip()[:200]); continue
    print("ACK", short, json.loads(r.stdout)["ack"]["id"][:8])
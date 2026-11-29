import json, glob, os, subprocess, sys
EV = {
 "64493396": "Read full body on 2026-11-27. Reconciled the requested Step1 file arrangement against on-disk paths: 29 HTML in history/book and 29 in history/book/src, 204 claims in data/modern-history/our-data, 12 mh-*.svg. Returned in CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md v2 sections 4 and 12.",
 "a5304684": "Read full body on 2026-11-27. Combined the Chief1 Step1 OCR/MP mandate with the Owner file index without claiming any Chief1 artifact; verified history/resource/mp_gk is ABSENT on this checkout. Step1 disposition recorded in canonical v2 sections 1, 4 and 12.",
 "7ca55292": "Read full body on 2026-11-27 (R2-065). The five-stage lossless flow, immutable extraction ledger, restore-tested backups and per-stage validation plus improvement are recorded in canonical v2 section 2; no competing plan copy created.",
 "6e4a32a5": "Read full body on 2026-11-27 (R2-066). Produced ONE canonical document that links the Step1 source index and candidate TOC instead of duplicating them, with draft inventory, current-affairs policy, text-first architecture and index-first taxonomy.",
 "2cba85ab": "Read full body on 2026-11-27 (R2-067). Zero-Theos labels are recorded as UI labels at capture, not verified API IDs, rankings or free quotas; trial role allocation and AVD safety limits are in canonical v2 sections 6 and 9.",
 "7aeb3bcd": "Read full body on 2026-11-27. The Owner five-lane launch, Step1-only gate and non-author cross-lane review chain are recorded in canonical v2 sections 3 and 5; no lane, chapter or feature claim is taken by this session.",
 "96ddccd5": "Read full body on 2026-11-27. Chief1 Step1 OCR/MP and Squad4 mandate noted; Step1 gate honored and no mp_gk corpus assumed present (verified ABSENT). No persistent process, VBS or security action taken.",
 "3e133b8e": "Read full body on 2026-11-27. This amends 96ddccd5 for the Step1 gate and shared prompt/index paths. 9249d153 and ba3f91e4 remain Chief1 authorship and are not counted as Chief2 output anywhere in canonical v2.",
}
root = "work/coordination-v1/data"
co = [sys.executable, "tools/coordination/coordination.py", "--actor", "deepai-avd"]
for mid, ev in EV.items():
    files = glob.glob(root + "/mail/deepai-avd/" + mid + "*.json")
    assert len(files) == 1, (mid, files)
    p = files[0]
    d = json.load(open(p, encoding="utf-8"))
    old = (d.get("ack") or {}).get("id")
    d["ack"] = None
    open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, indent=2) + "\n")
    r = subprocess.run(co + ["ack", os.path.basename(p)[:-5], "--evidence", ev], capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL", mid, r.stdout.strip()[:200], r.stderr.strip()[:200])
        continue
    ack = json.loads(r.stdout)["ack"]
    print("ACK", mid, "old", (old or "none")[:8], "new", ack["id"][:8])
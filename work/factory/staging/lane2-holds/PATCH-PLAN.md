# Lane2 hold-marker patch plan: MH-05 to MH-08

Status: STAGED ONLY. This plan is prepared for the lane2 owner or an authorized integration commit. The staging child did not create the worktree, copy files, commit, or push. The current session stays on its own branch (arena/deepai-master-factory); no branch switch is required or performed.

Authority: HOLD-MARKERS-MH01-08.json (pending_lane2_patch entries for MH-05 to MH-08), cross-review 6962cb88, lane2 return 43445d82, work/factory/manuals/03-LANE-PRODUCER.md section 4.

## 1. What is staged

Additive-only repair of the four Step 1 validation files on branch arena/deepai-squad2-mh05-08 at revision 43445d82. Every existing field and value of each original file is preserved byte-for-value (verified by JSON key-by-key comparison against the git blobs). Two fields are appended to each object:

- `blocker_codes`
- `downstream_holds`

Staged source: `work/factory/staging/lane2-holds/<mh-id>/step1-validation.json`

| Chapter | Blocker codes | Basis in chapter files |
| :--- | :--- | :--- |
| MH-05 | OCR_PENDING, BLOCKED_ENCRYPTED | ocr_pending list non-empty (4 entries incl. Grover, tribalandpeasantsrevolt no-text-layer, Viceroys infographics); open_notes: "Vision_2021_Modern_History.pdf: password-protected; not read (no extraction attempted)." |
| MH-06 | OCR_PENDING, BLOCKED_ENCRYPTED | ocr_pending list non-empty (5 entries incl. NCERT Part 3 OCR_PENDING); same Vision 2021 password note; corroboration in c1-source-map.json ("Password-protected (245 sheets); not opened") and our-data.json |
| MH-07 | OCR_PENDING, BLOCKED_ENCRYPTED | ocr_pending list non-empty (incl. "NCERT Part 3"); same Vision 2021 password note; c1-source-map.json vision_2021 status UNREADABLE_PASSWORD_PROTECTED; our-data.json "Vision 2021 is password-protected: UNREADABLE, not attempted." |
| MH-08 | OCR_PENDING, BLOCKED_ENCRYPTED | ocr_pending list non-empty (incl. "NCERT Part 3", "B_L_Grover"); same Vision 2021 password note |

`downstream_holds` (identical in all four staged files):

```json
{
  "step2": "HELD_STEP2",
  "step3": "HELD_STEP3",
  "reason": "Step 1 gate open; mh-01..08 hold per cross-review 6962cb88",
  "recorded_by": "deepai-avd",
  "recorded_at_utc": "2026-11-27T19:29:17.817Z"
}
```

## 2. SHA-256 values

Originals are the blobs at revision 43445d82 (verified by reading `git show 43445d82:<path>` directly).

| Path (data/modern-history/v2/...) | Original sha256 (at 43445d82) | Staged sha256 (work/factory/staging/lane2-holds/...) |
| :--- | :--- | :--- |
| mh-05/step1-validation.json | d7997a7bdc552a9a3a8732e6273488e91defd4ebfb99c04912747e64103dc166 | ecb1113e671f60180290a77f0d990d5a0a579b86b4e6a428466c1a35d6f5dcf1 |
| mh-06/step1-validation.json | d342e8189cd4106b2778599fe3e38637d36b040a2c46d7b234369f31d2b74bbb | 62d5fa4497df8de9532ba14c7171a2893888c8adbf0a9037924a5ccfc788a4a5 |
| mh-07/step1-validation.json | 8acc7ad3032830ef2c2285bbdd70606f2d015fed5c60aa128c132e1c3f32deaf | 5ecb412fe25aad0b36b3b623d3a8a998c8e331f86ebf1b5f2e9fda65a82179ba |
| mh-08/step1-validation.json | 27d124ea8fdd27771d70348b0f945e7cb65955e9b150cd366552ca98323bb1ee | 9f8933ab23d87b413aa4cb0f22586c6e59b1554bc046c3866b3af7d71323669d |

## 3. Evidence gaps: codes NOT added and why

- BLOCKED_MISSING_CORPUS: not added to any of the four chapters. A scan of all 16 chapter files at 43445d82 (step1-validation.json, c1-source-map.json, our-data.json, step2-validation.json for mh-05 to mh-08) found zero occurrences of mp_gk or any missing-corpus statement. The MH-01 to MH-04 register entries carry this code, but no equivalent text exists in the MH-05 to MH-08 files, so the code is not supported here. If the lane2 owner knows of a corpus dependency recorded elsewhere, it must be evidenced before the code is added.
- OCR_PENDING_PARTIAL: present in the MH-01 to MH-04 register entries but outside this staging task's authorized code set (the task scoped exactly three derivable codes). Evidence does exist for partial status ("15.tribalandpeasantsrevolt.pdf (MH-05): no text layer, OCR pending; only title page status recorded" appears in all four ocr_pending lists). Left to the lane2 owner or producer to add if their code vocabulary authorizes it.
- The HOLD-MARKERS register lists required_blocker_codes of [OCR_PENDING] only for MH-05 to MH-08. The staged files add BLOCKED_ENCRYPTED beyond that minimum because each step1-validation.json explicitly records the Vision 2021 password protection and the staging brief instructs deriving codes from file evidence, not from the register minimum alone.
- Manual section 4 also requires "the blocker code, the affected region and a one-line next action" for open blockers. This staging patch adds only blocker_codes and downstream_holds as authorized; affected-region and next-action fields remain a producer-side requirement, not silently invented here.

## 4. Safe temporary worktree procedure (for the lane2 owner / integrator)

Run from the repository root of the main checkout. This uses a detached worktree so the current branch of this or any session is never switched.

1. Verify the base revision exists:

```
git rev-parse 43445d82
```

Expected: 43445d8275a9518f40158c73396ca475f36ffa57

2. Create a detached temporary worktree (outside the current checkout, sibling directory):

```
git worktree add --detach ../mppsc-avd-lane2-hold 43445d82
```

3. Confirm the worktree state before touching anything:

```
cd ../mppsc-avd-lane2-hold
git status
git log --oneline -1
```

Expected: HEAD detached at 43445d82, clean tree, no branch checked out (so no conflict with arena/deepai-squad2-mh05-08 or any session branch).

4. Copy the staged files over the four validation files (run from the main checkout root; adjust the staging prefix if run inside the worktree):

```
cp work/factory/staging/lane2-holds/mh-05/step1-validation.json ../mppsc-avd-lane2-hold/data/modern-history/v2/mh-05/step1-validation.json
cp work/factory/staging/lane2-holds/mh-06/step1-validation.json ../mppsc-avd-lane2-hold/data/modern-history/v2/mh-06/step1-validation.json
cp work/factory/staging/lane2-holds/mh-07/step1-validation.json ../mppsc-avd-lane2-hold/data/modern-history/v2/mh-07/step1-validation.json
cp work/factory/staging/lane2-holds/mh-08/step1-validation.json ../mppsc-avd-lane2-hold/data/modern-history/v2/mh-08/step1-validation.json
```

5. Confirm the diff touches exactly these four files and nothing else:

```
cd ../mppsc-avd-lane2-hold
git status --porcelain
git diff --stat
```

Expected: exactly 4 modified files, all step1-validation.json under data/modern-history/v2/mh-05 to mh-08.

## 5. Validation commands (run inside ../mppsc-avd-lane2-hold)

```
python -m json.tool data/modern-history/v2/mh-05/step1-validation.json > /dev/null && echo MH05-OK
python -m json.tool data/modern-history/v2/mh-06/step1-validation.json > /dev/null && echo MH06-OK
python -m json.tool data/modern-history/v2/mh-07/step1-validation.json > /dev/null && echo MH07-OK
python -m json.tool data/modern-history/v2/mh-08/step1-validation.json > /dev/null && echo MH08-OK
grep -rPn "[\x{2013}\x{2014}]" data/modern-history/v2/mh-05/step1-validation.json data/modern-history/v2/mh-06/step1-validation.json data/modern-history/v2/mh-07/step1-validation.json data/modern-history/v2/mh-08/step1-validation.json; echo DASH-CHECK-EXIT:$?
```

The dash check must exit nonzero (no matches). On Windows Git Bash, if grep -P is unavailable, use the repository's own dash checker or:

```
python -c "import sys,io; [sys.exit(1) if any(c in open(p,encoding='utf-8').read() for c in ('\\u2013','\\u2014')) else None for p in sys.argv[1:]]" data/modern-history/v2/mh-05/step1-validation.json data/modern-history/v2/mh-06/step1-validation.json data/modern-history/v2/mh-07/step1-validation.json data/modern-history/v2/mh-08/step1-validation.json && echo DASH-CLEAN
```

Preservation check (staged file must equal original plus exactly the two added keys):

```
python - <<'EOF'
import json, subprocess
rev = "43445d82"
for m in ("mh-05","mh-06","mh-07","mh-08"):
    orig = json.loads(subprocess.run(["git","show",rev+":data/modern-history/v2/"+m+"/step1-validation.json"],capture_output=True,text=True,check=True).stdout)
    new = json.load(open("data/modern-history/v2/"+m+"/step1-validation.json",encoding="utf-8"))
    assert set(new) - set(orig) == {"blocker_codes","downstream_holds"}, m
    assert {k:v for k,v in new.items() if k in orig} == orig, m
    print(m, "PRESERVED")
EOF
```

Marker presence check (all four must show OCR_PENDING, BLOCKED_ENCRYPTED, HELD_STEP2, HELD_STEP3):

```
grep -l OCR_PENDING data/modern-history/v2/mh-0{5,6,7,8}/step1-validation.json
grep -l BLOCKED_ENCRYPTED data/modern-history/v2/mh-0{5,6,7,8}/step1-validation.json
grep -l HELD_STEP2 data/modern-history/v2/mh-0{5,6,7,8}/step1-validation.json
grep -l HELD_STEP3 data/modern-history/v2/mh-0{5,6,7,8}/step1-validation.json
```

## 6. Commit

Run inside ../mppsc-avd-lane2-hold:

```
git add data/modern-history/v2/mh-05/step1-validation.json data/modern-history/v2/mh-06/step1-validation.json data/modern-history/v2/mh-07/step1-validation.json data/modern-history/v2/mh-08/step1-validation.json
git commit -m "lane2 hold markers: add blocker_codes and downstream_holds to mh-05 to mh-08 step1-validation.json" -m "Additive-only patch per HOLD-MARKERS-MH01-08.json pending_lane2_patch and cross-review 6962cb88. blocker_codes derived from file evidence: OCR_PENDING (non-empty ocr_pending in all four) and BLOCKED_ENCRYPTED (Vision 2021 password protection recorded in each step1-validation.json). downstream_holds: HELD_STEP2 and HELD_STEP3, recorded_by deepai-avd, recorded_at_utc 2026-11-27T19:29:17.817Z. No existing field or value changed. BLOCKED_MISSING_CORPUS not added: no chapter file records mp_gk or a missing corpus. Staged under work/factory/staging/lane2-holds/; base revision 43445d82."
```

## 7. Push target

```
git push origin HEAD:arena/deepai-squad2-mh05-08
```

Target: origin (github.com/sindhusinha10-cmyk/mp), branch arena/deepai-squad2-mh05-08. Do not force push. If the branch has advanced past 43445d82, rebase or re-derive the patch from the new tip before pushing; do not push stale markers over newer content.

## 8. Cleanup after accepted push

```
cd <main checkout root>
git worktree remove ../mppsc-avd-lane2-hold
```

## 9. Limits of this staging

- The staging child did not execute sections 4, 6, 7 or 8. Nothing has been committed or pushed.
- The lane2 producer has not re-run its own validation over the patched files; independent_acceptance remains PENDING in all four staged files.
- This patch does not close Step 1, does not accept any chapter, and does not replace a non-author review. It only makes existing blockers and holds explicit.

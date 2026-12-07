# State ledger, navigation and recovery plan

Date: 2026-12-07
Branch: arena/deepai-master-factory
Author: Freebuff Mak coding session in the mppsc avd workspace (mail identity deepai-avd)
Status: CODE, UI, PLAN AND LOCAL MAIL DONE. COMMIT AND PUSH BLOCKED BY A DAMAGED GIT STORE AND DEAD GITHUB AUTH. NOT INDEPENDENTLY ACCEPTED.

## 1. What the Owner observed

- Modern History showed S0 red while the same card said S0 ACCEPTED.
- Work done by one session appeared to reset later, so another session could not trust the UI.
- Browser Back left the whole application; Escape did nothing.

## 2. Root cause of the S0 reset

The per-subject reports were on disk and correct:

- runtime/reports/subjects/modern-history/step0/validation.json: PASSED, 27/27, 2026-12-07T08:29:05Z
- runtime/reports/subjects/modern-history/step0/testing.json: PASSED, 27/27, 2026-12-07T08:29:06Z
- runtime/reports/subjects/modern-history/step0/implementation.json: FAILED, 26/27

GateLedger.read in step0/subject_pipeline.py downgrades a PASSED report to FAILED when the report is older than the newest artifact for its step. For step0, _artifact_mtime globbed every runtime/step0/*.json. That directory also holds jobs.json, catalog.json, settings.json and _extract_summary.json, which the server rewrites on every job, scan and probe. At 11:42 _extract_summary.json was newer than the 08:29 reports, so validation and testing were reported as stale and S0 flipped to FAILED by itself. No report had changed, and no work was lost; the reader invalidated it.

The only genuine S0 blocker is catalog book 7fe31002d6daa656812c03fc (B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf). It has no extracted Markdown, so the implementation report correctly fails that one check. The Home card already showed 25/26 MDs ready and 1 error for the same reason.

A second defect made the screen contradictory: the S0 ACCEPTED badge was computed on the client from a 90 percent book count, while the S0 strip came from the strict report ledger. Both were displayed at once.

## 3. Changes implemented

1. step0/subject_pipeline.py, GateLedger._artifact_mtime
   - Step 0 staleness is now measured against the newest extracted Markdown file of that subject, read from runtime/step0/book_md_index.json.
   - Queue, catalog and settings files are ignored, so a job update or rescan no longer invalidates passing reports.
   - A rebuilt or changed Markdown file still makes older reports stale, which is the intended protection.

2. frontend/src/views/HomeView.jsx
   - The card badge now reads the same per-subject ledger as the strip.
   - When Step 0 is not accepted it shows S0 NOT ACCEPTED with the blocking detail, plus a line such as: implementation 26/27 | testing 27/27 | validation 27/27.
   - Empty buckets no longer show an acceptance or rejection badge.
   - The 90 percent count remains visible as progress but no longer claims acceptance.

3. frontend/src/App.jsx
   - The view lives in the URL hash (#/home, #/step0 to #/step5), with one seeded history entry.
   - Browser Back and Forward now move between Home and steps instead of leaving the application.
   - Escape closes the reports modal, then the AI or settings drawer, then the activity console, then the open view dialog, and finally returns to Home.

4. frontend/src/views/Step0View.jsx
   - Registers an Escape handler so the inspection dialog closes first.

## 4. Verification actually run

- Gate read after the fix: modern-history S0 FAILED only on implementation (26/27); testing and validation PASSED with stale false. Polity, Economy and Ancient History PASSED with all three reports and stale false.
- pytest test_subject_pipeline.py test_subject_api.py: 9 passed.
- npm run build in mppsc new nov/frontend: success, served bundle reloaded at http://127.0.0.1:8089.
- Live Home grid after the build: Modern History shows S0 NOT ACCEPTED with implementation 26/27, testing 27/27, validation 27/27; Polity, Economy, Ancient, Medieval and Language show S0 ACCEPTED; Geography and Exam Preparation show S0 reports not run.
- tools/nodash.py: clean. Manual scan of the changed files: zero U+2013 and U+2014.
- Loading the page at #/step0 renders Step 0, so the hash route is read on mount.
- NOT verified: the visual Back and Escape behaviour. The preview tab reported visibilityState hidden, the browser paused animation frames, and the framer-motion exit never completed, so the view did not change in that tab. The hash did change on a nav click. A visible-browser check is still required.

## 5. Commit and push blocker with evidence

No commit or push was made. The workspace .git is damaged:

- .git/objects/info/alternates points at C:/Users/AkshatSinha/.deepai-code/scratch/2026-11-18-machine-setup-directive-for-deepai-160b1c05/mppsc avd/.git/objects, which does not exist. The scratch parent directory is gone.
- 2,099 blobs referenced by the index are missing, for example 80cdafebbd160b82f39762f24724bcef254d8d43 for book/ai-work-packets/external/EXTERNAL-02-ECONOMY-OFFICIAL-RESEARCH.md.
- 44 of those index paths have no working-tree file at all, so they cannot be re-hashed from disk. The remaining 2,130 files total about 937.6 MB, and even re-hashing them would still leave write-tree failing on the 44 absent files. git status and git write-tree fail.
- GitHub auth is dead: the credential helper C:/Users/AkshatSinha/git-cred.cmd calls cred-helper.sh in the same deleted scratch folder, the Windows credential manager token is rejected, gh is not logged in, and anonymous access to the private repository asks for a username.

A patch with every intended change is saved at work/coordination-v1/patches/2026-12-07-state-ledger-and-nav.patch so the work can be applied after a clean clone.

## 6. Recovery steps

1. Restore GitHub authentication: run gh auth login, or repair the git credential helper and token.
2. Clone the repository fresh into a new folder with valid credentials, and check out arena/deepai-master-factory.
3. Apply the patch from work/coordination-v1/patches/2026-12-07-state-ledger-and-nav.patch in the new clone.
4. Run pytest step0/test_subject_pipeline.py step0/test_subject_api.py, npm run build in mppsc new nov/frontend, and tools/nodash.py.
5. Commit and push the branch. Re-send the mail records if the new clone does not carry the local coordination data.

## 7. Remaining product actions

1. Convert B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf, or record it as an authorized unreadable source. Then rerun Step 0 implementation for modern-history so the implementation report can pass.
2. Restart the running Step 0 server process so the Python change loads, and reload the page to pick up the rebuilt UI assets.
3. Decide one acceptance rule for Step 0. Today the strict ledger wins and the 90 percent chip is gone from Home. If 90 percent is the intended rule, it must be implemented inside the ledger, not only in the browser.
4. Consider a per-subject report panel that lists the three report files, their status, counts and timestamps.

## 8. Delegation status

This runtime exposes only a web research subagent, not free-model coding subagents. No child coding session was spawned and none is claimed. Implementation and the checks above were done in this session. Peer notification was sent through the existing work/coordination-v1 mail records to 13 registered actors, and copies were written into the local work/mailboxes/<identity>/ folders. Those records are local only until a push succeeds.

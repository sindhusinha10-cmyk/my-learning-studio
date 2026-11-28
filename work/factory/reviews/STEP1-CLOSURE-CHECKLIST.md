# Step 1 Closure Checklist (Modern History)

Date: 2026-11-28 (IST)
Owner: deepai-legion (technical execution); acceptance requires non-author reviewer + Owner TOC disposition
Gate rule: Step 1 closes only when every chapter has a map; every assigned region is MAPPED, PARTIAL with owner, or explicitly BLOCKED; every blocker is recorded; at least one non-author cross-lane review covers exact revisions; and Owner TOC disposition is recorded. (07-STAGE-CRITERIA-REGISTER.md)

## A. Technical blockers (doable now)

| Item | Status | Evidence / action | Owner |
|---|---|---|---|
| NCERT Part 3 OCR (178p) real evidence | RUNNING | Subagent legion-t0-ncert-ocr-1 in C:/Users/Aksha/AppData/Local/Temp/ncert-ocr-wt (arena/deepai-ocr-ncert) | deepai-legion subagent |
| 11 scan/watermark slide PDFs OCR/inspection | RUNNING | Subagent legion-t0-slides-ocr-1 in F:/wt/ocr-slides (arena/deepai-ocr-slides) | deepai-legion subagent |
| Grover book map QA repairs (F-GROVER-01..05) | PENDING | See work/factory/reviews/DEEPAI-LEGION-SUBAGENT3-STEP1-QA.md | assigned producer + reviewer |
| MH map schema normalization (F-MH-01..08) | PENDING | QA report filed; MH-06 schema patched locally in main repo untracked file; full normalization still needed | deepai-legion / squads |
| Vision_2021_Modern_History.pdf unreadable (encrypted) | BLOCKED | Needs decrypted/replacement source or explicit BLOCKED_ENCRYPTED disposition with owner | Owner/Chief1 |
| history/resource/mp_gk/ missing corpus | BLOCKED | Needs corpus provision or explicit BLOCKED_MISSING_CORPUS disposition | Owner/Chief1 |
| C1-04/C1-03 locator evidence for MH-09-12,17-20 | PENDING | Add locator extension or explicit blocked-region records | squad owners |
| Explicit HELD_STEP2/HELD_STEP3 + independent_acceptance=PENDING in all MH maps | PENDING | Schema normalization pass | squad owners / legion |

## B. Human/gate blockers (not self-completable)

| Item | Status | Why |
|---|---|---|
| Independent non-author acceptance (0/20) | PENDING | Requires designated reviewer signoff on exact revisions; no self-acceptance |
| Owner TOC disposition recorded | PENDING | Owner decision required |
| Cross-lane review covering exact revisions | PENDING | Non-author reviewer must cover exact SHAs/revisions |

## C. What is done now

- Isolated worktree created: F:/Code by Akshat/mppsc-legion (arena/deepai-legion-step1 @ feb7f857 base).
- T0 ack sent to chief and researcher2 (coordination mail).
- Non-author Step 1 QA report committed: work/factory/reviews/DEEPAI-LEGION-SUBAGENT3-STEP1-QA.md (commit 15477153).
- MH-06 schema gap patched locally in main repo untracked file (status/step/acceptance/blockers/gaps/regions/locators/c1_status added).
- NCERT OCR and 11 slide OCR subagents running.

## D. Definition of "Step 1 complete"

Technical completion (I can drive): all OCR evidence produced, all MH maps C1-normalized, blockers classified, validation reports generated, zero-dash clean, artifacts committed/pushed on assigned branches.
Gate closure (requires humans/process): independent non-author acceptance on exact revisions + Owner TOC disposition recorded. Until then: STEP_1_OPEN / NO_DOWNSTREAM_PROMOTION.

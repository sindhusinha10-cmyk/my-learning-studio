# Deliverable G: Human Runner Packet (packet 8, prepared, not assigned)

Task: `factory-subarch-coverage-20261118-d1`. Status:
`PREPARED_NOT_ASSIGNED`. No person is designated. A2 and A4 stay `NOT_RUN`
for independent status until the owner names a runner. A model run can
never fill this role.

## 1. Why this exists

Two gates cannot move on model work: A2 teaching probes and A4 assistive
technology. The factory requires a non-author human, and the independence
rule reserves `INDEPENDENT_RUN` for a human runner only.

## 2. Who qualifies

1. Not the author of the page, the probe key, or the visual.
2. Has not previously reviewed the same bytes in this lane.
3. Reads the instrument only after the target bytes are locked.

## 3. What the runner receives

| Item | Path |
|---|---|
| Target lock procedure | `05-BOOK-TEST-PLAN.md` section 1 |
| Probe and beta protocol | `06-CRITIC-AND-BETA.md` section 3 |
| Frozen subject pair | `work/topics/history-1858/content/draft-r4.html` at 53,257 bytes, SHA-256 `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`; `draft-r4-claims.yaml` at 25,399 bytes, SHA-256 `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` |
| Re-keyed instrument | owned by the visual lane; only a frozen version with recorded hashes may be administered |
| Boundary rule | only F2, F3, F6 dispositions are learner-administrable at r4; F1, F4, F5, F7, F8 need owner disposition first |

## 4. Runner tasks

1. A2: administer the frozen probes to at least 3 consenting learners per
   `06-CRITIC-AND-BETA.md`; fewer than 3 is `PILOT_FEEDBACK`, not a gate
   result. Record verbatim answers, timing, and the eight teaching-quality
   questions. Write `qa-runs/BETA-<chapter>-<date>-sN/`.
2. A4: name the assistive technology and version; run the screen reader
   pass and the keyboard pass at the frozen bytes; capture the transcript
   and any landmark or announcement defects. Write `qa-runs/AT-<date>/`.
3. Report observed defects; do not fix them (tester does not fix).

## 5. What the runner may not do

1. Approve, release, or label anything `MET` on an unadministered item.
2. Grade recall against expectations outside the page and evidence
   boundary (the inherited T2 to T6 defect class).
3. Cite the quarantined knowledge base, coaching channels, or model memory
   as authority.
4. Substitute a model for a learner or for the AT run.

## 6. Output contract

Each record carries: target bytes and hashes, runner name, date, instrument
version and hash, raw results, and a verdict limited to `NOT_RUN`,
`PARTIAL`, or `EVIDENCED_PARTIAL`. Coverage is not approval.

## 7. Current state

| Item | State |
|---|---|
| Runner named | `NONE` |
| A2 | `NOT_RUN` |
| A4 assistive technology | `NOT_RUN` |
| Model-assisted substitute | prohibited for these two gates |

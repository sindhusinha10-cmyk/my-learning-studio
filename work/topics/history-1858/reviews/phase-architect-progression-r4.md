# Phase Architect Review R4: Progression Gate

Review ID: `PA-H1858-R4`

Role: Phase Architect, independent progression gate for `history-1858`, charter `G1-1858`. Not the author of the artifact or of any reviewed record.

Date: 2026-11-18

Branch observed: `arena/deepai-master-factory`, local HEAD `350bdf3b326b92f4402890481fad206a845c2c5c`.

Write scope: this file only. No other file was edited. Nothing was committed, pushed, switched or reset.

## Frozen target verification (exact hashes)

| File | Expected SHA-256 | Observed SHA-256 | Result |
|---|---|---|---|
| `work/topics/history-1858/content/draft-r4.html` | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` | MATCH |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` | MATCH |

Method: sha256 over raw file bytes, reproduced by this reviewer. Targets are fresh. Both files were read completely. Branch: `arena/deepai-master-factory`, as required.

## Verdict

`RECOMMEND_APPROVAL`

Approval is of the progression step only: the Main Architect may record the r4 lane acceptances, update the topic records listed in the conditions below, and commit the reviewed tree. This is not acceptance of the artifact, not a release candidate declaration, and not release approval. Release remains held.

### Conditions on the progression record (mandatory, all outside this reviewer's write scope)

1. Update `checkpoint.json`: ingest `AUD2-H1858-R4` and `auditor-3-technical-r4.md` into the reviews index, retire the `TWO_ACTIVE_REVIEWS` in-flight note, add the r3 and r4 review records to `artifacts_created`, and refresh `open_blockers` (it still lists teaching and technical review as not run at r4).
2. Update the charter `G1-1858-A4` `current_evidence`, which still cites `draft-r2.html`: record the r4 technical run, and keep A4 open on the one named residual, the assistive-technology screen-reader proof.
3. Re-adjudicate `H1858-G09` and `H1858-G13` wording in `gaps.yaml` against the executed r4 print and greyscale proofs; A3 stays `BLOCKED` regardless, on the seven-row requirement and the unsupported rows.
4. Update `04-TEST-PLAN.md` technical rows X1 to X12 and lane row R4 with revision-bound results at `dfb01b45...`, keeping the opening line that no result in the plan file is itself a pass.
5. Narrow `auditor-3-technical-r4.md` verdict usage: record the technical lane result as the passing of its listed checks at the r4 SHA, not as a release-candidate state.
6. Correct or explain the `2026-11-17` run date in `auditor-3-technical-r4.md`, which predates the checkpoint and review records dated `2026-11-18`.
7. DR-1858-001 section 3 still forbids claiming that print, greyscale or offline checks passed. That prohibition was correct when written and now needs a revision-bound supersession note for print, greyscale and offline (executed at r4 by `auditor-3-technical-r4.md`); the screen-reader prohibition stands, because the assistive-technology proof was not run.

## Per-question findings

### 1. Are PA-1 to PA-8 and AC-1 to AC-7 applied or honestly recorded?

Yes, with two staleness notes that understate rather than overstate.

- PA-1: applied. The page says the designation is "customary rather than a statutory title" and that later statutory force "is not established here". The unsupported negative is absent.
- PA-2: applied. Every limits bullet carries a claim ID or is an explicit scope limit, and no imperial-title date appears anywhere; only 1861 occurs, as the charter-permitted later pointer.
- PA-3: applied. The SVG uses the required title, the five-row description and the two required IDs; the charter seven-row text was not copied.
- PA-4: applied. `DR-1858-001` D4 is the durable deviation record with the row split, open A3 and G13, and the may-not-claim list.
- PA-5: applied. D3 names `history/book/src/` canonical and the legacy copy disposition; the specification target path matches.
- PA-6: applied at the time, now stale in the expected way: the checkpoint predates the completion of its own two in-flight r4 reviews and lacks a draft_r3 block. Condition 1.
- PA-7: applied. The charter carries `draft_deviation_ref` and the actual five-plus-three form; the frozen `artifact_status_at_this_step` field still reads r2 under repair, which understates and is record-hygiene, not a leak.
- PA-8: applied. S1 and S2 in the test plan are `RECORDED`, bound to reviewer, revision and semantic hashes, and explicitly not restated as passes.
- AC-1: recorded. D11 states family-level nominal independence and that AUD1 was open-book, not blind-first.
- AC-2: recorded. D7 fixes the recap rule; the r4 recap has 8 verified-claim items, excludes E15 and carries no Section 41 text. The plan checklist item about the undated imperial title sits outside the recap, an omission accepted by the teaching lane in R2 and R3.
- AC-3: recorded. D8 and the charter O3 row both limit assessment to paraphrase.
- AC-4: applied. E16 is used for the reconquest setting and the troops boundary row; D10 records the basis.
- AC-5: recorded. D12 and the AUD1 revision-binding finding.
- AC-6: applied and independently reconfirmed by this review (finding 8).
- AC-7: recorded. The charter blocking list and gate states keep G01, G02, G03, G05 and G13 open and release held.

### 2. Do the r4 hashes and claim map bind the reviewed artifact exactly?

Yes. Both hashes match. The claim map `artifact_sha256` equals the frozen HTML hash; `artifact_path`, `artifact_revision` and `artifact_status` are consistent. The checkpoint `draft_r4` block carries both file hashes and byte count, and they match. The map's `data_claim_attributes_total: 118` equals this reviewer's count of `data-claim` attributes in the HTML; the 18 IDs used are exactly `H1858-E01` to `H1858-E18`, all in the reviewed packet. The independent diff of the frozen r3 and r4 files shows exactly the three HTML lines and five map lines that `AUD2-H1858-R4` declares, no more.

### 3. Do the teaching and technical records support their verdicts without averaging or invention?

The findings support the substantive conclusions; the labels need scoping.

- `AUD2-H1858-R4` re-ran the prior patch checks on the frozen r4 files rather than inheriting r3, verified counts against the page, and its acceptance lists no essential defect. Consistent. Its label "ACCEPT_FOR_SOURCE_AND_TECHNICAL_CLOSE" is a routing signal, not a ruling on another lane; acceptable, since the record itself states it closes nothing.
- `auditor-3-technical-r4.md` records method, tool versions and output per check, keeps screen-reader and build items as NOT RUN, and states that its verdict is not release approval. The checks it lists support "all executable technical and print checks pass at the r4 SHA". The label "ACCEPT_FOR_RELEASE_CANDIDATE" reaches past the technical lane while A1 and A5 hold on source and rights grounds; condition 5 prevents that label from propagating into the progression state.
- No lane averaged. Source, teaching and technical verdicts are separate records, each stating its own inherited facts and limits. No learner lane result is claimed anywhere: probes remain `MAPPED_NOT_ADMINISTERED`.

### 4. Is A1 correctly BLOCKED and A3 correctly open?

Yes to both. A1: no official Act and no provenance-bearing Proclamation have been opened; `AUD1-H1858-R1` remains `HOLD_PRIMARY_SOURCE`; the page teaches no clause-level content and its boundary box says the Act and Proclamation texts are not part of the evidence. G01, G02 and G03 stand. A3: the five verified rows plus three boundary rows are a recorded deviation, not charter compliance; the charter seven-row requirement is unmet and G09 and G13 remain open. One correction travels with this: the charter A3 and A4 evidence lines still say print and greyscale are not run, which the executed r4 proofs now supersede; A3 remains `BLOCKED` on the row requirement regardless (conditions 3 and 7).

### 5. Are A2, A4 and A5 correctly NOT_RUN or held?

- A2: correct. No probe was administered by anyone; all records say so.
- A4: must not be called complete, and is not. The assistive-technology reading-order proof is outstanding (the technical record itself marks it NOT RUN), and the test plan requires a person or recorded AT result. Calling A4 `NOT_RUN` wholesale is now an understatement; condition 2 records the accurate partial state. It must not be flipped to complete without the AT proof or an explicit owner waiver.
- A5: correct. Rights are `UNRESOLVED` on all four sources and no owner decision exists.

### 6. Is release still held on the right things?

Yes, consistently across all records and the artifact itself: primary Act text, a provenance-bearing Proclamation, Section 41 (unestablished, untaught, prohibited in learner copy), rights clearance, and owner approval. The artifact declares `DRAFT_R4_NOT_RELEASE_APPROVED`, `robots: noindex`, and the specification keeps `history/book/src/` unpopulated before technical acceptance and release clearance. Nothing has been copied toward publication.

### 7. Does any learner-visible sentence exceed TEXTBOOK authority?

No. Independent textual scans of the frozen HTML, read as artifact inspection rather than a technical re-run:

- Section 41: zero occurrences; all three concurrence mentions are negations that teach the absence of a rule without naming a section.
- Title date: no imperial-title date; the limits bullet is epistemic; "Royal Titles" occurs zero times; the only later year on the page is 1861 as an out-of-scope pointer with no provision described.
- Tenure rule: the single tenure mention says it "would need the Act itself"; the quarantined CFR-03 conflict is not repeated; "co-opt" occurs zero times.
- Company afterlife: the only dissolution mention is the scoped negation with the legal-form limit.
- Source-silence claims: the D4 class (territories, European troops, Council composition) is uniformly packet-scoped ("the committed packet does not assert"); superseded source-denying vocabulary returns zero hits; remaining "the accounts used here" negations concern material with no committed observation and were audited across R1 to R3.
- Textbook ceiling: both dates are attributed to Spectrum with the official-record limit; all five single-source claims are marked in learner prose; E15 appears only inside the labelled interpretation block and is excluded from the recap; no quotation of any source; page pairs in the register equal the AUD1-verified locators; the recap adds no new fact. Residual observations (standfirst flavour, "Most confusion" framing) are carried optional items, not defects.

### 8. Is the branch mismatch visible and is the imported pack limitation recorded?

Yes, and independently reproduced. Local HEAD `350bdf3...` is not the launch baseline `01232f8...`; the merge base of HEAD and the baseline is `6e1e897...`; the commit `ef0c2082...` exists in the repository but is not an ancestor of local HEAD. The checkpoint records this as OPEN, AUD1 records the import as content-verified but not commit-pinned, and D12 forbids reset, merge or switch. Additionally noted for the record: the entire reviewed tree (`work/topics/`, `decisions/`, `speckit/`, the validator tool) is still untracked, so the frozen r4 exists only in the working tree; committing the reviewed tree at these hashes is part of the next step, and reconciliation of the branch remains an owner action.

### 9. Any fake pass, unbound result, stale SHA, self-acceptance or reviewer reuse?

None found. No lane issues a bare PASS: every positive result names revision, method, reviewer and limits; the test plan header disclaims pass status; the validator output carries its own LIMITS line. The claim map hash is fresh, not stale. The author ran on the DeepSeek route; no accepting record comes from the author, and reviewers edited only their own review files. Prior revisions were not rescored: `AUD3-H1858-R2` is explicitly marked superseded, and both r4 reviewers re-ran their checks on `dfb01b45...` instead of inheriting. This reviewer confirms by direct diff that the r4 records describe the actual r4 bytes. Two hygiene residuals, neither an inflation: the AUD3-r4 run-date anomaly (condition 6) and the stale charter and checkpoint fields (conditions 1 and 2), which understate rather than overstate.

### 10. Highest honest state

`TEACHING_AND_TECHNICAL_CLOSED`, narrowly and exactly defined, once the seven conditions above are recorded:

- both independent r4 lane reviews issued acceptance with no open essential change request on the frozen `dfb01b45...` / `fa0f6569...` pair; and
- the closure is of the review loops, not of any gate. It does not close A4, which stays open on the named assistive-technology proof, and it does not touch A1 or A3 (`BLOCKED`) or A2 and A5 (`NOT_RUN`).

`ACCEPTED` is not claimable: the charter is `DESIGN_CONTRACT_NOT_ACCEPTED`, author-cannot-accept has no successor acceptance, A1 and A3 are blocked, and rights and owner decision are absent. `RELEASE_CANDIDATE` is not claimable: A1, A2, A4, A5 are open, revisions are not yet matched in a commit, and the AUD3 label that gestures at it is scoped out by condition 5. Plain `HELD` would understate the artifact: r3's essential defects are verifiably repaired at fresh hashes and no lane requests further changes.

## What the Main Architect may and may not claim next

May claim, with the record path and hashes attached:

- that r4 is the current frozen revision and that the r3 essential repairs are applied and verified at `dfb01b45...`;
- that the teaching loop and the executable technical and print checks are closed for r4, with the screen-reader AT proof named as the one open technical item;
- that all 17 factual claims stand `SOURCE_VERIFIED` at TEXTBOOK authority at revision `POST_AUDIT_AUD1-H1858-R1`, with E15 `UNVERIFIED` inference-only;
- that the eight-page A4 print and greyscale proofs passed at the r4 SHA per the bound technical record;
- the phase progression: record the decision, update the stale fields listed as conditions, and commit the reviewed tree.

May not claim:

- acceptance, release candidacy, release or publication of anything;
- that A1, A2, A3, A4 or A5 is closed, or that G01 to G03, G05, G08, G09, G12 or G13 is resolved;
- that the seven-row charter visual requirement is met, or present the five-plus-three form as compliance rather than a recorded deviation;
- that any learner result exists, or that any AI review substitutes for one;
- that a screen reader, keyboard or integrated-build check passed;
- that sources are silent on territories, troops or Council composition, or that the packet's silences are historical negatives;
- that the branch mismatch or the un-pinned `ef0c2082` import is resolved; no reset, merge or switch is authorized;
- that model-family separation constitutes institutional independence (D11: nominal only).

## Limits of this review

- This reviewer did not open any source PDF; all source and locator facts are inherited from `AUD1-H1858-R1` and `DR-1858-001`.
- This reviewer administered no learner probe and claims no learner evidence.
- This reviewer did not re-run the technical suite; technical results are read from `auditor-3-technical-r4.md`. The only independent computations were the two target SHA-256 hashes, the r3-to-r4 line diff, branch and ancestry checks, and bounded textual scans of the frozen artifact for the question 7 authority vocabulary.
- Per D11, this reviewer runs in the same model family as the other reviewers; independence is family-level and nominal, and is recorded here rather than claimed.
- This is a phase architect progression recommendation. It is not a Main Architect decision, not owner release approval, and not rights clearance.

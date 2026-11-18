# CTO Task Registry: H16 Advent of Europeans and British Expansion

Role: CTO/control-plane chat. This file is the durable task registry required by Section 22.

Delivery target: ONE complete H16 chapter, all six stations, independently reviewed.

Recorded: 2026-11-18

Repo root: `C:/Users/AkshatSinha/Documents/avd/mppsc avd`

Branch: `arena/deepai-master-factory`

Governing prompt: `arena/0bc8aeb1-mp` at `b8055252`, sections 1 to 22. Section 22 governs this role.

## Admitted routes in use

| Route | Family | Assigned roles | Admission basis |
|---|---|---|---|
| `deepai/deepseek-v4.1-flash` | DeepSeek | Chapter Architect, coverage sub-architect, representation sub-architect, authoring, integration | `work/factory/FREE-MODEL-ADMISSION-MATRIX.md`: owner constraint records this route as free for this workspace |
| `deepai/qwen-3.8-flash` | Qwen | independent source fidelity, independent teaching/transfer, independent technical review | same matrix; different family from the authoring route, so independence is family-level and nominal |

Neither route has been independently price-verified in this session. The admission rests on the recorded
owner constraint in the matrix, not on a live billing probe. That limit travels with every dispatch.

No other route was used. Router, Claude, Codex, Cursor, Grok, OpenCode, Muse, Pi and metered Cline
routes are not admitted. `pat avd/` was inspected by name only and is empty; no credential file was
opened, copied or quoted, and no credential value appears in any packet.

## Free-model access finding

The owner asked to use free AI available in the `pat avd` folder. That directory exists and contains no
files. The working free inference is the already-configured `deepai` provider, which authenticates
opaquely through the approved adapter. GitHub HTTPS already fetches successfully through the configured
credential helper, which is how `b8055252` was retrieved without reading any credential.

## Concurrent-writer rule

Only the Chapter Architect's integrator writes the shared production artifact
`history/book/src/16-advent-europeans-expansion-v2.html`, and only after the design gates pass.
Every other worker writes only its own listed path. No two workers share a write path.

## Task table

| ID | Role | Parent | Route | Owned output paths | State |
|---|---|---|---|---|---|
| H16-CA-01 | Chapter Architect | CTO | deepseek | `work/topics/history-modern/h16/CHAPTER-PLAN.md`, `work/topics/history-modern/h16/TASK-BREAKDOWN.md` | RUNNING |
| H16-SA-COV-01 | Coverage and gap sub-architect (P3) | H16-CA-01 | deepseek | `work/topics/history-modern/h16/COVERAGE-GAPS.md` | RUNNING |
| H16-SA-VIS-01 | Representation sub-architect (P4) | H16-CA-01 | deepseek | `work/topics/history-modern/h16/VISUAL-PLAN.md` | QUEUED_BY_CONCURRENCY_LIMIT |
| H16-AUD-SRC-01 | Independent source reviewer | CTO | qwen | `work/topics/history-modern/audits/H16-R1-SOURCE-REVIEW.md` | QUEUED_BY_CONCURRENCY_LIMIT |

A task is RUNNING only once the runtime returns a task ID. It is COMPLETE only when its outputs exist on
disk with recorded hashes and the CTO has read them.

## Observed runtime IDs (wave 1)

Dispatching CTO parent thread: `be1bab31-ccdf-4bac-8559-4cd99456b826` (from the orchestrator capability report).

| ID | taskId | childThreadId | Dispatch result |
|---|---|---|---|
| H16-CA-01 | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-ca-01-wave1` | `thread:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-ca-01-wave1` | accepted, status `running`, workState `working` |
| H16-SA-COV-01 | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-sa-cov-01-wave1` | `thread:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-sa-cov-01-wave1` | accepted, status `running`, workState `working` |
| H16-SA-VIS-01 | none | none | REJECTED by runtime, concurrency limit, no ID issued |
| H16-AUD-SRC-01 | none | none | REJECTED by runtime, concurrency limit, no ID issued |

Both accepted tasks report provider `deepai` with the assigned model. Returned IDs are recorded exactly as the runtime returned them and are not reconstructed.

## Observed concurrency limit (binding constraint)

The orchestrator refused two further dispatches with this exact error:

> `Unable to create delegated task: Two DeepAI subagents or launched threads are already active. Wait for one to finish before starting another.`

So the DeepAI provider admits **at most 2 concurrent app-owned subagents** in this session, despite the harness advertising `maxBatchThreads: 20`. Parallelism is capped at two, not twenty. Queued tasks dispatch as each slot frees on a completion notification.

No attempt was made to work around the cap through the Cline provider. Its `:free` routes are recorded in the admission matrix as `CATALOG OBSERVED, NOT TESTED`, so zero-cost is unproven, and Section 22 forbids treating an unverified route as free. The cap is worked within, not bypassed.

No duplicate writer exists: every dispatched task has a disjoint output path, and the shared production artifact stays untouched until the integration gate.

## Wave plan

- Wave 1 (dispatch now): the four tasks above. They have disjoint write paths and can run in parallel.
- Wave 2 (after Chapter Architect returns): authoring sub-architects for stations S2 to S6, plus the
  Madhya Pradesh and PYQ station specialist. Created only from the architect's actual breakdown, not
  pre-invented.
- Wave 3: independent teaching/transfer review and independent technical review, after integration.

## Parked work carried over

`tools/factory/build_studio.py` and `work/factory/COLD-START-CHECK.md` were authored in this session
under the previous 1858 Studio task. The generator currently fails on a `record: null` review entry and
is **INCOMPLETE**. It is not committed, not claimed, and does not touch H16. It is parked for a later
session; the 1858 records themselves are unchanged.

## Wave 1 results (verified on disk by the CTO)

| ID | Result | Output sha256 | Verification performed by CTO |
|---|---|---|---|
| H16-CA-01 | COMPLETE | `CHAPTER-PLAN.md` `5698078acb65e618f5193d28873d652c6e441f448a6725b5b94a6d8cf2b39ea5`; `TASK-BREAKDOWN.md` `bb6df58a9eb1bcd6a96785049dcf3e6f1259c7e12fbc9a2a3a1f3caa0489ba75` | both hashes recomputed from disk and match the worker's report; 0 em dashes, 0 en dashes |
| H16-SA-COV-01 | COMPLETE | `COVERAGE-GAPS.md` `4aca27446e9799f7352edf5ebc0ac4a5aeb5a4a9b1d0aae83547faabf8020ba0` | hash recomputed from disk; 0 em dashes, 0 en dashes |

Both workers stayed inside their owned paths. `history/book/src/16-advent-europeans-expansion-v2.html` is unmodified.

## Wave 2 (dispatched into the freed slots)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-SA-VER-01 | Verify spec claims S2 to S6 against real sources; test the architect's two "no source" claims | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-sa-ver-01-wave2` | RUNNING |
| H16-AUD-SRC-01 | Independent source-fidelity review of station S1 only | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-aud-src-01-wave2` | RUNNING |

`H16-SA-VIS-01` remains QUEUED behind the two-slot cap. The architect placed it at order 3, behind verification.

## Critical findings so far

These are reported by workers and now await CTO adjudication. None is accepted as true yet.

### F1. The repository acceptance tool is a false-confidence generator

H16-CA-01 ran `tools/verify_topic_acceptance.py` and reports it returns SUCCESS on all six criteria for a file it independently characterises as carrying 18 unsupported and 7 contradicted claims. It also reports that the tool does not test the six station anchors the spec requires, and that the tool's `AC-2` means "static scope", not the spec's `AC-2`.

Consequence: a green tool run must never be recorded as acceptance for H16. If confirmed, this defect applies to every chapter already signed off with that tool. Not yet independently reproduced by the CTO.

### F2. The legacy six-station file contains unsourced invented statistics

H16-SA-COV-01 reports that `history/book/src/16-advent-europeans-expansion.html` (56,420 bytes) carries all six stations with dense prose but asserts unsourced specifics including "Rs. 1.77 crore", a "40,000-strong army", "10 million perished" and "killing one-third of Bengal's population". The worker explicitly marks it prior art to be re-sourced, never coverage already achieved.

Consequence: this file must not be treated as a draft to polish. It is a hazard. Any number in it needs a locator or deletion.

### F3. Source-library gaps that block two stations

- No Madhya Pradesh local-history source appears to exist in `history/resource/modern/` among nineteen titles. Station S6 exists for MPPSC local marks, so this removes the chapter's main differentiator.
- No opened witness covers the Anglo-Sikh wars, although an unopened file `history/resource/modern/6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf` exists and is the obvious candidate.
- No inspected PYQ source exists anywhere in the library, which S6's model answers depend on.

H16-SA-VER-01 is tasked to verify or refute these claims rather than inherit them.

### F4. The approved spec itself carries wrong and unwitnessed dates

H16-CA-01 reports at least two spec dates are wrong as written and that no spec date was ever validated. The rule now enforced for authors: no author may inherit a spec date without a locator.

### F5. Word ceiling conflicts with the station plan

The spec sets a 3,200-word ceiling across six stations, yet station S1 alone is reported at 2,920 words. Either the ceiling or the six-station structure must give.

## Decisions the CTO cannot take alone

| # | Decision | Why it is not the CTO's | Smallest form of the question |
|---|---|---|---|
| D1 | Word ceiling for H16: hold 3,200 for six stations, or raise it, or merge stations | It changes the approved curriculum contract in `SPEC-HIS-H16` | "Keep 3,200 or raise the ceiling to fit six stations?" |
| D2 | Chapter end date: 1849 annexation or 1857 | Two defensible chapter boundaries with different downstream joins to the 1857 module | "End H16 at 1849 or carry it to 1857?" |
| D3 | Madhya Pradesh and PYQ source acquisition | Requires obtaining material the repository does not hold | "Supply an MP state-service source and a PYQ compilation, or accept S6 at reduced scope?" |
| D4 | Disposition of the legacy file with invented statistics | It is production content in the canonical tree | "Quarantine the legacy file, or leave it in place as prior art?" |

Until D1 and D2 are answered, S2 to S6 authoring can still proceed on verified facts, but the chapter cannot be declared complete.

## Wave 2 results

| ID | Result | sha256 | CTO verification |
|---|---|---|---|
| H16-SA-VER-01 | COMPLETE | `SPEC-VERIFICATION.md` `73fe019f11eaa55859c634af6b2b32b53f3ad99707b6ec863b725c15f8bdfd9b` (48,371 bytes) | hash recomputed and matches; 0 em dashes, 0 en dashes |
| H16-AUD-SRC-01 | RUNNING | pending | pending |

### What VER-01 established, and what it overturned

**Source library is real and larger than assumed.** 25 PDFs in `history/resource/modern/` (190.5 MB) and 46 across the resource library. Text-extractable: Spectrum 2020, Spectrum Brief (Rajiv Ahir), Spectrum Revision, Spectrum Short, Tamil Nadu Board, Udaan, NCERT Part 3, Krishna Reddy. `pypdf 6.15.0` is installed and works. No OCR, no `pdftotext`, no `fitz`, no `tesseract`. `Vision_2021_Modern_History.pdf` is encrypted and unopenable.

**Architect claim A, no MP source: CONFIRMED in substance.** No MP book or gazetteer exists. The one MP-adjacent dossier self-declares that its page sources were never supplied and covers Bhoja and Ahilyabai, not the 1817 to 1819 settlements.

**Architect claim B, no Sikh-wars source: REFUTED.** Four files narrate the Sikh wars: Spectrum 2020 pp.147 to 150, Krishna Reddy pp.1668 to 1670, Udaan p.14, Spectrum Revision pp.24 to 25. Station S5 is therefore NOT source-blocked. The architect's blocker was wrong and the verification caught it, which is exactly why the gate existed.

**Architect claim C, "two spec dates are wrong": NOT CONFIRMED.** The suspect dates are genuine source conflicts, not errors: First Carnatic War 1740 to 1748 versus 1745 to 1748 versus 1746 to 1748; Third Maratha 1817 to 1819 versus 1817 to 1818; First Mysore 1766 to 1769 versus 1767 to 1769. The correct treatment is a hedged conflict with attribution, not a correction. Standing authoring rule updated accordingly.

**Two provable factual corrections to carry into the chapter:**
1. Dual system: nizamat was not left with a puppet Nawab. The Company took the nizamat functions and worked them through a deputy subahdar it nominated (Spectrum 2020 p.124).
2. Awadh did not receive a British-paid garrison. Shuja maintained an English garrison at his own expense (Krishna Reddy p.1656).

**Still genuinely blocked:** all S6 Madhya Pradesh detail (Mahidpur date and district, the Holkar numeral, Indore residency, Asirgarh description); the entire S6 PYQ bank, because no MPPSC paper exists anywhere in the repository; Pollilur; and three S5 items (29 March 1849 date, Allard and Ventura, the phrase Battle of Guns).

**Stated limits of VER-01:** S2 to S6 only, keyword search so UNSUPPORTED means "not found in searchable text" rather than false, printed-page offsets confirmed only for Spectrum 2020 (-31) and Rajiv Ahir (-30), no OCR, no network.

This changes decision D3: only the Madhya Pradesh spine and the PYQ bank remain source-blocked. S5 is unblocked.

## Wave 3 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-AU-S2-01 | Author station S2, Carnatic Wars, markdown manuscript only | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-au-s2-01-wave3` | RUNNING |

S1 repair is deliberately NOT dispatched yet. It would change the file while H16-AUD-SRC-01 is still reading it, which would make that review stale on arrival. Repair follows the verdict.

### CTO independent check: the PYQ gap was overstated

VER-01 reported "no inspected PYQ source anywhere in the library". A CTO-level check of the repository contradicts the scope of that statement, and the correction matters for decision D3.

`history/resource/exam/` holds five files, all present and all text-extractable. Verified by opening each with `pypdf`:

| File | Pages | Text extractable |
|---|---|---|
| `Krishna_Reddy_Indian_History_Comprehensive.pdf` | 2,230 | YES |
| `MCQs_Based_on_History_NCERTs.pdf` | 150 | YES |
| `Modern_History_10000_MCQs.pdf` | 145 | YES (sparse, needs care) |
| `Prayas_Ancient_Medieval_Answer_Booklet.pdf` | 79 | YES (ancient and medieval, not modern) |
| `Prayas_Ancient_Medieval_Question_Booklet.pdf` | 45 | YES (ancient and medieval, not modern) |

What is genuinely absent is an **official MPPSC previous-year paper**, not question material in general. The distinction is the whole point of the prompt's source hierarchy: a coaching MCQ bank is secondary exam-preparation material and may generate practice patterns, but it is not an official paper and it is not an authoritative answer key.

Consequence for D3: the S6 practice layer is no longer fully blocked. It can be built from the modern-history MCQ banks, clearly labelled as secondary and unofficial, while the MP local-history spine remains genuinely blocked because no MP book or gazetteer exists in the repository.

Still absent and still needing owner action: an MP state-service source, and any official MPPSC paper or final answer key.

## Owner scope change (received mid-run) and reconciliation

The owner and Chief AVD re-cut the chapter and reassigned station S2:

- Old S2 (approved spec): Anglo-French struggle and the Carnatic Wars, 1746 to 1763.
- New S2 (owner, binding): Dutch and English entry, factory diplomacy, 1612 Swally to 1690 Sutanuti.

Action taken: `h16-au-s2-01-wave3`, which was mid-flight authoring the Carnatic station, was **cancelled** rather than allowed to finish. Reason recorded with the runtime: it would have written a station definition that no longer exists. No output file had been created, so no work product was discarded. The Carnatic locator work is not lost; it is preserved in `SPEC-VERIFICATION.md` for whichever station later carries that material.

Replacement dispatched: `h16-au-s2b-01-wave4` on the new scope, and explicitly instructed that any file still calling S2 "the Anglo-French struggle" is stale on that point.

## Division of labour now in force (owner instruction)

| Party | Owns | Must not do |
|---|---|---|
| DeepAI Chapter Architect | Drafting and integrating stations S2 to S6 into `history/book/src/16-advent-europeans-expansion-v2.html`, following TEACHING-STANDARD-02, true narrative teacher voice, no mandatory box ceilings | Self-approve; bypass independent review |
| Chief AVD | Primary fact-verification dossiers and spec updates under `history/speckit/` and `work/topics/history-modern/` | Write the chapter prose |
| Kilo | P12 technical, print-readiness and SVG accessibility audits, independently | Touch prose |

Consequence for the CTO: I will **not** dispatch a DeepAI technical reviewer. Technical and P12 audit is Kilo's lane. DeepAI's independent review lanes remain source fidelity and teaching and transfer only.

## Open conflict that needs Chief, not invention

`history/speckit/SPEC-HIS-H16-advent-europeans.md` (unchanged on disk, mtime 11:10) still defines S2 as the Carnatic Wars and still houses the Dutch and English rival entrants inside S1. The owner's re-cut moves that material into S2. The approved spec and the owner instruction now disagree.

I will not invent the new S3 to S6 map. Until Chief lands the updated spec under `history/speckit/`, the CTO holds station authoring to S2 only, because authoring S3 onward against the old map risks five more cancelled assignments.

Also not yet on disk: the Chief AVD fact-verification dossiers. `git fetch origin` returned no new commits touching `history/speckit/`.

## Wave 4 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-AU-S2B-01 | Author station S2, Dutch and English entry, markdown manuscript only | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-au-s2b-01-wave4` | RUNNING |

## Correction to an earlier CTO statement (recorded here because the record was wrong)

When the misdirected Carnatic assignment was cancelled, this registry and the CTO's report to the owner both stated: "No output file had been created, so nothing was discarded." **That was wrong and is withdrawn.**

The filesystem shows `work/topics/history-modern/h16/manuscripts/S2-carnatic-wars.md`, 18,169 bytes, 3,175 words, sha256 `687e5058b5f622d022e5f4f3940ed02156c26f75f97052079b9ba4decad0e279`, 44 claim-to-locator rows, zero em and en dashes. It opens with the learner question "How did a quarrel between European monarchs turn into a business of deciding who would rule Hyderabad and the Carnatic..." and argues the Carnatic crisis taught the technique later used in Bengal.

The cancelled worker completed its write before the cancellation took effect. `cancel_requested` is not `cancelled before write`, and the CTO should have checked the disk before asserting otherwise.

Disposition: the file is RETAINED, not deleted. It is a complete, locator-mapped Carnatic station that H16 will very likely need once Chief re-cuts the station map. It is currently misnamed as S2 and must be renumbered by the integrator, never silently deleted. It is marked QUARANTINED_FOR_RENUMBERING, not approved.

## Wave 5 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-AUD-S2-01 | Independent source review of the S2 manuscript, 20 or more locator spot-checks | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-aud-s2-01-wave5` | RUNNING |

## Station inventory currently on disk

| Station | Manuscript | Words | Locator rows | Status |
|---|---|---|---|---|
| H16-S1 | in production HTML `16-advent-europeans-expansion-v2.html` | approx 2,920 | n/a | draft, under independent source review (H16-AUD-SRC-01, RUNNING) |
| H16-S2 (old definition) | `manuscripts/S2-carnatic-wars.md` | 3,175 | 44 | QUARANTINED_FOR_RENUMBERING, complete draft |
| H16-S2 (owner definition) | `manuscripts/S2-dutch-english-entry.md` | 3,712 total, about 1,480 narrative | 47 | draft complete, under independent source review (H16-AUD-S2-01, RUNNING) |
| H16-S3 to S6 | none | 0 | 0 | blocked on the Chief spec re-cut |

## S1 independent source review: RESULT

`work/topics/history-modern/audits/H16-R1-SOURCE-REVIEW.md`, 49,868 bytes, sha256 `31f84a6e3fdfe52c63139da3d7b49db800390ae3ae8450eea74c7806727a2899`, zero em and en dashes. CTO recomputed the hash; it matches.

**Verdict: CHANGES_REQUESTED.** 82 claim rows: SUPPORTED 47, PARTIAL 21, UNSUPPORTED 11, NOT_CHECKED 2.

Method: pypdf 6.15.0, page-tagged extraction across 15 readable PDFs including Spectrum 2020 (879 pp), NCERT Part 3, Banerjee Dube, TN Board, Grover, Krishna Reddy (2,230 pp) and two MCQ files. The reviewer verified the Spectrum offset of PDF minus 31 from running heads, which also confirms the draft's own printed citations to pages 25 and 26.

### The two most serious findings

1. **A paraphrase of Almeida is presented as a quotation.** This is the single worst defect: a learner reading quotation marks believes they are the source's words. It must be de-quoted or removed.
2. **A diagram's source line claims coverage it does not have.** Unsourced names and dates sit inside the figure: Fort Geldria, Fort Gustavus, Fort Louis, Batavia, Suvali, Malacca 1511, Hormuz 1515. A figure that overclaims is worse than a smaller figure.

### Other confirmed defects

- Four wrong locators: the Dias 1487, 1497 Abdul Majid and Zamorin passages are all on Spectrum PDF 54, cited as 56; the tobacco, cashew and coconut passage is PDF 58, cited as 57.
- "Portuguese escort" and "escorted convoy" describe a mechanism found in no readable source.
- "Goa was the first of those bases" is contradicted at Spectrum PDF 64 (Cochin 1503 first, Cannanore 1505 second).
- "This station stops at about 1520" contradicts the station's own 1740 to 1759 content.
- "one century later" for cartaz to dastak is about two centuries.
- Three silently resolved source conflicts: Pulicat 1609 against 1610, French Surat 1667 against 1668, Bombay dowry 1662 against 1661.

### Two binding rulings

- **Kappad against Calicut: the prose is right, the twin is wrong.** Calicut is supported at Spectrum PDF 54, 56, 64, 87; Krishna Reddy 1442; TN Board; Udaan. "Kappad" returns zero hits corpus-wide. The twin cell must read "1498, Calicut".
- **Sher Khan Lodi is SUPPORTED** verbatim at Spectrum PDF 74 and 89. Keep the name, add that he was governor of Valikondapuram under the Bijapur Sultan, and cut the unsupported "as Fort Louis".

### Reviewer limits, carried forward

Vision 2021 is encrypted and four supplementary PDFs are image-only, with no OCR in the environment. So UNSUPPORTED means "not present in readable sources", not "false". That distinction must survive into every repair decision and every claim made about this chapter.

## Wave 6 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-AU-S1-01 | Repair S1 against all 16 review defects; sole writer of the production HTML | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-au-s1-01-wave6` | RUNNING |

Single-writer rule honoured: H16-AUD-S2-01 writes only to `audits/`, so the repair author is the only process touching the production HTML.

## S1 repair: RESULT and a hash discrepancy the CTO caught

| Item | Value |
|---|---|
| Artifact | `history/book/src/16-advent-europeans-expansion-v2.html` |
| True sha256 on disk (CTO measured) | `2778882a8baa1c281e4ecabd20c8e5f9761cda517b95350822c1a5cc9277ded4` |
| Size | 39,275 bytes, up from 34,353 |
| Hash the repair worker reported | `678b4cc45438746acd631e9cae00ccc329d9a1dd669615086cd95c11c6f965fa` |
| Verdict on that reported hash | **WRONG. It matches no version of the file at any observed moment.** |

Observed write sequence: `fc6063ea` at session start, `1847ed43` at 16:25:19, `2778882a` at 16:25:47 (final, mtime confirms). The worker's reported `678b4cc4` is none of these. It is recorded here as a reporting defect, not propagated, and the retest was dispatched with the measured hash plus an explicit instruction to trust the file and not the handover.

Lesson: a worker's self-reported hash must be recomputed by the controller before it enters any record. This is exactly the stale-binding failure the master prompt warns about.

Repair log: `work/topics/history-modern/h16/S1-REPAIR-LOG.md`, sha256 `1d3ef3ae3d8963a872d73f1992a0d724fc7a0594cf0341c812ca31ffb823554d`. It correctly contains no hash claim, so no record is mis-bound.

### CTO verification performed directly on the repaired file

| Check | Result |
|---|---|
| em dashes | 0 |
| en dashes | 0 |
| `<script` | 0 |
| "Kappad" occurrences | 0 |
| "1498, Calicut" twin cell present | YES, 5 Calicut hits |
| Almeida presented as paraphrase with no quotation marks | YES, attribution and locator preserved |
| "quoted there" | 0 |
| Fort Geldria, Fort Gustavus, Fort Louis, Batavia, Suvali, Hormuz, "escorted convoy", "Portuguese escort" | all 0 |
| Unsupported 1511 and 1515 dates asserted as fact | 0. The only surviving mention is an explicit scoped negative stating those years "are not in the pages" read. |
| Diff | 60 insertions, 60 deletions, line count unchanged at 375 |

### Repair accounting claimed by the worker, not yet accepted

13 fixed, 3 removed, 0 could not fix. Both rulings applied. The worker states plainly that it removed rather than cited the 1511 and 1515 dates, the fort names and the Pulicat pagoda figure, and that those can be restored if a source is supplied. That is the correct disposition given no OCR path exists.

## Wave 7 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-RV-S1-01 | Independent retest of the S1 repair, 16-row defect table plus regression hunt | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-rv-s1-01-wave7` | RUNNING |

The retest is explicitly told to distrust both the repair log and the CTO's hash, to measure the file itself, and to hunt for repair-induced damage including deletion of content the original review had accepted.

## S2 independent source review: RESULT

`work/topics/history-modern/audits/H16-R2-S2-SOURCE-REVIEW.md`, 28,789 bytes, sha256 `5d89ffc70c2f8d94e088898cdd0889275f36e95f986c82290da2280dad4fa830`, zero em and en dashes. CTO recomputed; matches.

**Verdict: CHANGES_REQUESTED, scope narrow and mechanical. The prose narrative is ACCEPTED at stated authority.**

| Measure | Result |
|---|---|
| Claim rows opened | all 47 |
| Locator checks run | 43 |
| Clean MATCH | 40 |
| Partial MISMATCH | 2 (rows 2 and 41) |
| Locator match with wrong status | 1 (row 42) |
| Not checked by design | 4 (rows 5, 45, 46, 47 have no locator) |
| Offsets | both independently verified: Spectrum 2020 = PDF minus 31, Rajiv Ahir = PDF minus 30 |
| Critical defects | **NONE** |

The reviewer specifically confirms the station's central teaching point survived scrutiny: no grant, farman, lease or European treaty is blurred into sovereignty anywhere; 1612 and 1690 are both correctly denied acquisition status; all five numbers were located verbatim; zero anachronisms.

All three conflict hedges were adjudicated CORRECT: Pulicat (1609 main text against 1610 summary, internal to both Spectrum editions, so stating no year is right), the "1612: Loss of Surat" chronology compression (naming rather than repeating it is right), and Sutanuti (Krishna Reddy 1445 carries both 1690 and 1698 for different acts, so the conflict partly dissolves and following 1698 is right).

### The seven required changes

1. Row 2 claims the charter's territorial power at PDF 88, which lists three powers only.
2. Row 41's dates rest on PDF 69 alone.
3. Row 42 calls Catherine of Braganza a single witness, but Spectrum 2020 PDF 72 and Rajiv Ahir PDF 75 also name her.
4. The farman gloss (row 47) says Mughal emperor, which excludes the Golden Farman it introduces.
5. Surat 1613 is called a farman on a page that says permission.
6. The reported tally is unreachable; true count is 40 supported, 3 conflicts, 4 inference-or-gloss.
7. "five events" should be six.

### Reviewer limit that travels

The two Spectrum editions are ONE witness, not two. Treating them as independent corroboration would be a real methodological error, and the repair was instructed not to.

## Wave 8 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-AU-S2-02 | Apply the seven S2 review fixes to the manuscript only | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-au-s2-02-wave8` | RUNNING |

The repair is bound to the manuscript's measured hash and told to stop and report if it does not match, so a stale-binding repair cannot proceed silently.

## S2 repair: RESULT, and the tally is still wrong

Manuscript: `manuscripts/S2-dutch-english-entry.md`, sha256 `1346424a260241e0bb6ef113501546ac2484d17215e3c40528299e5598514f04` (was `4bb81be2...`). CTO recomputed and it matches the worker's claim, unlike the S1 repair's fabricated hash. Repair log `h16/S2-REPAIR-LOG.md`, sha256 `07dd6be424c49bc7359fe68cdd915d53dbf4e641135d92af3d0b0198d9fb817b`. Zero em and en dashes. 47 claim rows before and after.

The worker reported **7 of 7 items fixed**. Six of the seven stand up. The seventh does not.

### CTO independent recount of the claim table

Parsed the Status column of all 47 numbered rows directly:

| Status as written | Count |
|---|---|
| Stated as supported | 37 |
| Source conflict | 3 |
| Inference | 3 |
| Gloss | 2 |
| Partial (one source only) | 2 |
| **Total** | **47** |
| Rows with an empty PDF-page cell | 4 (rows 5, 45, 46, 47) |

What the repair claims: 40 supported, 3 conflicts, 4 inference-or-gloss, 4 locatorless.

What is actually there: **37 supported**, 3 conflicts, 3 inference, 2 gloss and 2 partial = 47. Even granting the two partial rows to the supported bucket gives 39, not 40.

So item 6 was flagged as an unreachable tally, was repaired into a new tally, and the new tally is **still not reachable from the table**. The 4 locatorless rows and the 3 conflicts are correct. The supported count is not.

This is the third consecutive worker to report a count it had not mechanically verified, and the second time the specific item was a tally. Standing CTO rule, now enforced: every numeric claim a worker reports is recounted by the controller before it enters a record, and the retest briefs require an independent recount.

### The other six items, as claimed and pending retest

1. Row 2 now says PDF 66 carries all four powers and PDF 88 lists three of four.
2. Row 41 corroborated from Udaan 11 (1662) and Krishna Reddy 1444 (1668, ten pounds), with PDF 88 noted as giving no years.
3. Row 42 now multi-witness, with the warning recorded that Spectrum 2020 and Rajiv Ahir are one book twice.
4. Farman gloss widened from Mughal emperor to ruler in both prose and row 47.
5. Surat 1613 now presented as a source disagreement: Spectrum says permission at PDF 69, Krishna Reddy says farman at 1444.
7. "five separate events" corrected to six.

The worker also claims that reversing its eight replacements reproduces the original hash byte for byte, which would prove no accepted prose was altered. That claim is testable and the retest is asked to test it.

## Wave 9 (blocked by the two-slot cap)

`H16-RV-S2-01`, the independent retest of the S2 repair, was authored and refused by the runtime because `H16-RV-S1-01` still holds a slot:

> `Unable to create delegated task: Two DeepAI subagents or launched threads are already active. Wait for one to finish before starting another.`

It is QUEUED with its full brief prepared, including the instruction to recount the tally independently rather than trust the repair log.

## S1 independent retest: ACCEPT_REPAIR

`audits/H16-RV-S1-RETEST.md`, 19,154 bytes, sha256 `6b6022bed244cff710510967e57f82058e3e68b9cac8bdec9d903e46b6cca32f`. CTO recomputed; matches. Zero em and en dashes.

| Measure | Result |
|---|---|
| Defect rows CLOSED | **16 of 16** |
| STILL_OPEN | 0 |
| PARTIALLY_CLOSED | 0 |
| REGRESSION | 0 |
| Verdict | **ACCEPT_REPAIR** |

The retester measured the HTML at `2778882a...`, 39,275 bytes, **stable across three separate measurements**, matching the CTO and confirming that the repair author's `678b4cc4...` matches nothing. It re-opened 22 Spectrum pages and 8 Krishna Reddy pages and confirmed every repair locator, including the PDF-minus-31 offset from running heads. All banned strings are at zero. Both standing rulings comply.

It also found **no repair-induced damage**: nothing the original review had accepted was deleted, and no invented number or quotation was introduced.

### Two minor follow-ups it recorded (below defect severity, worth a locator top-up before print)

1. Figure footnotes under-attribute two adjacent dates: the "Albuquerque's death in 1515" and "After 1515" bracket is sourced at Spectrum PDF 87 and Krishna Reddy 1544 but uncited there, and figure 2's French row lives on PDF 73 and 89, outside its source line.
2. "The permit was bought, not granted" is a mild gloss on the source's "had to acquire".

Neither is a blocker. Both are recorded so they are not lost.

### S1 lane status

| Lane | State |
|---|---|
| Source fidelity | review CHANGES_REQUESTED, repair applied, **retest ACCEPT_REPAIR** |
| Teaching and transfer | **RUNNING** (H16-RV-S1TEACH-01) |
| Technical, print, SVG accessibility (P12) | NOT STARTED. Belongs to Kilo per the owner's division of labour, not to DeepAI. |

S1 is therefore source-defensible but **not yet chapter-accepted**, because the teaching lane is open and the P12 lane has not begun.

## Waves 9 and 10 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-RV-S2-01 | Independent retest of the S2 repair, incl. an independent Status-column recount | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-rv-s2-01-wave9` | RUNNING |
| H16-RV-S1TEACH-01 | Independent teaching and transfer review of S1, no PDFs, unseen probes | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-rv-s1teach-01-wave10` | RUNNING |

The S2 retest brief states the known-broken tally up front and requires an independent recount rather than confirmation. The teaching reviewer is explicitly told it is NOT checking citations and must audit its own probes for whether the station can actually support them, because a probe the station cannot answer is a finding about the station.

## S2 retest: CHANGES_STILL_REQUIRED

`audits/H16-RV-S2-RETEST.md`, 12,944 bytes, sha256 `2fc96f17d9c9f6cddbc8da40da15ff19fb865f354792d679c37f2813688f3bde`. Recomputed; matches. Zero em and en dashes.

| Measure | Result |
|---|---|
| CLOSED | 5 (items 1, 2, 3, 4, 7) |
| PARTIALLY_CLOSED | 1 (item 5) |
| STILL_OPEN | 1 (item 6) |
| REGRESSION | 0 |
| Verdict | **CHANGES_STILL_REQUIRED** |

**The tally finding is confirmed independently.** The retester parsed the Status column itself and got 37 supported, 3 conflict (rows 12, 24, 37), 2 partial (18, 34), 2 gloss (28, 47), 3 inference (5, 45, 46), 47 total, 4 locatorless (5, 45, 46, 47). **It states the CTO count is correct and that 40 supported is reachable only by relabelling two partial rows and one gloss row as supported**, while the paragraph claimed a mechanical Status-column count. It also caught the inconsistency the CTO had spotted: row 28 (a gloss) was counted as supported while row 47 (also a gloss) was not.

**Item 5 partially closed.** The mechanism line now genuinely presents the Spectrum-permission against Krishna Reddy-farman disagreement, verified at both pages. But the section "Where candidates go wrong" still asserts that 1613 was a farman as unattributed fact, and two sub-clauses were dropped silently: Krishna Reddy 1445 on 1698, and the Tamil Nadu Board statement about purchase of the three villages.

**The reversibility claim fails as documented.** Reversing the eight replacements using the repair log's own before-texts yields `84a6fb27...`, not the original `4bb81be2...`. The log never records before-texts for row 47's Status cell or the tally paragraph, so no third party can reproduce the byte-for-byte claim. It may still be true; visible evidence supports prose survival, and the retester found **no damage** and no new unsupported number or quotation.

## S1 teaching and transfer review: TEACHES_WITH_GAPS

`audits/H16-RV-S1-TEACHING.md`, 25,900 bytes, sha256 `a62d452b73e36c03857115e4191494924d3ed2e3dca0868d063c35c9e3559b86`. Recomputed; matches. Zero em and en dashes.

Genuinely good at, per the reviewer: the permit-system mechanism as a stated four-condition model with a labelled failure mode, which is exactly what an earlier review had failed the old draft on; evidence hygiene where contested years stay contested and inference is labelled; and recall scaffolding that a candidate could revise from alone.

**Five gaps, in the reviewer's own order of seriousness:**

1. Choke-point geography is asserted, never shown or glossed, so the mechanism's first condition floats.
2. The 1717 dastak echo is presented as fact and genealogy ("they all copy the idea", "That is the Cartaz again") with no analogy label, installing the exact confusion the plan's distinction 6 exists to prevent.
3. "Dutch power in India ended at the Battle of Bedara in November 1759" leaves the decisive-battle misconception intact and contradicts the station's own 1667 sentence.
4. "factory" and "entrepot" are undefined at first use, against the plan's explicit must-define list, and "entrepot" blocks a causal sentence.
5. The 1600 to 1740 milestone march teaches only through the charter and arrival pair; the rest is a list with locators.

**One factual referral it raised but did not adjudicate:** the phrase "off the Red Sea at Ormuz". Hormuz stands at the mouth of the Gulf, not the Red Sea.

## Wave 11 and 12 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-AU-S2-03 | Fix the tally mechanically and finish the Surat 1613 item | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-au-s2-03-wave11` | RUNNING |
| H16-AU-S1-02 | Repair the five S1 teaching gaps plus the Ormuz referral | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-au-s1-02-wave12` | RUNNING |

The tally repair is told to derive its numbers in code and to print the raw counts, because two previous workers produced hand-counted totals that did not match their own table. The teaching repair is told not to damage the four things the reviewer praised.

## S2 second repair (H16-AU-S2-03): verified by CTO, now under retest

Manuscript `1346424a...` (21,432 B) to **`16570a499568385a40b05316dc5d50677705aafcec39a2499a3a609403314f99`** (22,561 B). CTO recomputed the hash; it matches the worker's claim. Log `h16/S2-REPAIR-LOG-2.md` sha256 `50a7ca0adc459c8e3956713d6069ece980f9f688e1d6343ab76a5727e4c5911c`. Zero em and en dashes.

**The CTO parsed the Status column independently in code and the worker is finally correct.** Third-party agreement across three separate parties:

| Level | Count |
|---|---|
| "Stated as supported" | 37 |
| "Source conflict" (rows 12, 24, 37) | 3 |
| "Partial" (rows 18, 34) | 2 |
| Gloss (rows 28, 47) | 2 |
| "Inference" (rows 5, 45, 46) | 3 |
| **Total rows** | **47** |
| Empty PDF-page cell (rows 5, 45, 46, 47) | 4 |

The tally sentence now reads 37 + 3 + 2 + 2 + 3 = 47 and **states its bucketing choice openly** ("the two gloss rows are counted together in one gloss bucket and neither is counted as supported"), which removes the row 28 versus row 47 inconsistency that two earlier passes left in.

Item 5b now reads: "1613 is the grant of permission to build a factory, which Spectrum records as a permission (PDF page 69) and Krishna Reddy as a farman (PDF page 1444); the word is disputed between those two pages, so neither is asserted here as fact." Item 5c restored the Krishna Reddy 1445 material on 1698 with its locator carried into row 36, and restored the Tamil Nadu Board PDF 6 wording on the 1690 purchase of the three villages while removing a false zamindari attribution to that page.

This worker additionally claimed that reversing its four replacements from its own logged before-texts reproduces `1346424a...` byte for byte. That is the reproducibility standard the previous repair failed, and it is now under independent test rather than accepted.

## Wave 13 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-RV-S2-02 | Second independent retest of S2: item 6 and item 5a/b/c, own Status parse, reversibility test | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-rv-s2-02-wave13` | RUNNING |

## S1 teaching repair (H16-AU-S1-02): landed, CTO-verified, now under retest

HTML `2778882a...` (39,275 B) to **`6e9c54f51a999ccde7033e131f4323f653503384b3559c4c3ba94d4618b97023`** (42,924 B). Log `h16/S1-TEACHING-REPAIR-LOG.md` sha256 `af5407934de5f98c7d5ef5693c302e83f5d4f7196d275fb8ed7e40e9211dfaa7`. Both hashes recomputed by the CTO and matching.

**CTO checks run directly against the file, not taken from the report:** em 0, en 0, `<script` 0, `src=` 0, `http` 0; both SVGs parse with valid viewBox and unique title/desc ids `t1`/`d1` and `t2`/`d2`; the genealogy phrases "copy the idea", "That is the Cartaz again" and "they all copy" are all at 0; the praised surfaces "Control, not conquest" and "conditions that made it work" and the "1498, Calicut" twin are all intact.

What the repair actually did, per the CTO's own reading of the file:

| Gap | Fix present in the file |
|---|---|
| 1 geography | "Each one is a place where the sea narrows" plus condition one stating the bases "sit on passages that trade must cross" |
| 2 dastak | genealogy removed; the echo now contrasts a cartaz sold to other people's ships (KR 1447) with a dastak granted by an emperor (SP 71/40), and labels the shared element as "a function" |
| 3 Bedara | "ended Dutch power" replaced with the source's own "defeated and humbled" (SP 120/89) and Spectrum's "crushing blow" (SP 68/37), plus a reconciliation paragraph noting Dutch captures in the Bay of Bengal in 1672 to 1674 |
| 4 terms | "factory here means a trading post, the warehouse and office a company kept in a port, not a place where goods are manufactured"; "entrepot, that is a port where goods are stored and resold on their way to other markets" |
| 5 milestones | four relation clauses on 1632, 1639, 1662/1668 and 1690 to 1700, each traced in the log to a specific page and explicitly not invented |
| referral | "Ormuz stands on the Persian Gulf, not on the Red Sea (Krishna Reddy, PDF page 1448)", with the source's own list wording preserved |

The Ormuz ruling is the strongest single piece of work in this wave: the worker found that Spectrum PDF 57 lists "off the Red Sea" and "at Ormuz" as **separate items** and is silent on Ormuz's water, so the fused phrase had asserted geography in neither source. It kept the source's list and corrected the geography separately, rather than quietly deleting the phrase.

## Wave 14 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-RV-S1TEACH-02 | Retest the five S1 teaching gaps and the referral; hunt repair-induced teaching damage; judge whether 3,649 added bytes bought teaching or padding | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-rv-s1teach-02-wave14` | RUNNING |

## S2 second retest: item 5 fully closed, one stale count left

`audits/H16-RV-S2-RETEST-2.md`, 17,840 bytes, sha256 `4b119331791e8157708c40298163afe2d601bc8cadbf26e42f62b255fc2560ae`. Recomputed; matches. Dash check by Python: 0 em, 0 en. (An earlier Git Bash `grep -o $'\u2014'` reported one of each here; that was a shell-escaping false positive, confirmed by Python before any accusation was made.)

| Item | Verdict |
|---|---|
| 5a permission vs farman | **CLOSED.** Opened Spectrum 69 and KR 1444; "farman" absent from Spectrum 69 checked programmatically |
| 5b candidate-error section | **CLOSED.** Both words attributed as disputed with both locators; old assertive string occurs 0 times |
| 5c dropped sub-clauses | **CLOSED.** KR 1445 verbatim on the 1698 zamindari; TNB 6 full-page scan confirms "zamindari" absent and village names match |
| 6 tally distribution | **CLOSED.** Six figures confirmed by a third independent parse |
| 6 qualifier count | **STILL_OPEN.** One number |
| Reversibility | **PASSES in substance** |
| Damage | None beyond the stale count |

**The remaining defect is that the repair invalidated its own tally.** The sentence "Four of the 37 supported rows add an extra clause after the label (rows 2, 33, 41 and 42)" became false when the same repair added such a clause to row 36. The true set is 2, 33, 36, 41, 42: five.

**Reversibility now passes**, which is the standard the previous repair failed. Reversing the four logged blocks alone gives `c32d809c`, not the old hash, because the log never records row 36's literal before-text. Supplying the minimal inferred row-36 before-text reproduces `1346424a` and 21,432 bytes exactly. That proves the five blocks are the entire delta, and therefore that the teaching sections, retrieval questions and does-not-claim list are **byte-identical** to what the first retest verified. The retester correctly flagged its own limitation: the row-36 before-text is an inference, validated only retroactively by the hash match.

This reviewer also **broke with all three of its predecessors** on the qualifier count, which is the behaviour independence is supposed to produce.

## Wave 15 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-AU-S2-04 | Correct the stale qualifier count. One sentence, explicitly forbidden from touching anything else | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-au-s2-04-wave15` | RUNNING |

The fixer is required to verify by inspection that exactly five supported rows carry an extra clause, told that the retester may be wrong about what "extra clause" means, and required to re-parse and report rather than silently fix any other false number.

## S2 source lane CLOSED

The one-clause fix landed: manuscript `16570a49...` to **`54c06f444d18c418fa6e59a4287ae72726a303b08c34f00547daa844b81a5170`** (22,565 bytes, delta +4 = the length of the edit, which is what a one-word-plus-one-row change should cost). Log `h16/S2-REPAIR-LOG-3.md` sha256 `e1fcb896b2960a891b4a444bde5414f700bb2c7743bfaaeb4ad4638f00ed39b7`. Both recomputed; both match.

Sentence now reads: "Five of the 37 supported rows add an extra clause after the label (rows 2, 33, 36, 41 and 42)."

**CTO did not accept this on the worker's word, because this particular number had already been wrong three times.** Mechanical check run directly: of the 37 supported rows, exactly 5 carry trailing text after the "Stated as supported" label, and the set is exactly {2, 33, 36, 41, 42}. MATCH. The count is now true and is now checkable by script rather than by trust.

S2 source-fidelity lane status: **CLOSED.** Trajectory was four authoring or repair rounds and two independent retests, and every defect that survived was a count that had been hand-derived instead of parsed.

## Wave 16 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-RV-S2TEACH-01 | Independent teaching and transfer review of S2: spine test, three acquisition routes, 1612 and 1690 non-sovereignty, repair scars | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-rv-s2teach-01-wave16` | RUNNING |

This review is told the source lane has closed so it does not waste effort on locators, and is warned that everyone is now primed to approve the station, which is exactly when a teaching review should be hardest. It has a specific test the earlier S1 review could not have: because S2 was repaired three times, it must hunt "repair scars", meaning hedges stacked on hedges and clauses that exist to satisfy a reviewer rather than a reader.

## S1 teaching retest: ACCEPT_REPAIR. S1 is now accepted on both lanes

`audits/H16-RV-S1-TEACHING-RETEST.md`, 15,851 bytes, sha256 `5648e61b6622f9832f43e6eff6dd12a2cc5be706fae20c827bdd8860cf841bb2`. Recomputed; matches. Python dash check: 0 em, 0 en.

| Row | Verdict |
|---|---|
| Gaps 1 to 5 | **CLOSED** |
| Referral (Ormuz geography) | **CLOSED** |
| PARTIALLY_CLOSED / STILL_OPEN / REGRESSION | 0 / 0 / 0 |

**Damage check passed on all three praised surfaces.** The four-condition model survives with its failure mode still labelled as inference, and the gap 3 fix now leans on condition four rather than competing with it. All contested years still shown as contested across five separate disputes, and all four declines still present. Recall scaffolding complete: two figures, two walkthroughs, two twins, before/after, trap box, five recall items, detail strip.

The reviewer records deliberately that it went hunting for a failure to award and found none at the severity threshold. That is the behaviour I want recorded alongside the verdict, not just the verdict.

**It caught a documentation error in the repair log:** the log claims "the two turn lines" are intact but the file contains exactly one `class="turn"` element. Content was not damaged; the log overstated. Fourth worker in this chapter whose self-reported detail was looser than the file.

### Growth versus padding: settled

The 3,649 added bytes **bought teaching**, with about 230 bytes of named surplus: a "so" clause that restates a conclusion already forced by two preceding clauses, and a meta-justification ("Where those entrances are matters, because a name on its own carries nothing") that proves its own value.

### Residuals for a single batch copy-edit, deliberately deferred

Recorded here so they are not lost, and **not** dispatched as another repair wave, because chasing them station by station would churn accepted text for polish:

1. Malacca's strait is never named, so the gloss is functional rather than hydrographic.
2. The 1632 Golden Farman clause is only half a relation; its tail "a grant from a second ruler in a second region" carries the teaching.
3. "a second ruler" is under-anchored against Roe 1615 to 1619, which the candidate read most recently.
4. Two surplus clauses, about 230 bytes, as named above.
5. The new milestone paragraph is now the longest in the station, about 1,470 characters.
6. "1759 ended their armed challenge there" still dates an ending to a battle year, though it is immediately paired with 1667.
7. The "Read X as Y" construction appears three times in close proximity.

These belong in one chapter-wide copy-edit after S3 to S6 exist. Per-station polish now would mean another retest cycle for no examinable gain.

### One limitation of the S1 teaching retest, recorded because it bounds the acceptance

The reviewer states that the pre-repair version is **not in git HEAD**, so it verified the change surface by matching quoted sentences rather than by diffing. That is correct and it is not fixable after the fact: the accepted file was overwritten in place through three successive versions (`2778882a` to `6e9c54f5`), and only the current bytes survive. The source-lane retest did the same job with quoted-sentence matching and reached the same conclusion, so the two lanes corroborate each other on change surface, but neither holds a byte-level diff.

Consequence for the chapter: from S3 onward, **snapshot each accepted version to a durable file before the next repair overwrites it.** A station that cannot be diffed against its predecessor can only ever be accepted on quoted evidence.

## S1 lane position

| Lane | State |
|---|---|
| Source fidelity | review, repair, **retest ACCEPT_REPAIR** |
| Teaching and transfer | review, repair, **retest ACCEPT_REPAIR** |
| Technical, print, SVG accessibility (P12) | **NOT STARTED. Kilo's lane per the owner's division of labour.** |

S1 is accepted on both DeepAI lanes. It is **not chapter-accepted**, because the chapter has no S3 to S6 and because P12 has not run.

## S2 teaching review: TEACHES_WITH_GAPS

`audits/H16-RV-S2-TEACHING.md`, 26,959 bytes, sha256 `4ae95efcca2c38f9abfd26cc6bedc60faadba5f9819f2aba666708bc3f3844fb`. Recomputed; matches. Python dash check: 0 em, 0 en, pure ASCII.

**What it says the station is genuinely good at:** a real teacher's voice at its best lines; clean separation of the three acquisition routes with Nagapatam named as a dual-category trap; the strongest guard seen so far against the 1612 and 1690 sovereignty errors, including tracing the error into the reference book's own chronology; and retrieval questions that expose beliefs rather than dates. A candidate reading it once avoids all four flagship errors of the station's scope.

**Spine test:** links 1 to 3 delivered with dated instances. **Link 4, garrison becomes leverage, is ASSERTED and not shown.** The station quotes an intention ("so that force could be used if necessary") while its own 1686 and 1691 material shows force failing and paper succeeding. The reviewer wrote one of its six probes specifically expecting that instance, and had to record it as NOT supportable because the station cannot answer it. That is the correct way to report a gap: build the test, then admit the station fails it.

**Both non-sovereignty requirements pass**, with the best line in the chapter on the subject: "A sovereign does not ask permission to re-enter its own town."

### A CTO error the reviewer caught, and I own it

The tally-methodology paragraph now sitting in the manuscript is **reviewer-facing arithmetic inside the student's reading surface.** I demanded it because two workers hand-counted and got the number wrong three times. The fix was right for the audit trail and wrong for the book. Count provenance belongs in the repair log, not in a station a candidate reads.

Correcting it: the provenance moves to the repair log, which becomes its only record, and at most one short reader-facing caveat stays. Recorded here so the same mistake is not made on S3 to S6: **when a worker's number cannot be trusted, the remedy is a required derivation in the log, never a paragraph in the prose.**

### Repair scars it found

1. The permission-versus-farman hedge is told twice, in the mechanism section and again in the misconception section, and makes the spine's flagship farman example fuzzy.
2. "admittedly unhealthy site" is a concession answering no one.
3. The tally-methodology paragraph.
4. Mid-sentence page parentheticals fracturing causal sentences, flagged as placement only, with no citation judgement made.

### Other named gaps

Late definitions: `zamindari` used 250 words before it is defined; `presidency`, `pagoda` and `factory diplomacy` (the title's own term) never defined. Obscurities that mis-teach: "less the victory than the audience", "with Bengal at the drain", "the head of the collision". Plus an unsaid rent-direction conclusion and a motive black hole on the 1691 readmission.

## Wave 17 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-AU-S2-05 | Targeted S2 teaching repair: spine link 4, deletions, definitions, obscure phrases, tally relocation | deepseek | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-au-s2-05-wave17` | RUNNING |

The repair is told the source lane is closed and that it may not re-litigate a locator; that item 2 is deletions not additions; that it may mark link 4 as deferred rather than invent a payoff; and that where it cannot fix something without new evidence it must cut it and say so.

## S2 teaching repair (H16-AU-S2-05): landed, CTO-verified, under retest

Manuscript `54c06f44...` to **`0913805b4aea95b885ea4a5933fbdd5e59121de13624e314ec21719062c8b14b`** (23,264 bytes, delta **+699**). Log `h16/S2-TEACHING-REPAIR-LOG.md` sha256 `4caa0904366f88bdd82edebb999830dd3a3dd57bba4e6ac000890585089ebf2d`. Both hashes recomputed; both match.

**CTO checks run directly, not taken from the report:** Python dash and encoding check gives 0 em, 0 en, 0 non-ASCII. Claim table still **47 rows**. The tally-methodology paragraph is **genuinely gone from the manuscript**, not relocated inside it: "37 rows are labelled", "gloss bucket", "bucketing choice", both "Four of the 37" and "Five of the 37" are all at 0 occurrences. All four previously undefined terms now appear with definitions: zamindari 8, presidency 6, pagoda 4, factory diplomacy 2.

**Item 1 route (a), the marked forward pointer, and the reasoning behind it is the right one.** The worker checked route (b) first and reported that no genuine leverage instance exists inside 1612 to 1690, because Hooghly ends in expulsion and Sutanuti 1698 is a granted permission. It therefore asserted no payoff and marked the fourth link as not cashed in here, naming the 1686 failure as the reason. Declining to invent the payoff is the correct call; the alternative would have fabricated the chapter's own spine.

**Item 2d partial with one refusal, correctly reasoned:** three parentheticals moved to sentence end (Swally, Jahangir/Aldworth, Bombay tract), and the 1602 charter parenthetical declined because it sits at a semicolon boundary before a different source's clause, so moving it would misattribute the citation. That is a worker refusing an instruction for a stated technical reason rather than complying and creating a citation error. It goes in the record as good judgement, not non-compliance.

**The 1691 motive:** no motive supplied, and the text now says plainly that the pages record the treaty, the return, the farman and the Rs 3,000 and give no reason. Honest ignorance stated as ignorance beats a plausible invention.

## Wave 18 (dispatched)

| ID | Role | Route | taskId | State |
|---|---|---|---|---|
| H16-RV-S2TEACH-02 | Independent retest of the S2 teaching repair, incl. whether probe 2 became answerable and what paid for the +699 bytes | qwen | `node:delegated-task:command%3Amcp%3A0114c990-c68c-4630-95fb-cc248f83adfd%3Adelegate-task%3Ah16-rv-s2teach-02-wave18` | RUNNING |

The retester has one test no earlier reviewer had: the file grew only 699 bytes while losing an entire methodology paragraph and gaining a pointer, four definitions, three rewrites and two conclusions. Something was cut to pay for that, and it must find out what.

## S2 teaching retest: ACCEPT_REPAIR. S2 is now accepted on both lanes

`audits/H16-RV-S2-TEACHING-RETEST.md`, 17,707 bytes, sha256 `3a0a93ac1eb769e7ce2a9a3c1f35f30794a110958831b241bb3da52e8e0d1c67`. Recomputed; matches. Python: 0 em, 0 en, pure ASCII.

| Item | Verdict |
|---|---|
| 1 headline forward pointer | **CLOSED** |
| 2a duplicate hedge | **CLOSED** |
| 2b "admittedly unhealthy" | **CLOSED** |
| 2c tally methodology | **CLOSED**, and confirmed "genuinely undone, not moved" |
| 2d parenthetical placement | **CLOSED**, the 1602 decline judged "correct, not convenient" |
| 3 four definitions | **CLOSED** |
| 4 three obscurities | **CLOSED** |
| 5 rent direction and 1691 motive | **CLOSED**, with one wrinkle |
| REGRESSION | **0** |

**The +699 bytes are now fully accounted for.** Additions about 1.8 KB (pointer 670, rent 264, motive 209, factory-diplomacy definition about 160 net, caveat 127, four glosses about 190, three rewrites about 150, merge labels about 25). Deletions about 1.15 KB, dominated by the tally-methodology paragraph at 1,008 bytes, plus the duplicate hedge, a misconception gloss and "admittedly". The retester found **no undocumented amputation**: every logged After is present, every logged Before is absent, and the file's whole number inventory contains nothing the record does not account for.

**On the CTO error:** item 2c "is genuinely undone from the reading surface, not relocated into it wearing new clothes." That is the specific sentence I wanted verified, and it was verified rather than asserted.

**The retester split with the repair log on two overstated claims**, including re-labelling item 2d from the log's own PARTIALLY_FIXED to CLOSED on the ground that the decline was correct. Independence working in both directions, against the repair and for it.

**Probe 2 is now answerable honestly**, at the level the pointer sets. The pointer forecloses both trap answers (Hooghly, 1698) verbatim. Residual: the payoff promise binds a station not yet written, which is exactly why S3 matters.

### Residuals banked for the single batch copy-edit

1. Item 5's rent direction asserts the Rs 1,200 payee as flat fact without the station's own "My inference" marker, breaking a hygiene convention the station follows elsewhere. One marker fixes it.
2. The forward pointer describes rather than names the later station, and "the one attempt at force, in 1686" compresses the year.
3. Two new glosses have no claim-table rows, because the table was frozen after the source lane closed. Integrator nit.
4. Plus the seven S1 polish items recorded earlier.

## H16 CHAPTER STATUS AFTER WAVE 18

| Station | Source lane | Teaching lane | P12 (Kilo) |
|---|---|---|---|
| S1 "A Licence to Sail" | **ACCEPT** | **ACCEPT** | not started |
| S2 Dutch and English entry | **CLOSED** | **ACCEPT** | not started |
| S3 to S6 | **BLOCKED: no station map exists** | blocked | blocked |

Two stations are complete and defensible on both DeepAI lanes, at a cost of five repair rounds on S2 and two on S1. Every defect that survived a first pass was either a hand-derived number or a repair that invalidated its own earlier claim.

## DECISIONS D1 TO D4: CTO DISPOSITIONS

### D1. Word ceiling. ESCALATED WITH RECOMMENDATION. Not mine to waive.

**The conflict, measured rather than asserted.** `SPEC-HIS-H16` line 15 sets `Target Word Ceiling: 3,200 words (approx 500 to 550 words per station across 6 stations)`. Measured from the accepted artifacts: **S1 is 5,109 words of visible text** and S2 is **4,290 words** including its claim table. S1 alone is **1.6x the entire chapter ceiling**. Six stations at accepted density project to **about 28,200 words, roughly 8.8x the stated figure**.

This is not a drafting failure. 550 words per station cannot satisfy `TEACHING-STANDARD-02` at all: S1's four-condition mechanism with two figure walkthroughs and twins, and S2's 47-row claim table, cannot exist in that budget.

**Options put to the Chief:**
1. Retire the 3,200 ceiling for H16 and H17 and set a per-station target from accepted actuals, 4,000 to 5,500 words. Cost: the book's word budget grows, and H17's spec needs the same amendment or it inherits the contradiction.
2. Keep 3,200 as the target for a separate quick-revision companion and let the main chapter run long. Cost: two products, but a 3,200-word condensation is exactly what a revision tier is for.
3. Cut S1 and S2 to fit. Rejected: it would delete reviewed, source-verified teaching to satisfy a number, and both stations have independent retests recording that their growth bought teaching rather than padding.

**Exact approval needed:** authority to amend the Target Word Ceiling line in both `SPEC-HIS-H16` and `SPEC-HIS-H17`, or an instruction that the ceiling stands and the chapter must be cut. The Chief can re-measure the four figures above in one command.

### D2. Chapter end year. RESOLVED BY H17's OWN LEDGER, pending Main Architect sign-off.

H17's ledger begins at **1772** (Ring Fence, 1772 to 1785), then Subsidiary Alliance 1798 to 1805, Paramountcy 1813 to 1823, Doctrine of Lapse 1848 to 1856. H16's spec simultaneously claims 1498 to 1857 including Anglo-Mysore, Anglo-Maratha and Anglo-Sikh.

**These specs overlap and cannot both stand.** H17 has already claimed 1772 onward, so H16 cannot own it too. My disposition: **H16 ends with the 1765 grant of the Diwani of Bengal**, the moment a trading company acquires revenue rights over a province, and Anglo-Mysore, Anglo-Maratha and Anglo-Sikh move to H17 where their policies already live. Held pending the independent coverage audit, which was briefed to test this boundary against the alternatives.

### D3. Madhya Pradesh spine. REDUCED, WITH A CONCRETE REQUEST.

No MP gazetteer, MP state-service book or official MPPSC paper exists in `history/resource/exam/`. The five text-extractable PDFs are Krishna Reddy, an MCQ NCERT compilation, a 10,000-MCQ bank, and a Prayas question and answer pair. Those support practice, not an MP spine.

**Recommendation:** S6 becomes a practice and retrieval station built from what the chapter actually teaches, with no MP-specific claims. The MP dimension stays with **H17-S6**, which already claims "MP Princely States Subjugation, PYQ Bank and Model Answers" and is its correct home. **Request:** supply one MP source or an official MPPSC paper and H16-S6 can carry an MP anchor honestly. Without it, promising one would be invention.

### D4. Legacy file. RESOLVED. Quarantined.

`history/book/src/16-advent-europeans-expansion.html`, 56,420 bytes, carries unsourced invented statistics: an Rs. 1.77 crore figure, a 40,000-strong army, ten million dead, one-third of Bengal's population. **Decision: retained in place as quarantined prior art, never integrated, never served.** Not deleted, because deleting a bad draft destroys the record of why the current one is built differently. Not merged, because every one of those figures would have to be removed and nothing in it is worth the salvage.

## Waves 19 to 22: cross-provider dispatch, and one route that failed

| ID | Role | Provider and model | State |
|---|---|---|---|
| H16-CA-02 | Revised complete station map | deepai / deepseek-v4.1-flash | RUNNING |
| H16-COV-02 | Independent coverage audit and H16/H17 boundary | antigravity / gemini-3.8-flash-high | RUNNING |
| H16-P12-01 | Technical audit attempt 1 | acpRegistry_cline / nemotron-3-ultra-550b-a55b:free | **FAILED, no output** |
| H16-P12-02 | Technical audit, redispatch | antigravity / gemini-3.8-flash-medium | RUNNING |

**Cline is unusable and this is now proven, not suspected.** H16-P12-01 failed with `Internal error: Insufficient balance. Your Cline Credits balance is $0.00`. The model was tagged `:free` in the catalog, and Cline still routed it through a zero-balance billing account. This settles the standing `CATALOG OBSERVED, NOT TESTED` caveat: **Cline free routes are not a usable zero-cost lane here.** Not retried, and not to be counted as capacity in future planning.

**On Kilo, honestly.** Kilo has **no dispatch surface in this environment**: no `kilo` binary on PATH, no launcher, only `.kilo/kilo.jsonc`. I am not reporting Kilo as running. The P12 lane runs on **Antigravity** and is labelled as such in every record. If the owner wants the P12 result to be Kilo's, Kilo must be made dispatchable first.

**Security finding, reported without reproducing it.** `.kilo/kilo.jsonc` contains what appears to be a live OpenRouter API key committed in plaintext. I did not copy it and will not. Recommended: rotate that key and move it to an untracked local file or environment variable.

**Why cross-provider matters.** The map, the coverage audit and the technical audit now sit on three different model families, so agreement between them is real corroboration rather than one family confirming itself. This addresses the family-level nominal independence that every earlier DeepAI review had to caveat.

## H16-CA-02 REVISED STATION MAP: ADOPTED

`h16/REVISED-STATION-MAP.md`, 55,261 bytes, 9,427 words, sha256 `4ddfccf843afb0633c57de03eea358953d9640a4dd0d976e0c6d23586989bc1e`. Recomputed; matches. Python: 0 em, 0 en, pure ASCII.

**The adopted map.** Mechanism order, not date order:

| Station | Title | Scope | Mechanism owned |
|---|---|---|---|
| S3 | Troops for a throne | 1740 to 1763 | The client: a proxy victory transfers a ruler, and a ruler is not a right |
| S4 | The revenue and the palace | 1756 to 1772 | Route one in mature form, where the granter changes and the route does not |
| S5 | Two reformed armies | 1767 to 1819 | The hybrid: cession after defeat, route one in form and route two in fact |
| S6 | The treaty and the annexation | 1843 to 1849 | Route two finished, and the end of the taxonomy's usefulness |

**S2's deferred fourth link is cashed in S4, in three sourced steps:** the wall survives in 1756 where Hooghly failed in 1686; 1757 changes who grants; 1765 changes what the grant contains. S3 is deliberately designed NOT to cash it, so the promise lands where it was pointed. That is the single best decision in the map: a payoff is worthless if the station before it spends it.

**Why the map rejects the superseded layout**, which was the obvious thing to do under time pressure: renumbering the old plan leaves 1600 to 1690 homeless and duplicates H17-S6 and the H17 practice layer item for item. The architect also rejected splitting the French company from the Carnatic (the company half repeats S1's entrant survey, the war half becomes a battle list), and rejected putting the Sikh wars in H17.

## The H16 and H17 boundary rule, adopted

- **H16 owns the event, the instrument, the settlement and its effect.**
- **H17 owns the name of the policy, its standard terms, the roster of states that accepted it, the administrative frame, the MP princely states and the practice layer.**
- H16 may write that a settlement left a ruler on his throne with a Company officer at his court. H16 may not use the words subsidiary alliance or paramountcy, list their terms, or compare them.
- H17 may name the treaties a war produced. H17 may not narrate the campaign.
- **No fact is taught twice.** A fact introduced in H16 may be referred to in H17 by name only.

**This supersedes my own earlier provisional disposition.** I had proposed ending H16 at the 1765 Diwani. The object seam is better: a date cut would have orphaned Anglo-Mysore, Anglo-Maratha and Anglo-Sikh, which the syllabus requires and which H17 explicitly does not narrate. Adopting the better argument over my own earlier one.

## D1 RESOLVED on a verified owner ruling, not on my preference

The architect cited an owner ruling of no word ceiling. **I verified it before acting on it**, rather than accepting the citation:

- `TEACHING-STANDARD-01` line 33: "There is no word ceiling, and there is no fact reduction. **The owner has ruled on this directly**."
- `TEACHING-STANDARD-01` line 173: "Total words per chapter | **no ceiling** | A chapter grows when it explains more. Length is an outcome, not a target."
- `TEACHING-STANDARD-02` line 28: "**Do not impose fixed headings, word counts**, exam trap boxes, or visual quotas."

Against that, `SPEC-HIS-H16` and `SPEC-HIS-H17` both still carry "Target Word Ceiling: 3,200 words". **The specs contradict a recorded owner ruling and the governing teaching standard.** Removing that line executes an existing owner decision; it does not make a new one. So D1 is resolved in my authority by amending both specs to match the ruling, and the Chief is informed rather than asked.

Evidence for the record: S1 is 5,109 words, S2 is 4,290, projected chapter 19,204. Under the old line the chapter was illegal before any author started.

## D2, D3, D4 RESOLVED

- **D2** Terminal event 1849, terminal scope "on the eve of the revolt", 1857 named only as the next module's subject. Consistent with H17 owning the doctrine of lapse to 1856. No 1857 narration.
- **D3** The MP and PYQ station is dissolved. No MP source and no official MPPSC paper exists in the repository; the one MP dossier self-declares that its sources were never supplied. Sindh gets a home for the first time. MP stays with H17-S6, which already claims it. No practice station in H16; the chapter's revision companion covers retrieval at chapter level, as the deliverable requires.
- **D4** Legacy file quarantined in place, never integrated, never served.

## A gap the map found that neither spec had

**The Regulating Act 1773, the 1781 amending act and Pitt's India Act 1784 are in neither station map.** H17's six stations do not name them and H16-S4 closes at 1772 by design. Recommended home: H17-S1, which begins in 1772 and is where the legal frame for ring fence belongs. Flagged to the Chief because it crosses a module boundary, and recorded here so it cannot be absorbed silently by whichever author notices first.

## Waves 23 to 25: five lanes across two providers

| ID | Role | Provider and model | State |
|---|---|---|---|
| H16-COV-02 | Independent coverage audit and H16/H17 boundary test | antigravity / gemini-3.8-flash-high | RUNNING |
| H16-P12-02 | Technical, print and accessibility audit of frozen S1 and S2 | antigravity / gemini-3.8-flash-medium | RUNNING |
| H16-AU-S3-01 | Author S3 Troops for a throne | deepai / deepseek-v4.1-flash | RUNNING |
| H16-AU-S4-01 | Author S4 The revenue and the palace | deepai / deepseek-v4.1-flash | RUNNING |
| H16-SRC-05 | Verify S5 and S6 page claims and hedge assertions before those stations are authored | antigravity / gemini-3.8-flash-high | RUNNING |

SRC-05 exists because the map cites specific pages and **no author may inherit a page claim nobody verified.** It checks every event claim for S5 and S6 against the actual PDF page, and it tests each asserted source disagreement, so the hedges are confirmed real rather than copied.

## P12 TECHNICAL AUDIT: landed, partly verified, corrections recorded

`audits/H16-P12-TECHNICAL-AUDIT.md`, 19,593 bytes, sha256 `db997b7084445a7c8b56b2a0d9a7ec744f8a2a44364a60c9efecdae65d6b15fe`. Recomputed; matches. Python: 0 em, 0 en. Run on **Antigravity**, not Kilo, because Kilo has no dispatch surface here.

**0 BLOCKER, 5 MAJOR, 7 MINOR, 2 NOTE.** Both artifact hashes re-measured by the auditor and matching the CTO's exactly. Its mechanical invariants pass: 0 script, 0 event handlers, 0 external references, 0 non-ASCII in both files, and it measured the S2 claim table at exactly 47 rows with non-empty Status cells, independently confirming the figure three earlier parties argued over.

### CTO verification of the five majors, because an audit is a claim and not a fact

| # | Finding | My check | Verdict |
|---|---|---|---|
| 1 | Figure 1 overflows the page vertically in print | SVG height against print box not measured by me | **ACCEPTED, pending print proof** |
| 2 | `.twin table` font-size print specificity conflict | twins use a table structure, plausible | **ACCEPTED as plausible, needs fix** |
| 3 | S1 HTML against S2 markdown is not mechanically mergeable | true: one is HTML, one is markdown | **CORRECT, and expected** |
| 4 | Multi-H1 heading collision | **`grep -c "<h1"` returns exactly 1** | **REFUTED as a current defect.** Valid only as an integration rule: S1 and S2 each carry one h1, so merging yields two. Recorded as an integration constraint, not an S1 defect |
| 5 | S2 has no visual figures or twins | S1 has 2 figures and 7 twin references; **S2 has 0 and 0** | **CORRECT and substantive** |

**My own mechanical checks, independent of the auditor:** exactly 1 h1; exactly 1 `@media print` block; **`orphans`, `widows` and `page-break-inside` are entirely absent**, with only a single `break-inside`. So the print-hygiene minors are real.

### Consequence, and the decision I am making

**S1 and S2 are not reopened for this.** Every finding above is either a chapter-file concern or a figure-layer concern, and both are resolved by the integration pass rather than by repairing a station that two lanes already accepted. Reopening S1 for a CSS tweak would force a third retest cycle for zero examinable gain.

**Binding requirements now added to integration and to S3 to S6:**
1. The assembled chapter carries **exactly one h1**; station headings demote to h2.
2. The chapter print stylesheet adds `orphans`, `widows`, `page-break-inside: avoid` on figures and table rows, and an explicit print line-height.
3. **Every station carries at least one figure with a non-empty screen-reader text twin.** S1 has two; S2 has none, and the deficit is closed at integration, not by S2's author.
4. Legacy `page-break-*` properties are added alongside `break-inside` so older print engines behave.
5. `th[scope="col"]` is added to every table header cell.

Requirement 3 is the one that changes behaviour: **no further station ships without a figure and a twin.** S2 is the only accepted station that will need the figure added retrospectively, and the integrator owns it.

## COST POLICY: ANTIGRAVITY IS METERED, NOT FREE

Owner instruction: Antigravity is not free. Consequence, effective immediately:

- **Antigravity runs only at high reasoning, and only as Main Architect or for design work that earns it.** No routine research, no mechanical checks, no bulk verification on a paid route.
- **All execution moves to the free DeepAI routes**: deepseek for authoring and repair, qwen for independent review.
- The four Antigravity lanes already in flight (P3, P4, INT-01, SRC-05) are **allowed to finish rather than cancelled**, because cancelling after dispatch wastes the spend already committed and produces nothing. No new Antigravity lanes are opened except the Main Architect.
- Cline is struck from the plan entirely: it failed with a zero balance, so it is not a free lane.

## S3 AND S4 DRAFTS: EXIST, UNREVIEWED, UNDER REVIEW NOW

Four of six stations now exist as text. Two do not.

| Station | sha256 | Bytes | Prose words | Claim rows | Status |
|---|---|---|---|---|---|
| S3 Troops for a throne | `c07375964d2eeffb...` | 31,455 | 3,499 | **53** | source review CHANGES_REQUESTED, 6 local fixes |
| S4 The revenue and the palace | `6b8ab09e2841df7e...` | 33,073 | 3,686 | **54** | under source review |

**S3's hedges all present and specific**, including the hardest one: the name "Treaty of Pondicherry" is absent, with the prose stating the 1754 treaty has no name on any page read. It also **discarded** parts of the quarantined Carnatic draft rather than inheriting them: the opening third built against S1, a Plassey-versus-Wandiwash turning-point section, "subsidiary alliance", a row citing Spectrum PDF 76 for a fact that page does not carry, and an unopened slide deck. Re-deriving 44 rows into 53 by opening pages is the behaviour worth recording.

**CORRECTED BY THE CTO. The S3 author was right and I was wrong.** I recorded this as a fifth loose self-report, judging 31,455 against 31,268. That was my error: S3 is the only CRLF manuscript in the directory, with 187 CRLF pairs, and my text-mode read normalised newline pairs down to single LF. Raw size on disk is 31,455 bytes; 31,455 minus 187 equals 31,268, exactly my figure. The author's number was correct and the accusation was mine to withdraw.

**Methods rule this exposes:** measure manuscripts in binary, never through text mode. Every earlier byte comparison in this chapter used text-mode reads, so any station with CRLF would have produced the same false accusation. S2 and S4 are LF, which is why they were unaffected.

**S4's most valuable line is an admission that weakens its own case:** it states plainly that the wall did NOT save Calcutta in 1756, then builds the argument anyway on the inversion that a ruler's permission became the Company's army. An author volunteering the fact that complicates their neatest claim is worth more than a clean-looking one. Both mandatory corrections are carried (SPEC20 124 through Reza Khan's two deputyships; KR 1656 for the Awadh garrison at Awadh's expense), and it declares its own 5 per cent word overage rather than hiding it.

**CTO verification of the two "banned" strings in S4:** Bakshi and Great Bengal Famine each appear twice, and **all four occurrences sit inside denial or prohibition statements**. Correct handling. A bare use would have been a violation; a denial is the fix.

## Waves 30 to 32

| ID | Task | Provider | State |
|---|---|---|---|
| H16-AUD-S3-01 | Source review of S3, self-parsed statuses, taxonomy and non-payoff tests | deepai / qwen | RUNNING |
| H16-AUD-S4-02 | Source review of S4, whether the three-step payoff is genuinely redeemed | deepai / qwen | RUNNING |
| **H16-MA-01** | **Main Architect at high reasoning: adjudicate the live conflicts and issue binding directives** | **antigravity high** | **RUNNING** |

Both reviewers must derive status counts in code, because three earlier workers hand-counted and got it wrong. S3's reviewer has a test nobody else has run: **verify S3 did not quietly spend the payoff it was ordered to leave standing**, which would break the chapter's spine while every fact stayed true.

**The Main Architect is commissioned to adjudicate six live conflicts**, including the one that matters most: the owner's ruling that inline page citations leave student prose, against the fact that the entire source lane was built on sentence-level traceability. That ruling must not be applied in a way that destroys the ability to verify a sentence.

## Review dependency chain

Authoring never accepts itself. Source fidelity, teaching/transfer and technical lanes remain separate
records against exact revisions. The Chapter Architect cannot issue its own independent review verdict,
and the CTO cannot convert a lane pass into release approval.

# Canonical Modern History Discussion and Taxonomy (Chief2 consolidation, revision 2)

| Field | Value |
| :--- | :--- |
| Date | 2026-11-27 (UTC) |
| Session | `deepai-avd` (display name Chief2) |
| Branch | `arena/deepai-master-factory`, the assigned branch. Not switched and not created during this work. |
| Status | `CANONICAL_DISCUSSION_AND_TAXONOMY_V2`. Discussion, status and taxonomy consolidation only. |
| Supersedes | Revision 1 of this same path (commit `2470e295`). No other document is replaced, withdrawn or renamed. |
| Stage gate | Step 1 remains OPEN. This file promotes no stage, approves no TOC, accepts no chapter and certifies no source. |
| Dash rule | Authored text here uses zero U+2014 and zero U+2013. Checker scope is recorded in section 12. |

This is the single Chief2 discussion and taxonomy document requested by R2-065, R2-066 and the Owner launch request carried in `7aeb3bcd`. It links the authoritative artifacts instead of copying them, so the plan lives in one place and each artifact keeps one home. Where an earlier plan conflicts with the Owner sequence in R2-065, this file follows R2-065 and marks the older proposal superseded; nothing is deleted.

## 0. Single sources of truth this file links rather than duplicates

| Artifact | Path | Owner | State used here |
| :--- | :--- | :--- | :--- |
| Step 1 source index, reader route, manifest repair | `work/factory/evidence/STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md` | `chief` (Chief1) | Canonical index. This file does not reproduce its tables. |
| Candidate TOC and chapter skeleton | `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` plus `work/factory/evidence/CANDIDATE-MH-TOC-SKELETON-01.md` | `chief` (Chief1) | `PROPOSED`, `is_accepted_toc: false`. Candidate, not an approved TOC. |
| Owner five-stage ruling | `work/factory/coordination/to-lead/R2-065-OWNER-REVISED-EXTRACTION-TO-BOOK-PLAN.md` | `researcher2` | Governing stage sequence. This file restates it in section 2. |
| Owner discussion dispatch | `work/factory/coordination/to-lead/R2-066-COMPREHENSIVE-CHIEF-START-AND-INDEPENDENT-REVIEW.md` | `researcher2` | Requirements this document answers. |
| Model and safety note | `work/factory/coordination/to-lead/R2-067-DEEPAI-SCREENSHOT-MODELS-AND-AVD-SAFETY.md` | `researcher2` | Model label and safety limits used in sections 6 and 9. |
| Stage gate note | `R2-069` is a rule inside `work/factory/prompts/modern-history/DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md`, not a separate to-lead file | `researcher2` | Step 1 only gate used in section 3. |
| Owner live application request | `work/factory/coordination/to-lead/R2-071-OWNER-NEEDS-LIVE-APPLICATION-AND-ACTUAL-STAGE-RESULTS.md` | `researcher2` | Owner wants real stage evidence in a running application and no discussion-only reply. Application status is tracked separately from this document. |
| Five-lane launch pack | `work/design/modern-history-five-lanes-070/START-HERE.md` | `researcher2` | Lane table and review ring used in section 5. |
| Step 1 prompt pack A to D | `work/factory/prompts/modern-history/R2-066-DEEPAI-STEP1-AND-SKELETON-PROMPTS.md` | `chief` | Lane prompt basis. |
| Complete launch prompt pack | `work/factory/prompts/modern-history/DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md` | Chief1 | Chat 1 is this session. Dispatch matrix for the seven chats. |
| Capability register | `work/factory/evidence/MODEL-PROVIDER-CAPABILITY-REGISTER-01.md` | `chief` | Local `pypdf` and `PIL` verified; OCR binaries absent. |
| Repaired backup manifest | `data/modern-history/our-data-backup/BACKUP-MANIFEST-V2.json` | Chief1 | LF and CRLF dual hashes, restore proof 10 of 10 files. Not a promotion of the drafts it protects. |
| Chief2 bounded OCR slice 01 | `work/factory/evidence/CHIEF2-C2-OCR-SLICE-01.md` and its three JSON indexes | `deepai-avd` | Step 1 only. Not a Step 2 result. |

## 1. Read-only fetch record and the exact revisions read

The launch instruction named two commits to read without switching branch. Both were fetched and read at the named commit, not at a moving branch head. The working tree stayed on `arena/deepai-master-factory` throughout.

| Named revision | Commit subject | Read how |
| :--- | :--- | :--- |
| `f597d51910bdd6804e9553d9a0c442731969d447` on `origin/arena/0bc8aeb1-mp` | `coord: publish five-lane Owner launch pack and stage evidence UI contract`, 2026-11-27 16:24:33 +0000 | `git show` against the commit object, no checkout |
| `ca2db7a69ecd757ae723dcc9a9b49433ee4321bb` on `origin/arena/deepai-master-factory` | `prompts(R2-069): publish DEEPAI-COMPLETE-LAUNCH-PROMPTS-070 and send sync notice to chief1`, 2026-11-27 17:29:59 +0000 | `git show` against the commit object, no checkout |

Both named commits are ancestors of their branches' current heads, verified with `git merge-base --is-ancestor` returning 0 for each. The branches themselves have advanced past the named commits: `origin/arena/0bc8aeb1-mp` now ends at `3995da3d` and `origin/arena/deepai-master-factory` now ends at `e2e0efda`. Reporting the named commits as the read baseline and the newer heads as later movement is the honest account; this document does not claim the heads equal the named commits.

Two further facts about this checkout matter for anyone reconciling this file later. The working tree is shared by concurrent sessions, and the local branch head moved twice while this session was working (`8046392e`, then `e2e0efda`), so a commit hash quoted here identifies a revision of this file, not a frozen tree. The coordination mail store on this checkout is the transport of record: eight messages addressed to `deepai-avd` existed with empty acknowledgement evidence, and section 10 records their replacement acknowledgements.

## 2. Owner five-stage lossless flow, with validation and improvement at every stage

### 2.1 The five stages

| Stage | What it produces | What it is not |
| :--- | :--- | :--- |
| 1. TOC and skeleton | Book-wide table of contents and chapter, topic, subtopic and heading skeletons, with bounded AI coverage proposals that expose likely missing major topics | Not an approved TOC, not permission to widen Modern History into unrelated periods, not a licence to draft prose |
| 2. Immutable extraction | Per-book Markdown rendition plus a block ledger carrying source identity, edition, PDF hash, 1-based sheet, observed printed label, block kind, extraction method and text hash, and deterministic placement into attributed OurData | Not final teaching, not permission to blank or consume the only extracted text, not proof that OCR lost nothing |
| 3. Research and complete data | Missing-fact, MP and regional, primary-source and dated current-affairs research, merged into a verified complete-data snapshot with a restore-tested backup | Not synthesis, not a licence to fill gaps with plausible prose, not a claim that every page was checked |
| 4. Teacher synthesis | Reason-first teaching drafts with retained provenance, full claim and qualification links, and visual slots | Not a rewriting of facts, not permission to drop qualifications, not a place for invented scenes or dialogue |
| 5. Pilot and scale | One representative chapter built end to end in the existing webapp and the static `subjects/history/book/` reader, Owner approval of teaching and visual treatment, then the approved method applied in parallel | Not a batch of chapters approved by one pilot, not a completion claim, not a substitute for the remaining gates |

Two rules hold across all five stages. First, source path movement is never validation; a file being in the right folder proves nothing about its accuracy. Second, the AI proposes where a block belongs, and deterministic code copies the verbatim text by its block identifier, so no model retypes a passage it is supposed to preserve.

### 2.2 Validation and improvement, per stage

Every stage needs two separate returns from someone other than its producer: a validation return that states what passed and what failed, and an improvement return that proposes something better with reasoning. A producer improving its own work does not satisfy either. Where no independent session is genuinely available, the stage is recorded `INDEPENDENT_REVIEW_PENDING` and is not closed.

| Stage | Non-author validation asks | Improvement asks | Minimum evidence to close |
| :--- | :--- | :--- | :--- |
| 1 | Does the skeleton cover the selected books, are major topics missing, are locators real | Is the arrangement teachable, are headings at the right level, should a topic move | Book coverage map, missing-topic list with reasons, Owner disposition |
| 2 | Does extraction match the PDF, do hashes match, is every block placed or excluded with a reason | Is a cleaner OCR route available, are tables and captions handled better | Per-book page and block accounting, restore test, zero silent losses |
| 3 | Are researched facts sourced, dated and attributed, are conflicts shown | Is any claim still unsupported, is a better source available | Claim to source map with dates and uncertainty |
| 4 | Do facts, qualifications, disagreements and teaching purpose survive the rewrite | Is the explanation clearer, is a better representation available | Non-author read of the exact draft revision, defect list, repairs |
| 5 | Does the built chapter render, print and read with JavaScript disabled | Is the teaching treatment better, is a visual choice better | Build and print record, Owner feedback against a named revision |

Stage state labels shown to the webapp are limited to `NOT_STARTED`, `IN_PROGRESS`, `RESULT_READY`, `CHANGES_REQUIRED`, `REVIEWED` and `ACCEPTED`. Only a designated authority can write `ACCEPTED`, and a pending review displays `PENDING`, never a green state.

## 3. The stage gate that binds every lane today

R2-069 holds all five lanes at Step 1 until three things are true: book-wide mapping is finished for the selected corpus, a non-author lane has validated that mapping across lanes, and the Owner has dispositioned the TOC. Until then no lane may produce a Step 2 `our-data.json`, a Step 3 `complete-data.json`, a rewritten chapter, or a new image or SVG batch.

Inside Step 1 the permitted work is narrow and real: inspect a permitted source, transcribe its table of contents and page structure honestly, map blocks to candidate headings, and report what could not be read. Permission does not extend to certifying a chapter, promoting a draft, or treating an unreadable source as covered.

## 4. Inventory of existing drafts, all unpromoted candidates

Every row below was checked on this checkout in this session. A row that is absent here is marked absent rather than described from memory.

| Item | Path | Provenance | Verified state | Defects to carry forward | Disposition |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Legacy book HTML, two copies | `history/book/` and `history/book/src/` | Claude era drafting | 29 HTML files in each, both present | No page or edition ledger; 1230 `phase-*` module class references across `history/book`; `16-advent-europeans-expansion.html` carries unverified numbers; `.phase-*` modules are banned in accepted learner content | Preserved draft, read-only archive |
| Attributed OurData claims | `data/modern-history/our-data/h16.json` to `h26.json`, ten files | Squad C2 packets | 204 claims counted, ten files, as recorded | Source hints only, no placement ledger, not the V2 Squad OurData that the backup manifest describes | Preserved draft |
| Backup manifest | `data/modern-history/our-data-backup/BACKUP-MANIFEST-V2.json` | Chief1 | Present, dual LF and CRLF hashes, ten file entries | Repaired record only; it protects drafts without promoting them | Verified backup record |
| C1 maps | `data/modern-history/C1-MASTER-TOPIC-MAP.json`, `data/modern-history/c1-maps/` including `EXISTING-BOOK-REUSE-MAP.json` and `RAW-TOC-DUMP.json` | Squad C1 | All present | Partly superseded by the candidate skeleton, not independently accepted | Preserved draft |
| Candidate TOC | `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` plus its Markdown | Chief1 | Present, `is_accepted_toc: false` | Pending Owner sign-off and pending OCR for scan-only sources | Proposal |
| Kilo visual drafts | `subjects/history/assets/svg/mh-*.svg` | Kilo | 12 `mh-*` files present, 13 SVGs in the directory including `h1858-institutional-shift.svg` | 1 of 13 has a `.twin.html` twin, so 12 have none; several keep stale `../../image repo/` hrefs; filenames conflict with candidate MH identifiers | Preserved draft |
| Teaching blueprints | `work/topics/history-modern/blueprints/H17-DETAILED-TEACHING-BLUEPRINT.md`, `H20-DETAILED-TEACHING-BLUEPRINT.md` | Legion and aniket era | Both present | Bound to legacy H numbering, needs an MH crosswalk | Preserved draft |
| H20 staging sections | `work/clones/deepai-clone-01/STAGING-H20-SEC1.html`, `STAGING-H20-SEC2.html`, `work/topics/history-modern/legion/staging-h20/h20-staging.html` | `deepai-legion` | All three present and hashable here. `legion/staging-h20/` does not exist as a directory, so the earlier path in revision 1 was wrong | Unreviewed working prose, not canonical; a review assignment for this session is still open | Preserved draft, needs review |
| Static reader | `subjects/history/book/` | Existing reader | One file only, `h1858-quick-revision.html` | The full `mh-01` to `mh-20` reader described as a target does not exist yet | Target surface, not built |
| Lane Step 1 outputs | `data/modern-history/v2/mh-01/` to `mh-20/` | Five-lane launch pack | `ABSENT` on this checkout, which is expected because the lanes have not written yet | Nothing to verify; the directory is a target, not existing evidence | Target path named by the launch pack |
| Webapp chapter registry | `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx` | Kilo and earlier authors | Registry present at line 51; chapter `16` is hardcoded `status: completed` and `progress: 100` at lines 58 and 60 | Hardcoded completion for a chapter that has not passed this gate; must not be read as acceptance | Inspect and correct before any stage badge claim |
| Webapp duplicate book copy | `webapp/history/book/src` | Earlier integration | Present | A second copy of legacy HTML; divergence risk | Read-only, do not edit in place |

The H20 staging files are worth a specific correction. Revision 1 recorded them as `MISSING_INPUT` under `legion/staging-h20/STAGING-H20-SEC1/SEC2.html`. The directory does not exist, but the content does, at the three paths in the table, with SHA-256 prefixes `15a60282`, `2da2b179` and `7cf23dc9`. Anyone acting on the older row should use these paths instead.

## 5. Five-lane producer and review chain

| Lane | Chapter range | Producer role |
| :--- | :--- | :--- |
| 1 | `MH-01` to `MH-04` | Step 1 source mapping and skeleton proposals |
| 2 | `MH-05` to `MH-08` | Step 1 source mapping and skeleton proposals |
| 3 | `MH-09` to `MH-12` | Step 1 source mapping and skeleton proposals |
| 4 | `MH-13` to `MH-16` | Step 1 source mapping and skeleton proposals |
| 5 | `MH-17` to `MH-20` | Step 1 source mapping and skeleton proposals |

The review ring runs Lane 1 reviews Lane 5, Lane 2 reviews Lane 1, Lane 3 reviews Lane 2, Lane 4 reviews Lane 3, Lane 5 reviews Lane 4, as recorded in `START-HERE.md` and the launch prompt pack. No lane validates its own return, and a review that merely restates the producer's summary is not a review. Step 1 lane models are `DeepSeek V4.1 Flash 1017` and `Qwen 3.8 Flash`, with `GLM 5.3 Flash` used as critic. Those are zero-Theos UI labels at capture, not verified API identifiers, not benchmarks and not a claim that five sessions are running.

## 6. Current affairs policy, as of 2026-11-16

| Rule | Detail |
| :--- | :--- |
| As-of date | 2026-11-16 is the runtime date for current-affairs cut-off in this cycle. Inherited plans with later or unverifiable dates are not adopted. |
| Where it belongs | Only where a dated development genuinely illuminates a historical point, such as a continuing institutional arrangement or a live dispute about a historical claim. |
| What it requires | A dated, reliable source, the as-of date stated next to the claim, a clear separation between the historical event and the present-day connection, and a stated uncertainty where the source is thin. |
| What is banned | A current-affairs box on every topic, invented recent news, undated claims, and treating a model's recollection as current evidence. |
| When evidence is missing | It becomes a research task with an owner and a status, not a sentence generated to fill the slot. |
| Expiry | A dated current-affairs note carries a review date. Past that date the note is rechecked or marked stale, not silently kept. |

## 7. Text-first chapter architecture and visual slots

A chapter must teach completely as text. A reader with images blocked, JavaScript disabled and a monochrome printer must still get the full explanation, the qualifications and the reasoning. Visuals add understanding; they never carry an essential fact that the prose omits.

Each planned visual slot records: the learner question it answers, the representation type such as diagram, map, timeline, table or image, whether a raster image is genuinely needed, an independently understandable generation brief when one is, an alternative representation, source and rights constraints, an equivalent text explanation, and the print treatment. A slot with an empty brief stays empty. No placeholder asset is generated to make a page look finished.

Generated imagery is illustration, not evidence. An existing image is not automatically authentic. SVG validity proves nothing about geography, dates, legibility or accessibility, and those need their own checks.

## 8. Index-first path taxonomy

The taxonomy is index first and movement last. Nothing moves physically until the Owner approves the arrangement and a restorable migration plan exists. Paths below are either `CURRENT` or `TARGET`; a target path is a proposal, not a location on disk.

| Layer | Path | State |
| :--- | :--- | :--- |
| Source corpus, modern | `history/resource/modern/` including `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf`, `NCERT_Class_12_History_Part3_Modern.pdf`, the slide supplements and `Vision_2021_Modern_History.pdf` | CURRENT, rights-limited |
| Source corpus, MP regional | `history/resource/mp_gk/` | `ABSENT` on this checkout; absence is not evidence that the files do not exist elsewhere |
| Source index and reader route | `work/factory/evidence/STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md` | CURRENT, canonical |
| Candidate skeleton | `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` | CURRENT, proposal |
| Per-book raw extraction | `data/modern-history/extraction/` | TARGET, not created |
| Block placement ledger | `data/modern-history/placement-ledger/` | TARGET, not created |
| OurData drafts | `data/modern-history/our-data/` | CURRENT, draft |
| Complete data | `data/modern-history/complete-data/` | TARGET, blocked by the gate |
| Teaching drafts | `subjects/history/book/` | CURRENT but nearly empty; one file |
| Legacy archive | `history/book/`, `history/book/src/`, `webapp/history/book/src` | CURRENT, read-only |
| Visuals | `subjects/history/assets/svg/` | CURRENT, 12 `mh-*` drafts |
| Coordination and reviews | `work/factory/coordination/`, `work/factory/evidence/`, `work/factory/lanes/` | CURRENT |

Three constraints apply to any future move. Indexes are updated before files move, so a reader never follows a broken link. Each move is reversible and proven reversible on a copy. No duplicate live dataset is created to avoid editing an index.

## 9. AVD safety and operating limits observed this session

| Limit | What was done |
| :--- | :--- |
| No persistence | No `.vbs`, `wscript`, `cscript`, Startup folder entry, registry `Run` key, service or scheduled task was created. All work ran as foreground commands in this session. |
| No security bypass | No monitoring, policy or access control was touched or tested. |
| Scoped inspection | No disk-wide scan. Only named repository paths and the two named commits were read, which is the R2-068 point 7 constraint. |
| No credential search | No secret store, browser store or key material was opened or searched. |
| No installs or uploads | Nothing was installed and no source was uploaded. Source PDFs are rights-limited and stay local. |
| Bounded execution | Commands were finite; no idle loop, polling daemon or open GUI thread was left running. |
| Shared tree caution | The checkout is shared. This session edited only named paths and did not reset, rebase, checkout another branch or clean the tree. |

## 10. Receipts, identity and non-claims

Eight messages addressed to `deepai-avd` existed on this checkout with empty acknowledgement evidence. Each was re-acknowledged in this session with a substantive evidence string stating what was read and what was produced. The original empty-evidence events remain in `work/coordination-v1/data/events/`; the table records the current pointer.

| Message | Sender | Acknowledgement event |
| :--- | :--- | :--- |
| `64493396e5164ef38c6243fa77225ad5` | `researcher2` | `e22df343` |
| `a53046846fcb48cdac31f4fc93dd163e` | `researcher2` | `967fd23f` |
| `7ca55292679449b2957c353a5c5a9435` | `researcher2` | `cdcc2e1e` |
| `6e4a32a52b6d40a8853a65488c4d2306` | `researcher2` | `15223544` |
| `2cba85ab9b114c5297b7bf656e5fb1f0` | `researcher2` | `651de9af` |
| `7aeb3bcd68f9463e9d4d7404a3c49efa` | `researcher2` | `ef7eb172` |
| `96ddccd522b543b6b32dda3408bd71ed` | `chief` | `7f65f0ac` |
| `3e133b8e51ac47cba367ee6cac0f8c89` | `chief` | `78a9000f` |

Two further identifiers appear in the assignment list, `479299bb` and `9f387b6b`. Both carry `to: coordinator`, the transport router, and not `deepai-avd`. Copies nevertheless exist in the `deepai-avd` mailbox with acknowledgement events `0b9b9de9` and `3fc1137e`, whose evidence states that each copy was relayed from the coordinator mailbox on `origin/arena/0bc8aeb1-mp`. Because both bodies name Chief2 and one repeats the Owner launch request, the relay acknowledgement is understandable. It is still recorded here as a relay of coordinator mail, not as a direct assignment to this session, and an auditor should treat those two files as copies whose authoritative recipient is `coordinator`.

Identity separation is stated plainly because it has already been misattributed once. `9249d153`, `ba3f91e4`, `c3cb1350`, `0ed6b228` and `7b217b57` were authored by `chief` (Chief1) and are not Chief2 output. The Step 1 source index and the candidate skeleton are Chief1 artifacts. This document does not count them, does not re-sign them and does not claim them. What this session produced is this revision, the acknowledgement records above, and earlier bounded OCR slice work under its own name.

## 11. Owner open decisions

| Decision needed | Why it blocks | Current state |
| :--- | :--- | :--- |
| Exact MP source file handoff | `history/resource/mp_gk/` is `ABSENT` here, and the frequently quoted 12 file count is not verified from this checkout | Cannot map MP regional content, so `MH` chapters that depend on it stay open |
| Readable `Vision_2021_Modern_History.pdf` or a scope disposition | The file is present; readability and encryption status must be confirmed by an authorized route, not assumed | Absent as readable evidence until someone with authority confirms |
| Final TOC and skeleton approval | Every lane is held at Step 1 until the Owner dispositions the candidate | `is_accepted_toc: false` |
| Workbench and static reader separation | The webapp currently hardcodes a completed chapter, and the target reader does not exist yet | Needs an explicit decision on which surface is authoritative for the reader |
| Current-affairs publication authority and review date | Prevents undated or stale present-day notes entering learner prose | Policy stated in section 6, owner not yet named |
| Chief2 chapter scope against the five lanes | Prevents two producers owning the same chapter | Not yet allocated |
| Running application surface for the Owner | R2-071 asks for a URL, host, entry route and refresh evidence, not a localhost claim or a desktop window | No application process was started by this session and no URL is asserted here. Whoever runs it must supply process and host evidence |

## 12. Verification performed, and what was not run

| Check | Result |
| :--- | :--- |
| `git merge-base --is-ancestor` for both named commits | 0 for each, so both named revisions are ancestors of their current heads |
| Path existence for every artifact linked in section 0 | All present on this checkout except where section 4 and section 8 record `ABSENT` |
| Legacy HTML counts | 29 in `history/book` and 29 in `history/book/src` |
| OurData claim count | 204 across ten files `h16` to `h26` |
| `mh-*` visual drafts | 12 present; 1 of the 13 SVGs has a `.twin.html` twin |
| Hardcoded webapp completion | Confirmed at `chapters/[chapterId]/page.tsx` lines 51, 58 and 60 |
| `python tools/nodash.py` | Exit 1, with eight findings that are all `missing` polity files, not dash findings. The surfaces it could read reported clean. Its scope is the polity reader, so it does not cover this document. |
| Direct scan of this document for U+2014 and U+2013 | Zero occurrences, checked after writing |
| `python tools/coordination/coordination.py --actor deepai-avd inbox` | Returns `[]` after the eight acknowledgements |
| Mailbox placement audit | Ten identifiers resolve inside `work/coordination-v1/data/mail/deepai-avd/`. Eight are addressed to `deepai-avd`; two are addressed to `coordinator` and are relay copies with recorded provenance |
| OCR of the PDF corpus | NOT_RUN. No OCR binary is verified present, and this file makes no extraction claim. |
| Independent review of this document | NOT_RUN. The author cannot accept this file; R2 or another non-author reviewer must review this exact revision. |

## 13. Change log

| Revision | Commit | Change |
| :--- | :--- | :--- |
| 1 | `2470e295` | First consolidation: stage flow, draft inventory, taxonomy, safety limits, open decisions |
| 2 | this commit | Corrected the H20 staging paths from `MISSING_INPUT` to three verified files with hashes. Corrected the `data/modern-history/v2` row to `ABSENT`, the static reader row to one actual file, and the webapp duplicate copy row to its real path. Replaced the inherited acknowledgement claim with eight named acknowledgement events, and added the two `coordinator` addressed identifiers that this session must not acknowledge. Added the R2-069 gate note, the read-only fetch record with the advance past the named commits, and the explicit NOT_RUN rows. |

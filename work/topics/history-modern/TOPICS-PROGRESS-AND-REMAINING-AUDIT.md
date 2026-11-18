# Topics Progress and Remaining Audit

**Audit owner:** Quality and Operations Auditor, Modern History and AVD Curriculum
**Audit date:** 2026-11-18
**Repository:** `C:/Users/AkshatSinha/Documents/avd/mppsc avd`
**Branch:** `arena/deepai-master-factory`
**Audited head:** `4861ab91`
**Scope:** H16, H17, History 1858 (Crown Rule), Polity Article 136 (Special Leave Petition)
**Invariant:** pure ASCII, zero em dashes (U+2014), zero en dashes (U+2013)

---

## 1. Definitive answer

**No topic is 100 percent complete end to end through P0 to P16.**

No topic has passed all phases, all gates, Gate F, and release. The highest honest state in the repository
is H16 at about 60 percent, and even H16 still has unapplied review fixes, empty scene-plate slots, stale
webapp copies, no signed P10.5 regression, no P11 cross-chapter pass, and no P16 benchmark.

| Topic | Honest state | Audited completion | 100 percent end to end |
| --- | --- | ---: | --- |
| H16 Advent of Europeans and British Expansion | Strong draft, six stations assembled, open fixes and visual gaps | 60% | NO |
| H17 Constitutional and Administrative Acts | Design and acceptance suite only | 20% | NO |
| History 1858 Crown Rule | Teaching and technical closed at r4, release held | 46% | NO |
| Polity Article 136 SLP | Evidence, quick revision, one visual, no assembled chapter | 45% | NO |

The completion figure is the unweighted mean of the 17 phase rows P0 to P16. The four sub-gates
(P1.5, P2.5, P7.5, P10.5) are folded into their parent phase for readability, except that P10.5 is
explicitly called out in each topic section because it is unrun everywhere. The governing protocol is
`work/MASTER-UNIFIED-PHASE-PROTOCOL.md`, which defines 21 stops. This report maps those stops to the
17 labels the owner requested.

**Hard truth:** no topic has all seven Gate F sweeps. No topic has a release record. No topic has a
P16 scorecard. The repository currently contains a strong H16 pilot, a well-designed H17 shell, a
bounded and heavily qualified 1858 draft, and a solid Article 136 revision asset. That is real work.
It is not a finished product.

---

## 2. How the percentages were derived

Each phase receives a 0 to 100 state score from artefacts and evidence on disk, not from labels,
commit messages, or the webapp registry.

| Score | Meaning |
| ---: | --- |
| 0 | No artefact and no executed check |
| 25 | Intent or plan only |
| 50 | Partial artefact, material gaps |
| 75 | Substantially complete, one or more verification gaps |
| 100 | Artefact exists and the phase gate has evidence of execution and sign-off |

Phase points are averaged equally. This deliberately does not reward long prose. A chapter can have
130 KB of HTML and still lose most of its points at P7, P10.5, P11, P14, and P16 if those gates never ran.
The percentages are therefore operational readiness estimates, not literary quality scores.

---

## 3. Snapshot of all four topics

| Capability | H16 | H17 | 1858 | Art 136 |
| --- | --- | --- | --- | --- |
| Topic charter or specification | Yes | Yes | Yes | Yes |
| Station map | Yes, six stations | Yes, six stations | Bounded one-slice charter | Yes, four stations |
| Source ingestion file | Yes | No dedicated file | Yes, 4 textbooks | Yes, bare text plus Laxmikanth |
| Claim ledger | 373 claims | 115 seeded, no ledger file | 18 evidence units | 12 claims |
| Verified claims | 345 verified, 10 pending, 18 conflicted | 108 READ, 3 CONFLICT, 4 GAP, 7 DROP | 17 verified, 1 inference | 10 opened, 2 pending |
| Manuscripts | S1 to S6 smart manuscripts | None | One r4 draft | Quick revision, no full modules |
| Master HTML | Yes, 6 stations | None | Draft r4 only | None |
| SVG assets | 6 of 6 required | 0 of 6 | One 5-row matrix, not 7 | 1 of 2 specified |
| Scene plates | 20 placeholder slots, 0 images | 0 | Scene not approved | Not applicable |
| Independent reviews | S1 to S6 source, S1 and S2 teaching, P12 tech | None executed | Source, teaching, technical, progression | Evidence only |
| Webapp mount | Present but stale | None | None | None |
| Release | Blocked | Not started | Held | Not started |

---

## 4. Topic H16: Advent of Europeans and British Expansion, 1498-1849

### 4.1 What is done

| Item | Verified state | Evidence |
| --- | --- | --- |
| Six station designs | Complete revised station map | `work/topics/history-modern/h16/REVISED-STATION-MAP.md`, 55,261 bytes |
| Station manuscripts S1 to S6 | All six smart manuscripts exist | `h16/manuscripts/H16-S1-SMART-MANUSCRIPT.md` through `H16-S6-SMART-MANUSCRIPT.md`, 7,348 words total |
| Long-form station manuscripts | S2 to S6 also exist in long form | `S2-dutch-english-entry.md`, `S3-troops-for-a-throne.md`, `S4-revenue-and-palace.md`, `S5-two-reformed-armies.md`, `S6-treaty-and-annexation.md` |
| Central claim KB | 373 claims seeded | `h16/ledger/H16-TRACK-A-CLAIM-KB.md` |
| Claim status distribution | 345 verified, 10 pending, 18 conflicted | Ledger header and row status scan |
| S1 to S4 consolidated evidence table | 231 claim rows | `h16/audits/H16-CLAIM-EVIDENCE-TABLE.md`: S1 77, S2 47, S3 53, S4 54 |
| S5 evidence table | 170 claim rows | `h16/audits/H16-S5-CLAIMS.md` |
| S6 evidence rows | 67 rows in the ledger and S6 review | `H16-S6-SMART-MANUSCRIPT.md` and central ledger |
| Six SVG vectors | All six exist and parse as XML | `history/assets/svg/svg-h16-s1-...` through `svg-h16-s6-annexation-frontiers.svg` |
| SVG quality checks | XML parse passed for all six | Audited this session with ElementTree |
| Master v2 HTML | All six stations, compendiums, 131,519 bytes | `history/book/src/16-advent-europeans-expansion-v2.html`, 14,749 words |
| Embedded vector count | Six `img` references, one per station | Lines 170, 355, 580, 760, 1002, 1263 of the master HTML |
| Zero-dash invariant | 0 em dashes, 0 en dashes in master HTML | Audited this session |
| Source review coverage | S1, S2, S3, S4, S5, S6 all have source review records | `audits/H16-R1-SOURCE-REVIEW.md` to `audits/H16-R5-S6-SOURCE-REVIEW.md` |
| Teaching review coverage | S1 and S2 have teaching review and retest records | `audits/H16-RV-S1-*` and `H16-RV-S2-*` |
| P12 technical audit | A technical audit exists | `audits/H16-P12-TECHNICAL-AUDIT.md` and `h16/audits/P12-PRINT-ACCESSIBILITY-AUDIT.md` |
| Webapp copy | A chapter copy exists under the Next.js tree | `webapp/history/book/src/16-advent-europeans-expansion-v2.html` |
| Next build artefact | A production build exists | `webapp/.next/BUILD_ID` is `8B8T6k1VqyyAR1YUiSmPe` |
| MP depth content | Mahidpur, Mandasor, Asirgarh, Gwalior and Holkar material is present | S5 and S6 station content |

This is substantial work. H16 is the only topic with a complete six-station HTML and a complete
six-vector set. The problem is not that nothing exists. The problem is that several gates are being
reported as complete when the underlying evidence is stale or conditional.

### 4.2 What is genuinely left in H16

#### A. Six required S6 fixes are not applied

The independent S6 review at `work/topics/history-modern/h16/audits/H16-R4-S6-SOURCE-REVIEW.md`
returns CONDITIONAL PASS with six required fixes. The current smart manuscript and the current master
HTML still carry the old wording. This is a direct, checkable gap, not an opinion.

| Fix | Current text | Required change | Current status |
| --- | --- | --- | --- |
| R4-F1 | HTML line 1290: "1838: Lord Auckland forces a Subsidiary Treaty" | Separate the 1838 protectorate treaty from the February 1839 Subsidiary Treaty | NOT APPLIED |
| R4-F2 | HTML line 1296: "June 1843" | Drop "June"; canonical sources give 1843 only | NOT APPLIED |
| R4-F3 | HTML lines 1297, 1419, 1510: bare "Peccavi" | Hedge as reported anecdote, "is said to have", and drop diary dispatch phrasing | NOT APPLIED |
| R4-F4 | HTML line 1306: "Captured Lahore in 1799 from Afghan ruler Zaman Shah" | Both witnesses say appointed governor by or with the help of Zaman Shah | NOT APPLIED |
| R4-F5 | HTML line 1331: trigger omits Sher Singh | Add Sher Singh, sent to suppress Multan and then joined the revolt | NOT APPLIED |
| R4-F6 | HTML line 1228 and MS line 8: "eleven-year-old" Duleep Singh | Duleep Singh was ten in March 1849 | NOT APPLIED |

Non-blocking review notes also remain outstanding:

- NOTE-1: both canonical sources list Buddelwal as a fifth First Anglo-Sikh War engagement. The chapter
  teaches four major battles. The ledger should record the fifth engagement.
- D-1 to D-5: Miani day, 2,200 versus 20,000 figures, Fuleli riverbed, 22nd Cheshire naming, boat-bridge
  detail, "Battle of the Guns" nickname, Chillianwala day, 29 March 1849 day, Bombay Presidency
  incorporation, Fauj-i-Khas unit name, Allard and Ventura roster, and "Elphinstone's army" all need
  ledger annotations as uncanonical but historically sound.

The separate file `audits/H16-R5-S6-SOURCE-REVIEW.md` reviews the older long manuscript
`S6-treaty-and-annexation.md`, not the current smart manuscript. It lists F1 to F9 and a 91 of 100 score.
It should not be confused with the six fixes above.

#### B. Visual scene plates are placeholders, not images

The master HTML contains all 20 scene-plate captions and filenames, but every scene figure is an empty
`div.img-slot` with text inside it. There is no `<img>` tag in any scene figure. A directory scan found
zero `h16-*.jpg` files under `image repo/` or `history/assets/img/`.

| Measure | Result |
| --- | ---: |
| Scene figures declared | 20 |
| Scene figures with a real image | 0 |
| SVG figures with a real asset | 6 |
| Scene JPG files found | 0 |

Consequence: P7 is not done. The chapter has excellent vector scaffolding and zero cinematic scene
plates. The Chief 2 and Omni Flow image suite is still an external dependency.

#### C. P12 print and accessibility proof is stale and internally contradictory

Two P12 records disagree:

- `h16/audits/P12-PRINT-ACCESSIBILITY-AUDIT.md` says all checks pass, but its line references and its
  two-SVG inventory belong to the old single-station file, not the current six-station, six-SVG file.
- `audits/H16-P12-TECHNICAL-AUDIT.md` finds five major and seven minor issues, including an oversized
  unbreakable figure, a print font-size specificity collision, missing table-row break protection,
  missing legacy `page-break-*` properties, and no orphan or widow control.

What is missing for a real P12 pass:

1. A print proof generated from the current 131 KB file, not the old 42 KB file.
2. A genuine A4 PDF page-by-page inspection for clipped figures, orphan headings and table splits.
3. A screen-reader reading-order pass on the current file.
4. A greyscale contrast check on all six SVG maps and matrices.
5. Resolution of the five major P12 technical findings.

#### D. Claim conflicts and pending rows are still open

The ledger is honest: 345 of 373 claims are verified, 10 are pending, and 18 are conflicted. That
means 28 claims, or 7.5 percent, are not verified. The chapter cannot pass Gate F Sweep F1 while any
claim is unverified unless the owner grants a written scope waiver. No such waiver exists.

#### E. Phases P8, P9, P10.5, P11 and P16 have no closing artefact

| Phase | State | Why |
| --- | --- | --- |
| P8 depth enhancement | Partial | MP depth is present in prose, but there is no `P8-DEPTH-ENHANCEMENT.md` and no closure record |
| P9 editorial and dash guard | Partial | Zero-dash and locator removal are real, but no P9 sweep record exists and S6 wording fixes are open |
| P10.5 regression | NOT RUN | No full-suite regression after repairs |
| P11 cross-chapter | NOT RUN | No H16 to H17 or H16 to Polity 01a consistency record |
| P16 benchmark | NOT RUN | No 100-point scorecard |

#### F. The webapp mount is stale and the build is not evidence for the current file

This is a material operational finding.

| File | SHA-256 prefix | Bytes | Modified |
| --- | --- | ---: | --- |
| `history/book/src/16-advent-europeans-expansion-v2.html` | `535bd4e7` | 131,519 | 21:57 |
| `webapp/history/book/src/16-advent-europeans-expansion-v2.html` | `ca066989` | 131,567 | 21:32 |
| `webapp/.next/standalone/history/book/src/16-advent-europeans-expansion-v2.html` | `ca066989` | 131,567 | 21:32 |

The source and webapp copies differ. The build output contains the older copy. The build ID is real,
but it is not a build of the latest canonical file. A green build of a stale copy does not satisfy P14.

The webapp chapter registry also makes claims that the audit evidence does not support:

- `status: 'completed'`
- `progress: 100`
- `reviewLanes: 'All 6 Stations Independent Dual-Lane Reviewed and Accepted (100% PASS)'`

Those strings are in `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx`. They are false
against the source reviews, the unapplied S6 fixes and the empty scene plates. A learner-facing status
block must not ship with invented completion. This is a repository integrity issue, not a formatting
preference.

The registry lists only three SVGs, while six exist. That is a smaller mismatch but confirms the
registry was not regenerated from the current artefact.

### 4.3 H16 phase ledger

| Phase | Score | Status | Basis |
| --- | ---: | --- | --- |
| P0 Setup and identity | 100 | DONE | Spec, mapping register, boundaries |
| P1 Source ingestion and validation | 100 | DONE | Sources present, fact validation, reviews |
| P2 Syllabus and station construction | 100 | DONE | Revised six-station map |
| P3 Coverage and gap analysis | 85 | MOSTLY DONE | Coverage audit and gap file exist, not refreshed after S6 |
| P4 Modality and visual planning | 80 | PARTIAL | Visual plan exists, no P4 sign-off record |
| P5 Teaching blueprint | 80 | PARTIAL | Integration spec exists, no final blueprint for current six-station build |
| P6 Content authoring | 85 | PARTIAL | Six manuscripts and HTML, S6 fixes open |
| P7 Visual production and consolidation | 45 | PARTIAL | Six SVGs, zero of twenty scene plates |
| P8 Depth enhancement | 25 | PARTIAL | MP depth in prose, no P8 closure |
| P9 Editorial and dash guard | 70 | PARTIAL | Invariants pass, no P9 record, S6 wording open |
| P10 Quad-lane validation and regression | 60 | PARTIAL | Source reviews strong, no consolidated quad-lane or P10.5 regression |
| P11 Cross-chapter consistency | 0 | NOT RUN | No record |
| P12 Print and accessibility | 40 | PARTIAL | Stale or contradictory audits, no current PDF proof |
| P13 Final assembly | 75 | PARTIAL | One HTML with six stations, not final due open fixes |
| P14 Webapp mount and build | 45 | PARTIAL | Stale copy and stale build, registry overclaims |
| P15 Learner feedback simulation | 35 | PARTIAL | S1 and S2 transfer work, no whole-chapter blind test |
| P16 Benchmark and system learning | 0 | NOT RUN | No scorecard |

**H16 completion: 60 percent.**

### 4.4 H16 verdict

H16 is a strong pilot and the closest topic to completion. It is not release ready. The shortest honest
path is:

1. Apply the six S6 fixes to both the smart manuscript and the master HTML.
2. Re-scan ASCII, inline locators and XML after the fixes.
3. Generate the 20 scene plate images or formally revise the visual plan to remove them from scope.
4. Resolve the 28 non-verified claims or document a bounded waiver.
5. Run P8, P9, P10.5, P11 and P12 against the current 131 KB file.
6. Regenerate the webapp copy, rebuild, and test the real route.
7. Replace the webapp 100 percent registry with measured state.
8. Run P15 and P16, then Gate F.

---

## 5. Topic H17: Constitutional and Administrative Acts, 1773-1853

### 5.1 What is done

| Item | Verified state | Evidence |
| --- | --- | --- |
| Module specification | Exists | `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md`, 7,202 bytes |
| Station map | Complete design, 89,545 bytes | `work/topics/history-modern/h17/H17-STATION-MAP.md` |
| Station count | Six stations, mechanism order not date order | S1 Parliament builds a leash, S2 renewals, S3 buffers and garrisons, S4 supremacy to annexation, S5 district administration, S6 legal and military order |
| Seeded claims | 115 exact claim rows | 16 S1, 26 S2, 18 S3, 16 S4, 16 S5, 23 S6 |
| Claim gates | 108 READ, 3 CONFLICT, 4 GAP, 7 DROP | Station map section 8 |
| BDD acceptance suite | 74 scenarios | `h17/H17-BDD-SPECS.md`, 41,166 bytes |
| BDD feature groups | Six groups: constitution, policy, administration, Central India, voice, production and evidence | BDD sections 1 to 7 |
| Word budget | 3,700 words proposed | Station map section 2.2, above the stale 3,200 ceiling |
| Boundary with H16 and H18 | Explicit | H16 owns war and treaty, H17 owns statute and machinery, H18 owns revenue settlements |
| Central India gap | Recorded honestly | Agency 1854, Indore headquarters and first Agent need source verification |
| Visual requirements | Six required visuals V1 to V6 specified | But no SVG files exist |

This is a good design package. The station map is genuinely detailed and the BDD suite is executable
in form. None of it is a chapter.

### 5.2 What is left

| Missing item | State | Consequence |
| --- | --- | --- |
| Main Architect approval of station map and BDD suite | NOT OBTAINED | Design is explicitly "AWAITING MAIN ARCHITECT APPROVAL" |
| Dedicated source ingestion dossier | NOT CREATED | Claims cite pages inside the station map, but P1 has no standalone ingestion artefact |
| Claim ledger file | NOT CREATED | 115 seed claims exist only inside the map; `audits/H17-CLAIM-EVIDENCE-TABLE.md` does not exist |
| Claim verification | NOT RUN | READ means a page was read at design time, not independently verified |
| Manuscripts S1 to S6 | NOT STARTED | Zero prose files |
| SVGs V1 to V6 | NOT STARTED | Zero H17 SVG files on disk |
| Text twins | NOT STARTED | None |
| Master HTML | NOT STARTED | No H17 chapter file |
| Webapp mount | NOT STARTED | None |
| BDD execution | NOT RUN | All 74 scenarios unexecuted because no chapter exists |
| Independent reviews | NOT STARTED | None |
| Learner tests | NOT RUN | None |

A Kilo SVG work order exists in `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md`, but it
mixes H17 labels with 1857 revolt content and no H17 SVG has been delivered. The Legion status ledger
records two payloads as received and queued, not completed. Do not count queued work as done.

### 5.3 H17 phase ledger

| Phase | Score | Status | Basis |
| --- | ---: | --- | --- |
| P0 Setup and identity | 90 | MOSTLY DONE | Spec and station map, approval pending |
| P1 Source ingestion and validation | 35 | PARTIAL | Source pages named, no ingestion dossier, no P1.5 gate |
| P2 Syllabus and station construction | 90 | MOSTLY DONE | Strong six-station map, not approved |
| P3 Coverage and gap analysis | 45 | PARTIAL | Gaps named inside map, no P3 artefact |
| P4 Modality and visual planning | 50 | PARTIAL | Six visuals specified, no visual plan file or sign-off |
| P5 Teaching blueprint | 30 | PARTIAL | BDD acceptance contract and word budgets, no station blueprint |
| P6 Content authoring | 0 | NOT STARTED | Zero manuscripts |
| P7 Visual production and consolidation | 0 | NOT STARTED | Zero SVGs and twins |
| P8 Depth enhancement | 0 | NOT STARTED | No draft to deepen |
| P9 Editorial and dash guard | 0 | NOT STARTED | No draft |
| P10 Quad-lane validation and regression | 0 | NOT STARTED | No chapter and no executed BDD |
| P11 Cross-chapter consistency | 0 | NOT RUN | None |
| P12 Print and accessibility | 0 | NOT STARTED | No HTML |
| P13 Final assembly | 0 | NOT STARTED | No HTML |
| P14 Webapp mount and build | 0 | NOT STARTED | None |
| P15 Learner feedback simulation | 0 | NOT RUN | None |
| P16 Benchmark and system learning | 0 | NOT RUN | None |

**H17 completion: 20 percent.**

### 5.4 H17 verdict

H17 is a design-complete, production-empty module. Its 115 claims and 74 BDD scenarios are assets, not
progress through the content pipeline. The next honest step is not prose. It is source ingestion plus
a real claim ledger, then approval of the station map and word budget, then S1 and S2 manuscripts, then
the first two SVGs. The 1854 Central India Agency claim must be verified or explicitly hedged before
any prose uses it.

---

## 6. Topic History 1858: Crown Rule

### 6.1 What is done

| Item | Verified state | Evidence |
| --- | --- | --- |
| Charter | Exists, bounded 1858 slice | `work/topics/history-1858/charter.yaml` |
| Draft | r4, 5,544 words, 53,257 bytes | `work/topics/history-1858/content/draft-r4.html` |
| Evidence units | 18 committed units | `evidence/evidence-packet.yaml` |
| Claim verification | 17 verified, 1 inference only | `studio-record.json` |
| Authority ceiling | TEXTBOOK | Primary Act and Proclamation absent |
| Source register | Four textbooks opened, 10 selected pages | Grover, Spectrum, Dube, NCERT |
| Gap register | 13 gaps, 8 blocking, 4 unexecuted checks | `evidence/gaps.yaml` |
| Source review | HOLD_PRIMARY_SOURCE | `reviews/auditor-1-source-review-r1.md` |
| Teaching review | ACCEPT_FOR_SOURCE_AND_TECHNICAL_CLOSE at r4 | `reviews/auditor-2-teaching-r4.md` |
| Technical review | Print and technical checks pass at r4 | `reviews/auditor-3-technical-r4.md` |
| Progression review | RECOMMEND_APPROVAL, not acceptance | `reviews/phase-architect-progression-r4.md` |
| Visual | One static matrix, five verified rows plus a three-row boundary table | Draft r4 |
| Visual repair plan | Seven-row r5 proposal exists | `visuals/visual-plan-r5-proposal.md` and `.yaml` |
| Zero-dash and static checks | Passed on r4 | Auditor 3 record |
| Print proof | 8-page A4 proof passed | Auditor 3 record |

This is the most review-disciplined topic in the repository. It is also the most explicitly held.

### 6.2 What is left

| Blocker | State | Why it matters |
| --- | --- | --- |
| Official Government of India Act 1858 | ABSENT | Clause-level teaching cannot be completed |
| Provenance-bearing Proclamation text | ABSENT | Exact assurances and exceptions cannot be verified |
| Section 41 financial rule | NOT ESTABLISHED | Must not be taught or drawn |
| Council tenure, eligibility and vacancy rules | NOT ESTABLISHED | Composition is qualified |
| Source rights | UNRESOLVED | Public release blocked |
| Seven-row visual matrix | NOT BUILT | r4 has five verified rows; r5 is a proposal only |
| Territories visual row | UNSUPPORTED | No committed packet assertion |
| European troops visual row | UNSUPPORTED | No committed packet assertion |
| Governor-General Council composition | UNSUPPORTED | Office continuity only |
| Screen-reader run | NOT RUN | A4 technical gate remains partial |
| Learner probes T1 to T8 | NOT ADMINISTERED | All eight probes are authored only |
| Integrated Next.js build | NOT RUN | No P14 evidence |
| Owner release approval | NOT RUN | Release gate A5 absent |
| Canonical and public copies | NOT MADE | Deliberately withheld before release clearance |
| Branch mismatch record | OPEN in checkpoint | Checkpoint records local versus expected baseline mismatch |

The r5 visual proposal is careful and correct in method. It is still a plan. It does not close gate A3.

### 6.3 1858 phase ledger

| Phase | Score | Status | Basis |
| --- | ---: | --- | --- |
| P0 Setup and identity | 100 | DONE | Charter bounded |
| P1 Source ingestion and validation | 45 | PARTIAL | Four textbooks, primary sources absent |
| P2 Syllabus and station construction | 100 | DONE | Charter outcomes and slice defined |
| P3 Coverage and gap analysis | 55 | PARTIAL | 13 gaps recorded, whole-book census not attempted |
| P4 Modality and visual planning | 100 | DONE | Static matrix form selected |
| P5 Teaching blueprint | 100 | DONE | Technical plan and blueprint recorded |
| P6 Content authoring | 100 | DONE | r4 teaching and technical closed |
| P7 Visual production and consolidation | 50 | PARTIAL | Five-row matrix exists, seven-row gate unmet |
| P8 Depth enhancement | 0 | NOT RUN | No depth review |
| P9 Editorial and dash guard | 0 | NOT RUN | No editorial review record |
| P10 Quad-lane validation and regression | 65 | PARTIAL | Three reviews plus progression, no P10.5 regression, release lane absent |
| P11 Cross-chapter consistency | 0 | NOT RUN | No cross-chapter check |
| P12 Print and accessibility | 70 | PARTIAL | Print and greyscale pass, screen reader not run |
| P13 Final assembly | 0 | NOT RUN | No canonical assembly |
| P14 Webapp mount and build | 0 | BLOCKED | Release held |
| P15 Learner feedback simulation | 0 | NOT RUN | No probes administered |
| P16 Benchmark and system learning | 0 | NOT RUN | No benchmark |

**1858 completion: 46 percent.**

### 6.4 1858 verdict

The 1858 draft is trustworthy within its stated ceiling. It is not released. The single highest-value
unblock is obtaining a provenance-bearing Act and Proclamation. Without those, no amount of prose
polish can close A1 or A5. The visual matrix is the second blocker, and it cannot be honestly expanded
to seven verified rows until the owner either supplies evidence for territories and European troops or
amends the charter. The screen-reader proof and learner probes are separate and both unrun.

---

## 7. Topic Polity Article 136: Special Leave Petition

### 7.1 What is done

| Item | Verified state | Evidence |
| --- | --- | --- |
| Topic specification | Exists, four stations | `speckit/polity/article-136-slp/SPEC.md` |
| Bare constitutional text | Exists and is canonical | `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` |
| Evidence pack | Exists | `work/topics/polity-art136/evidence/ART136-EVIDENCE-PACK.md` |
| Claim register | 12 claims | `ART136-CLAIMS.yaml` |
| Claim verification | 10 OPENED_VERIFIED, 2 PENDING_SOURCE | Bare text and Laxmikanth pages 421, 422, 433 opened |
| Quick revision | 157 lines, complete revision companion | `content/quick-revision.md` |
| Clause comparison | Clause 1 versus clause 2 table | Quick revision section 1 |
| Two-gate doctrine | Gate 1 leave, Gate 2 appeal, merger at Gate 2 | Quick revision section 3 |
| Armed Forces exclusion | Forum test explained | Quick revision section 4 |
| Exam trap matrix | Eight traps | Quick revision section 7 |
| Answer sketches | 5-marker and 11-marker recall models | Quick revision sections 5 and 6 |
| Decision tree SVG | Exists, valid XML, accessible title and desc | `visuals/slp-decision-tree.svg` |
| Text twin | Exists | `visuals/slp-decision-tree.twin.html` |
| Case citations | Two cases named, both PENDING_SOURCE | Kunhayammed and Pritam Singh |
| Honest status labels | Evidence sheet says NOT_RUN and PROPOSED | Quick revision section 9 |

This is high-quality revision material. The statutory core is verified and the two-gate explanation is
clear. It is not a finished chapter.

### 7.2 What is left

| Missing item | State | Consequence |
| --- | --- | --- |
| Full module prose for ART136-S1, S2, S3 | NOT WRITTEN | Quick revision compresses, it does not replace the three 550-word modules |
| PYQ and answer bank ART136-S4 | PARTIAL | Sketches exist, exam-year provenance unverified |
| Second required SVG | NOT STARTED | Spec requires two visuals; only the decision tree exists |
| Text twin for second SVG | NOT STARTED | None |
| Assembled HTML | NOT STARTED | `article-136-slp.html` does not exist |
| Station anchors ART136-S1 to S4 | NOT PRESENT | No DOM |
| Learner probe administration | NOT RUN | Requires a non-author operator |
| Independent source review | NOT RUN | Evidence pack is producer-side |
| Teaching review | NOT RUN | None |
| Technical review | NOT RUN | No HTML to review |
| Print proof | NOT RUN | No HTML |
| Webapp mount | NOT STARTED | None |
| Reporter citations | PENDING_SOURCE | No SCC or SCR volume in repository |
| Armed Forces Tribunal section citations | PENDING_SOURCE | No section number grounded |

### 7.3 Article 136 phase ledger

| Phase | Score | Status | Basis |
| --- | ---: | --- | --- |
| P0 Setup and identity | 100 | DONE | Spec and four-station design |
| P1 Source ingestion and validation | 100 | DONE | Bare text plus Laxmikanth pages opened |
| P2 Syllabus and station construction | 100 | DONE | Four station anchors specified |
| P3 Coverage and gap analysis | 55 | PARTIAL | Trap and misconception matrices, no standalone P3 record |
| P4 Modality and visual planning | 55 | PARTIAL | Two-visual requirement, one visual produced |
| P5 Teaching blueprint | 100 | DONE | Detailed module beats, word budgets and evidence obligations |
| P6 Content authoring | 65 | PARTIAL | Quick revision exists, full modules do not |
| P7 Visual production and consolidation | 50 | PARTIAL | One SVG plus twin, second SVG absent |
| P8 Depth enhancement | 55 | PARTIAL | Strong doctrine depth, no P8 record |
| P9 Editorial and dash guard | 80 | PARTIAL | Zero dash verified, no P9 record |
| P10 Quad-lane validation and regression | 20 | PARTIAL | Evidence only, no independent review |
| P11 Cross-chapter consistency | 0 | NOT RUN | No check against Supreme Court chapter |
| P12 Print and accessibility | 0 | NOT RUN | No HTML |
| P13 Final assembly | 0 | NOT RUN | No HTML |
| P14 Webapp mount and build | 0 | NOT STARTED | None |
| P15 Learner feedback simulation | 0 | NOT RUN | No probes |
| P16 Benchmark and system learning | 0 | NOT RUN | None |

**Article 136 completion: 45 percent.**

### 7.4 Article 136 verdict

Article 136 has the cleanest evidence base of the four topics. It has the weakest production chain.
The quick revision is a good learner asset, but the pipeline requires full modules, two visuals, an
assembled static page, an independent review, a learner probe, and a release record. None of those
exists. The pending case reporter citations are an honest limit and must remain marked until a law
report is opened.

---

## 8. Cross-topic findings

### 8.1 The completion myth

Three separate surfaces overstate completion:

1. The webapp chapter registry marks H16 as `completed`, `progress: 100`, and all six stations
   `done`, with a 100 percent PASS review claim. The review evidence does not support that.
2. The old P12 print audit marks all checks passed against an outdated two-SVG file. The current file
   has six SVGs, twenty empty scene slots, and unresolved P12 technical findings.
3. Commit messages and status ledgers use words such as "complete" and "verified" for work that is
   phase-local. Examples include "complete phase 1 end to end" for H16 when P8 to P16 were unrun.
   Commit subjects are not evidence. Artefacts and executed gates are evidence.

The repository needs one rule: a phase may be marked DONE only with a named artefact and a gate record
at the current revision. Anything else is PARTIAL.

### 8.2 Claim verification is not the same as source review

H16 has strong source reviews and still carries 28 unverified claims. 1858 has 17 verified claims and
still cannot reach clause-level accuracy because primary sources are absent. Article 136 has 10 verified
claims and two pending case citations. H17 has 115 seed claims and no ledger. Source review reduces
risk. It does not close a claim until the claim row itself changes status at the same evidence revision.

### 8.3 The visual pipeline is the largest shared gap

| Topic | Required visuals | Delivered | Real scene images |
| --- | ---: | ---: | ---: |
| H16 | 6 SVG plus 20 scene plates | 6 SVG | 0 |
| H17 | 6 SVG plus twins | 0 | 0 |
| 1858 | 1 seven-row matrix | 0 accepted, 1 five-row draft | Scene not approved |
| Art 136 | 2 SVG plus twins | 1 SVG plus twin | Not applicable |

Across the four topics: 26 vector or matrix assets required, 7 delivered, 0 cinematic scene plates
delivered. This is not a polish issue. It is a production capacity issue.

### 8.4 Release discipline is working in 1858 and absent elsewhere

1858 is held because the owner has not supplied primary sources, rights are unresolved, and the owner
has not approved release. That is correct discipline. H16 and Article 136 have no equivalent release
gate record. H17 has not reached one. The repository should not let the absence of a release gate read
as readiness.

### 8.5 What "100 percent" would actually require

For any topic to reach 100 percent, all of the following must be true at one frozen revision:

1. P0 to P16 each have an artefact and an executed gate record.
2. Every claim row is verified or explicitly waived.
3. Every required visual exists as a real asset with a text twin.
4. The master HTML is assembled and print-proven at A4.
5. The webapp copy matches the canonical file byte for byte and the production build is green.
6. The learner transfer test is administered by a non-author and passes.
7. P16 records a score against the six pillars.
8. Gate F seven sweeps pass and the owner signs release.

No topic meets condition 1, let alone all eight.

---

## 9. Recommended order of work

### Priority 1: Make H16 genuinely release-candidate grade

1. Apply R4-F1 to R4-F6 to the smart manuscript and the master HTML.
2. Re-run zero-dash, locator, XML and tag-balance scans.
3. Resolve or waive the 28 unverified claims.
4. Decide scene plates: generate all 20 or formally remove them from the P4 scope.
5. Run P8, P9, P10.5, P11 and P12 against the current file.
6. Regenerate the webapp copy, rebuild, and test the real route.
7. Replace the false 100 percent webapp registry with measured state.
8. Run P15 and P16, then Gate F.

### Priority 2: Turn H17 from design into a chapter

1. Get Main Architect approval of the station map, 3,700-word budget and 74 BDD scenarios.
2. Create the H17 source ingestion dossier and real claim ledger for all 115 seeds.
3. Resolve the 3 conflicts and 4 gaps, especially Central India Agency 1854.
4. Author S1 and S2 first, with claims verified before prose.
5. Build V1 and V2 SVGs with twins.
6. Then proceed station by station.

### Priority 3: Unblock 1858 with evidence, not prose

1. Obtain the official Act and a provenance-bearing Proclamation.
2. Decide source rights.
3. Build the seven-row matrix only after the owner chooses the evidence route or charter amendment.
4. Run the screen-reader proof and the eight learner probes.
5. Build and mount, then seek owner release approval.

### Priority 4: Finish Article 136 production

1. Write the three full modules from the verified spec.
2. Build the second SVG and twin.
3. Assemble the static HTML with station anchors.
4. Run independent source, teaching and technical review.
5. Administer learner probes.
6. Resolve or retain the two pending case citations as limits.

---

## 10. Final statement

The repository has real intellectual assets: a six-station H16 chapter, a 373-claim ledger, six valid
SVGs, a rigorous H17 design, a disciplined 1858 review chain, and a clean Article 136 evidence base.
It does not have a completed topic.

**Definitive percentages:**

- H16: 60 percent. Closest to completion. Not release ready.
- History 1858: 46 percent. Best reviewed. Blocked on primary sources and rights.
- Article 136: 45 percent. Best evidence base. No assembled chapter.
- H17: 20 percent. Design only. No prose, no ledger, no visuals.

**Definitive answer:** no topic is 100 percent complete end to end through P0 to P16. The first topic
to reach that state should be H16, and the critical path is the six S6 fixes, the 20 scene plates or a
scope decision, the 28 unverified claims, the unrun late phases, and a truthful webapp mount.

---

## Appendix A: Evidence index

| Evidence | Path |
| --- | --- |
| Unified phase protocol | `work/MASTER-UNIFIED-PHASE-PROTOCOL.md` |
| H16 station map | `work/topics/history-modern/h16/REVISED-STATION-MAP.md` |
| H16 claim ledger | `work/topics/history-modern/h16/ledger/H16-TRACK-A-CLAIM-KB.md` |
| H16 S1 to S4 claim table | `work/topics/history-modern/h16/audits/H16-CLAIM-EVIDENCE-TABLE.md` |
| H16 S5 claims | `work/topics/history-modern/h16/audits/H16-S5-CLAIMS.md` |
| H16 S6 review with six fixes | `work/topics/history-modern/h16/audits/H16-R4-S6-SOURCE-REVIEW.md` |
| H16 master HTML | `history/book/src/16-advent-europeans-expansion-v2.html` |
| H16 webapp copy | `webapp/history/book/src/16-advent-europeans-expansion-v2.html` |
| H16 webapp registry | `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx` |
| H16 P12 audits | `work/topics/history-modern/audits/H16-P12-TECHNICAL-AUDIT.md` and `h16/audits/P12-PRINT-ACCESSIBILITY-AUDIT.md` |
| H17 station map | `work/topics/history-modern/h17/H17-STATION-MAP.md` |
| H17 BDD suite | `work/topics/history-modern/h17/H17-BDD-SPECS.md` |
| H17 specification | `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md` |
| 1858 charter | `work/topics/history-1858/charter.yaml` |
| 1858 studio record | `work/topics/history-1858/studio-record.json` |
| 1858 r4 draft | `work/topics/history-1858/content/draft-r4.html` |
| 1858 gaps | `work/topics/history-1858/evidence/gaps.yaml` |
| 1858 visual r5 proposal | `work/topics/history-1858/visuals/visual-plan-r5-proposal.md` |
| Article 136 spec | `speckit/polity/article-136-slp/SPEC.md` |
| Article 136 evidence | `work/topics/polity-art136/evidence/ART136-EVIDENCE-PACK.md` |
| Article 136 claims | `work/topics/polity-art136/evidence/ART136-CLAIMS.yaml` |
| Article 136 quick revision | `work/topics/polity-art136/content/quick-revision.md` |
| Article 136 visual | `work/topics/polity-art136/visuals/slp-decision-tree.svg` |

## Appendix B: Audit limits

1. This audit read the repository as it stood at head `4861ab91`. It did not run a new Next.js
   production build, a headless browser render, or a fresh PDF print proof.
2. Completion percentages are phase-coverage estimates, not measured learning outcomes.
3. No historical claim was independently re-verified against a PDF in this audit. Claim status is
   taken from the existing ledger and review records, which are the authoritative artefacts for this
   repository state.
4. The 1858 studio record and checkpoint contain a recorded branch mismatch from an earlier workspace
   path. The current repository branch is `arena/deepai-master-factory`. The mismatch is reported as a
   recorded operational risk, not re-adjudicated here.
5. The Kilo and Legion records show queued or received payloads, not delivered H17 assets. Queue state
   was not counted as completion.

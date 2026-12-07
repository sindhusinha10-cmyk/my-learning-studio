# Polity: Owner Accept TOC decision packet

Status of this decision: **NOT YET GIVEN**. The acceptance marker is still `PENDING_M4_REVIEW` and `is_accepted_toc` is still `false`. Nothing in this packet changes that. This document only assembles the evidence the Owner needs so that the accept_toc gate can be answered in one sitting.

Step 1 acceptance is the only thing that unblocks Steps 2, 3, 4 and 5 for polity.

---

## 1. What the TOC actually covers

### 1.1 Where the artifact is, and what it currently holds

The Step 1 runtime directory IS present in this checkout, at `mppsc new nov/runtime/step1/`. It is a **single shared root for every subject**, not a per-subject directory, so the file on disk is whatever subject ran Step 1 last.

| Artifact | Observed now |
| --- | --- |
| `runtime/step1/toc.json` | 26 books, 1,092 TOC rows, 4,037 sheet records, 24 gaps, `generated_at` 2026-12-07T22:11:01Z |
| `runtime/step1/skeleton.json` | 859 nodes, `acceptance_status` PENDING_M4_REVIEW, `is_accepted_toc` false, `step2_status` HELD |
| Books whose `relative_path` contains `polity` | **0 of 26** |

The books in that file are modern-history sources (for example `history\resource\modern\...`, `history\resource\exam\...`). So the file at `runtime/step1/toc.json` today is a **modern-history** TOC. It is not the polity TOC and it cannot be accepted as one.

### 1.2 Where the polity evidence really lives

Polity Step 1 evidence is bound through `work/subjects/polity/reports/step1/`, and the corpus is `work/subjects/polity/books/` (19 books with `book.md` and `step0_meta.json`).

The 12,061 node figure recorded in the parent's ground truth, and in `mppsc new nov/testing/polity_step1_check.json`, came from `Step1Service.build(book_ids=polity_ids)`, which also recorded 11,976 gaps, 38 blockers and 159 books in inventory. Both of those writers are shared-root: they write `runtime/step1/toc.json`, `skeleton.json`, `state.json` and delete `runtime/step1/export/`. Several later shared-root runs have overwritten them since. **That polity artifact is no longer on disk** and I did not recreate it, because doing so would overwrite another session's modern-history artifacts.

### 1.3 Polity breadth measured now (read-only, in memory)

To give the Owner real current numbers, I re-ran the checked-in Step 1 builders in memory against the 19 polity `book.md` files only: `toc_extractor.build_toc`, then `topic_spine.derive_topic_spine`, then `skeleton_builder.build_skeleton`. Nothing was written into `runtime/`. Results:

| Measure | Value |
| --- | --- |
| Books extracted | 19 |
| TOC rows across those books | 3,132 |
| Rows with a real source range | 3,131 |
| Skeleton nodes at level 1, 2, 3 | 73, 282, 2,322 |
| Skeleton nodes total | 2,677 |
| Printable sheet locators | **0** (none of the 19 books has a `pages.json` ledger) |

### 1.4 Root causes the Owner should know before deciding

These are deterministic findings from reading the artifacts, not opinions.

1. **There is no polity syllabus scaffold in the repo.** `mppsc new nov/step1/canonical_topics.json` is the only topic scaffold on disk, its `subject` is `Modern History`, and its status is `DRAFT_ORGANIZATIONAL_SCAFFOLD_PENDING_OWNER_CONFIRMATION`. The polity build therefore inherits four modern-history pins which appear in the polity skeleton at level 1: `Socio-Religious Reform Movements`, `Revolt of 1857 and Its Aftermath`, `Gandhian Phase: Non-Cooperation Movement`, `Madhya Pradesh in the Freedom Struggle`. They are marked `GAP_CANDIDATE` because no polity text matches them. They must not be accepted.
2. **`topic_spine.py` cannot produce a polity spine from this scaffold.** Its `FOREIGN_FAMILIES` list routes polity, constitution, governance, legislature, judiciary and panchayat pins to the polity family, so a scaffold dated to Modern History yields no legitimate polity topics.
3. **No polity book has a page ledger.** All 19 `pages.json` files are empty (`{}`), so `pages_total` is 0 for every book. Node ordering inside a book is therefore positional only. Whether pagination should be rebuilt before acceptance is a real Owner decision (see 4.4).
4. **Polity `book.md` files carry almost no headings.** They are page-marker files (`## Page N` or `## PDF sheet N`) plus a title line. Real structure is recovered by `heading_recovery.py`, which reads ALL-CAPS lines, `CHAPTER n` markers, `PART n` markers and numbered sections straight from the page text.
5. **The recovered headings are noisy in places.** Of the 2,677 polity nodes: 1,096 titles are two words or fewer, 31 start lowercase, and 148 title strings repeat. Some are fragments of sentences (e.g. `Supremacy of the`, `TH AMENDMENT ACT`) and some Hindi-script books produce garbled headings from a bad legacy font encoding (e.g. `zv. ⁄UÊÖÿ`).
6. **Six of the 19 books contribute little or no readable structure right now, and three tables dominate.** Five books collapsed to a single book-binding node (Basu twice, Raj Holkar, the hand-written notes, Khan sir), and SAMPOORNA Indian Polity 2 yielded one row. Meanwhile 2,206 of the 3,132 rows (70.4 percent) come from the Disha compendium, 511 from AKS IAS quick revision notes and 291 from JN Pandey. That is a concentration risk, not coverage.
7. **Nothing in the polity corpus is subject-checked at Step 1.** The Thorpe volume (`f0c78ea155c30b5aa4792941`) also covers economy, and its extracted headings are demography lines (`Lakh bales of 170 kgs. each`, `Age-specific fertility rate (ASFR)`). Some nodes are not polity at all.

---

## 2. Top-level structure the Owner would be accepting

The honest answer first: **there is no clean, one-page chapter list to accept right now.** The polity skeleton has 73 level-1 nodes. All 56 nodes taken from the only real contents block in the corpus (the Ufaber UPSC Pathshala book) are level 1, and they mix 17 genuine subject headings with 39 section fragments. The other 17 level-1 nodes are book-binding titles, recovered fragments, inherited history topics and demography lines misread from a mixed-subject volume.

Below is the actual level-1 structure, in build order, with what each item really is.

### 2.1 Content-bearing spine (one row per broad polity subject)

These 17 titles come from the Ufaber contents block, are all present verbatim in that book's level-1 rows, and are the only genuinely structural top-level entries in the current build. The remaining 39 of that book's 56 level-1 rows are section fragments such as `Supremacy of the`, `TH AMENDMENT ACT`, `Substantive Motion` and `Consolidated Fund of India`, which belong further down the tree.

1. The Nature of the Indian Constitution
2. Fundamental Rights (spelled `Funamental Rights` in the source)
3. Directive Principles of State Policy
4. Fundamental Duties
5. Indian Parliament
6. Central Government
7. State Government
8. Indian Judiciary
9. Emergency Provisions
10. Panchayati Raj and Local Governance
11. Constitutional Bodies
12. Non-Constitutional Bodies
13. Transparency Framework and Officials
14. Amendment to the Constitution
15. Political Parties
16. Official Language
17. Public Interest Litigation

### 2.2 Everything else currently sitting at level 1, and why it should not be accepted as-is

| Level-1 item | Count | Real nature |
| --- | --- | --- |
| Ufaber contents fragments | 39 | Sections of one book, not chapters of the subject |
| Book-binding full-volume nodes | 5 | The whole book as one node: Basu, D D Basu, Raj Holkar notes, hand-written notes, Khan sir notes |
| `It adopted` or `It elected` lines from IAS Network short notes | 5 | Facts from the Constituent Assembly narrative, one level too high |
| Demography lines from the Thorpe volume | 6 | Not polity |
| Inherited modern-history pins | 4 | Foreign subject, must be removed |
| `of Parliament` fragment | 1 | A single recovered fragment |

### 2.3 Per-book extraction result (owner-facing diagnosis)

| Book | Extraction origin | Rows | L1 rows |
| --- | --- | --- | --- |
| JN Pandey constitution | headings | 291 | 0 |
| Polity (Ufaber UPSC Pathshala) | contents_block | 56 | 56 |
| INDIAN POLITY HINDI NOTES BY IAS NETWORK | heading_recovery | 32 | 0 |
| General Studies Vol II (Thorpe) | headings | 7 | 6 |
| Indian Polity 8e (Laxmikanth) | headings | 6 | 0 |
| INDIAN POLITY SHORT NOTES BY IAS NETWORK | printed_contents | 5 | 5 |
| Indian Constitution (S G Subramanian) | headings | 3 | 1 |
| SAMPOORNA INDIAN POLITY 1 (onlyIAS) | headings | 3 | 0 |
| UPSC Mindmap Indian Polity (PW) | headings | 3 | 0 |
| Polity Notes Manuj Jindal | heading_recovery | 2 | 0 |
| Indian Polity Quick Revision (AKS IAS) | heading_recovery | 511 | 0 |
| The Polity and Governance Compendium (Disha) | heading_recovery | 2,206 | 0 |
| SAMPOORNA INDIAN POLITY 2 (onlyIAS) | headings | 1 | 0 |
| Indian Polity (M Laxmikanth) | headings | 1 | 0 |
| Introduction To The Constitution (D D Basu) | book_binding | 1 | 1 |
| Introduction to the Constitution (D D Basu) | book_binding | 1 | 1 |
| M.Laxmikant Notes by Raj Holkar | book_binding | 1 | 1 |
| 7. Polity complete Hand Written | book_binding | 1 | 1 |
| Khan sir Polity | book_binding | 1 | 1 |

### 2.4 Where the readable chapter structure actually is

The two Laxmikanth files and the JN Pandey file are the strongest polity texts, but their headings sit below level 1 (level 2 and 3), under book-binding or headings parents. A tautology: today's polity tree has good leaves and a weak top. Repairing the top is Step 2 and Step 3 work, which is exactly what acceptance unlocks.

---

## 3. Coverage honesty

**19 of 40 polity source PDFs are converted.** The other 21 PDFs are present on disk under `polity/resource/` but are not in the corpus. This is not a plan, a schedule or a promise: it is the current state.

One method note, stated plainly because it matters: `step0_meta.json` for polity books does **not** record the source path, and the Step 0 catalog has no polity entries (`3ece2544b183c684d0c7b3b0` is the Thorpe volume, filed under `economy\resource\`). The pairing below is therefore by **exact normalized filename-to-title match**, plus one verified cross-reference for Thorpe. It is UNVERIFIED at the level of a signed ledger entry, and the Owner should read it that way.

### 3.1 Converted: the 19 titles, as recorded in `step0_meta.json`

| # | Title in `step0_meta.json` | Book ID | Matched source PDF |
| --- | --- | --- | --- |
| 1 | INDIAN POLITY SHORT NOTES BY IAS NETWORK | 02c5f602c7e030ee7a1f27bc | resource\INDIAN POLITY SHORT NOTES BY IAS NETWORK.pdf |
| 2 | Introduction To The Constitution Of India (Dr Durga Das Basu) | 058e211a44e013c064e64ede | resource\Introduction To The Constitution Of India (Dr. Durga Das Basu) (z-library.sk, 1lib.sk, z-lib.sk).pdf |
| 3 | JN Pandey - constitution (JN Pandey) | 1307f2201fea6637d62961de | resource\JN Pandey - constitution (JN Pandey) (Z-Library).pdf |
| 4 | Indian Polity 8e (M Laxmikanth) | 28213f581e1df2a88c20539b | resource\Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf |
| 5 | M.Laxmikant Polity Notes By Raj holkar | 45c647ad8fd1b4c50be0bad8 | resource\M.Laxmikant Polity Notes By Raj holkar.pdf |
| 6 | SAMPOORNA INDIAN POLITY AND CONSTITUTION 2 (onlyIAS) | 49f717bb600644c2e84867e0 | resource\SAMPOORNA INDIAN POLITY AND CONSTITUTION 2 (onlyIAS) (Z-Library).pdf |
| 7 | INDIAN POLITY HINDI NOTES BY IAS NETWORK | 50f7292a80dcf17840fec1d2 | resource\INDIAN POLITY HINDI NOTES BY IAS NETWORK.pdf |
| 8 | Indian Constitution and Indian Polity (S G Subramanian) | 52305784c24542e2fd8a5188 | resource\Indian Constitution  Indain Polity For Civil Service Preliminary  Main Examinations (S. G. Subramanian) (...).pdf |
| 9 | Introduction to the Constitution of India by D D Basu | 6360e274f9b83ed9a595fe4f | resource\Introduction to the Constitution of India by D D Basu (z-lib.org).pdf |
| 10 | 7. Polity complete Hand Written | 67c0932dba67b52bf1e4a8c7 | resource\7. Polity complete Hand Written.pdf |
| 11 | Indian Polity Quick Revision (AKS IAS) | 6e5a1938f61ed0b4173aa913 | resource\Indian Polity Quick Revision (for Competitive Exams) (AKS IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf |
| 12 | Khan sir_Polity | 72ba2ad8e1a75625bf89ed9d | resource\Khan sir_Polity.pdf |
| 13 | Indian Polity (M Laxmikanth) | b0f854cccbcfcca76ced0a5f | resource\Indian Polity (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf |
| 14 | SAMPOORNA INDIAN POLITY AND CONSTITUTION 1 (onlyIAS) | b15037a07071dda11884d161 | resource\SAMPOORNA INDIAN POLITY AND CONSTITUTION 1 (onlyIAS) (Z-Library).pdf |
| 15 | Polity Notes Manuj Jindal AIR 53 | c6b3721719781697104ac805 | resource\Polity Notes Manuj Jindal AIR 53.pdf |
| 16 | Polity (Ufaber, UPSC Pathshala) | cb1ea93a7ffecc4d0541d37c | resource\Polity (Ufaber, UPSC Pathshala) (z-library.sk, 1lib.sk, z-lib.sk).pdf |
| 17 | UPSC Mindmap Indian Polity (Physics Wallah) | e291db530823594ef96c8531 | resource\UPSC Mindmap Indian Polity (Physics Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf |
| 18 | The Polity and Governance Compendium (Disha Experts) | e392b65e506e49cf4809c47b | resource\The Polity  Governance Compendium for IAS Prelims General Studies CSAT Paper 1, UPSC  State PSC (Disha Experts) (...).pdf |
| 19 | General Studies Vol II Indian Polity and Economy (Thorpe) | f0c78ea155c30b5aa4792941 | catalog path: economy\resource\General Studies for Civil Services Preliminary Examination Vol II Indian Polity and Economy (Thorpe) |

### 3.2 Not yet in the corpus (21 PDFs)

| # | Source PDF (relative to `polity/`) | Note |
| --- | --- | --- |
| 1 | resource\22.)  Polity Part-1  (Vision-2021).pdf | duplicate of the `vision/` copy below |
| 2 | resource\23.)  Polity Part-2    (VISION-2021).pdf | duplicate of the `vision/` copy below |
| 3 | resource\24.)  Polity Part-3   (VISION-2021).pdf | duplicate of the `vision/` copy below |
| 4 | resource\25.)  Polity Part-4   (VISION-2021).pdf | duplicate of the `vision/` copy below |
| 5 | resource\A Complete Solution to Important Judgements and Their Significance (Only IAS).pdf | unique |
| 6 | resource\Ghatna Chakra Preview Purvavlokan Polity 2026 (Ghatna Chakra).pdf | unique, current-affairs oriented |
| 7 | resource\Laxmikant 8th edition (M. Laxmikant).pdf | a third Laxmikanth copy, likely duplicate |
| 8 | resource\Polity  Governance 2021 in English (Vision IAS).pdf | duplicate of the `vision/` copy below |
| 9 | resource\UPSC 2026 Udaan 500+ Indian Polity (Physics Wallah).pdf | unique |
| 10 | resource\UPSC CSE Smash Mains 2026 X-Factor Notes Indian Polity (CivilsDaily).pdf | unique |
| 11 | resource\UPSC Prelims 2026 Magnum CA Yearly Polity and Governance (PMF IAS).pdf | unique, yearly current affairs |
| 12 | resource\UPSC Udaan 2026 Polity (Physics Wallah).pdf | unique |
| 13 to 22 | ten PDFs under `resource\vision\` | Vision parts 1 to 4, Vision IAS 2021, PT-365 Polity 2022, Vision Polity 2021 (1) and (3) |

Counts: 40 PDFs on disk; 4 of the `resource/` copies mirror `resource/vision/` copies, and `Laxmikant 8th edition` is very likely a third Laxmikanth copy. So roughly **13 to 17 genuinely distinct unconverted sources** remain, depending on how the duplicates are resolved. I have not opened and compared the duplicate pairs; that comparison is UNVERIFIED.

---

## 4. Open decisions, each with a recommended default

### 4.1 Do you accept the current polity TOC as the Step 1 baseline?

**Recommendation: NO. Reject this revision and ask for a rebuild before you accept.**
Why: the polity artifact that carries the 12,061 node figure is no longer on disk, `runtime/step1/toc.json` is a modern-history TOC with 0 polity books, and the in-memory polity rebuild is 2,677 nodes with 1,096 fragment titles and four inherited history topics at level 1. Accepting it would freeze a tree that the next rebuild is bound to replace, and a later source change invalidates the acceptance anyway.

### 4.2 Which polity syllabus scaffold should the TOC hang from?

**Recommendation: you supply, or approve, a polity Level-1 topic list before the next build.** I did not author, propose or paraphrase a polity syllabus here, because that would be me inventing scope on your behalf and then asking you to bless it.

The prerequisites you can state in one line each:
- The MPPSC Paper 2 Unit 5 polity and governance scope, plus what counts as MP-level polity content.
- Whether Madhya Pradesh polity, panchayats and local government are part of this subject or a separate MP-GK subject.
- Whether current-affairs polity is freezeable at all, or should stay a live chapter (the modern-history scaffold already splits it into `Current Affairs 2020-2024` and `Post-2024 Current Affairs`).

Once that list exists, `step1/canonical_topics.json` becomes per-subject rather than modern-history-only, and `FOREIGN_FAMILIES` stops leaking history pins into polity.

### 4.3 Should the four inherited modern-history topics be removed?

**Recommendation: yes, remove them.** `Socio-Religious Reform Movements`, `Revolt of 1857 and Its Aftermath`, `Gandhian Phase: Non-Cooperation Movement` and `Madhya Pradesh in the Freedom Struggle` belong to Modern History and appear in polity only because the shared scaffold is Modern History's.

### 4.4 Do you require page locators before accepting a polity TOC?

**Recommendation: require them for the books you care about most, and accept a labelled `NO_LEDGER` marking for the rest.** All 19 `pages.json` files are empty, so every node today is located only by position in the text. If page locators are required for citation accuracy, a Step 0 page-ledger rebuild is a prerequisite and should be requested as its own task rather than folded into acceptance.

### 4.5 Is the Thorpe Vol II volume in scope for polity?

**Recommendation: keep it, tagged `mixed_subject`, and do not let its demography headings become polity nodes.** It is the one converted source that also carries economy material, and it is the source of the `Lakh bales` and `Age-specific fertility rate` level-1 entries.

### 4.6 Which unconverted sources are worth converting next?

**Recommendation: convert in this order: (1) the numbered Vision Part 1 to 4 set, (2) UPSC Udaan 2026 Polity and Udaan 500+, (3) the CivilsDaily Mains notes, (4) the Only IAS judgements solution.** Skip the duplicate Vision copies and the probable third Laxmikanth until a byte comparison confirms whether they differ. Do not convert the 2026 current-affairs yearlies if 4.2 makes current affairs a live chapter.

### 4.7 Are you answering this as accept, reject or defer?

**Recommendation: DEFER, with the conditions in 4.1 to 4.4 listed as the acceptance checklist for the next revision.** A deferral recorded here is a real decision, and it keeps Steps 2 to 5 correctly blocked while the rebuild happens.

---

## 5. What changes after acceptance, and what does not

### 5.1 What acceptance unlocks

`accept_toc` is read through `is_accepted_toc` and `acceptance_status`. While it says `PENDING_M4_REVIEW` and `false`:
- `skeleton.step2_status` stays `HELD` and `step3_status` stays `HELD_STEP3`;
- the `holds` list stays `HELD_STEP2`, `HELD_STEP3`;
- Steps 2, 3, 4 and 5 are blocked for polity.

On a real, recorded acceptance those markers flip and Steps 2 to 5 open for polity. That is the entire effect. It is a gate, not a quality verdict.

### 5.2 What does not change

- **Step 0 evidence stays where it is.** The polity Step 0 reports at `work/subjects/polity/reports/step0/` are hash-verified and remain `PASSED`. Acceptance does not re-run or re-certify them.
- **Step 1 evidence already recorded is not rewritten by the acceptance.** `reports/step1/validation.json`, `testing.json` and `implementation.json` keep their own hashes. The validation report is extended, never overwritten with a prettier story.
- **Acceptance is not content acceptance.** It accepts the shape of the table of contents only. No chapter text, no claim, no citation and no learner-facing content is approved by it, and Step 5 independent acceptance remains the gate for content.
- **The 19 of 40 coverage figure stays true.** Acceptance does not convert the other 21 PDFs.
- **Nothing in this packet asserts that acceptance happened.** It does not.
- **`pipeline-state.json` is untouched by this packet.** I did not edit it; the parent agent owns that record.

---

## 6. Evidence index

| Path | What it is |
| --- | --- |
| `mppsc new nov/runtime/step1/toc.json` | Shared root TOC, currently 26 modern-history books |
| `mppsc new nov/runtime/step1/skeleton.json` | Shared root skeleton, 859 nodes, acceptance held |
| `mppsc new nov/runtime/step1/state.json` | Hashes matching both files above |
| `mppsc new nov/testing/polity_step1_check.json` | The 12,061 node polity build record |
| `mppsc new nov/step1/canonical_topics.json` | The only scaffold, Modern History, draft status |
| `mppsc new nov/step1/topic_spine.py` | Subject routing, explains the history pins in polity |
| `mppsc new nov/step1/heading_recovery.py` | How structure is recovered from page text |
| `work/subjects/polity/books/*/step0_meta.json` | The 19 converted titles |
| `work/subjects/polity/reports/step1/*.json` | The recorded Step 1 evidence |
| `polity/resource/**/*.pdf` | 40 source PDFs, 22 unconverted |

Numbers in section 1.3 and 2.3 come from an in-memory rerun of the checked-in builders that writes nothing to `runtime/`. They describe the current build; they are not an accepted artifact and they carry no acceptance status.

Nothing in this packet is submitted for acceptance by writing it.

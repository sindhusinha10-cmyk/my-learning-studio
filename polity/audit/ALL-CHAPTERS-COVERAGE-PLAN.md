# All Chapters · Indian Polity: chapter count, PDF book count, and per-chapter coverage plan

Date: 27 October 2026. Prepared by the Second Auditor at the editor's request.
Branches measured: `arena/861081c9-mp` (auditor, remote head `329bc21`; chapter files for 03 to 27 measured at the shared base `9bb93b6`) and `arena/fee670f7-mp` (implementor, remote head `45a5243` at fetch time). Links: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp and https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp
Method note: every number below was measured. PDF texts were extracted with pypdf into a scratch folder and probed with four signature phrases per chapter (details in section 6). Keyword coverage is a floor, not a grade: a book can name a topic and explain it badly.

---

## 1. Answer in short

| Question | Answer |
|---|---|
| How many chapters do we have? | **29 chapters in the plan** (MASTER-PLAN.md, and 29 cards on the index). **27 numbered topics are built** (01 to 27). They live in **32 chapter files** on the auditor branch and **36 chapter files** on the fee branch (2 of the 36 are redirect stubs). Served pages: 35 here, 39 there. |
| How many PDF books did you share? | **40 PDF files** in `polity/resource/` (881 MB), which are **30 unique files** by content hash and **22 distinct books or sets** once duplicate scans and volumes are merged. Plus 2 DOCX note files. |
| How many of those books can a machine actually read? | **18 book texts were extracted and probed** in this analysis. Basu, the handwritten notes and the Vision combined volume are image-only. The file named JN Pandey extracts as garbled Hindi font text. Details in section 3. |
| Which books may be cited or followed? | Under house rules only the canonical layer governs facts: Laxmikanth (spine), Basu and J. N. Pandey (doctrine), the Constitution and official archives. Every other PDF is a cross-check or current-affairs layer and must never be named on a served page. |

Numbering problems to fix on the index: cards for `28-elite-document.html` and `29-mains-answer.html` point to files that do not exist on the auditor branch (the same content currently lives at `03b-the-charges.html` and `04-mains-answer.html`), and the card `03-preamble.html` is dead (the Preamble is `05-preamble.html`). Decide the final numbering once, then freeze it.

## 2. The chapters: what exists today

Words include site boilerplate (navigation and sidebar), so a 1,300 word chapter carries only a few hundred words of real content. Laxmikanth coverage means: of the Articles, Acts and bodies named in the matching Laxmikanth text (already extracted in `polity/corpus/`), the share that appear at least once in our chapter. Books covering means: of the 18 probed book texts, how many carry at least 10 signature-phrase hits for that chapter.

| Ch | Chapter (files) | Words | Stations | Figures | Laxmikanth chapters | Lax coverage | Books covering (of 18) | Strongest books after Laxmikanth | Status today |
|---|---|---|---|---|---|---|---|---|---|
| 01 | Historical Background (fee: 01a, 01b, 01c) | 85,386 on fee | 43 on fee | 204 on fee | 1 | 86% | 9 | Ghatna Chakra PYQ bank, Subramanian, Vision 2021 | Built. Second auditor 75.5 of 100 Conditional. One gate line to remove |
| 02 | Making of the Constitution (02) | 6,690 | 19 | 10 | 2 | 38% alone; higher as a unit with 03 | 11 | Ghatna PYQ bank, Vision 2021 | Audit Round 01 done (55.5 Reject on old tree). Rebuild running on fee |
| 03 | The Assembly, the Charges, the Legacy (03a, 03b, 03c) | 12,041 | 27 | 15 | 3 and 4 (salient features) | 34% (our files are Assembly-centred, Laxmikanth 3 and 4 are features-centred) | 10 | Vision 2021, Subramanian | Same production unit as 02. Borrowed features home is 03b station s3b-4 |
| 04 | Mains Answer Lab (04) | 2,406 | 13 | 2 | 4 and 91 (landmark judgements) | 7% (skills lab, percentage not meaningful) | 14 | Vision 2021, PW Mindmap, OnlyIAS Judgements | Built as a lab. Finish after the chapters it draws on |
| 05 | Preamble (05) | 6,055 | 12 | 8 | 5 | 65% | 15 | Vision 2021, Ghatna PYQ bank | Built, healthy. Audit round still due |
| 06 | Citizenship (06) | 4,534 | 13 | 8 | 7 | 39% | 10 | Vision 2021, OnlyIAS Sampoorna 1 | Built. Needs post-2019 layer (CAA rules, census) from PMF Magnum |
| 07 | Union and its Territory (07) | 3,558 | 10 | 7 | 6 and 41 | 31% | 10 | Subramanian, Ghatna PYQ bank | Built thin. States list and reorganisation history to deepen |
| 08 | Fundamental Rights (08a, 08b, 08c) | 12,080 | 36 | 21 | 8 | 37% | 17 | Subramanian, Ghatna PYQ bank, JN Pandey doctrine on screen | Biggest built chapter after 01. Case layer is the gap |
| 09 | DPSP and Fundamental Duties (09) | 3,786 | 11 | 6 | 9 and 10 | 33% | 13 | Vision 2021, Ghatna PYQ bank | Built. Case and implementation layer to add |
| 10 | Amendment and Basic Structure (10) | 3,409 | 11 | 6 | 11 and 12 | 33% | 16 | OnlyIAS Sampoorna 1, OnlyIAS Judgements | Built. Full amendment table and case ladder to add |
| 11 | System of Government (11) | 4,288 | 11 | 8 | 13, 14 and 95 | 29% | 11 | OnlyIAS Sampoorna 1, Vision 2021 | Built. World constitutions comparison is the gap |
| 12 | Union Executive (12) | 5,445 | 14 | 10 | 18 to 22 | 32% | 17 | Subramanian, Ghatna PYQ bank | Built. Ordinance and pardon case layer to add |
| 13 | Union Legislature, Parliament (13) | 4,797 | 13 | 9 | 23 to 25 | 25% (largest Laxmikanth source, 34,707 words) | 14 | Vision 2021, Ghatna PYQ bank | Built but far under source size. Priority rebuild |
| 14 | State Executive (14) | 4,049 | 11 | 8 | 30 to 32 | 50% | 14 | OnlyIAS Sampoorna 1, Ghatna PYQ bank | Built. Governor controversies need current layer |
| 15 | State Legislature (15) | 5,546 | 13 | 7 | 33 | 61% | 15 | Subramanian, Ghatna PYQ bank | Built, comparatively healthy |
| 16 | Supreme Court (16) | 5,318 | 13 | 9 | 26 to 29, 36, 92 to 94 | 23% (source 33,371 words, case-heavy) | 18 | Vision 2021, OnlyIAS Judgements | Priority rebuild. Cases and doctrines are the gap |
| 17 | High Courts and Subordinate Courts (17) | 4,959 | 15 | 10 | 34, 35, 37, 38 | 43% | 18 | Vision 2021, Disha Compendium | Built. Madhya Pradesh High Court layer needed for MPPSC |
| 18 | Emergency Provisions (18) | 4,951 | 14 | 10 | 17 | 72% | 12 | Vision 2021, Ghatna PYQ bank | Built, healthiest coverage after 01 |
| 19 | Centre-State Relations (19) | 11,578 | 20 | 17 | 15 | 60% | 14 | OnlyIAS Sampoorna 1, Ghatna PYQ bank | Built strong. Finance and GST layer to refresh |
| 20 | Inter-State Relations (20) | 1,336 | 5 | 2 | 16 and 72 | 46% of a small source | 11 | OnlyIAS Sampoorna 1, Ghatna PYQ bank | Skeleton. Rebuild needed |
| 21 | Local Government (21) | 1,600 | 7 | 2 | 39, 40 and 73 | 22% | 15 | Disha Compendium, Ghatna PYQ bank | Skeleton. High MPPSC weight. Priority rebuild |
| 22 | UTs, Scheduled and Tribal Areas (22) | 1,539 | 5 | 2 | 41, 42, 77, 78 | 18% | 16 | Vision 2021, Ghatna PYQ bank | Skeleton. Rebuild needed |
| 23 | Constitutional Bodies (23) | 1,456 | 8 | 3 | 43 to 54 (twelve bodies) | 23% | 17 | Vision 2021, Ghatna PYQ bank | Skeleton covering twelve bodies in 8 stations. Priority rebuild |
| 24 | Non-Constitutional Bodies (24) | 8,122 | 17 | 10 | 56 to 71 selection | 55% (59 of 104 bodies named) | 16 | OnlyIAS Sampoorna 2, Vision 2021, CivilsDaily Smash | Recently rebuilt. Audit round due |
| 25 | Regulatory and Quasi-Judicial Bodies (25) | 1,376 | 6 | 3 | 36 to 38, 62, 63 | 15% (sector regulators are not in Laxmikanth at all) | 17 | Vision 2021, OnlyIAS Sampoorna 2 | Skeleton. Source must be Vision and official regulator sites |
| 26 | Elections and RPA (26) | 1,320 | 6 | 3 | 79 to 86 | 21% | 13 | CivilsDaily Smash, Vision 2021 | Skeleton. RPA bare text is not on the shelf |
| 27 | Administration and Governance (27) | 1,180 | 5 | 3 | 55, 74 to 76, 87, 88, 90 | 10% (lowest in the book) | 14 | Vision 2021 by a wide margin | Skeleton. Substance must come from Vision 2021 and PMF Magnum |

Reading of the table: the book is top-heavy. Chapters 01, 02 plus 03, 08, 19 and 24 carry real depth. Chapters 20 to 27 (except 24) are skeletons of 1,180 to 1,600 words including boilerplate, yet they include high-weight exam areas: local government, constitutional bodies, elections and governance. No chapter from 05 onward has had a forensic audit round of the kind Chapters 01 and 02 received.

## 3. The PDF books: full inventory

40 PDF files, 30 unique by content, 22 distinct books or sets. Duplicate findings: the four Vision parts exist twice (main folder and `vision/` subfolder), Vision Part 1 exists four times under two names, Part 3 three times, PT-365 twice, and `7. Polity complete Hand Written.pdf` and `Khan sir_Polity.pdf` are byte-identical (same file, two names). Deleting exact duplicates would free roughly 120 MB of the 881 MB.

| # | Book or set | Files in repo | Pages | Words extracted | Machine readable? | Layer and permitted use | Chapters covered (of 27, at 10 or more hits) |
|---|---|---|---|---|---|---|---|
| 1 | Laxmikanth, Indian Polity 8th edition (plus second scan and one older 1,646 page edition) | 3 | 1,186 | 372,653 in corpus | Yes | **Spine. Canonical.** Wording and coverage for every chapter | 27 of 27 |
| 2 | D. D. Basu, Introduction to the Constitution of India (two scans, 248 and 513 pages) | 2 | 248 | 0 | **No, image only** | **Doctrine. Canonical.** Read on screen until OCR is done | Not probed. By table of contents it spans all doctrine chapters |
| 3 | File named JN Pandey, Constitutional Law of India | 1 | 550 | 163,224 words of garbled font text | **No.** Content is the Hindi Constitution text in a non-Unicode font | **Doctrine. Canonical in print form.** Needs OCR or a clean English copy before any use | Not probed (extraction garbage). Do not mistake zero hits for zero coverage |
| 4 | S. G. Subramanian, Indian Constitution and Indian Polity | 1 | 521 | 236,391 | Yes | Second textbook. Cross-check for Articles and cases until Basu is OCRed | 26 of 27 |
| 5 | Vision IAS, Polity and Governance 2021, Parts 1 to 4 (plus one combined image-only copy) | 9 files counting duplicates | 822 across 4 parts | 404,371 | Parts yes; combined copy no | Contemporary and Mains layer. Strongest after Laxmikanth. Never cite on a served page | 27 of 27 |
| 6 | Vision IAS PT-365 Polity 2022 | 2 | 60 | 23,761 | Yes | Current affairs 2021 to 2022 and trap patterns | 8 of 27 |
| 7 | PMF IAS, Prelims 2026 Magnum, Yearly Polity and Governance | 1 | 105 | 31,462 | Yes | Freshest current affairs layer (2024 to 2025 facts) | 8 of 27 |
| 8 | OnlyIAS, Sampoorna Indian Polity and Constitution, volumes 1 and 2 | 2 | 322 and 222 | 190,543 and 118,779 | Yes | Cross-check and tables. Volume 1 is text-order, volume 2 carries bodies and governance | 26 and 15 of 27 |
| 9 | OnlyIAS, Important Judgements and their Significance | 1 | 61 | 20,019 | Yes | Case bank for chapters 04, 08, 10, 16, 18 | 7 of 27 (by design) |
| 10 | Disha, Polity and Governance Compendium for Prelims | 1 | 220 | 158,215 | Yes | Prelims fact cross-check | 27 of 27 |
| 11 | CivilsDaily, Smash Mains 2026 X-Factor Notes | 1 | 331 | 164,434 | Yes | Mains framing, strongest single source for chapter 26 | 22 of 27 |
| 12 | UPSC Pathshala (Ufaber), Polity | 1 | 658 | 118,208 | Yes | Plain-language cross-check | 23 of 27 |
| 13 | Physics Wallah, Udaan 2026 Polity | 1 | 158 | 79,812 | Yes | Prelims revision cross-check | 26 of 27 |
| 14 | Physics Wallah, Udaan 500 Plus, 2026 | 1 | 98 | 47,201 | Yes | Fact-list revision | 16 of 27 |
| 15 | Physics Wallah, Mindmap Indian Polity | 1 | 134 | 88,452 | Yes (text under diagrams) | Diagram ideas only. Our diagrams must be original | 26 of 27 |
| 16 | Manuj Jindal AIR 53, Polity Notes | 1 | 250 | 49,309 | Yes | Answer-writing register for chapter 04 | 19 of 27 |
| 17 | AKS IAS, Indian Polity Quick Revision | 1 | 68 | 36,462 | Yes | Revision lists only | 24 of 27 |
| 18 | IAS Network, Short Notes (English) and Hindi Notes | 2 | 103 and 120 | 34,822 (English probed) | Yes | Skim layer. Verify every fact before use. Hindi volume for Hindi terms | 23 of 27 |
| 19 | Ghatna Chakra, Purvavlokan Polity 2026 (previous year questions) | 1 | 530 | 332,067 | Yes | **PYQ bank for internal checking only.** Widest question coverage on the shelf. House rule: re-source every question from official UPSC and MPPSC archives and never name this book on a served page (see CH01 review, S1) | 27 of 27 |
| 20 | Handwritten complete notes (same file also named Khan Sir Polity) | 2 copies of 1 file | 96 | about 0 usable | No (handwriting scans) | Not usable | Not probed |
| 21 | Laxmikanth notes by Raj Holkar | 1 | 64 | about 0 usable | No (scans) | Not usable. The book itself is already item 1 | Not probed |
| 22 | Two DOCX files, Polity Notes and Polity Short Notes | 2 (not PDF) | n/a | n/a | Yes but unvetted | Do not cite. Delete or verify line by line | Not probed |

Missing from the shelf, and each absence has a cost:
1. **The Constitution of India bare text (updated English PDF).** The only constitutional text on the shelf is the garbled Hindi font file. Every verbatim quote currently depends on Laxmikanth's paraphrase.
2. **Constituent Assembly Debates and Granville Austin** for Chapters 01, 02 and 03 primary sourcing. Cited in footers, not present as files.
3. **A modern-India history book** (for example Spectrum or Bipan Chandra). Chapter 01 has the thinnest book support on the shelf (9 of 18 books, top score only 63 hits against 940 for the Supreme Court chapter).
4. **Any Madhya Pradesh specific book** (MPPSC polity and Madhya Pradesh general knowledge). Every Madhya Pradesh panel in the book currently has no shelf source.
5. **Bare Acts**: RPA 1950 and 1951 (chapter 26), Citizenship Act as amended (chapter 06), and the new criminal codes where they touch Articles 20 to 22 (chapter 08).

## 4. Per-chapter source recipe (simple rule)

For every chapter the recipe is the same shape. Spine: Laxmikanth chapters listed in section 2, pulled from `polity/corpus/`. Second voice: Vision 2021 parts, except chapters 24 and 25 where OnlyIAS Sampoorna 2 is level or better, and chapter 26 where CivilsDaily Smash leads. Doctrine check: Subramanian now, Basu on screen for contested points, Pandey after OCR. Questions: Ghatna Chakra bank to discover what has been asked, then re-source from official UPSC and MPPSC papers before anything is printed. Current affairs: PMF Magnum 2026 first, PT-365 2022 second, each touching only about 8 chapters, so chapters outside that list need the CURRENT-AFFAIRS-REGISTER, not these PDFs. Cases for 04, 08, 10, 16 and 18: OnlyIAS Judgements plus Laxmikanth chapters 91 to 94, verified against judgments themselves.

Chapters where the shelf is weak and writing must lean on official sources instead: 01 (history), 25 (sector regulators SEBI, TRAI, CCI, IRDAI), 26 (election law bare text), 27 (governance schemes and reports), and every Madhya Pradesh panel in every chapter.

## 5. The plan: order of work for all chapters

Same unit of work as Chapters 01 and 02 for each chapter: fact register first, representation map second, build third, forensic audit round last. No chapter is called done on the builder's word.

| Phase | Chapters | Why this order | Main sources to pull |
|---|---|---|---|
| 0. Finish what is running | 02 plus 03 unit (Round 02 audit when fee returns it), 01 fixes S1 to S10 | Implementation is already moving on fee at `45a5243`. Closing these frees the pattern for every later chapter | Audit files already delivered; official UPSC and MPPSC archives for 01 station 4.8 |
| 1. Heavy and weak | 16, 13, 21, 23, 26, then deepen 08 | Largest Laxmikanth sources with lowest coverage (16 at 23%, 13 at 25%) and three skeleton chapters with high exam weight (21, 23, 26). 08 is big but its case layer is thin | Laxmikanth corpus; OnlyIAS Judgements for 16 and 08; Vision 2021 for 21 and 23; CivilsDaily for 26 plus RPA bare Acts to acquire |
| 2. Skeletons and governance | 27, 25, 22, 20, 11, 12 | 27 at 10% and 25 at 15% are the weakest coverage in the book; 20 and 22 are short chapters that can be finished fast | Vision 2021 (leads 25 and 27), Sampoorna 2, PMF Magnum, official regulator and ministry pages |
| 3. Built middle | 06, 07, 09, 10, 17, 14, 15 | Real chapters needing one audit round each: fact register, representation, case and current layers | Laxmikanth corpus; Sampoorna 1; Subramanian; PMF Magnum for 06 |
| 4. Polish and skills | 05, 18, 19, 24, then 04 | Healthiest chapters (60 to 72% coverage). Light audit and consistency pass. The Mains lab (04) goes last because it must quote finished chapters | Manuj Jindal notes for 04 register; completed chapter text |
| 5. Book-level repairs | Index numbering (28, 29, dead 03 card), OCR Basu and Pandey, de-duplicate resource folder, acquire the five missing sources in section 3 | These unblock every later audit. OCR alone converts two canonical books from decoration into evidence | OCR tooling; official Constitution PDF; one history book; one Madhya Pradesh book; bare Acts |

Acceptance bar proposed for every chapter, same shape as Chapter 02: Absent 0 on that chapter's fact register, Thin under 10% of probes, Laxmikanth named-thing coverage at or above 75% (with written exemptions for the rest), zero dashes, `check_polity.py` clean, and an auditor score at or above 75 with no gate breached.

## 6. Method and limits (EVIDENCE)

Commands: `git ls-tree` on both branches for file counts; `md5` over all 40 PDFs for duplicate detection (30 unique contents); pypdf 6.21 extraction of 19 book files into scratch text (JN Pandey excluded from probing after inspection showed non-Unicode Hindi font output; the 18 probed texts are listed in the CSV header); four signature regex probes per chapter with word-boundary Article matching (full 27 by 18 matrix saved as `polity/audit/all-chapters-book-matrix.csv`); Laxmikanth coverage recomputed with the entity extractor from `tools/coverage.py` over `polity/corpus/NN-laxmikanth.txt` against chapter HTML stripped of SVG, script and style.

Limits: (a) signature probes measure presence, not quality or correctness; (b) extractor word counts for speech-bubble and mindmap PDFs understate visual content; (c) Basu and Pandey coverage cannot be probed until OCR, so doctrine depth is understated for chapters 08, 10 and 16; (d) word counts of our chapters include navigation boilerplate; (e) Chapter 01 and 02 numbers mix branches because the fee branch is mid-rebuild, and the fee head will move again.

## 7. DELTA since the last whole-book statement

MASTER-PLAN recorded 29 planned chapters, 30 pages built and 79 diagrams at its last measurement. Served pages are now 39 on fee with 722 diagrams clean. What changed is concentration: Chapters 01 and 02 absorbed almost all deep work (43 stations and 85,386 words in 01 alone on fee, a full audit and rebuild cycle in 02), while chapters 20 to 27 remain at their skeleton sizes. The proposed phase order above is designed to flatten that curve, heaviest sources and weakest skeletons first.

Claim permitted: **29 chapters planned, 27 topics built, 22 PDF books shared (40 files). Two chapters audited. Twenty-five chapters awaiting their first forensic round, seven of them still skeletons.**

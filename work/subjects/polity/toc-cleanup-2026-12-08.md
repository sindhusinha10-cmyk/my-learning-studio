# Polity Step 1 TOC cleanup, 2026-12-08

Recorded by the ZCode session taking over Polity Steps 2-5 after the Percher session hit its usage limit. This file documents an Owner-review quality repair to the Step 1 draft TOC. The Owner Accept gate stays PENDING; nothing here accepts the TOC.

## Problem

The Owner reviewing the Step 1 UI found junk entries in the TOC tree. Investigation confirmed two junk classes and one encoding class:

1. Body sentences promoted to Main Topics: five nodes beginning "It elected...", "It ratified...", "It adopted..." (constituent-assembly narrative sentences from book 02c5f602, IAS Network short notes).
2. Publisher front-matter and OCR cut lines used as chapter titles: "DELHI JAIPUR PUNE HYDERABAD AHMEDABAD LUCKNOW CHANDIGARH" (publisher city list) used as the parent of the Emergency and President chapters, truncated all-caps lines ("MODEL CODE OF CONDUCT AND ELECTION", "COURTS, ISSUES, JUDICIAL REFORMS AND", "PILLARS OF EFFECTIVE GOVERNANCE ENVISAGED BY NITI"), a stray "of Parliament" node with fragment children ("untouchability", "institutions"), and an OCR garbage node "Hz。12-35".
3. The truncated headings are truncated in the source books themselves (OCR cut the line); the missing words were recovered from the adjacent source lines, not invented.

## What was changed

Surfaces repaired: `runtime/step1/polity/skeleton.json` (Owner review surface, 623 to 614 nodes) and the Step 1 TocNode table in `runtime/step1/step1.db`, then a fresh consolidated merge (consolidated_id 699; earlier 697 and 698 were intermediate merges of the same repair and are superseded, none accepted).

Deleted (9 skeleton nodes, 11 DB rows):

- 5 sentence-fragment Main Topics ("It elected Dr. Rajendra Prasad...", "It ratified India's membership...", "It adopted the national anthem/song/flag..."). No page ranges, no children.
- "of Parliament" with fragment children "untouchability" and "institutions" (book 52305784).
- "Hz。12-35" (book 67c0932d).
- 2 "© Vision IAS DELHI | JAIPUR | PUNE..." footer rows (books 054d5bee, ce650bd9) found during API verification.

Retitled (5 skeleton nodes, 4 DB rows), each grounded in its own children or the book's own heading lines:

| Old title | New title | Grounding |
|---|---|---|
| DELHI JAIPUR PUNE ... CHANDIGARH (book 32372951) | Emergency Provisions | child nodes "Criticisms of Emergency Provisions", "Important Articles related to Emergency Provisions" |
| DELHI JAIPUR PUNE ... CHANDIGARH (book 8ea0a6a0) | The President of India | child nodes "Conditions of the President's Office", "Powers and Functions of the President" |
| MODEL CODE OF CONDUCT AND ELECTION | Model Code of Conduct | same book's TOC entry "10.2 Campaigning Guidelines and Model Code of Conduct" |
| COURTS, ISSUES, JUDICIAL REFORMS AND | Judiciary: High Courts, Subordinate Courts, Judicial Reforms and Judicial Activism | same book's own heading line "Student Notes: JUDICIARY- HIGH COURT, SUBORDINATE COURTS, ISSUES, JUDICIAL REFORMS AND JUDICIAL ACTIVISM" |
| PILLARS OF EFFECTIVE GOVERNANCE ENVISAGED BY NITI (skeleton only) | Pillars of Effective Governance Envisaged by NITI Aayog | source line continues "AAYOG" on the next line in book cb1ea93a |

Mojibake check: no U+00C6 or other encoding-damaged characters remain in node titles; apostrophes are U+2019 (correct typography).

## Validation after cleanup

- Step 1 validation: PASSED, 0 failed checks (reports regenerated via write_report).
- Step 1 testing: PASSED, 0 failed checks.
- Consolidated TOC API check: fixed titles present, the 12 repaired junk titles absent.
- Nodash: zero U+2013/U+2014 in this file; runtime artifacts scanned by the Step 1 dash check inside validation.

## Scope limits (honest record)

- The consolidated TOC in the DB contains about 45k nodes across ALL subjects (merge_toc without a book filter). Only Polity-facing junk was repaired today. Junk-like rows may exist in other subjects' TOC rows (for example several "Institutions" level 2-3 rows in books 2fe36138, 31a73544, b783bc8a, 60ff3a2b, b19bde51, d7f39a8f); those need their own subject-scoped review before those subjects reach their gates.
- The uncommitted `mppsc new nov/step0/subject_reports.py` working-tree diff (Step 4 toc_present and artifact path changes) was left exactly as the previous session left it; not committed by this session.
- runtime/ is gitignored by design, so the repaired skeleton and DB are local to this checkout; this file is the tracked provenance record.

## Next

Step 2 (evidence linking) last measured 2025/2651 claims linked (76.4 percent) against the old draft TOC and honestly FAILED. One observed contributor: several claim blocks carry huge text_spans (whole PDF sheets) with empty node_id, which no single TOC node can honestly absorb. Step 2 must be re-run after the Owner accepts the repaired TOC, and the linking pass needs a proper diagnosis before any threshold is touched. The 90 percent minimum is committed code (STEP2_LINK_MIN_RATIO = 0.90) and was not changed.

# H20 Repair Log R2: finding by finding disposition

Repair lane: Blueprint Repair Architect B2, DeepAI Legion Stream B, chapter H20.
Repaired artifact: `H20-BLUEPRINT-R2.md` (H20-B1-002), which supersedes `H20-BLUEPRINT.md` (H20-B1-001) in full.
Basis: independent challenge `H20-BLUEPRINT-CHALLENGE-R1.md` (verdict CHANGES_REQUESTED) and the 14 repair directives issued with this lane.
Files written by this lane: this log and `H20-BLUEPRINT-R2.md`. No other file was created, edited or deleted. `H20-BLUEPRINT.md`, `H20-BLUEPRINT-STRUCTURE.json` and every dossier, charter, audit and draft are untouched.
Posture: repair, not defence. Where v1 was right, R2 says so; where v1 was wrong, R2 states what replaces it.

## 1. Disposition summary

| Status | Count | Findings |
|---|---|---|
| REPAIRED | 11 | F-01, F-03, F-05, F-06, F-07, F-08, F-09, F-10, F-11, F-13, F-14 |
| ESCALATED (gate in place, print blocked pending an answer) | 3 | F-02, F-04, F-12 |

No source fact was invented to close a gap. Where a fact is missing, R2 either writes around it, prints the month or year, forbids the print, or records a new claim row request (NR-01 to NR-08) that must be answered before the affected sentence can print.

## 2. Finding by finding disposition

### F-01 Date tie-break meta-rule

- **Challenge mapping:** verdict item 3. Related: L-04, blueprint v1 section 2.2.
- **What was wrong:** v1 had no tie-break rule. div-03 printed Spectrum's 4 May 1930 as the primary and relegated the standard 5 May to a named variant; div-04 did the exact opposite, printing the standard 5 March 1931 and relegating Spectrum's 14 February. Two HIGH-versus-standard conflicts, two opposite resolutions, no stated principle. Section 3.8 went further and asserted in declarative form, "Print 5 March 1931 as the examination answer", converting an unresolved MED row into a teaching instruction before the row existed.
- **The repair:** one rule with six ordered clauses (Rule A ledger record first, Rule B two readings named in one sentence, Rule C never a sole contested value in a table, figure, stepper or companion list, Rule D MED or LOW attribution in the same sentence or row, Rule E function before date, Rule F an open gate means unprintable), stated once in 2.1 and applied to all eight divergences in 2.2. The closing paragraph of 2.2 states the withdrawals explicitly: no "examination answer" instruction, no bare-date carve-out, no per-divergence exception. Each divergence row carries the clause letters that govern it.
- **Sections changed in R2:** 2.1, 2.2, 2.3, and every divergence mention in 4.3, 4.5, 4.7, 4.8, 4.9.
- **Status:** REPAIRED. No open question: the rule decides each case, and where it cannot decide it forbids the print (Rule F).

### F-02 N-072, 42 of 141 versus S4's 42 of 101

- **Challenge mapping:** verdict item 4.
- **What was wrong:** v1's section 3.6, section 7 and companion printed 141 with no disclosure, while `S4-CHAPTER-AUDIT.md` section 4.1 stated as fact that the draft's "42 of 101 seats in 1923" is correct. Two Stream B artifacts would have shipped different examination numbers. v1 listed N-072 only as a re-verification item (R-02 list), which satisfies neither 2.2 nor the divergence rule.
- **The repair:** both texts were read. div-07 is opened in 2.2 with both figures and their exact attribution: N-072 is the ledger row, Spectrum 2019 print, ch. 17, printed p. 343, HIGH; the 101 figure is the audit's assertion in section 4.1, which gives no locator and calls the draft correct. The fraction is marked **not printable**: it may not appear in prose, a table, a figure, a twin text or the companion. What may print from N-072's own row text is "42 elected seats" with no denominator and "a majority in the Central Provinces assembly". Section 5 prints that gated form, the companion's numbers list excludes the fraction, FIG H20.3 and T-08 are checked against the gate, and Appendix A.3 records the closing condition.
- **Sections changed in R2:** 2.2 (div-07), 4.5, 4.12, 7.1, Appendix A.3, R-08, R-18, 11 item 3.
- **Status:** ESCALATED, with the gate in place. Exact open question: **which denominator does Spectrum, ch. 17, printed p. 343 actually carry, 141 or 101, and who re-reads that page against the draft's source and records the locator?** Until that is answered the fraction does not print anywhere.

### F-03 Gandhi-Irwin 5 March 1931 as "the examination answer"

- **Challenge mapping:** verdict item 3.
- **What was wrong:** v1's section 7 date table carried the row as "div-04: 5 March 1931 as exam answer, 14 February 1931 in Spectrum", and section 3.8's unresolved block instructed authors to "Print 5 March 1931 as the examination answer, then one sentence naming Spectrum's 14 February". N-108 is MED, from an image-only copy at chapter level with OCR pending, and its own gap note says "resolve before print". The instruction therefore printed an unresolved row as the answer.
- **The repair:** the meta-rule governs. div-04 now reads under Rule B and Rule C: the pact was concluded in the first quarter of 1931, Spectrum dates the Delhi agreement to 14 February 1931 [H20-N-107, printed p. 379], and standard references give 5 March 1931 [H20-N-108, chapter level, OCR pending, MED]. Both print, both are named, neither is "the examination answer". The v1 instruction is marked **withdrawn** in the register, and section 2.2's closing paragraph repeats the withdrawal. Section 4.7's date discipline adopts it.
- **Sections changed in R2:** 2.2 (div-04), 4.7.
- **Status:** REPAIRED. The copy can now be drafted: it names both dates in one sentence and asserts neither as the answer. Residual risk (the pact day is still single-sourced on the standard side) is recorded in R-03, not left in the copy.

### F-04 Poona Pact Award seats, 78 in N-116 and 71 in N-119

- **Challenge mapping:** verdict item 5.
- **What was wrong:** T-05 printed "78 with double vote, versus 147" and silently discarded the 71 that N-119 says the Pact raised the figure from. Both rows are HIGH and both come from the same work, printed pp. 389-392, so the ledger contradicts itself inside one chapter and v1 resolved the contradiction by dropping one reading.
- **The repair:** both rows were read against their own texts. N-116: "78 seats for depressed classes with double vote for 20 years". N-119: "reserved seats raised from 71 to 147 provincial and 18 per cent central". Both purport to describe the same quantity, the Award's provincial reserved-seat figure for the depressed classes; N-119's "from 71" is the Award's figure, not a Pact figure. The rows do not support treating them as two different quantities (Award seats versus Pact seats, or general versus total). Therefore div-08 is opened as a genuine conflict, not as a distinction. T-05 carries the direction of change and the Pact figures (147 provincial and 18 per cent central, corroborated by SRC-04 p. 33), plus a disclosure line; no single unqualified Award numeral ships, and FIG H20.2's Award node carries no numeral. Section 7's prose either omits the starting numeral or prints both with attribution. Appendix A.3 records the closing condition.
- **Sections changed in R2:** 2.2 (div-08), 4.7, 6, 7.1 (T-05 and FIG H20.2), Appendix A.3, R-18, 11 item 4.
- **Status:** ESCALATED, with the gate in place. Exact open question: **is the Award's depressed-class provincial figure 78 or 71, and are the two readings one quantity or two; who re-reads printed pp. 389-391 and printed p. 392 together with SRC-04 p. 33 and records the answer on one row?** Until then neither numeral prints as settled.

### F-05 N-121 and N-154, interpretive rows used assertively

- **Challenge mapping:** verdict items 5 and 6. Related: L-03.
- **What was wrong:** both rows carry the gap note "interpretive, attribute to Spectrum". v1 put N-121 inside T-05, a numbers table, so an interpretive denunciation of the Poona Pact rode in as if it were a cell value, and it sat in section 7's unconditional claim list. v1 put N-154 in section 9's unconditional "claims drawn on" list with no attribution condition.
- **The repair:** both are moved out of the unconditional lists and into the interpretive category in 4.7 and 4.9. N-121 is removed from T-05's claim IDs and from any table; its home is the prose that answers what the Pact did and did not settle, attributed to Spectrum in the same sentence, and it may not be the only verdict in the section: the gain side is stated from the rows (separate electorates abandoned, 147 provincial, 18 per cent central, the government accepting the Pact as an amendment to the Award) [H20-N-119][H20-N-120]. N-154 prints only as Spectrum's reading, attributed in the sentence, and is banned from tables, figure labels and the companion's numbers list.
- **Sections changed in R2:** 2.3, 4.7, 4.9, 7.1 (T-05 claim IDs).
- **Status:** REPAIRED.

### F-06 The MP pending note versus the lane D prohibition

- **Challenge mapping:** verdict item 8. Related: charter goal G3, L-05.
- **What was wrong:** v1 section 4.3 made it mandatory to print a reader-view note naming Sitamau, Sailana, Bhainsdehi, Mandsaur, Shajapur, three named leaders, Ganjan Singh Korku, Gyananand and Premdhan, while 4.4.2 said the place names were "dropped from all copy, tables and SVGs" and the L-D prohibition said the author "may not name" the same list. Lane D violated one mandatory instruction whichever way it wrote, and the note also taught the distractors back to a revising student in the one block a student reads for what might be true.
- **The repair:** the two functions are separated into two artifacts that never mix. (1) Reader-facing: section 5.3 defines a category-level pending note with no names, five categories, the settling works and institutions, the file-scoped rule, and the explicit silence sentence; 5.4 states that no name from the excluded list appears in reader copy in any role, including as a correction or a distractor warning. (2) Build-time: Appendix A.1 is a gap register addressed to future researchers, holding the names, rows, statuses and settling sources, with a header saying it is never assembled and never printed. Lane D's prohibition is rewritten in 9.2 so the lane must do exactly one thing with those names, record them in the never-assembled gap block of its claims footer; 9.1 defines that block; 9.3 requires assembly to strip it; R-17 adds a review grep so a leak returns the file.
- **Sections changed in R2:** 5.3, 5.4, 5.5, 9.1, 9.2, 9.3, Appendix A.1, R-17.
- **Status:** REPAIRED. The internal contradiction is gone: the lane is now required to record the names where they cannot be read by a student, and required not to print them where a student would read them.

### F-07 M-023 and the asserted "no MP parallel government"

- **Challenge mapping:** verdict item 8. Related: v1 section 4.1 tier 4, M-030.
- **What was wrong:** M-023 is a LEAD row with "NONE FOUND" as its source and zero hits for all eight names. v1 excluded it from teaching copy in 4.1 tier 4, then cited it in section 10's date table as the claim behind "No MP parallel government | negative statement". That converts absence of evidence into an asserted negative, and it contradicts the M-030 pattern, which states a negative only about the files searched.
- **The repair:** M-023 is removed from every claim-support column; 5.1 item 6 states the rule that no negative claim may rest on a zero-hit row. The negative is re-attributed to M-030's file-scoped scope language, and 5.6 states positively what is established for the region (Nagpur 1920, the March 1930 Nagpur reporting, the forest-law item and its regional execution, Tripuri 1939, the attributed Vidisha report, and the file-scoped finding). The explicit sentence is added in 5.3 item 5: for the princely states of the region the sources examined are silent, so the chapter makes no claim in either direction. The date table row is deleted, not reworded.
- **Sections changed in R2:** 4.10, 5.1, 5.3, 5.6, 5.5, R-13.
- **Status:** REPAIRED.

### F-08 The Charan Paduka day exception

- **Challenge mapping:** verdict item 8. Related: v1 sections 4.1 tier 3 and 4.4.1, L-05.
- **What was wrong:** v1's MP date rule said "no day-level MP date may be printed except 14 January 1931 in the cross-reference sentence", an explicit carve-out from its own rule, and the trap block printed the day. At the same time 4.1 tier 3 required a same-sentence attribution or confidence flag for every VERIFIED-LOCAL MED row, including M-011. Two instructions governed the same sentence and only one could be obeyed. The MED attribution rule was the right one; the day exception was the wrong one.
- **The repair:** the carve-out is deleted. Rule D now governs: one MED row, no conflict, so the date prints only with its basis and confidence in the same sentence. The repaired sentence is specified in 5.2 item 8: a local MP compilation records a firing on 14 January 1931, Makar Sankranti, on the Urmil river in Chhatarpur district [H20-M-011, MED; detail and the event belong to H26], with no casualty figure, no village name and no officer's rank. The H26 cross-reference is kept. A single closing rule in 5.2 item 11 replaces the exception and applies to every MP day-level date: no MP day-level date prints without its basis in the same sentence or the same table row.
- **Sections changed in R2:** 2.1 (Rule D), 4.10, 5.2 items 8 and 11, 5.5 item 6.
- **Status:** REPAIRED.

### F-09 M-008 dated arrests versus the MP no-day rule

- **Challenge mapping:** verdict item 8.
- **What was wrong:** T-07 admitted a dated seven-name list (8 April 1930 meeting, 29 April 1930 arrests) while the section's own date rule forbade every day-level MP date except the single carve-out. The row itself is MED to LOW and says "teach if confirmed, else reduce to undated statement", so v1 shipped the most specific form of the least certain row while telling authors not to print day-level MP dates at all.
- **The repair:** one decision, stated and applied. In prose the two events print at month level, "April 1930". The day pairs appear only in T-07, in a row whose confidence column reads MED to LOW and whose source column names the local compilation, which satisfies Rule D by carrying the basis and the confidence in the same row. No day-level M-008 date enters a sentence, a figure, a trap block or the companion. The rule in 5.2 item 11 is the single date rule for the whole section, so Charan Paduka and M-008 are now governed by the same clause instead of two.
- **Sections changed in R2:** 4.10, 5.2 item 10, 5.5 item 6, 7.1 (T-07), 6.
- **Status:** REPAIRED.

### F-10 H20-BRIDGE heading 1907-1915 against content running to 1919 and 1921

- **Challenge mapping:** verdict items 1 and 2.
- **What was wrong:** the section heading said "1907-1915" while the section was required to teach the Montagu statement of 1917, the Montford report of 1918, the Act of 1919 and its commencement in 1921, and while T-01's own learner question said 1907-1919. A heading that contradicts its own claim set is a date-discipline failure in the first screen the learner sees. Worse, T-01 printed "Government of India Act 1919: passage December 1919" citing N-024, whose row carries only "report July 1918; Act in force 1921"; the December passage exists in D1 prose with no coverage row, so a table cell asserted more than its row.
- **The repair:** the heading is retitled and rescoped in 3.1 and 4.2: "The Bridge Behind 1915: Repression, Home Rule and the Constitutional Answer, 1907-1919", with the substance enumerated as the nine obligations in 4.2 (repression, war, the overseas plan, the two leagues, Lucknow, Montagu, Montford, and the 1919 Act as the bridge's output). The chapter title stays 1915-1942 as instructed, and 3.2 states the span once for every artifact. The December 1919 passage is removed from print and gated on NR-06; T-01 prints "in force 1921" only. Two cell rules are added: a cell may not assert more than its row's text, and a cell may not carry a contested value alone. Every item beyond 1919 that v1 assigned to the bridge moves out: N-017 (the 1920 Home Rule League renaming) is removed from section 2's claim list and parked in Appendix A.4, because the carried-forward lane ranges cannot move it into L-B.
- **Sections changed in R2:** 3.1, 3.2, 4.2, 7.1 (T-01), Appendix A.2 (NR-06), Appendix A.4, 0.3, R-08.
- **Status:** REPAIRED. The heading, the learner question, the claim set and the table now cover one range, and no printed date lacks a row.

### F-11 The legacy anchor h20-s1 against the 9 January 1915 opening

- **Challenge mapping:** verdict item 13. Related: charter section 3 and P0 boundary.
- **What was wrong:** v1 put the bridge first and mapped the legacy anchor `h20-s1`, whose old station opened with Gandhi's arrival and early local satyagrahas, to H20-LAB in second place. The chapter therefore no longer opened with the arrival the anchor expects, and a reader following an old deep link landed after the material had been displaced. The mapping was formally legal and substantively wrong.
- **The repair:** the order is resolved rather than the link drift accepted. Section 1 is H20-LAB, now titled "The Return and the Laboratory: Arrival and the Three Local Campaigns, 1915-1918", and it opens with the January 1915 return. Section 2 is H20-BRIDGE, the bounded backward bridge. The anchor register is restated in 3.3 with, for each of the six anchors, the old station content, the new section, and the reason it is the nearest surviving section; `h20-s4` is the only judgement call, and the reason is stated (the bulk of the old station is the Swarajist interlude, Chauri Chaura now closes section 4, and section 5's opening clause back-refers to it). Anchors are placed as the first child of the section element, HTML ids do not encode section numbers, and no anchor beyond the six is created.
- **Sections changed in R2:** 3.1, 3.3, 4.1, 4.2, 0.3.
- **Status:** REPAIRED.

### F-12 Cripps and the 1940 to 1942 window

- **Challenge mapping:** verdict item 6, and the unowned coverage hole noted in the challenge's coverage test.
- **What was wrong:** no coverage row existed for the August Offer of 1940, the individual satyagraha of 1940 to 1941, or the Cripps Mission of March 1942. Section 9 nonetheless opened with "Five pressures, one decision", and D1 itself names the Cripps failure as the first pressure. The charter assigned 1939 to 1946 to H23, but H23 is scoped to Bose and the INA, so the constitutional sequence had no owner and the chapter ended with a four-year hole that readers would fill by inference.
- **The repair:** ownership is assigned as instructed. H20 owns the individual satyagraha and the Cripps failure as the immediate cause of Quit India, because H23 owns Bose, the Forward Bloc after Tripuri, the INA, the postwar trials and 1945-46, not the constitutional sequence. Section 9 is retitled "From the August Offer to Do or Die: The Constitutional Dead End, Quit India and Its Aftermath, 1940-1944" and given a gated opening block. Five new row requests are recorded in Appendix A.2: NR-01 August Offer 1940, NR-02 individual satyagraha 1940 to 1941, NR-03 Cripps Mission March 1942, and NR-04 and NR-05 for the remaining two pressures of D1's list. The instruction is explicit: section 9's opening may print a pressure only from a row, and NR-01 to NR-03 are required before the opening is written. The boundary with H23 is stated in section 6 of the blueprint, and the span statements are aligned in 3.2 (no narrative development beyond 1943-44, with Satara's 1945 terminus printing as the row gives it).
- **Sections changed in R2:** 3.1, 3.2, 4.9, 6, 9.2, Appendix A.2, R-16, 11 item 5.
- **Status:** ESCALATED, with the gate in place. Exact open question: **who opens NR-01, NR-02 and NR-03 (and decides whether NR-04 and NR-05 will be opened), and by when, since section 9's opening cannot be drafted until those rows exist?** The blueprint cannot answer this without reading pages it does not hold, and inventing the sequence from D1 prose is exactly the defect the lane rule forbids.

### F-13 Mandatory h3 tiering, the two-h4 quota, and the length justification

- **Challenge mapping:** verdict items 10 and 14.
- **What was wrong:** every one of v1's twelve sections carried a "Required tiering (h3)" list of five to ten verbatim headings, mirrored as `requiredH3` in the JSON. That is a compulsory per-section template by another name: if every lane shipped its set, the six-identical-stations diagnosis would return with new labels. Separately, 2.1's "maximum two h4 per h3" was a numeric quota of exactly the rejected kind, 2.2 contradicted itself on structured regions, and the 9,000 to 10,950 word target was 3.5 times the current draft, cited against an S4 finding that actually supports roughly a 40 to 100 per cent increase, when the siblings run about 3,500 words.
- **The repair:** the mandatory sets are deleted and replaced by a heading freedom rule (1.2): one h2 per section, as many tiers as the content needs, h3 headings descriptive of this section's material, no two sections sharing a heading or a heading sequence, no h5, and refused stock forms including the four phase labels. Section 4 carries content obligations, explicitly labelled obligations and not headings. The two-h4 quota is deleted. The 2.2 contradiction is replaced by 1.4 item 2 (a structured region is used where it helps; no section is required to carry one). The word budget is re-derived in 3.4 from S4's own numbers: 2,700 plus 40 per cent is about 3,780 and plus 55 per cent about 4,185, against siblings at 3,480 and 3,637. The total becomes 3,480 to 4,210, roughly 3,500 to 4,200, and the twelve per-section ranges sum to that. The two v1 padding risks are capped: the companion at 180 to 220 and section 11 at 180 to 220 with citation-only content.
- **Sections changed in R2:** 1.2, 1.4, 3.1, 3.4, all twelve entries in section 4, 0.3, R-09, R-12.
- **Status:** REPAIRED.

### F-14 Table and visual ID ownership

- **Challenge mapping:** verdict items 9 and 12.
- **What was wrong:** four incompatible statements existed at once. T-05b appeared only in v1's section 3.10, was never defined, was absent from the mirror, and its cross-reference pointed at the synthesis design instead of the MP design. T-06 was assigned to the companion in 3.7 and to section 10 in section 6 and in the mirror. T-07 was assigned to the companion in 3.12 and to section 10 elsewhere. 3.13 gave the companion T-07 and T-08. Separately, Tripuri 1939, Nagpur 1920 and the forest-law item were each planned as prose in two sections. A validator reading the file could not tell which statement was authoritative.
- **The repair:** one register in 7.1 lists thirteen items (three figures, two steppers, eight tables) with one owner section and one owner lane each, the claims each may carry, and the notes that gate them. 7.2 states the rules: one ID one owner, no phantom or optional IDs, the register is an ownership instrument and not a quota, a stepper is not an SVG. 7.3 deletes T-05b outright and records that no T-09 or later exists, and that sections 5, 6, 9 and 11 carry no table. A named-ownership register in section 6 assigns the doubled facts: Tripuri to section 8 (section 10 keeps the location in one clause), Nagpur 1920 to section 4 (section 10 keeps a clause and the geography caveat), the forest-law item to section 7 (section 10 keeps the regional execution only), the Central Provinces ministry to section 8, the Swarajist result to section 5, the Pact arithmetic to section 7, and Charan Paduka to H26. Every other mention is capped at one cross-reference sentence with no numbers. FIG H20.3's national labels are given an explicit, narrow citation permission so lane D is not in breach of its own prohibition.
- **Sections changed in R2:** 6, 7.1, 7.2, 7.3, 7.4, 4.4, 4.5, 4.7, 4.8, 4.9, 4.10, 9.2, 0.3.
- **Status:** REPAIRED.

## 3. Verification performed on this lane's output

| Check | Method | Result |
|---|---|---|
| Zero-dash rule | python scan of both files for U+2014, U+2013, U+2012, U+2015, U+2212, U+2010, U+2011, U+00AD, plus a full non-ASCII inventory | 0 hits; both files are pure ASCII |
| No third-party channel or coaching handle | grep for channel, handle and watermark strings | 0 hits; local coaching material is referred to only as "local MP compilation" |
| Forbidden names in reader-facing text | grep for the eight excluded names and the two village names | the names appear only in Appendix A.1 of the blueprint, which is declared never assembled; the open-decisions list was reworded to remove the one name it had carried |
| Files touched | directory comparison before and after | exactly two new files; v1 blueprint, mirror, dossiers, charter, audit and drafts are unmodified |
| Every claim ID cited exists in the ledger | spot check of N-017, N-024, N-072, N-107, N-108, N-116, N-119, N-121, N-130, N-154, M-001 to M-011, M-023, M-030 against `H20-CLAIM-COVERAGE.tsv` | all present; N-017 is present and is parked rather than used |
| No source fact invented | every repaired sentence either cites a row or is a gate instruction | no new historical fact was introduced; the three blockers are escalated instead of closed by inference |

## 4. Coordination note (not one of the 14 findings)

A parallel lane (H20-LB) began drafting the Khilafat, Swarajists and Simon sections against the superseded v1 blueprint during this repair. Its permitted claim range (N-055 to N-092) is unchanged and its T-03 assignment is unchanged, so most of its work remains usable, but three R2 deltas touch it directly and its fragment will need a conformance pass:

1. It must not print the 42 of 141 seat fraction; R2 section 4.5 permits only "42 elected seats" with no denominator plus the Central Provinces majority clause (F-02).
2. It must not reproduce a required h3 list; headings are the author's, written to R2 section 1.2 (F-13).
3. Its Nagpur December 1920 material is correctly placed: section 4 owns that statement, and section 10 will cross-refer (F-14).

No file owned by that lane was read for content or modified by this lane.

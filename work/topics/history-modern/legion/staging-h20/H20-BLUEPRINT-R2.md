# H20 Blueprint R2: The Gandhian Era and Mass Movements (1915-1942)

Blueprint ID: H20-B1-002 (repair revision 2). Supersedes H20-B1-001 in full.
Author: Blueprint Repair Architect B2, DeepAI Legion Stream B, chapter H20.
Revision basis: independent challenge `H20-BLUEPRINT-CHALLENGE-R1.md` (verdict CHANGES_REQUESTED) and the 14 repair directives issued with this lane.
Status: DRAFT_FOR_INDEPENDENT_REVIEW (R2). Production staging only. No canonical file is touched by this document.
Files this lane wrote: this file and `H20-REPAIR-LOG-R2.md`. Nothing else was created or modified by this lane.
Machine-readable mirror: `H20-BLUEPRINT-STRUCTURE.json` was **not** modified by this lane and is now out of date. See 0.3 for the regeneration checklist. Where R2 and the mirror differ, R2 governs.

## 0. What R2 changes, and what it carries forward

### 0.1 The fourteen repairs, and where each lands

| # | Repair | Lands in R2 at |
|---|---|---|
| F-01 | One date tie-break meta-rule, applied everywhere | 2.1 to 2.3 |
| F-02 | div-07 opened for 42 of 141 versus 42 of 101, fraction not printable | 2.2, 4.5, Appendix A |
| F-03 | Gandhi-Irwin: meta-rule replaces "examination answer" | 2.2, 4.7 |
| F-04 | div-08 opened for Award seats 78 versus 71, no single unqualified number | 2.2, 4.7, 7.1 |
| F-05 | N-121 and N-154 moved to interpretive, attributed prose only | 2.3, 4.7, 4.9, 7.1 |
| F-06 | MP pending note split from lane D prohibition, names moved to a build-time register | 5.3, 5.4, 9.2, Appendix A |
| F-07 | M-023 inference removed, file-scoped negative and explicit silence sentence | 4.10, 5.6, 9.2 |
| F-08 | Charan Paduka day: basis attributed in the sentence, no bare date | 2.1 (Rule D), 4.10 |
| F-09 | M-008 dates reduced to month in prose, day pairs only in T-07 with confidence | 4.10, 7.1 |
| F-10 | Bridge retitled and rescoped 1907 to 1919, unsupported passage date removed | 3.1, 4.2, 7.1 |
| F-11 | Chapter opens with the arrival, bridge becomes the following section, anchor register restated | 3.1, 3.3, 4.1, 4.2 |
| F-12 | 1940 to 1942 gap rows, ownership assigned, boundary with H23 stated | 4.9, 6, 11, Appendix A |
| F-13 | Mandatory heading sets deleted, heading freedom rule, word budget recomputed | 1.2, 3.1, 3.4 |
| F-14 | One visual, table and stepper register with one owner each | 7 |

### 0.2 Carried forward unchanged

1. **Free-form reader surface rule.** No phase boxes, no compulsory Trigger / Mechanism / Outcome / Exam Trap modules, no word caps, no per-section word quotas, no model-answer bands, no mark-allocation tables, no fixed visual quotas and no callouts-per-section counts. The four questions (trigger, mechanism, outcome, exam nuance) remain an authoring discipline inside the lane's head, never a printed box. C-08 still returns any fragment that carries a `div.phase` or `p.phase-label`.
2. **The two draft corrections.** C-01 (Hunter censure) and C-02 (Matangini Hazra age) are carried unchanged (section 8). The remaining v1 corrections C-03 to C-08 are also retained unchanged; nothing in the challenge asked for their removal.
3. **Zero-dash invariant.** No em-dash and no en-dash anywhere, including code spans, tables, captions and twin text. Hyphens for ranges. Python scan on every fragment and on the assembled file.
4. **Claim marker convention.** Every factual sentence in a lane fragment ends with its row marker in square brackets, for example `[H20-N-096]`, and a sentence drawing on two rows carries both, for example `[H20-N-116][H20-N-119]`. A sentence whose fact has no row does not print; the gap goes to the claims footer and to the build-time gap register (Appendix A). R2 writes its own markers the same way.
5. **The four lane assignments and their claim ranges.** L-A: H20-N-001 to H20-N-054, sections 1, 2 and 3. L-B: H20-N-055 to H20-N-092, sections 4, 5 and 6. L-C: H20-N-093 to H20-N-154 plus H20-N-155 as a section-head reference only, sections 7, 8 and 9. L-D: H20-M-001 to H20-M-030 restricted to the 5.1 allow-list, sections 10, 11 and 12, with citation-only use of H20-N-001 to H20-N-160 in sections 11 and 12.

### 0.3 Mirror regeneration checklist (for the integrator, not this lane)

Before any lane drafts, `H20-BLUEPRINT-STRUCTURE.json` must be regenerated from R2. The items that must change:

1. Section order: H20-LAB is section 1, H20-BRIDGE is section 2, and every sectionNumber from 3 onward shifts by one. HTML ids do not change.
2. `requiredH3` arrays are deleted and replaced by `contentObligations` arrays copied from section 4 of R2. No mandatory heading text survives in the mirror.
3. Section 9 heading becomes the 1940 to 1944 heading in 3.1, and section 9's range note is replaced by the NR-01 to NR-05 gate.
4. Section 1 claimIds drop H20-N-017. Section 2 claimIds drop H20-N-017.
5. Section 5 claimIds keep H20-N-072 but the mirror adds `"printGate":"div-07"`. Section 7 claimIds drop H20-N-121 and move it to conditionalClaimIds as interpretive.
6. Section 9 claimIds drop H20-N-154 and move it to conditionalClaimIds as interpretive; sections 7 and 9 add the NR row placeholders.
7. `divergences` gains div-07 and div-08; div-03, div-04 and div-01 lose every `handling` string that prints a single date as the answer and gain `"rule":"Rule B plus Rule C"`.
8. `tables` drops T-05b (it never existed as a defined table) and marks T-06 and T-07 as section 10 only; `visuals` and `tables` are replaced by the register in 7.1.
9. Section 10 claimIds drop H20-M-023 as a claim-support row and add H20-M-020 and H20-M-026 as correction-only.
10. `openDecisions` is replaced by section 11 of R2.

### 0.4 Inputs read for R2

| Input | Used for |
|---|---|
| `H20-BLUEPRINT.md` (H20-B1-001) | the text being repaired |
| `H20-BLUEPRINT-STRUCTURE.json` | mirror drift, section and visual IDs |
| `H20-BLUEPRINT-CHALLENGE-R1.md` | the 14 findings, read in full |
| `H20-CLAIM-COVERAGE.tsv` (190 rows) | row text, confidence, gap notes for every ID R2 cites |
| `dossiers/D1-NATIONAL-NARRATIVE.md` | phase detail, date-function matrix, divergences, defect list |
| `dossiers/D2-MP-PARTICIPATION.md` | 30 MP rows, allow-list, boundary contract, name hygiene |
| `P1-SOURCE-INTAKE.md` | editions, pagination offsets, watermark and OCR rules |
| `P0-CHARTER.md` | goals, boundary, bridge ownership, cross-chapter contract |
| `S4-CHAPTER-AUDIT.md` | sibling weights, structural audit, the 42 of 101 assertion, the two draft defects |
| `LEDGER-NOTES.md` | L-01 to L-06, divergence list, file-scoped negative rule |

## 1. Reader-surface contract

### 1.1 Rejected for the reader surface (carried, with two corrections)

1. Compulsory Trigger / Mechanism / Outcome / Exam Trap boxes per station.
2. Word caps and fixed per-section word quotas. The ranges in 3.1 are planning ranges for the lane, not printed limits and not validator counts.
3. Model-answer bands (3-marker, 5-marker, 11-marker) printed as fill-in templates.
4. Fixed visual quotas, including any callouts-per-section rule.
5. The S4 instruction that each station carry exactly four phase divs in the fixed order. Rejected; see C-08.
6. Any statement that a section must carry a visual. "No visual" is a recorded decision (7.4).

Corrections to v1 inside this list: the v1 rule "maximum two h4 per h3" was a numeric quota of exactly the rejected kind and is **deleted**. The v1 rule "every section carries at least one region of structured text, and no section is forced to carry one where it does not" contradicted itself and is replaced by 1.4 item 2.

### 1.2 Heading freedom rule (replaces every mandatory heading set)

1. Each section carries exactly one `h2`, numbered, assertive, and readable as a table-of-contents line.
2. Below the `h2` the author uses as many tiers as the material needs and no more. Some sections will carry four `h3`s, some two, some none; one may need an `h4` for a statutory list. Tier depth is a property of the content, never of the section number.
3. An `h3` states something about this section's material: a claim, a contrast, or a question specific to the content. It never reuses a stock phrase.
4. No two sections may share a heading, and no section may repeat another section's heading sequence. If two sections open with the same words, one of them is wrong and the reviewer returns the file.
5. No `h5`. If a thought needs a sixth level it belongs in prose.
6. Register examples, which are illustrations of tone and are **not** required headings and **not** a pattern to copy: "Why a law that was never used destroyed the constitutional method"; "The clause that made the Indemnity Act the real scandal"; "Three bodies, three different launch dates". A stock form such as "Trigger", "Mechanism", "Outcome", "Exam trap", "Introduction" or "Overview" is refused at review.
7. The companion (section 12) is the only section permitted a fixed internal shape, because it is a revision surface with a stated retrieval order (4.12). Even there, the labels are what the reader needs, not a template for the other eleven sections.

### 1.3 Claim markers, corrections and the dash invariant

- Markers as in 0.2 item 4. A marker is a row reference, not a citation format: the printed source-strip names canonical works only.
- Each correction (C-01 to C-08) is binding on the lane that owns the section, and each is checkable in review. A correction may not be softened into a suggestion.
- Zero-dash invariant as in 0.2 item 3.

### 1.4 Prose rules

1. Paragraphs of three to six sentences. A phase is broken at each change of actor, arena or date function. No monolithic walls.
2. A structured region (numbered list, table, stepper) is used where enumeration or lookup genuinely helps. No section is required to carry one, and a section that carries none is not deficient.
3. Numbers print with their function attached: "379 identified dead, the official figure" is acceptable; a bare 379 is not. A number under an open divergence gate follows Rule F and does not print as a settled value.
4. Where two sources diverge, one crisp sentence names the divergence and then states what the chapter teaches. Silent harmonisation is a defect (L-04). The sentence is written once, at first mention, and not repeated at every later mention.
5. Every section closes with the one nuance MPPSC tests, in the section's own words. Not a labelled trap box; a closing clause or a short paragraph.

## 2. Date discipline: one meta-rule, applied everywhere

### 2.1 The rule

This is the only divergence rule in R2. Every divergence, every single-source date and every table cell follows it. Six clauses, applied in order:

- **Rule A, ledger record first.** The chapter teaches the date that the ledger's own record supports, taken in this order: a primary institutional record carried in the ledger (a statute's text, a session or committee record, an instrument or agreement, an official publication), then a date that the ledger's gap note itself resolves, for example by identifying a printing as a source defect. A secondary printed history does not, by itself, settle a contested date; it competes under Rule B.
- **Rule B, no record or two readings: both, in one sentence, with named attribution.** Where the ledger carries no decisive record and the readings conflict, the chapter prints both readings in one sentence, each named to the work that carries it, and teaches no single one as the answer.
- **Rule C, never a sole contested value in a table, figure, stepper or companion list.** A cell, node or line carries the month or year, or carries both readings with their tags. It never carries one contested day or figure as if settled.
- **Rule D, single MED or LOW row with no conflict: attribute in the same sentence or the same table row.** The basis and the confidence print with the value. This clause governs the one MP day-level date in the chapter (Charan Paduka) and every MED sub-date in sections 1, 6 and 8.
- **Rule E, function before date.** Passage, commencement, announcement, occurrence, decision, ratification and closure are separate objects, and a date prints with the function it belongs to. Where a "divergence" is really two functions (passage versus enforcement), Rule E governs and no contested single date exists.
- **Rule F, an open gate means unprintable.** A divergence whose resolution gate has not closed prints no settled value. The section prints the agreed part, or the month or year, or writes around the fact.

### 2.2 Divergence register (eight divergences, one handling each)

| ID | Fact | Readings, with attribution | Clause | Handling in R2 |
|---|---|---|---|---|
| div-01 | Gandhi and the Kaiser-i-Hind title | "title surrendered in the 1919 aftermath" [H20-N-050, Spectrum 2019 print, ch. 15, printed p. 323]; "formal return of the medals 1 August 1920" [H20-N-051, Grover, chapter level, OCR pending, MED] | B, C | One sentence naming both. If the item enters T-02 at all, the cell reads "1919 aftermath (formal return of medals 1 August 1920 in standard chronologies; sources differ)". No table cell carries a single date. |
| div-02 | The Morning Post collection | 26,000 pounds and 30,000 pounds inside one chapter [H20-N-054, printed pp. 326 and 329] | B, C | "A public subscription in Britain" with no amount, or both amounts in one sentence with the internal contradiction named. Never a figure in a table or a figure label. |
| div-03 | Gandhi's arrest in the salt satyagraha | 4 May 1930 [H20-N-097, Spectrum 2019 print, ch. 19, printed pp. 372-373, HIGH; the row's gap note directs disclosure]; 5 May 1930 in standard chronologies, no row | B, C | One sentence: arrested in the first days of May 1930, on 4 May in Spectrum's account and 5 May in standard chronologies. STEP H20.1 step five reads "early May 1930 (4 or 5 May; sources differ)". T-02 and T-05 do not carry the day. |
| div-04 | Gandhi-Irwin Pact signing | 14 February 1931, Delhi [H20-N-107, Spectrum 2019 print, ch. 19, printed p. 379, HIGH]; 5 March 1931 [H20-N-108, Grover, chapter level, OCR pending, MED] | B, C | The pact was concluded in the first quarter of 1931: Spectrum dates the Delhi agreement to 14 February 1931 and standard references give 5 March 1931. Both print, both are named, and neither is printed as "the examination answer". The v1 instruction that 5 March is the examination answer is **withdrawn**. |
| div-05 | The Faizpur session | December 1936, as the ledger's gap note records the actual date [H20-N-130]; "late 1937" as the printing in SRC-01 has it | A, E | Print December 1936 with the function "session". One clause may name the misprint if the exam context needs it. Never print "late 1937". |
| div-06 | The Government of India Act 1935 | passed August 1935 [H20-N-123, HIGH]; described in one place as enforced July 1935 | E, A | Rule E governs: passage is one object, commencement is another. Teach passage August 1935 and provincial autonomy operative 1937. Never print "enforced July 1935"; a disclosure clause is permitted, an assertion is not. |
| div-07 | The Swarajist seat fraction, November 1923 | "42 of 141 elected seats" [H20-N-072, Spectrum 2019 print, ch. 17, printed p. 343, HIGH]; "42 of 101" [S4-CHAPTER-AUDIT section 4.1, which calls the current draft's figure correct and gives no locator] | B, C, F | **Gate open, number not printable.** The fraction does not print in R2 in prose, table, figure, twin text or companion list. What prints from the row: "42 elected seats" with no denominator, and "a majority in the Central Provinces assembly", both carried by H20-N-072's own text. The companion's divergence list carries a no-numeral note (4.12), and T-08 carries no seat fraction. See Appendix A.2. |
| div-08 | The Award's depressed-class provincial figure | 78 seats with a double vote [H20-N-116, Spectrum 2019 print, ch. 19, printed pp. 389-391, HIGH]; "raised from 71 to 147 provincial" [H20-N-119, same work, printed p. 392, HIGH, corroborated by SRC-04 p. 33 for the 147 and the 18 per cent] | B, C, F | Both rows describe the same quantity, the Award's provincial reserved-seat figure for the depressed classes, and they disagree. The rows do not support reading them as two different quantities: H20-N-119's "from 71" is the Award's figure, not a Pact figure. Therefore the Award's starting number ships only in a cell or sentence that carries both values with attribution, or not at all. The Pact's 147 provincial and 18 per cent central do print, from H20-N-119. T-05 carries a disclosure line, not a single Award numeral. See Appendix A.2. |

Rule withdrawals, stated once: any v1 instruction to print a contested date as "the examination answer" (div-04), any bare-date exception (the MP 14 January 1931 carve-out), and any per-divergence rule that reverses another (div-03 printing Spectrum while div-04 printed the standard reference) are **deleted**. R2 has no per-divergence exceptions.

### 2.3 Divergence-adjacent rules that are not divergences

1. N-049 casualty pair: official 379 identified dead and about 1,100 wounded, plus the Congress estimate of about 1,000 killed and over 1,500 injured, in one construction. "Identified" may not be dropped. This is a paired figure, not a divergence, and Rule C does not apply.
2. The three numbers 379, 10,000 and 1.5 to 3 million belong to three events and never share a table column, a figure or a comparison sentence.
3. N-156 (LOW, no page locator) and N-157 (HIGH, not a page-locator claim) print only as attributed propositions with no locator, or not at all.
4. N-155 (NCERT) is a section-head reference only, never a body-text claim.

## 3. Section register, anchors and word budget

### 3.1 Register (twelve sections, renumbered)

The chapter opens with the return, because that is what the legacy anchor expects; the bridge follows as its own backward section (F-11). HTML ids are stable and do not encode section numbers, so deep links survive the renumbering. Word ranges are planning ranges for the lane, not caps.

| # | Section ID | HTML id | Legacy anchor | Final h2 heading | Lane | Word range |
|---|---|---|---|---|---|---|
| 1 | H20-LAB | `h20-lab` | `h20-s1` | 1. The Return and the Laboratory: Arrival and the Three Local Campaigns, 1915-1918 | L-A | 380 to 460 |
| 2 | H20-BRIDGE | `h20-bridge` | none | 2. The Bridge Behind 1915: Repression, Home Rule and the Constitutional Answer, 1907-1919 | L-A | 340 to 420 |
| 3 | H20-1919 | `h20-rowlatt-1919` | `h20-s2` | 3. The Black Act and the Bagh: Rowlatt, Jallianwala and the Failure of Inquiry, 1919 | L-A | 330 to 400 |
| 4 | H20-KHILAFAT | `h20-khilafat-ncm` | `h20-s3` | 4. Two Movements, One Programme: Khilafat and Non-Cooperation, 1919-1922 | L-B | 330 to 400 |
| 5 | H20-SWARAJISTS | `h20-swarajists` | `h20-s4` | 5. Councils as an Arena: Swarajists, No-Changers and the Case for Entry, 1922-1926 | L-B | 220 to 270 |
| 6 | H20-SIMON | `h20-simon-purna` | none | 6. From Statutory Commission to Purna Swaraj: Simon, the Nehru Report and Lahore, 1927-1930 | L-B | 260 to 320 |
| 7 | H20-CDM | `h20-cdm-poona` | `h20-s5` | 7. Salt as Leverage: Civil Disobedience, Bargaining and the Poona Pact, 1930-1934 | L-C | 400 to 460 |
| 8 | H20-ACT1935 | `h20-act-1935-ministries` | none | 8. A Constitution Without Power: The 1935 Act, the 1937 Ministries and the 1939 Break | L-C | 260 to 320 |
| 9 | H20-QUIT | `h20-quit-india` | `h20-s6` | 9. From the August Offer to Do or Die: The Constitutional Dead End, Quit India and Its Aftermath, 1940-1944 | L-C | 300 to 360 |
| 10 | H20-MP | `h20-mp` | none | 10. Madhya Pradesh in the Gandhian Era: What the Sources Establish | L-D | 300 to 360 |
| 11 | H20-SYNTHESIS | `h20-synthesis` | none | 11. Reading the Record: How to Reason Across Phases, Dates and Divergence | L-D | 180 to 220 |
| 12 | H20-COMPANION | `h20-companion` | none | 12. Revision Companion: The Chapter in One Sitting | L-D | 180 to 220 |

### 3.2 Chapter span statement (one statement, used by every artifact)

Chapter title and syllabus anchor: **1915-1942**. The v1 open decision on retitling is closed by the owner instruction for this repair: the title stays 1915-1942 and the bridge lives inside the chapter as its second section.

Content span, stated once and used in the kicker, the meta-strip and the mirror: the chapter opens with the return of January 1915 (section 1), steps back to 1907 for the bridge (section 2), runs through the phases to the 1942 resolution and its suppression (section 9), and closes with the 1943-44 afterlife items that the ledger actually carries: the February 1943 fast and Pakistan Day of 23 March 1943 [H20-N-152], the Bengal famine of 1943 [H20-N-153], and the Satara period as the row gives it, "mid 1943 to 1945" [H20-N-149]. There is **no narrative development beyond 1943-44**: the INA, the postwar trials, 1945-46, partition, integration and the 1956 reorganisation belong to H23 and H24, which receive one forward pointer each. The v1 phrases "1943-46 handed to H23" and a section range of "1942-1944" are both retired in favour of this paragraph.

### 3.3 Legacy anchor register (restated)

Charter rule: a legacy anchor survives as an empty span inside the nearest surviving section, placed as the first child of the section element, so an old deep link lands at the top of the section that now carries its content.

| Legacy anchor | Old station content | R2 section | Why this is the nearest section |
|---|---|---|---|
| `h20-s1` | Gandhi's arrival and early local satyagrahas | section 1, H20-LAB | Same content, and the arrival now opens the chapter exactly as the old station did (F-11). |
| `h20-s2` | Rowlatt, Jallianwala, Hunter Committee | section 3, H20-1919 | Same content. |
| `h20-s3` | Non-Cooperation and Khilafat | section 4, H20-KHILAFAT | Same content. |
| `h20-s4` | Chauri Chaura and the Swarajist interlude | section 5, H20-SWARAJISTS | The bulk of the old station is the interlude. Chauri Chaura now closes section 4, and section 5's opening paragraph back-refers to it in one clause, so a reader landing there is one clause from the old station's first subject. |
| `h20-s5` | Civil Disobedience, Dandi, RTCs | section 7, H20-CDM | Same content. |
| `h20-s6` | Quit India | section 9, H20-QUIT | Same content, now preceded inside the section by the 1940 to 1942 sequence that produced it. |

Anchors that do not exist in the current draft (`h20-s7` and later) are not created. The six are registered above and nowhere else.

### 3.4 Word budget: derivation and total

The v1 target of 9,000 to 10,950 words was 3.5 times the current draft and had no sibling basis. R2 re-derives it from the two measurements we actually hold:

1. S4 measured siblings H16 at about 3,480 visible words and H17 at about 3,637, and measured the current H20 at about 2,700 for a 27-year span, calling it "under-weight by at least 40 percent".
2. 2,700 plus 40 per cent is about 3,780. 2,700 plus 55 per cent is about 4,185.
3. H20 carries twelve sections against H16's six and H17's eleven, including a state section and a companion surface, so landing in the upper half of that band is defensible; landing far above it is not.

Body total target: **3,480 to 4,210 words** (the arithmetic sum of the twelve ranges in 3.1), stated in round terms as roughly 3,500 to 4,200. Against the current draft this is a 29 to 56 per cent increase, which is the range S4's own finding supports. A section that exceeds its range must record why in the lane's claims footer; a section that cannot reach its range must record the reason, and thinness (R-12) is a review defect, not a rounding error.

The v1 padding risks are now structurally removed: the companion is capped by its 180 to 220 range, section 11 carries no advice padding because it may cite only what sections 1 to 10 already printed, and the bridge is a bounded backward section, not a second narrative.

## 4. Section plan

Fields per section: heading, lane and claims, purpose, learner question, content obligations (these are obligations, not headings), claims drawn on, conditional or interpretive claims, date discipline, ownership hand-offs, visuals by register ID, boundary. Any heading text an author writes comes from 1.2, not from this document.

### 4.1 Section 1: H20-LAB (L-A)

- **Heading:** 1. The Return and the Laboratory: Arrival and the Three Local Campaigns, 1915-1918.
- **Purpose:** the chapter opens where the old one did, with the return; the three campaigns are where the method is assembled, and each adds exactly one instrument to a constant procedure.
- **Learner question:** which single instrument did each campaign add, and what stayed constant across all three?
- **Content obligations:**
  1. The return in January 1915, the year of deliberate silence, and the refusal to join any organisation that did not accept non-violent satyagraha as creed [H20-N-026][H20-N-027].
  2. Champaran: the tinkathia share, the order defied, the committee, the 25 per cent compromise, and the named associates [H20-N-028][H20-N-029][H20-N-030].
  3. Ahmedabad: 50 against 20, the 35 per cent demand, the first fast, the tribunal award, Anusuya Sarabhai and the 1920 union [H20-N-033][H20-N-034][H20-N-035].
  4. Kheda: the remission rule, the petition, the threatened seizure, Patel's field leadership and the settlement terms [H20-N-037][H20-N-038][H20-N-039][H20-N-160].
  5. What the three transferred, and the one thing none of them demanded, stated as the section's analytical close.
  6. The contested Kheda label: exam shorthand, attributed as shorthand, with the mechanism attached in the same breath (C-06) [H20-N-037].
- **Claims drawn on:** H20-N-026 to N-030, N-033 to N-035, N-037 to N-039, N-160.
- **Conditional:** N-031 (Champaran day-level dates, MED), N-032 (the 1918 agrarian statute, MED), N-036 (Ahmedabad day-level dates, MED). Each prints only with the marker in the same sentence.
- **Date discipline:** arrival at month level, "January 1915" [H20-N-026]. The day 9 January and the Pravasi Bharatiya Divas detail have no row and are gated on NR-07; until that row exists the chapter prints the month only. Champaran 1917 [H20-N-029]; the April, June and October 1917 sub-dates only with the MED marker [H20-N-031], otherwise omitted. Ahmedabad 1918, March as SRC-01 has it [H20-N-033]; the late February strike and mid-March fast only with the MED marker [H20-N-036]. Kheda 1918, concerning the assessment for 1919 [H20-N-037].
- **Ownership hand-offs:** none. Nagpur 1920, Tripuri 1939 and the forest item are not mentioned here at all.
- **Visuals:** FIG H20.1 only (7.1).
- **Boundary:** no Rowlatt content (section 3); no bridge material (section 2) beyond one orientation clause that points forward to it; H22 gets the tinkathia analysis in one forward clause.

### 4.2 Section 2: H20-BRIDGE (L-A)

- **Heading:** 2. The Bridge Behind 1915: Repression, Home Rule and the Constitutional Answer, 1907-1919.
- **Purpose:** a bounded backward bridge. It carries what had already failed before the return and what was already being conceded while the local method was being built, and it ends with the 1919 Act as its output. It is the second section, not a preface, and it does not re-tell 1915 to 1918 (F-10, F-11).
- **Learner question:** what had already failed, and what had already been conceded, before Gandhi had a mass base?
- **Content obligations:**
  1. The Surat split of December 1907 and the five laws that followed, with the statute names explicitly not printed [H20-N-001][H20-N-003].
  2. Tilak's trial and Mandalay, with the year handled as the row handles it [H20-N-004][H20-N-005].
  3. Wartime repression: the Defence of India Act of March 1915, detention without trial, and the internments that later feed Khilafat [H20-N-006][H20-N-007].
  4. The overseas plan that failed: the Ghadr party, Komagata Maru's 370 passengers and 22 dead, the planned rising of 21 February 1915 as a plan, and the Singapore mutiny as a separate occurrence [H20-N-008][H20-N-009][H20-N-010][H20-N-011].
  5. Two leagues, two headquarters, two dates, and why the agitation faded by 1919 [H20-N-012][H20-N-013][H20-N-014][H20-N-015][H20-N-016].
  6. Lucknow 1916 as two distinct acts: readmission and the Pact, with the Pact's concession of separate electorates named [H20-N-018][H20-N-019][H20-N-020].
  7. The Montagu statement of 20 August 1917, its promise and its missing time frame [H20-N-021][H20-N-022][H20-N-023].
  8. The Montford report of July 1918, the Act in force in 1921, and the Act's architecture at the level the row carries, including dyarchy in the provinces [H20-N-024][H20-N-025].
  9. A closing pointer: the Act's first test is the Rowlatt Act (section 3).
- **Claims drawn on:** H20-N-001 to N-016, N-018 to N-025. **H20-N-017 is not used in R2** (it is a 1920 item: Gandhi accepting the Home Rule League presidency and the renaming). It is parked in Appendix A.4 because the lane ranges cannot move it to section 4 without breaking the carried-forward range for L-B.
- **Conditional:** none. The bridge runs entirely on HIGH rows except the T-01 cell gate in T-01.
- **Date discipline:** split December 1907 [H20-N-001]; Tilak's sentence with the year implied, no day [H20-N-004]; Defence of India Act March 1915 [H20-N-006]; Komagata Maru arrival September 1914, 370 passengers, 22 dead [H20-N-009]; the 21 February 1915 rising stated as a plan and never as an occurrence [H20-N-010]; the Singapore mutiny separately [H20-N-011]; Tilak's league April 1916 and Besant's September 1916 [H20-N-012][H20-N-013]; Besant's arrest June 1917 and release September 1917 as two events [H20-N-015]; Lucknow December 1916 [H20-N-018]; Montagu 20 August 1917 [H20-N-021]; Montford July 1918 [H20-N-024]; the Act in force 1921 [H20-N-024]. **The Act's December 1919 passage does not print**: no coverage row carries it (F-10). The passage date returns to print only after NR-06 is opened. T-01's cell rule follows from this: a cell may not assert more than its row's text.
- **Ownership hand-offs:** the 1919 Act is the bridge's output and belongs here; section 3 uses it only as the immediate pre-history of Rowlatt, in one clause.
- **Visuals:** T-01 only. No inline SVG.
- **Boundary:** nothing after 1919 in this section. H19 receives one link clause on the Surat tail; H21 one clause on organised revolutionary work after 1915; H23 and H24 one forward pointer each; H22 is told the wartime peasant and tribal analysis is not developed here.

### 4.3 Section 3: H20-1919 (L-A)

- **Heading:** 3. The Black Act and the Bagh: Rowlatt, Jallianwala and the Failure of Inquiry, 1919.
- **Purpose:** 1919 is the hinge from petitioning to mass non-cooperation. The section carries the statutory mechanism, the April sequence with three distinct dates, the casualty pair, and an accurate inquiry finding, because the draft's Hunter sentence is a mark-losing error (C-01).
- **Learner question:** why did a law that was never used against most of its opponents destroy the credibility of the constitutional method?
- **Content obligations:**
  1. What the Act allowed, as a list of powers rather than a summary adjective [H20-N-040][H20-N-041].
  2. Every elected Indian member voted against it, and the three resignations, printed before the April sequence (C-03) [H20-N-042].
  3. The April sequence: the intended launch, the massacre, the withdrawal, each with its function [H20-N-043][H20-N-044][H20-N-045][H20-N-046][H20-N-047][H20-N-048].
  4. The casualty pair plus the Congress estimate in one construction (C-04) [H20-N-049].
  5. The inquiry: announcement, membership, hearings, the report's actual findings, and the minority report's existence (C-01) [H20-N-052][H20-N-053].
  6. The Indemnity Act as the procedural scandal, not the report as a whitewash (C-01) [H20-N-053].
  7. What 1919 transferred to 1920, in one closing paragraph (C-05).
- **Claims drawn on:** H20-N-040 to N-049, N-052, N-053.
- **Conditional:** div-01 (N-050, N-051) and div-02 (N-054) exactly as 2.2 provides.
- **Date discipline:** Rowlatt Committee 1918 and Act March 1919 [H20-N-040]; intended launch 6 April 1919 [H20-N-043]; firing 13 April 1919, also Baisakhi [H20-N-047][H20-N-048]; withdrawal 18 April 1919 [H20-N-044]; inquiry announced 14 October 1919, hearings from 29 October, report March 1920 [H20-N-052]; the Indemnity Act passage before the proceedings, order stated [H20-N-053]; div-01 and div-02 as 2.2 provides.
- **Visuals:** T-02.
- **Boundary:** H21 gets the revolutionary turn after 1919 in one sentence; H22 gets Punjab distress named, not analysed; the 1919 Act is referenced in one clause back to section 2.

### 4.4 Section 4: H20-KHILAFAT (L-B)

- **Heading:** 4. Two Movements, One Programme: Khilafat and Non-Cooperation, 1919-1922.
- **Purpose:** the first nationwide mass movement. Three things stay apart that the draft flattens: the Khilafat occasion, the Congress method, and the parallel Akali and peasant strands. The section presents three defensible launch dates by body rather than one start.
- **Learner question:** how did a religious grievance become the vehicle for a political general strike, and who actually launched what on which date?
- **Content obligations:**
  1. The Khalifa as a political fact, the committee, and the Delhi conference [H20-N-055].
  2. Three bodies and three launch dates, with what each body actually decided [H20-N-056][H20-N-057][H20-N-058][H20-N-059].
  3. What the programme asked people to give up, as a list [H20-N-058] plus the observed effects [H20-N-061][H20-N-062].
  4. Nagpur December 1920: the creed change and the organisational rebuild, **stated once here** (see section 6) [H20-N-059].
  5. Who moved and who left: the departures and the rival federation [H20-N-060].
  6. Chauri Chaura and the withdrawal order, then the three competing explanations, including the Khilafat collapse as a separate cause [H20-N-063][H20-N-064][H20-N-065][H20-N-066][H20-N-067].
  7. The three formal demands, stated with the movement so the reader sees the programme's scope [H20-N-068].
- **Claims drawn on:** H20-N-055 to N-063, N-065 to N-068, N-158.
- **Conditional:** N-064 (Bardoli CWC, February 1922, no day printed).
- **Date discipline:** Khilafat committee early 1919 and Delhi conference November 1919 [H20-N-055]; Sevres May 1920 and Allahabad June 1920 [H20-N-056]; Tilak's death 1 August 1920 and the Khilafat launch 31 August 1920 [H20-N-057]; Calcutta special session September 1920 [H20-N-058]; Nagpur December 1920 [H20-N-059]; Chauri Chaura 5 February 1922 with 22 policemen [H20-N-063]; Bardoli February 1922, no day [H20-N-064]; arrest March 1922 [H20-N-065]; Khilafat collapse November 1922 and abolition 1924 [H20-N-067]. The section must not print "non-cooperation began on 1 August 1920" or "on 8 August"; neither date is in the claim set.
- **Visuals:** T-03.
- **Boundary:** H22 gets peasant and tribal participation and trade-union organisation; H21 gets nothing; Nagpur is owned here (section 6).

### 4.5 Section 5: H20-SWARAJISTS (L-B)

- **Heading:** 5. Councils as an Arena: Swarajists, No-Changers and the Case for Entry, 1922-1926.
- **Purpose:** the interlude that kept the organisation alive while the mass phase was suspended. The teaching point is institutional: a defeat at Gaya produced a party, and the party was later readmitted, which is not a 1907-style rupture [H20-N-159].
- **Learner question:** why did council entry split the leadership without splitting the organisation?
- **Content obligations:**
  1. The transitional argument after the arrests, with both positions stated as arguments rather than as factions [H20-N-069].
  2. Gaya December 1922: the defeat, then the secession and the party's formation as a separate act [H20-N-070].
  3. The Delhi compromise of September 1923, described as a meeting and not as a session, and the November 1923 elections [H20-N-071][H20-N-072].
  4. Council work: the ceiling of obstruction, the Speaker, the Public Safety Bill, and the internal split [H20-N-074].
  5. Constructive work as preparation and its recorded limits, in one paragraph [H20-N-075][H20-N-159].
  6. The seat result without the gated fraction: "42 elected seats" and "a majority in the Central Provinces assembly" [H20-N-072, div-07].
- **Claims drawn on:** H20-N-069 to N-075, N-159.
- **Conditional:** none. H20-N-072 is used in gated form only.
- **Date discipline:** Gaya December 1922 [H20-N-070]; Delhi September 1923, a meeting [H20-N-071]; elections November 1923 [H20-N-071][H20-N-072]; Belgaum December 1924 [H20-N-073]; withdrawal from the legislatures March 1926 and the final walkout in 1930 [H20-N-075]. The brief's "Madras / Gaya / City Congress" list is defective: Gaya is December 1922, Delhi is the September 1923 compromise meeting, and Madras is December 1927 and belongs to section 6. No session may be invented to fill a third slot.
- **Visuals:** none (7.4, NV-02 pattern). The content is a two-position argument plus one gated seat result, which prose carries better than a diagram.
- **Boundary:** H22 owns No-Changer constructive work as organisation analysis; here it is one paragraph of preparation. The Central Provinces majority is stated once here (section 6) and section 10 refers back without numbers.

### 4.6 Section 6: H20-SIMON (L-B)

- **Heading:** 6. From Statutory Commission to Purna Swaraj: Simon, the Nehru Report and Lahore, 1927-1930.
- **Purpose:** the constitutional track and the street track converge. Four documents (appointment, Nehru Report, Jinnah's points, the Lahore resolution) and four functions (appointment, arrival, report, resolution) stay apart without collapsing.
- **Learner question:** why did the constitutional route produce a demand it was designed to avoid?
- **Content obligations:**
  1. Seven members, none of them Indian, and the statutory origin of the commission [H20-N-076].
  2. The boycott decision and the arrival, with the hartal and the slogan [H20-N-077][H20-N-078].
  3. Lajpat Rai's blows and death as two events, and the response handed forward [H20-N-079].
  4. The report and what it refused: no central responsibility, communal electorates retained, no universal franchise [H20-N-080].
  5. The Nehru Report: appointment, recommendations, and the precise communal sticking point, joint electorates with reservation only in minority provinces [H20-N-081][H20-N-082][H20-N-084].
  6. Three documents, three dates: Delhi Proposals, Jinnah's amendments, Fourteen Points [H20-N-085][H20-N-086].
  7. Irwin's declaration, the Delhi Manifesto, and Lahore: resolution, flag, pledge [H20-N-087][H20-N-088][H20-N-089][H20-N-090][H20-N-091][H20-N-092].
  8. 26 January 1930 as an observance, neither the resolution nor the march [H20-N-092].
- **Claims drawn on:** H20-N-076 to N-082, N-084 to N-092.
- **Conditional:** N-083 (Nehru Report month, MED, different edition), N-157 (the 1950 commencement as an attributed observation with no locator).
- **Date discipline:** appointment 8 November 1927 [H20-N-076]; Madras December 1927 [H20-N-077]; arrival 3 February 1928 [H20-N-078]; blows October 1928 and death 17 November 1928 [H20-N-079]; report May 1930 [H20-N-080]; All Parties Conference February 1928 [H20-N-081]; Nehru Report 1928, month August only with the MED marker [H20-N-082][H20-N-083]; Jinnah's amendments Calcutta December 1928 [H20-N-085]; Fourteen Points March 1929 [H20-N-086]; Irwin 31 October 1929 [H20-N-087]; Delhi Manifesto 2 November 1929 [H20-N-088]; Lahore December 1929 and the tricolour at midnight on 31 December 1929 [H20-N-090][H20-N-091]; first Independence Day 26 January 1930 [H20-N-092]; the 1950 echo as an attributed observation [H20-N-157].
- **Visuals:** none. The section carries no table in R2; if an author later needs one, a new ID must be registered by the blueprint owner before drafting (7.2). No conditional or optional IDs exist.
- **Boundary:** H21 gets the Saunders killing and the revolutionary response in one sentence.

### 4.7 Section 7: H20-CDM (L-C)

- **Heading:** 7. Salt as Leverage: Civil Disobedience, Bargaining and the Poona Pact, 1930-1934.
- **Purpose:** the largest section, because it carries the mechanism, the regional forms, three distinct closures and the Poona Pact. Three closures stay visible: negotiated suspension in 1931, unilateral resumption in 1932, final withdrawal in 1934.
- **Learner question:** why salt, what did the march actually do, and why did the movement end three times?
- **Content obligations:**
  1. Eleven demands and the choice of salt, with the reasons for salt as a list of properties, not a slogan [H20-N-093][H20-N-094].
  2. The march: the letter, the walk, the breach, with the step order preserved [H20-N-095][H20-N-096][H20-N-097].
  3. The no-tax phase and the forests, including the Working Committee's forest-law item, stated once here (section 6) and handed to section 10 for its regional execution [H20-N-098].
  4. Regional forms that MPPSC asks for, as a compact list, with Chittagong named and handed to H21 in a clause [H20-N-099][H20-N-100].
  5. The pact of 1931: what each side gave, and what the viceroy refused [H20-N-104][H20-N-105][H20-N-106], with the signing date under div-04.
  6. Karachi 1931: the executions before it, the session, and the two resolutions as the first statement of what swaraj meant for the masses [H20-N-109][H20-N-110].
  7. Three conferences and three outcomes, compact [H20-N-111][H20-N-112][H20-N-113].
  8. Resumption, the second phase, and the 80,000 figure attached to 1932 and to nothing else [H20-N-114][H20-N-115].
  9. The Award, the fast and the Pact, with the numbers handled under div-08 [H20-N-116][H20-N-117][H20-N-118][H20-N-119][H20-N-120].
  10. What the Pact did and did not settle: the gain side stated from the rows (separate electorates abandoned, 147 provincial, 18 per cent central, the government accepting it as an amendment), and the defeat side stated only as Spectrum's reading, attributed in the sentence [H20-N-119][H20-N-120][H20-N-121].
  11. The Harijan follow-up sequence [H20-N-122].
- **Claims drawn on:** H20-N-093 to N-120, N-122.
- **Conditional:** N-097 (div-03), N-107 and N-108 (div-04), and **N-121 moved here**: interpretive, attributed to Spectrum in the same sentence, never a table cell (F-05). The seat arithmetic carries the div-08 gate.
- **Date discipline:** eleven demands and the choice of salt at the end of February 1930 [H20-N-093][H20-N-094]; letter 2 March 1930 [H20-N-095]; march begins 12 March 1930 and the law broken 6 April 1930 [H20-N-096]; Nehru's arrest April 1930 and Gandhi's arrest under div-03 [H20-N-097]; Karachi 29 March 1931 with the executions on 23 March 1931 before it [H20-N-109]; RTC openings 12 November 1930, 7 September 1931 and 17 November 1932 [H20-N-111][H20-N-112][H20-N-113]; resumption decisions of 28 and 29 December 1931 with the arrest on 4 January 1932, and the two December functions stated distinctly (the return is the 28th, the decision the 29th) [H20-N-114]; withdrawal April 1934 [H20-N-115]; Award 16 August 1932 [H20-N-116]; fast begins 20 September 1932 [H20-N-118]; Pact 24 September 1932 and the fast ends 26 September 1932 [H20-N-119]; Harijan sequence September 1932 to August 1934 [H20-N-122].
- **Trap that survives revision:** April 1934 is a withdrawal, not a consequence of the Pact.
- **Visuals:** STEP H20.1, T-05, FIG H20.2, in that order of appearance, all owned here (7.1).
- **Boundary:** H22 gets no-rent campaigns and forest-rights analysis; H21 gets the Chittagong raid in one clause; H26 gets MP jungle satyagraha detail. The Central Provinces forest item is stated here as the national decision and in section 10 as the regional execution, with no sentence carrying both.

### 4.8 Section 8: H20-ACT1935 (L-C)

- **Heading:** 8. A Constitution Without Power: The 1935 Act, the 1937 Ministries and the 1939 Break.
- **Purpose:** compressed deliberately. Constitutional architecture belongs to the polity lane; this section teaches what the national movement did with the Act: reject it, contest the elections, work the ministries, resign over the war. It also owns the Tripuri session as a national event and closes on the resignation that opens section 9.
- **Learner question:** why did a bigger electorate and real ministries still leave the Congress unsatisfied?
- **Content obligations:**
  1. Four provisions and three statuses, so the "inoperative" pattern is visible rather than asserted [H20-N-123][H20-N-124][H20-N-125][H20-N-126][H20-N-127][H20-N-128].
  2. The second-stage debate as two positions, with office treated as a tactic [H20-N-129].
  3. The 1937 numbers: franchise, turnout, seats, and the different denominators [H20-N-131][H20-N-132].
  4. The ministries: eight provinces named, including the Central Provinces, and what they did and could not do [H20-N-133][H20-N-134][H20-N-135][H20-N-136][H20-N-137][H20-N-138].
  5. Tripuri March 1939 as a national session near Jabalpur, with the vote and the resignation, and the Bose trajectory handed to H23 in one clause [H20-N-140][H20-N-141].
  6. The resignation of October 1939 as the causal bridge into section 9, in the closing paragraph [H20-N-139].
- **Claims drawn on:** H20-N-123 to N-129, N-131 to N-138, N-140, N-141.
- **Conditional:** N-130 (Faizpur, div-05), N-139 (resignation spread, day-level not available), N-156 (LOW, attributed proposition with no locator, or omitted).
- **Date discipline:** Act passed August 1935 [H20-N-123], with div-06 governing and "enforced July 1935" never printed; federation never formed [H20-N-124]; provincial autonomy operative 1937 to 1939 [H20-N-126]; second-stage debate 1935 to early 1936 [H20-N-129]; Lucknow 1936 and Faizpur December 1936 [H20-N-130, div-05]; elections 1937 [H20-N-131][H20-N-132]; ministries 1937 in eight provinces [H20-N-133]; resignations October 1939 with a spread to mid-November 1939 and no day [H20-N-139]; Tripuri March 1939 [H20-N-140]; Bose's defeat in January 1939 [H20-N-141].
- **Visuals:** T-04.
- **Boundary:** the polity lane owns federalism, the three lists, emergency provisions and dyarchy levels; H23 owns everything Bose did after Tripuri; H24 owns the 1946 to 1950 translation. The Tripuri session is owned here (section 6), and section 10 may name the location in one clause.

### 4.9 Section 9: H20-QUIT (L-C)

- **Heading:** 9. From the August Offer to Do or Die: The Constitutional Dead End, Quit India and Its Aftermath, 1940-1944.
- **Purpose:** the movement with no central command, and the clearest case in the chapter where a decision, a ratification and an arrest are three different events on three different dates. The section now owns the 1940 to 1942 sequence that produced Quit India, because no other chapter does: H23 is scoped to Bose, the Forward Bloc after Tripuri and the INA, not to the constitutional sequence (F-12).
- **Learner question:** why did the most explosive movement of the era begin with a resolution nobody could implement, and why was 1942 the year?
- **Content obligations, in two blocks:**
  1. **The 1940 to 1942 dead end.** The August Offer of 1940 [NR-01], the individual satyagraha of 1940 to 1941 [NR-02], and the Cripps Mission of March 1942 with its failure as the immediate cause of the 1942 decision [NR-03]. Until those rows exist, this block cannot print; see 4.9 gating and Appendix A.2. If the author wants the other two pressures of D1's list (wartime scarcity and prices; reverses in South East Asia and the evacuation's racial arrangements), NR-04 and NR-05 must be opened first.
  2. **The 1942 sequence and its afterlife.** The Wardha decision [H20-N-142], the resolution and its contents [H20-N-143][H20-N-144], the instructions read but never issued as the analytical point behind the absent central command [H20-N-145], the arrests and the bans [H20-N-146], Aruna Asaf Ali [H20-N-147], the underground [H20-N-148], the parallel governments as prose with their own periods and no table [H20-N-149], who did not join and why that is an exam point [H20-N-150], the three numbers kept apart [H20-N-151][H20-N-152][H20-N-153], and the aftermath reading only as Spectrum's interpretation, attributed in the sentence [H20-N-154].
- **Gating (F-12).** The section's opening may print a pressure only from a row. NR-01, NR-02 and NR-03 are required before the opening is written. NR-04 and NR-05 are required only if those pressures are named. Without the rows the section cannot open with "five pressures"; it opens at the Wardha decision and the reason for 1942 is stated only at the level the rows carry. This is a build-time instruction, not a licence to write the sequence from D1 prose.
- **Claims drawn on:** H20-N-142 to N-154, plus NR-01 to NR-05 once opened. N-153 and N-154 are conditional as listed below.
- **Conditional:** N-153 (one attributed clause and an H23 pointer), **N-154 (interpretive, attributed to Spectrum in the same sentence, never a table cell or a companion list line)** (F-05).
- **Date discipline:** the 1940 to 1942 items print only from NR rows. Wardha CWC 14 July 1942 [H20-N-142]; ratification 8 August 1942 at Gowalia Tank [H20-N-143]; arrests in the early hours of 9 August 1942 [H20-N-146]; Aruna Asaf Ali 9 August 1942 [H20-N-147]; Ballia August 1942 about a week, Tamluk December 1942 to September 1944, Satara mid 1943 to 1945 [H20-N-149]; repression deaths about 10,000 [H20-N-151]; fast February 1943 and Pakistan Day 23 March 1943 [H20-N-152]; famine 1943, 1.5 to 3 million [H20-N-153]. Eight August 1940 and eight August 1942 are the same day and month in different years and must never be merged; that is why the 1940 item is gated on a row rather than written from memory.
- **Ownership hand-offs:** the 1939 resignation is section 8's closing event and section 9 opens from it; the boundary with H23 is stated in section 6 of this blueprint.
- **Visuals:** STEP H20.2 only.
- **Boundary:** H23 gets the INA, the postwar trials and 1945-46; H24 gets independence and partition; H26 gets MP tribal fighters in 1942; H22 gets the peasant participation analysis; H21 gets nothing.

### 4.10 Section 10: H20-MP (L-D)

Full design in section 5. Summary: heading "10. Madhya Pradesh in the Gandhian Era: What the Sources Establish", target 300 to 360 words, claims M-001 to M-006 and M-030 plus the flagged local subset, visuals FIG H20.3, T-06 and T-07, lane L-D.

### 4.11 Section 11: H20-SYNTHESIS (L-D)

- **Heading:** 11. Reading the Record: How to Reason Across Phases, Dates and Divergence.
- **Purpose:** teach the reasoning the chapter has been demonstrating, without bands or templates. A candidate who has read sections 1 to 10 should be able to build an answer from the chapter's own material; the section says how, not what to copy.
- **Learner question:** given an unfamiliar question on this period, how do I decide what to select, how deep to go, and what to do with two conflicting dates?
- **Content obligations:**
  1. Diagnosing the question before recalling content, with the four question kinds this period actually asks, described rather than tabulated.
  2. Selecting evidence by function rather than by chapter order.
  3. The disclosure habit: two dates, one sentence, which is the reader's version of Rules B and C.
  4. Where a diagram helps an answer and where it wastes a page.
  5. The three errors that cost most in this unit: date-function confusion, single-cause explanations for withdrawals, and importing one phase's participation pattern into another.
- **Claims drawn on:** citation only. No fact that sections 1 to 10 did not print. Permitted IDs: any H20-N or H20-M ID already used on the reader surface, cited for selection and not for new detail.
- **Prohibitions:** no "3-marker model answer", no "11-marker model answer", no band descriptors, no "write these five points" scaffolding, no mark-allocation table, no word-count advice tied to a marking scheme.
- **Optional, at the author's discretion:** one worked reasoning passage built strictly from cited rows, with no band label and no mark allocation. If it is included it counts inside the 180 to 220 range; if it is not, the section is a short one and is not deficient.
- **Visuals:** none. A question-type table is not used here; the only tables in the chapter are the ones in 7.1.

### 4.12 Section 12: H20-COMPANION (L-D)

- **Heading:** 12. Revision Companion: The Chapter in One Sitting.
- **Purpose:** a compact second-pass surface that condenses without introducing a single new claim. It ships as the chapter's final section and also as a standalone print fragment at `work/topics/history-modern/legion/staging-h20/companion/H20-REVISION-COMPANION.md` at assembly time (created downstream, not by this lane). The lane D text is the single source of truth for both; assembly must not fork it.
- **Learner question:** what must be in my head the night before, in the order my memory actually retrieves it?
- **Fixed internal shape (the one permitted fixed shape, 1.2 item 7):** (a) a one-page phase ladder with dates as functions and contested dates as month or year; (b) a divergence list, **eight entries**, one line each. Seven follow 2.2 in full. The div-07 entry names no numeral: it says that reference works give the 1923 Swarajist seat total differently, and that the chapter teaches only the seat count it can support; (c) a numbers list, each number tied to its event, with the div-07 fraction and the div-08 Award numeral absent; (d) a people and institutions list by phase, no biography; (e) a short statement of what changed between 1919 and 1942, in the author's own words and not a copied body paragraph; (f) the three errors.
- **Claims drawn on:** citation only, and only IDs already used in sections 1 to 10. The companion may not carry an MP claim that section 10 excluded, and may not carry a number or date that its section printed only under a gate.
- **Inherited flags:** a conditional claim that needed a marker in the body keeps the marker here or is dropped.
- **Visuals:** T-08 only.

## 5. Madhya Pradesh section design

### 5.1 Evidence gate (binding on every author and validator)

Only VERIFIED or VERIFIED-LOCAL claims may appear in teaching copy.

1. Canonical, HIGH, taught plainly: H20-M-001, M-002, M-003, M-004, M-005, M-030 (a negative finding, used as 5.6 states).
2. Canonical but caveated: H20-M-006. Print the 1956 transfer and "later capital of Madhya Pradesh"; the 1950 to 1956 pairing prints only after it is checked against a state reorganisation text.
3. VERIFIED-LOCAL, coaching-derived, MED or MED to LOW: M-007, M-008, M-009, M-010, M-011 (cross-reference sentence only), M-012 (cross-reference only), M-013 (cross-reference only), M-029 (trap only). Each prints only with its attribution and confidence in the same sentence or in the same table row (Rule D).
4. OUT of teaching copy entirely: M-014, M-015, M-016, M-017, M-018, M-019, M-021, M-022, M-023, M-024, M-025, M-027, M-028.
5. REFUTED, usable only as named errors: M-020 and M-026, one correcting clause each, never narrated as history.
6. **No negative claim may rest on a zero-hit row.** A zero-hit row records that a search found nothing in a named file set. It cannot support "there was none". H20-M-023 is such a row and appears in no claim-support column anywhere in R2 (F-07).

No MP date, name or place enters an SVG, table or teaching sentence without the coverage row it comes from. Where a lane is unsure, the strictest reading wins and the item goes to the build-time gap register.

### 5.2 Content obligations (obligations, not headings)

1. **The evidence position, stated as a finding.** The canonical national narratives examined for this chapter carry no district-level MP participation narrative for 1915 to 1942, and the word "Jabalpur" occurs once in the spine, as the Tripuri gloss [H20-M-030]. The finding is file-scoped, and the sentence says so.
2. **Two institutional anchors.** The December 1920 Nagpur session as a national decision taken at a Central Provinces location [H20-M-001], with one sentence on where Nagpur is now [H20-M-006]; and the March 1930 Nagpur reporting, including the 12 March 1930 school desertion and the 3,000-strong meeting, attributed in the sentence to the period report the source reproduces [H20-M-005].
3. **The programme item that reached the forests.** The Working Committee's decision that made violation of forest laws in the Central Provinces a named item of the 1930 programme [H20-M-002], and the regional execution described without a district and without a date [H20-M-003]. This is the section's central analytical sentence: the regional satyagrahas are the local execution of a named all-India item, not a regional improvisation.
4. **The session held in Madhya Pradesh.** Tripuri, March 1939, near Jabalpur, in one clause [H20-M-004], with the session's politics handed to section 8 in a second clause.
5. **What the local record adds, and how far it can be trusted.** The Vidisha 1942 report, attributed in the sentence [H20-M-007]; the Jabalpur April 1930 meetings and arrests at month level in prose [H20-M-008, see 5.2 item 10]; the Dhundiraj distinction as a trap only [H20-M-009]; the Ghunghuti line in one sentence with H26 named as the owner of its detail [H20-M-010]; the flag satyagraha and the Gond fighter as cross-references only [H20-M-012][H20-M-013].
6. **What the sources do not settle.** The reader-facing pending note (5.3), one block, no names.
7. **Exam traps safe to teach.** Nagpur's present-day state [H20-M-006]; the 1857 Bhopal item as a corrected confusion and never in a 1942 context [H20-M-029]; the Dandi route correction [H20-M-026]; the Charan Paduka correction [H20-M-020].
8. **The one MP day-level date in prose.** Charan Paduka gets exactly one cross-reference sentence, and that sentence carries its basis and confidence in the same breath: a local MP compilation records a firing on 14 January 1931, Makar Sankranti, on the Urmil river in Chhatarpur district [H20-M-011, MED; detail and the event belong to H26]. No casualty figure, no village name, no officer's rank, and no bare date (F-08; Rule D).
9. **The 1942 statement.** What is established for the region in 1942 is one local report that the movement began in Vidisha district with the burning of foreign cloth, attributed in the sentence [H20-M-007]. No other district-level 1942 claim is established here.
10. **M-008 dates.** In prose the two events print at month level, "April 1930", with the year and month as the claim's own limit. The day-level pairs (8 April 1930 and 29 April 1930) appear only in T-07, in a row whose confidence column reads MED to LOW and whose source column names the local compilation. No day-level M-008 date enters a sentence, a figure, a trap block or the companion (F-09; Rule D).
11. **The closing clause.** No MP day-level date prints without its basis in the same sentence or the same table row; that single sentence replaces the v1 carve-out for 14 January 1931 and ends the conflict between the date rule and the MED tier rule.

### 5.3 The reader-facing pending note (category-level, no names)

One block, in the reader's view, marked as a note. It carries no personal name and no name of any princely state in the excluded list; a district or region name appears only where the category is unintelligible without it, and never as a claim that an event happened there. This is the only reader-facing statement about unsettled items, and no lane may add a name to it. Required substance, in the author's prose:

1. An opening sentence of the form "The sources examined for this chapter do not settle several things that local compilations sometimes state", followed by categories:
   - a district-by-district itinerary for Gandhi's tours of the region in 1920 to 1921;
   - the identity, following and fate of several named forest satyagrahis in the Betul and Chhindwara belt in 1930;
   - the peasant leadership and conference name attached to the Nimar tracts;
   - whether any parallel government was formed in a princely state of the region in 1942;
   - the participation of Bhil villages in the Jhabua area during 1930 to 1932.
2. A statement that each is a lead and not a fact, and that a lead is not taught as history.
3. The settling sources, named as works and institutions only: the Collected Works of Mahatma Gandhi's chronological volumes with their place index; the district gazetteers of the region; the Madhya Pradesh State Archives Home Political files for 1930 and 1942; the Towards Freedom 1942 volumes; the Tribal Research and Training Institute, Bhopal; and an OCR pass on the two image-only local files already registered.
4. The file-scoped rule stated plainly: a "not found" result is scoped to the files searched, never to a library, an archive or the historical record.
5. An explicit sentence on the parallel-government question: for the princely states of the region the sources examined are silent, so the chapter makes no claim in either direction (F-07).

### 5.4 Names: the build-time gap register, and the lane rule

Naming is split into two artifacts that never mix:

1. **Reader-facing copy** (sections 1 to 12, tables, figures, captions, twin text, traps, the pending note): **no names from the excluded list appear at all**, in any grammatical role, including as a correction or a distractor warning. If a name must be refused, it is refused in the build-time register, not on the page.
2. **The build-time gap register** (Appendix A, addressed to future researchers, never assembled into HTML, never printed, stored with the lane's claims footer): holds the names, the rows, the settling sources and the gates. This is the only place a name from the excluded list may appear in this staging folder's chapter documents.

The v1 contradiction is closed here: 4.3 of v1 made a names list mandatory *in the reader's view* while 4.4.2 and the L-D prohibition forbade the lane from writing those names. In R2 the mandatory reader-view block is 5.3 and carries no names; the names live in Appendix A and are addressed to researchers. Lane D's prohibition is rewritten in 9.2 to match, so that the lane is now required to do exactly one thing with the names: record them in the gap block of its claims footer, which is never assembled.

### 5.5 Prohibitions for the MP section

1. No named enumeration in reader copy (5.4).
2. The 1942 princely-state list is reduced to what a named source supports: one local report about Vidisha, attributed in the sentence [H20-M-007].
3. No 1942 MP parallel-government claim in either direction. The Bhopal "Sipahi Bahadur government" is an 1857 item [H20-M-029] and appears only as a corrected confusion, never in a 1942 context.
4. No Bhil, Korku, Baiga or Gond named leader taught from this chapter; those names belong to H26, and where H26's own sourcing is thin the validator carries that exposure, not this chapter.
5. No "MP and Dandi" framing; Jalgaon is in Maharashtra and the route stays in Gujarat, one correcting clause only [H20-M-026, REFUTED].
6. No day-level MP date without its basis in the same sentence or table row (5.2 item 11).
7. No MP claim sourced to a zero-hit row (5.1 item 6).

### 5.6 What is established, stated positively (F-07)

The section must be able to open with what the sources do establish, in this order: the national decision taken at Nagpur in December 1920 [H20-M-001]; the March 1930 Nagpur reporting with its 3,000-strong meeting and deserted schools [H20-M-005]; the forest-law programme item and its regional execution [H20-M-002][H20-M-003]; the March 1939 session at Tripuri near Jabalpur [H20-M-004]; the local 1942 report from Vidisha, attributed [H20-M-007]; and the file-scoped finding that the canonical national narratives carry no district-level MP narrative [H20-M-030]. The negative that a resisting reader expects is not "there was no MP parallel government" but "the sources examined record none, and for the princely states of the region they are silent, so this chapter claims nothing either way".

## 6. Named-ownership register (single statement of every doubled fact)

A fact with two homes is taught once. The owning section states it; every other section may say at most what the last column permits, in one clause, without numbers, and without re-arguing it. This extends the v1 pattern that solved N-072 once and left the rest doubled (F-14).

| Fact | Owner section | Owning claim | What other sections may do, at most |
|---|---|---|---|
| Nagpur December 1920 session | section 4 | H20-N-059 | section 10: one clause naming the city as the session site with the present-day state caveat [H20-M-001]; FIG H20.3 connector label only. |
| Central Provinces forest-law programme item | section 7 | H20-N-098 | section 10: the regional execution only [H20-M-002][H20-M-003], without restating the national decision; FIG H20.3 connector label only. |
| Tripuri March 1939 session | section 8 | H20-N-140, H20-N-141 | section 10: the location in one clause [H20-M-004]; FIG H20.3 node label "session taught in section 8". |
| Central Provinces ministry, 1937 | section 8 | H20-N-133 | section 10: no ministry list and no second numbering; one cross-reference clause if the author needs it. |
| Swarajist seat result and the Central Provinces majority | section 5 | H20-N-072 (fraction gated by div-07) | section 10: one back-reference clause with no numbers; the companion's numbers list omits it. |
| Charan Paduka | H26, outside this chapter | H20-M-011 (cross-reference only) | section 10: one attributed sentence (5.2 item 8). |
| The Poona Pact seat arithmetic | section 7 | H20-N-116, H20-N-119, H20-N-120 | companion: one line, carrying the div-08 tag; no other section carries a numeral. |
| The 1940 to 1942 constitutional sequence | section 9 | NR-01 to NR-05 once opened | section 8: the closing clause on the 1939 resignation; H23: one forward sentence, no re-telling. |
| The 1919 Act | section 2 | H20-N-024, H20-N-025 | section 3: one clause as the immediate pre-history of Rowlatt. |
| The Hunter inquiry | section 3 | H20-N-052, H20-N-053 | nowhere else; the companion lists it as a divergence entry only. |

Ownership is a review test: a second full statement of any row above is a defect even if the second statement is accurate.

## 7. Visual, table and stepper ownership register (the single authority)

### 7.1 The register

Thirteen registered items. One owner section and one owner lane each. An assembly script can fail on any ID that is not in this table, and no ID appears twice.

| ID | Kind | Owner section | Owner lane | What it holds | Claim IDs | Notes |
|---|---|---|---|---|---|---|
| FIG H20.1 | inline SVG, comparative triad with a constant base strip | 1, H20-LAB | L-A | one constant procedure beneath three campaigns, each adding one instrument | N-026, N-027, N-028, N-029, N-030, N-033, N-034, N-035, N-037, N-038, N-039, N-160 | learner question and alternatives as v1; no other section may restate the triad |
| FIG H20.2 | inline SVG, closure and return band | 7, H20-CDM | L-C | five mobilizations with typed exits and labelled return arrows | N-044, N-063, N-064, N-104, N-105, N-106, N-114, N-115, N-116, N-117, N-119, N-120 | div-08 governs any numeral in a node; the Award node reads "reserved seats with double vote" with no numeral until the gate closes |
| FIG H20.3 | inline SVG, two-lane chronology with labelled absences | 10, H20-MP | L-D | national lane and MP lane, two sourced connectors, one MP-located session, visible "not sourced" spans | national nodes, citation only: N-043, N-059, N-090, N-098, N-143. MP nodes: M-001, M-002, M-003, M-004, M-005, M-006 | L-D may cite those national IDs **inside this figure's labels only**, and only as placements of facts already printed in sections 3, 4, 6, 7 and 9; the label text must match the printed sentence |
| STEP H20.1 | static numbered stepper, HTML ordered list | 7, H20-CDM | L-C | the march in five moves | N-095, N-096, N-097 | step five reads "early May 1930 (4 or 5 May; sources differ)" |
| STEP H20.2 | static numbered stepper, HTML ordered list | 9, H20-QUIT | L-C | the decision chain, four steps plus the visible void of the unissued instructions | N-142, N-143, N-145, N-146, N-147, N-148 | the 1940 to 1942 items are not steps here; they are prose in section 9, and only after NR-01 to NR-03 exist |
| T-01 | table, chronology with a function column | 2, H20-BRIDGE | L-A | 1907 to 1919 items by year and function | N-001, N-003, N-004, N-005, N-006, N-009, N-010, N-012, N-013, N-015, N-018, N-021, N-024, N-025 | two cell rules below; the 1919 Act cell prints "in force 1921" and no passage date |
| T-02 | table, 1919 date-function | 3, H20-1919 | L-A | committee, statute, hartal, firing, withdrawal, inquiry | N-040, N-043, N-044, N-047, N-048, N-052, N-053 | div-01 and div-02 items appear only in the disclosed form of 2.2 |
| T-03 | table, three bodies and three launch dates | 4, H20-KHILAFAT | L-B | body, date, what it decided | N-056, N-057, N-058, N-059 | no "Congress adopted non-cooperation on" cell |
| T-04 | table, 1935 framework with a status column | 8, H20-ACT1935 | L-C | four provisions and their statuses | N-123, N-124, N-125, N-126, N-127, N-128 | status column second, bold, greyscale safe; N-156 omitted or attributed |
| T-05 | table, Award and Pact by the numbers | 7, H20-CDM | L-C | item, Award column, Pact column, claim | N-116, N-119, N-120 | **N-121 is removed** (interpretive, prose only). Carries a disclosure line for div-08 instead of a single Award numeral |
| T-06 | table, verified MP matrix with a confidence column | 10, H20-MP | L-D | item, claim, confidence, what it licenses | M-001 to M-006, M-030 | no LEAD row may enter; M-023 does not appear |
| T-07 | table, local record with attribution and confidence | 10, H20-MP | L-D | report, source as named in copy, confidence, claim | M-007, M-008, M-009, M-010 | the only place the 8 April and 29 April 1930 pairs print, with MED to LOW in the row |
| T-08 | table, revision tables, citation only | 12, H20-COMPANION | L-D | the companion's ladder and lists as tables | none new | citation only; no gated number and no contested day |

Two cell rules for T-01 and, by extension, every table:

1. A cell may not assert more than its row's text. "Five new laws" prints with "statute names not printed in the source consulted"; Tilak's sentence prints "after his trial" or the year as the row implies it, with no day.
2. A cell may not carry a contested value alone (Rule C). It carries the month or year, or both readings with their tags.

### 7.2 Register rules

1. One ID, one owner section, one owner lane. The register is the only authority; a lane may not invent, rename or repurpose an ID.
2. No phantom IDs. Optional or conditional IDs are not created in R2. An author who believes a new table or figure is needed requests an ID assignment from the blueprint owner before drafting, and the assignment is recorded in the register before the fragment returns.
3. The register is an ownership instrument, not a quota. A section with no visual is a valid outcome; sections 5, 6, 9 and 11 carry no table and that is recorded, not corrected.
4. A stepper is not an SVG. Steps are ordered lists, semantic by construction, and their twin sentences state the date function of each step.

### 7.3 Deleted and refused IDs

- **T-05b is deleted.** It appeared in v1's section 9 and in v1's companion notes, was never defined, was absent from the mirror, and its cross-reference pointed at section 11 instead of the MP design. The parallel governments are prose in section 9 [H20-N-149], owned there, with no table.
- No T-09, T-10 or later exists. Sections 5, 6, 9 and 11 carry no table in R2.
- The v1 collisions are resolved: T-06 and T-07 belong to section 10 only, T-08 to section 12 only, and no table is assigned to a companion in sections 3.7 or 3.12.

### 7.4 No-visual decisions (recorded, not quotas)

| ID | Section | Decision | Reason |
|---|---|---|---|
| NV-01 | 3, H20-1919 | no Hunter Committee diagram | two claims and T-02 carry it; a diagram would teach the inquiry's sequence, not the report's finding, and the finding is the mark |
| NV-02 | 5, H20-SWARAJISTS | no diagram | a two-position argument plus one gated seat result reads better as prose |
| NV-03 | 8, H20-ACT1935 | no SVG of the 1935 Act | enumerative and status-based; T-04 is safer in print and greyscale |
| NV-04 | 10, H20-MP | no map of Madhya Pradesh | two safe locational nodes, one outside present-day MP; a map would imply district coverage the chapter does not have; FIG H20.3 shows the absences honestly |
| NV-05 | 9, H20-QUIT | no cross-event casualty comparison graphic | 379, 10,000 and 1.5 to 3 million belong to three unrelated events; a graphic would teach the number-scrambling error |
| NV-06 | whole chapter | no phase wheel or trigger, mechanism, outcome summary graphic | the rejected format returning through the visual door |

## 8. Corrections carried forward

Binding on the lane that owns the section, checkable in review. C-01 and C-02 are carried unchanged as the owner instructed; C-03 to C-08 are retained from v1 unchanged.

- **C-01 (section 3, Hunter Committee).** Delete the sentence describing the report as having "whitewashed Dyer's actions as a mere error of judgment". Replace with the report's actual findings: released in March 1920, it censured Dyer, found the firing unjustified, judged the failure to warn and the length of the firing grave errors, and condemned the motive of producing a moral effect; and no penal action followed because an Indemnity Act had already been passed before the proceedings began, which is the procedural scandal rather than a mere leniency. Claims H20-N-052, H20-N-053. "Whitewash" may appear only attached to the Indemnity sequence, never to the report's findings.
- **C-02 (section 9, Matangini Hazra).** Delete "73-year-old Matangini Hazra". She was born in 1892 and was killed in September 1942, so she was in her late forties. No coverage row exists, so the primary instruction is: drop the age qualifier, and either drop the name or open a row (NR-08) before print. The corrected fact is audit-supplied and must not print until a row exists.
- **C-03 (section 3, Rowlatt vote).** Add the legislative fact that every elected Indian member voted against the Act, that they were overruled by official nominees, and that Jinnah, Malaviya and Mazhar-ul-Haq resigned. Claim H20-N-042. Placed before the April sequence.
- **C-04 (section 3, casualty figures).** Replace any single number with the pair plus the estimate in one construction. Claim H20-N-049. "Identified" may not be dropped from 379.
- **C-05 (section 3, withdrawal).** Add the 18 April 1919 withdrawal with its reason and its consequence. Claim H20-N-044.
- **C-06 (section 1, Kheda label).** Soften or drop "Gandhi's First Non-Cooperation"; exam shorthand only, with the mechanism attached in the same sentence.
- **C-07 (whole file, mechanical).** `<strong>` and `<em>` for `<b>` and `<i>`; `div.meta-strip` in the header; `footer.source-strip` before the container closes; the H16 and H17 print block with `print-color-adjust: exact` on `th`; `h4` and list spacing rules in the stylesheet.
- **C-08 (whole file, format).** Remove every `div.phase`, `p.phase-label` and phase-label class from the reader surface. A reviewer finding a phase div returns the file.

## 9. Authoring lanes, the build-time gap block, and assembly

### 9.1 Common rules for every lane

1. One deliverable file, markdown fragment only, at the path given. No HTML, no CSS, no JSON.
2. Fragment starts with `## [SECTION-ID] heading text` per owned section, in blueprint order, followed by prose. No preamble and no meta-commentary.
3. The fragment ends with two blocks:
   - `Claims footer`: every claim ID used, marked plain, conditional with its marker, interpretive with its attribution, or cross-referenced.
   - `Build-time gap block`: the names, rows, gates and new-row requests the author encountered, written for future researchers. This block is **never assembled into HTML and never printed**, and it is the only place in the fragment where a name from the 5.4 excluded list may appear.
4. No em-dash and no en-dash, including inside code spans.
5. No `div.phase`, `p.phase-label`, `b`, `i`, `<script>`, inline handler or style attribute.
6. No new fact outside the lane's claim range. If a needed fact has no row, the author writes the sentence without the fact, records the gap in the build-time gap block, and does not approximate.
7. No third-party channel, handle or coaching product named in copy. Local coaching material may be named only as "local MP compilation" in a confidence column.
8. No mandatory heading set. The lane writes its own headings under 1.2.
9. No canonical file write, no branch operation, no assembly.

### 9.2 Lane assignments (claim ranges unchanged)

**Lane L-A, `H20-LA`.** Owns sections 1, 2 and 3 (H20-LAB, H20-BRIDGE, H20-1919). Permitted IDs: H20-N-001 to H20-N-054 only, with H20-N-017 not used (Appendix A.4). Carries C-01, C-03, C-04, C-05, C-06. Handles div-01 and div-02 by 2.2, and T-01's cell rules. Visuals: FIG H20.1, T-01, T-02. Prohibition: no other file, no ID above N-054, no Khilafat or later narrative, no repair of another lane's section.

**Lane L-B, `H20-LB`.** Owns sections 4, 5 and 6 (H20-KHILAFAT, H20-SWARAJISTS, H20-SIMON). Permitted IDs: H20-N-055 to H20-N-092 only. Carries no correction but must respect C-08. Handles div-07 in section 5 by printing no fraction, and the defective session list in 4.5. Visuals: T-03 only. Prohibition: no other file, no ID above N-092, no re-teaching of sections 1 to 3, no invented session.

**Lane L-C, `H20-LC`.** Owns sections 7, 8 and 9 (H20-CDM, H20-ACT1935, H20-QUIT). Permitted IDs: H20-N-093 to H20-N-154, plus H20-N-155 as a section-head reference only, plus NR-01 to NR-05 once they are opened. Carries C-02. Handles div-03, div-04, div-05 and div-06 by 2.2, and div-08 in section 7 and T-05. **Must not write the opening of section 9 before NR-01 to NR-03 exist.** Visuals: FIG H20.2, STEP H20.1, STEP H20.2, T-04, T-05. Prohibition: no other file, no H20-M identifiers, no model-answer band, no re-opening of the 1920-22 withdrawal debate beyond one back-reference.

**Lane L-D, `H20-LD`.** Owns sections 10, 11 and 12 (H20-MP, H20-SYNTHESIS, H20-COMPANION). Permitted IDs: teaching claims H20-M-001 to H20-M-030 restricted to the 5.1 allow-list; citation-only use of H20-N-001 to H20-N-160 in sections 11 and 12; and inside FIG H20.3's labels only, citation-only placement of the national IDs listed in 7.1.
  - **Naming rule (rewritten to be internally consistent, F-06).** The lane may not print any name from the Appendix A excluded list in sections 10, 11 or 12, in a table, a figure, a figcaption, a twin text or a trap block. The lane **must** record every such name it meets, with its row and its settling source, in the build-time gap block of its claims footer. The gap block is never assembled, so the two instructions no longer contradict each other.
  - **Other prohibitions.** No MP claim outside the allow-list; no national fact that sections 1 to 9 do not already print; no parallel-government claim in either direction; no day-level MP date without its basis; no model answer, mark band or number from an open gate; no other file.
  - **Visuals:** FIG H20.3, T-06, T-07, T-08.

### 9.3 Assembly (not a lane)

Merge order L-A, L-B, L-C, L-D; ids and headings from the regenerated mirror, not from lane prose. Assembly owns `head`, `meta-strip`, `source-strip`, figure numbering, `figcaption` text, `sr-only` twins, page-break rules, legacy anchor spans, and `h4` and list CSS. Assembly edits lane sentences only for mechanical sweeps and logs every change. If assembly finds a missing row, it returns the fragment rather than writing the fact. The build-time gap blocks are stripped before assembly and retained only in the lane files.

## 10. Risk register

| ID | Risk | Why it is real here | Action before canonical write |
|---|---|---|---|
| R-01 | MP ledger rows carry a wrong edition label | the TSV labels the MP spine as a 2019 print while the intake register identifies the 805-page file as the 2017 23rd edition; the MP locators match the 2017 pagination | relabel the edition on M-001 to M-004, M-026 and M-030; never convert a printed page between editions; re-observe one footer per chapter |
| R-02 | HIGH flags are the dossier author's own | L-03 records no independent verification | sample-verify one claim per section and all divergence claims against print |
| R-03 | single-source claims | N-031, N-032, N-036, N-051, N-083, N-108, N-155, N-156 and all of M-007 to M-018 | carry the MED or LOW marker in copy, open a second source, or drop the detail |
| R-04 | coaching-derived MP material | one non-canonical MP compilation with a glyph-lossy Devanagari layer | never cited as authority; confidence mandatory; omission preferred to assertion |
| R-05 | OCR-pending sources | two MP files have no text layer; Grover and Basu are image only | no page-level claim until OCR; every "not found" is file-scoped |
| R-06 | H26 inconsistencies H20 must not inherit | Charan Paduka village, Fisher's office, unsourced Korku details, the Mehta conflict | H20 takes none of them; the validator raises them as H26 exposures |
| R-07 | divergence handling regresses to a silent choice, or to a printed single answer | eight live divergences, and v1 already printed two opposite resolutions | each divergence appears once as a disclosure under 2.2; the review checks all eight |
| R-08 | number scrambling | 379, 10,000, 1.5 to 3 million; 147 and 18 per cent; 716 of 1,161 of 1,585; and two gated numbers | every number attached to its event and function; NV-05 forbids the comparison graphic; the div-07 fraction and the div-08 Award numeral do not print at all |
| R-09 | format regression | phase boxes, caps, bands and quotas keep re-entering from older packs, and a compulsory heading set is the same defect relabelled | a reviewer finding a phase div, a word-cap note, an answer band, a callout count or a repeated mandatory heading set returns the file |
| R-10 | zero-dash regression | ranges and quoted scans reintroduce en and em dashes | python scan on every fragment and on the assembled file |
| R-11 | attribution hygiene | two local PDFs carry watermark strings | source strip names printed works only |
| R-12 | thinness relapse, or the opposite error of padding | the draft is about 2,700 words and the new target is 3,500 to 4,200 | compare shipped words to 3.1 and record the reason for any shortfall or excess; the companion and section 11 are the padding risks |
| R-13 | MP over-claim | H26 carries richer unsourced detail authors may import, and a zero-hit row invites a negative claim | the allow-list is exhaustive; 5.1 item 6 forbids negative claims from zero-hit rows |
| R-14 | duplicating the polity lane | the 1935 architecture is polity material | compressed treatment only; T-04 carries the minimum |
| R-15 | print failure | wide tables, small SVG labels, `th` fill loss | A4 proof pass; five-column ceiling; the 11px SVG label minimum is an explicit assembly gate for FIG H20.1, not a specification line |
| R-16 | the 1940 to 1942 opening has no rows | section 9 is required to open the sequence, and the ledger carries none of its items | NR-01 to NR-03 must be opened before section 9 is drafted; lane C must not write the sequence from dossier prose |
| R-17 | a name leaks from the gap register into reader copy | the names are now written down in this staging folder | assembly strips the gap blocks; the reviewer greps the assembled file for every name in Appendix A.1 and returns the file on one hit |
| R-18 | a gated number returns through the companion or a figure node | T-05, FIG H20.2 and T-08 all touch the same two numbers | the reviewer checks the companion's numbers list and FIG H20.2's Award node against div-07 and div-08 |

## 11. Open decisions escalated (not resolved by this lane)

1. **NR-07, the 9 January 1915 day.** Will a row be opened for the day and the Pravasi Bharatiya Divas detail, or does the chapter print "January 1915" only? Until the row exists, the month prints.
2. **NR-08, Matangini Hazra.** Will a row be opened so the corrected age can be printed, or is the name dropped? Until the row exists, the age does not print.
3. **div-07 resolution.** Which denominator does the printed page carry, 141 or 101, and who re-reads ch. 17, printed p. 343 against the draft's source? The fraction does not print until that question is answered.
4. **div-08 resolution.** Is the Award's depressed-class provincial figure 78 (N-116) or 71 (N-119), and is the difference a quantity or an error? Both readings are recorded; neither prints as settled.
5. **NR-01 to NR-03 ownership.** Who opens the August Offer, individual satyagraha and Cripps rows, and by when? Section 9's opening is blocked until they exist.
6. **NR-04 and NR-05.** Will the wartime scarcity and the South East Asia reverses be rowed, so that the 1942 opening can name all its pressures? If not, section 9 opens with fewer pressures and says so.
7. **NR-06.** Will a row be opened for the December 1919 passage of the 1919 Act, so that T-01 can teach the passage and commencement pair the exam tests? Until then the table carries commencement only.
8. **H26 softening.** Will H26 soften its Korku leader paragraph and its Charan Paduka village and rank, so that the two chapters do not diverge in public?
9. **Companion packaging.** Does the companion ship only as the final chapter section, or also as the standalone print fragment described in 4.12?
10. **Closed in R2.** The module title question is closed: the title stays 1915-1942 and the bridge is section 2 inside the chapter (3.2).

## Appendix A: Build-time gap register (never assembled, never printed)

This appendix is addressed to future researchers and to the lane's claims footer. Nothing in it may enter sections 1 to 12, a table, a figure, a caption, a twin text or the companion. It exists because a name that must not be taught still has to be recorded somewhere honest.

### A.1 Named MP items excluded from reader copy

The names are recorded here, with their rows, so that a later researcher can settle them and so that a reviewer can grep for them. None of them prints.

| Item | Row | Status | Settling source |
|---|---|---|---|
| Gandhi's 1921 tours naming Gwalior, Indore, Bhopal, Jabalpur, Khandwa, Burhanpur, Malwa and Mahakoshal | H20-M-019 | LEAD, zero hits | Collected Works chronological volumes 1920-21 with the place index; district gazetteers; MP State Archives, Home Political 1921 |
| Ganjan Singh Korku, Banjari Singh Korku, Ramji Korku, Koma Gond, Jamburpani, Banjari Dhal, the August 1930 Ghodadongri forest satyagraha | H20-M-021 | LEAD, OCR pending | OCR of the 53-page MP tribes file; Betul gazetteer; Tribal Research and Training Institute; MP State Archives |
| Nimar kisan movement, Swami Gyananand, Premdhan, the "Nimar Tikamgarhi" conference | H20-M-022 | LEAD, zero hits, and the term is internally incoherent | Khandwa and Khargone gazetteers; a state-level MP national movement history; H22 ownership |
| 1942 parallel governments in Sitamau, Sailana, Bhainsdehi, Mandsaur and Shajapur under Shivendra Singh, Harivallabh Shukla and Raghunathrao Bhat | H20-M-023 | LEAD, zero hits for all eight names | Towards Freedom 1942 volumes; MP State Archives Home Political, August to December 1942; Malwa district gazetteers |
| Bhil participation in Jhabua, 1930 to 1932 | H20-M-025 | LEAD | Jhabua gazetteer; Tribal Research and Training Institute |
| Names rejected outright (no source, or a garbled form of another figure) | none | rejected | do not revive without a printed source: the three v1 brief candidates for MP Gandhian leadership, and the misspelled Bhil leader of the Mewar Eki movement whose theatre is Rajasthan, not MP |
| Charan Paduka village (Navgaon versus Singhpur) and the officer's office (Colonel versus Agent) | H20-M-011, plus H26 | conflict, H26 owns | Chhatarpur gazetteer; a state-level MP history; H26 source line |
| Durga Shankar Mehta's affiliation | H20-M-028 | conflict, H26 owns | H26 source line plus a district gazetteer |

### A.2 New claim rows required before print (NR series)

| ID | Item | Why it is needed | Settling source to read and row |
|---|---|---|---|
| NR-01 | August Offer 1940 | section 9 must open the 1940 to 1942 dead end; D1's trap matrix names the date but no coverage row exists | the printed national narrative chapter covering 1939 to 1942, plus a standard chronology; record the printed page |
| NR-02 | Individual satyagraha, 1940 to 1941 | same | same |
| NR-03 | Cripps Mission, March 1942, and its failure | same, and it is the immediate cause the section is required to teach | same |
| NR-04 | Wartime scarcity and prices, including boat commandeering in Bengal and Orissa | needed only if the 1942 opening names this pressure | the same chapter, plus a famine or war-economy study |
| NR-05 | British reverses in South East Asia and the evacuation's separate arrangements | needed only if the opening names this pressure | the same chapter |
| NR-06 | Passage of the Government of India Act 1919 in December 1919 | T-01 cannot teach the passage and commencement pair without it | the Act's own text, or a constitutional history with a printed locator |
| NR-07 | 9 January 1915 and the Pravasi Bharatiya Divas detail | the chapter's opening day; the month is rowed, the day is not | Collected Works and a standard chronology |
| NR-08 | Matangini Hazra, born 1892, killed September 1942 | the corrected age needs a row before it can print | a standard national movement reference with a printed locator |

### A.3 Divergence gates

| Gate | Closes when | Effect on print |
|---|---|---|
| div-07 | the printed page behind the 1923 seat result is re-read and the denominator recorded with a locator, by whoever holds the 2019 print | the fraction prints; until then "42 elected seats" with no denominator |
| div-08 | printed pp. 389-391 and printed p. 392 are re-read together, and SRC-04 p. 33 is checked, to decide whether 78 and 71 are one quantity or two | the Award's starting numeral prints; until then T-05 carries the disclosure line and the Pact figures |

### A.4 Parked rows and unused permissions

| Item | Status |
|---|---|
| H20-N-017 (Gandhi accepts the Home Rule League presidency in 1920, renames it, and it merges into the Congress within a year) | **not used in R2.** It is a 1920 item that v1 assigned to the bridge; the bridge now ends at 1919, and the lane ranges cannot move it to section 4 without changing L-B's carried-forward range. Parked for the owner. |
| H20-N-155 | section-head reference only, in section 9 or wherever the NCERT framing is acknowledged; never a body-text claim. |
| H20-N-156 | LOW; attributed proposition with no locator, or omitted. |
| H20-N-157 | HIGH but not a page-locator claim; attributed observation only. |
| The three PLATE assets held in `image repo` (1909, 1919, 1927) | not assigned to any section in R2, because no plate is registered in 7.1 and the format rule forbids a plate quota. If a lane wants one, it must request a registered ID first. |

End of R2. Zero-dash rule observed in this document: no em-dash and no en-dash character appears. No third-party channel, handle or coaching product is named. No fact is asserted beyond the claim ledger, the two dossiers, the source register and the audit, except where a correction is attributed to the audit that supplied it and gated on a coverage row before print.

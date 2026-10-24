# Chapter 03 · the plan, and the decisions that are now settled

**Chapter.** 03 · “An Elite Document”? · *Is the charge true in authorship and false in purpose?*
**Shape, approved.** Three parts: **3A the record · 3B the charges · 3C the legacy and the examination.**
**Current affairs, approved.** Full two windows, eight to twelve items.
**Research, approved.** All three passes run together, Part A first within the batch.
**Vision, unblocked.** The four Parts open with the password supplied, and are now in the corpus.

---

## 1. What the chapter is

The Assembly that wrote the Constitution was not elected by the people, sat for two years and
eleven months, was dominated by one party, was full of lawyers, and legislated for a society it
did not represent. Every one of those statements is true. The chapter states each charge in its
strongest form, tests it against the record, and asks what a body of notables had to gain from
writing the document it wrote. The verdict is in the question: **true in authorship, false in
purpose**.

---

## 2. How much data the shelf holds, after the password

`tools/extract_chapter.py` parses every readable file page by page, keeps page numbers, strips
repeating publisher furniture, matches sentences against a chapter spec of twelve subtopics
guarded by anchors, collapses duplicates, and reports a coverage matrix and the passages.
Output: `polity/work/03/01-corpus.md`.

**Twenty four books carry something. 1,130 passages, 640 of them distinct.**

| Book | Pages read | Pages with material | Passages | Subtopics |
|---|---:|---:|---:|---:|
| Ghatna Chakra, PYQ compendium | 530 | 40 | **219** | 7 of 12 |
| Laxmikanth, 8e (three identical copies; counted once) | 1186 | 58 | **147** | 8 of 12 |
| Indian Constitution, Civil Service Prelims and Mains | 521 | 39 | 89 | 6 of 12 |
| **Vision Polity Part-1** (and its readable duplicate) | 263 | 23 | **65** | 8 of 12 |
| Sampoorna, onlyIAS, part 1 | 322 | 31 | 63 | 6 of 12 |
| Polity and Governance Compendium | 220 | 14 | 46 | 5 of 12 |
| Udaan 2026 | 158 | 10 | 25 | 3 of 12 |
| Ufaber | 658 | 17 | 22 | 5 of 12 |
| Manuj Jindal notes | 250 | 9 | 18 | 4 of 12 |
| D D Basu, OCR | 22 | 7 | 16 | 4 of 12 |
| CivilsDaily Mains | 331 | 10 | 13 | 3 of 12 |
| **Vision Polity Part-2** | 241 | 7 | 9 | 1 of 12 |
| Quick Revision (AKS) | 68 | 3 | 9 | 3 of 12 |
| IAS Network short notes | 103 | 2 | 7 | 3 of 12 |
| Udaan 500+ | 98 | 2 | 5 | 3 of 12 |
| **Vision Polity Part-3** | 140 | 2 | 4 | 1 of 12 |
| PMF IAS CA yearly | 105 | 2 | 3 | 2 of 12 |
| Vision PT-365 2022 | 60 | 1 | 3 | 2 of 12 |
| **Vision Polity Part-4** | 178 | 1 | 1 | 1 of 12 |

### 2.1 The finding that decides the plan

| Subtopic | Books carrying it | Passages |
|---|---:|---:|
| The Assembly: how it was elected and who sat in it | 24 | 700+ |
| The committees and who chaired them | 15 | 141 |
| The sessions, the sittings and the three dates | 13 | 39 |
| Charge 1, not elected and not representative | 7 | 7 |
| Charge 2, one party and no opposition | **1** | **1** |
| Charge 3, lawyers and politicians | 5 | 5 |
| Charge 4, too fast or borrowed | 7 | 7 |
| Charge 5, the communal settlement and the League absent | **1** | **1** |
| Charge 6, no social revolution | 9 | 9 |
| The replies, in the Assembly and after it | 15 | 74 |
| **The amendments that were defeated** | **0** | **0** |
| The document after 1950 | 3 | 3 |

**The shelf supplies the setting and not the case.** Six charges with thirty passages in a
library of 1,130, and not one passage on a defeated amendment, is not a gap that more textbook
reading closes. It is the gap the research brief exists for, and Part A is the only thing that
can fill it.

---

## 3. The Vision check, completed

The password opened all four Parts, so the Vision picture is now whole.

| File | Status | What it gives this chapter |
|---|---|---|
| `22.) Polity Part-1 (Vision-2021)`, 263 pp | **read**, 65 passages | the best coaching treatment of the chapter: composition, indirect election on a limited franchise, Rajendra Prasad elected permanent Chairman on 11 December 1946, the Objectives Resolution, the sessions, and a line on charges 1, 3, 4 and 6 |
| `Vision Polity 2021 (1).pdf`, 263 pp | readable duplicate of Part-1 | ignore, counted once |
| `23.) Polity Part-2`, 241 pp | **read**, 9 passages | not this chapter's subject; it is the rights and directive principles volume |
| `24.) Polity Part-3`, 140 pp | **read**, 4 passages | thin here; it is the government and judiciary volume |
| `25.) Polity Part-4`, 178 pp | **read**, 1 passage | thin here; it is the current affairs volume |
| `Polity Governance 2021 (Vision IAS)`, 98 pp | OCR, 0 passages | governance current affairs, not this chapter |
| `VISION IAS PT-365 2022`, 60 pp | read, 3 passages | the 2022 window only |

**Conclusion.** Vision contributes one strong chapter, in Part-1, and nothing else that matters
for chapter 3. That is a useful result in itself: it means the coaching shelf cannot carry 3B,
and the plan does not pretend otherwise.

---

## 4. The three research passes, and what each must return

`polity/prompts/03-elite-document.md` has been extended, not replaced. It now opens with a
routing table that divides the work into three passes, and carries four new sections. All three
passes run in one batch, Part A beginning the batch.

| Pass | Returns | Feeds |
|---|---|---|
| **A · The record** | composition and franchise numbers; the eleven sessions with dates and sittings; committees with chairmen and membership; the drafting sequence; **at least ten defeated or withdrawn amendments** with mover, argument, division and CAD volume; the three speeches of November 1949 | **3A** |
| **B · The argument** | the six charges in their strongest published form; Austin, Jennings, and the contemporary charge; the reply the record permits for each; the honest list of what the Assembly got wrong | **3B** |
| **C · The examination and the present** | PYQs 2011 to 2025, MP PSC items, the two current affairs windows, Hindi terminology, the figure briefs | **3C** |

The new prompt sections, in order: **§1A** the routing table; **§3.7** the six charges with the
evidence each requires; **§3.8** the defeated amendments, with the six priorities named;
**§3.9** the quantitative profile as a required table; **§4.1** the current affairs seeds; **§12**
the division of labour, which tells the researcher what the shelf already holds so that no pass
is wasted re-transcribing Laxmikanth; **§13** the source hierarchy, Debates first.

---

## 5. Current affairs: eight to twelve items, two windows

Approved as the full two windows. The items must still pass the chapter's own test: **usable in
an answer about legitimacy, authorship or intent.** The seeds to verify, not to copy:

**Window A · 2020 to 2024.** Constitution Day on 26 November and the year it was instituted;
the seventy fifth year of adoption, marked in 2024; the 2024 notification of 25 June as
**Samvidhan Hatya Diwas**; a judgment that reasons from the Assembly's intent, most obviously
the Article 39(b) line decided in November 2024; any official history or archive release on the
Assembly in this window.

**Window B · 2024 to today.** The 75 years of commencement marked on 26 January 2025; the
political argument in which the Constitution is called elite, borrowed or in danger, with dates
and exact claims; any 2025 or 2026 judgment citing the Debates; the state of the Constitution
Day practice.

Each item: date, what happened, the provision or case, and one sentence on what it proves about
the chapter's question. Excluded, as the prompt already says: awards, appointments, ceremonial
items that will not survive the year.

---

## 6. The arrangement: three parts

### 3A · The record (about 3,500 words)

| § | Section | Form |
|---|---|---|
| 3A.0 | The map: six stages from Cabinet Mission to commencement | ladder |
| 3A.1 | The mandate, and the seat arithmetic: 389, then 299 | seat arithmetic plate |
| 3A.2 | How a member was chosen, and who could vote | flow: voter, provincial assembly, Assembly |
| 3A.3 | Who sat in the room | infographic: occupation, education, community, women |
| 3A.4 | The committees and their chairmen | tree of ten, drafting committee of seven |
| 3A.5 | Eleven sessions, 166 days, three dates | timeline, then sittings table |
| 3A.6 | How a clause was made | flow: Objectives Resolution, Rau's draft, three readings |
| 3A.7 | Who was not in the room | plate: the boycott and what it foreclosed |
| 3A.8 | The card | revision card with the Hindi gloss line |

### 3B · The charges (about 3,500 words)

| § | Section | Form |
|---|---|---|
| 3B.0 | The six charges at their strongest | matrix: charge, best form, evidence, verdict |
| 3B.1 to 3B.6 | One section per charge, each ending in a verdict | two of the six get a plate of their own |
| 3B.7 | The defeated amendments | table of ten with mover and fate, the proof of real argument |
| 3B.8 | The social revolution, tested | cascade: Article 17, Article 15(2), the Directive Principles |
| 3B.9 | What the Assembly got wrong | ledger: emergency, Article 356, privacy, the absence of a bill of rights in 1950 |
| 3B.10 | The verdict | one page, quotable, and the chapter's thesis |

### 3C · The legacy and the examination (about 2,500 words)

| § | Section | Form |
|---|---|---|
| 3C.0 | What the document became | bars: amendments, words, articles, 1950 to today |
| 3C.1 | Mains: the model answer | the answer, then the marking note |
| 3C.2 | The examination: traps and items | ten prelims items, two mains questions, keys naming sections |
| 3C.3 | Madhya Pradesh | MP-1 to MP-8, as the brief specifies |
| 3C.4 | Current affairs | two windows, eight to twelve items |
| 3C.5 | The memory hall | dates, names, numbers, three passes |
| 3C.6 | The ledger | what the shelf gave, what the internet gave, what is still missing |

**Visuals, minimum twelve**, at least one per part of a different kind: seat arithmetic,
voter to Assembly flow, composition infographic, committee tree, sessions timeline, drafting
flow, absentee plate, six charge matrix, defeated amendment matrix, social revolution cascade,
amendment bars, and one story plate for 25 November 1949. Every one labelled by kind, with its
explanation inside the frame.

---

## 7. Order of work

1. Mine the shelf (**done**).
2. Read the sixty best passages; mark usable, wrong, and missing.
3. Run the three research passes in one batch.
4. Verify every number returned against a second source; log disagreements.
5. Write `02-arrangement.md`: section by section, each with its fact register.
6. Approval, then write 3A, 3B and 3C, with cards and figures in the same pass.
7. Build, check, commit. Gates: `build_book` clean, `check_polity` clean, no figure without an
   aria label, no dash in prose, Hindi gloss on every card.

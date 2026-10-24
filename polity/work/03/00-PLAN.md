# Chapter 03 · the plan, before a word is written

**Chapter.** 03 · “An Elite Document”? · *Is the charge true in authorship and false in purpose?*

This is the planning note the build contract asks for, and it answers four questions: how much
material the shelf actually holds, what the Vision books contribute, what has to come from the
internet and in what order, and how the chapter should be arranged once the material is in.

---

## 1. What the chapter is

The Assembly that wrote the Constitution was not elected by the people, sat for two years and
eleven months, was dominated by one party, was full of lawyers, and legislated for a society it
did not represent. Every one of those statements is true. The chapter's work is to state each
charge in its strongest form, then test it against the record: who was in the room, what they
argued about, which amendments were defeated, and what the document did that a body of
notables had no reason to do. The verdict the chapter argues is in its own question: **true in
authorship, false in purpose**.

---

## 2. How much data the shelf holds

`tools/extract_chapter.py` was written for this turn. It parses every readable file page by
page, keeps the page numbers, matches sentences against a chapter spec (twelve subtopics, plus
a set of anchors so that the word "assembly" alone cannot flood the count), collapses
duplicates, and reports a coverage matrix and the passages themselves. Output:
`polity/work/03/01-corpus.md`. Re-run with
`PYTHONPATH=/tmp/vp python3 tools/extract_chapter.py 03`.

**Twenty two books carry something. 1,105 passages, 624 of them distinct.**

| Book | Pages read | Pages with material | Passages | Subtopics |
|---|---:|---:|---:|---:|
| Ghatna Chakra, PYQ compendium | 530 | 40 | **219** | 7 of 12 |
| Laxmikanth, 8e (three copies on the shelf) | 1186 to 1646 | 58 to 70 | **147** each | 8 of 12 |
| Indian Constitution, Civil Service Prelims and Mains | 521 | 39 | 89 | 6 of 12 |
| Sampoorna, onlyIAS, part 1 | 322 | 28 | 62 | 5 of 12 |
| **Vision Polity 2021** (two copies) | 263 | 23 | **62** | 8 of 12 |
| Polity and Governance Compendium | 220 | 13 | 44 | 4 of 12 |
| Udaan 2026 | 158 | 10 | 25 | 3 of 12 |
| Ufaber | 658 | 17 | 22 | 5 of 12 |
| Manuj Jindal notes | 250 | 9 | 18 | 4 of 12 |
| **D D Basu, OCR** | 22 | 7 | 16 | 4 of 12 |
| CivilsDaily Mains | 331 | 8 | 11 | 3 of 12 |
| Quick Revision (AKS) | 68 | 3 | 9 | 3 of 12 |
| IAS Network short notes | 103 | 2 | 7 | 3 of 12 |
| PMF IAS CA yearly | 105 | 2 | 3 | 2 of 12 |
| Vision PT-365 2022 | 60 | 1 | 3 | 2 of 12 |
| Vision Polity 2021 (the 140 page file) | 140 | 1 | 3 | 1 of 12 |

### 2.1 The finding that decides the plan

The shelf is strong on **the events** and almost silent on **the argument**.

| Subtopic | Books carrying it | Passages |
|---|---:|---:|
| The Assembly: how it was elected and who sat in it | 22 | 700+ |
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

Read that table as a division of labour. **The shelf supplies the setting; it does not supply
the case.** Six charges with thirty passages in the whole library, and not one passage on a
defeated amendment, is not a gap to fill with more textbook reading. It is a gap that only the
Constituent Assembly Debates can fill, and that is the first thing the internet work must do.

### 2.2 What each book is actually good for

* **Ghatna Chakra** is a question bank, not a narrative. 219 passages, mostly stems and keys.
  Its value is that it shows *how the chapter is asked*, and it should be mined for PYQs
  before anything is written.
* **Laxmikanth** gives the composition and committee skeleton, which is the same in all three
  copies on the shelf. One copy is enough; the other two add nothing.
* **Vision Polity 2021** is the best written of the coaching books on this chapter, with dates
  and the Objectives Resolution in quotation, and it is the model for tone.
* **D D Basu** writes about the Assembly as a lawyer, and his OCR gives the sovereignty
  argument that the coaching books skip.

---

## 3. The Vision check, done properly

The instruction was to check the Vision books properly, so here is every Vision file and what it
gives this chapter.

| File | Status | Chapter 3 material |
|---|---|---|
| `Vision Polity 2021 (1).pdf`, 263 pp | readable | **62 passages, 23 pages**, printed pages 60 to 95. Composition, committees, the Objectives Resolution, the sessions, and a short passage on each of charges 1, 3, 4 and 6. Quotable: 9 December 1946 first sitting, not a sovereign body, Rajendra Prasad elected permanent Chairman on 11 December 1946, indirect election on a limited franchise |
| `vision/Vision Polity 2021 (1).pdf` | duplicate of the above | ignore |
| `vision/Vision Polity 2021 (3).pdf`, 140 pp | readable | 3 passages. It is a supplement, not the main book |
| `VISION IAS PT-365 POLITY 2022.pdf`, 60 pp | readable | 3 passages. Current affairs, 2022 window only |
| `Polity Governance 2021 (Vision IAS)`, 98 pp | image scan, OCR'd | **0 passages.** It is a governance current affairs compendium, and this chapter is not in it |
| `22.)` to `25.) Polity Part-1 to Part-4 (Vision 2021)` | **encrypted, user password** | cannot be opened by any parser. If these four are the full Vision course, they are the single largest unread block on the shelf |

**Recommendation on the encrypted four.** Treat Vision Polity 2021 (1) plus PT-365 as the
Vision coverage for this chapter and record the Parts as unreadable, unless a password is
supplied. Nothing in the plan depends on them: the chapter's core is not in coaching material
at all, as §2.1 shows.

One tooling fix came out of this check and is now in the extractor: repeating publisher
furniture (the institute masthead, phone numbers, watermark lines) is stripped before sentences
are cut, because otherwise the most quoted sentence in Vision is its own header.

---

## 4. What the internet must supply, in three parts

The existing research prompt for this chapter is
`polity/prompts/03-elite-document.md`, 394 lines, already demanding a fact register, a PSC
drill, a diagram brief and a claims block. It is **not** being replaced. It is being extended
into three working parts, because one document asks for more than a single pass can verify,
and because the shelf audit above tells us exactly which part carries the risk.

**Part A · The record.** Primary material, quoted, with volume and paragraph:
the composition numbers from the Cabinet Mission plan and the official returns; the 1946
franchise (who could vote, what share of the adult population); the eleven sessions with dates
and sittings; the committee list with chairmen and membership; the drafting stages from the
Objectives Resolution to the third reading; **the defeated amendments**, at least ten, each with
the mover, the argument, the division and the fate; Ambedkar's 25 November 1949 speech;
Rajendra Prasad's 26 November 1949 address; Nehru's 26 November 1949 speech.

**Part B · The argument.** The six charges, each in its strongest published form, with the
reply the record permits: Austin's "cornerstone" and "social revolution" theses; Ivor Jennings'
criticism and the sentence it rests on; the elite document charge as made in the 1940s and as
made today; the lawyer-politician charge tested against the Directive Principles; the absent
League and what it did to Articles 25 to 30; and the honest list of what the Assembly got
wrong, emergency provisions included.

**Part C · The examination and the present.** PYQs 2011 to 2025 with year and paper, MP PSC
questions, the two current affairs windows, Hindi terminology, and the figure briefs that the
prompt already specifies.

Part A is the part that cannot be skipped, because the shelf has nothing on it. Parts B and C
are where a model can go wrong quietly, so they come second and are checked against the record
that Part A returns.

---

## 5. Does chapter 3 need current affairs? Yes, thinly

The chapter is historical, and a full two window current affairs panel here would be padding.
But three things are dateable and genuinely belong:

1. **The Constitution's public calendar.** Constitution Day on 26 November, instituted in 2015;
   the seventy fifth year of the adoption in 2024 and of the commencement in 2025.
2. **The 2024 notification of 25 June as Samvidhan Hatya Diwas**, and the argument about
   whether the Constitution's own history should be commemorated that way. This is exactly the
   elite document debate in modern dress.
3. **Judgments that reason from the Assembly's intent.** The Article 39(b) decision of
   November 2024 is the current example, because it reopens what the Assembly meant by
   "material resources of the community", and it is a live mains hook.

Recommendation: **four to six items, three in each window, and no more.** Every item must be
one the chapter can *use*, not one it can merely mention. The prompt's exclusion rule stays as
it is: no awards, no appointments, no ceremonial items.

---

## 6. How the chapter should be arranged

Chapter 1 proved that a very large chapter is readable when it is split at a change of
question. Chapter 3 splits the same way, and the split is not cosmetic: **3A is what the
record shows, 3B is what is charged and what answers it.**

### 3A · Who wrote it (about 4,500 words)

| § | Section | Form |
|---|---|---|
| 3.0 | The map, in two pages | ladder of the six stages, from Cabinet Mission to commencement |
| 3.1 | The mandate: 389 seats, then 299 | seat arithmetic, before and after Partition |
| 3.2 | How a member was chosen, and who could vote | flow: voter to provincial assembly to Assembly |
| 3.3 | Who sat in the room | infographic: occupations, education, community, women |
| 3.4 | The committees, and the men who chaired them | tree: 10 committees, chairmen, drafting committee of 7 |
| 3.5 | Eleven sessions, 166 days, three dates | timeline, then a table of sittings per stage |
| 3.6 | How a clause was actually made | flow: Objectives Resolution to Rau's draft to three readings |
| 3.7 | Who was not in the room | plate: the League boycott and what it changed |
| 3.8 | The card: the Assembly at a glance | revision card, Hindi gloss line |

### 3B · What is charged, and what answers it (about 4,500 words)

| § | Section | Form |
|---|---|---|
| 3.9 | The six charges, stated at their strongest | matrix: charge, best form, evidence, verdict |
| 3.10 | Charge by charge, with the record | six short sections, each ending in a verdict |
| 3.11 | The defeated amendments | table of ten, mover and fate; this is the proof of real argument |
| 3.12 | The social revolution charge | cascade: Article 17, Article 15(2), the Directive Principles |
| 3.13 | What the Assembly got wrong | honest ledger: emergency, Article 356, privacy |
| 3.14 | The verdict | the chapter's thesis, in one page, quotable |
| 3.15 | How it is examined | traps, ten prelims items, two mains questions |
| 3.16 | Madhya Pradesh | MP-1 to MP-8, as the prompt specifies |
| 3.17 | Current affairs, if approved | two windows, four to six items |
| 3.18 | The ledger | coverage: shelf, internet, and what is still missing |

**Visuals, minimum ten.** Seat arithmetic (389 to 299), voter to Assembly flow, composition
infographic, committee tree, sessions timeline, drafting flow, absentee plate, six charge
matrix, defeated amendments matrix, social revolution cascade. Every one labelled by kind, per
the standing rule, and every one carrying its explanation inside the frame.

---

## 7. The order of work, and what is decided where

1. Mine the shelf (**done**, `01-corpus.md`).
2. Read the shelf's best 60 passages and mark what is usable and what is wrong.
3. Run **Part A** of the research prompt; check every number against the record it returns.
4. Draft the arrangement into `polity/work/03/02-arrangement.md`, section by section, with the
   fact register attached to each section.
5. Blueprint approval, then write 3A, then 3B, with the cards and figures in the same pass.
6. Build, check, commit. Chapter 1's gate: `build_book` clean, `check_polity` clean, no figure
   without an aria label, no dash in prose.

Four decisions are open, and they are put to you as questions rather than assumed:
the shape of the chapter, the size of the current affairs panel, the order in which the three
research parts run, and what to do about the four encrypted Vision files.

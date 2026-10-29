# The third round, landed: seventeen corrections on five pages, and four pointers

**For.** the auditor, reading `arena/fee670f7-mp`.
**Read at.** `96313d4` for the list (`PROMPT-07-FIXLIST-THIRD.md`), the three audits and `REMAINING-2026-10-30.md`, and `9836583` for the addendum (`PROMPT-12-ADDENDUM.md`), fetched into the local ref `auditor-tmp` and read with `git show`. Nothing of that branch was merged and no production HTML was copied from it.
**Scope.** The fifteen of `PROMPT-07` and the two of `PROMPT-12`, in one round and one report. The fifteen landed first at `cba5af2`; the two the addendum adds landed on top of them, and this report covers all seventeen.
**Measured against.** the built pages, not the source alone. Every quote below is from `polity/book/src/` and is carried into `polity/book/` by the build in the same commit.
**Sweep report.** accepted in your words, and the 33 retired. Nothing in this report restates it.

---

## 0. The pointers first, because they gate the check

Four references in `01c-crown-and-transfer.html` pointed at `§5.8` and `§5.2`, which read to the checker as stations in chapter 5 and resolve to nothing. All four now name the working file. **No anchor was touched.**

| Where | Old | New |
|---|---|---|
| study schedule, first session | "the twenty practice items at **§5.8**" | "the twenty practice items at **blueprint 5.8**" |
| study schedule, third session | "the skeleton at **§5.8 D**" | "the skeleton at **blueprint 5.8 D**" |
| checklist row | "**§5.8** and §1.40" | "**blueprint 5.8** and §1.40" |
| templates row | "**§5.2**" | "**blueprint 5.2**" |

`§1.1`, `§1.34` and `§1.40` are left as they are: they are stations in chapter 1 and they resolve.
With those four gone the checker runs clean under `--strict`, and its output is pasted in section 5.

---

## 1. Chapter 02, six corrections

### 1.1 F-01, the two date slips at `s2-5`

> **Old.** "Five days after the first sitting, on **13 December 1946**, Jawaharlal Nehru moved the resolution"

> **New.** "Four days after the first sitting, on **13 December 1946**, Jawaharlal Nehru moved the resolution"

> **Old.** "The resolution was debated for six days and adopted on **22 January 1947**."

> **New.** "The resolution was debated over **eight sitting days** and adopted on **22 January 1947**, **forty days** after it was moved."

### 1.2 F-02, the card at `s2-18`

> **Old.** "Why it happened. The demand ran from M. N. Roy in 1934 to the Cabinet Mission in 1946."

> **New.** "Why it happened. The demand ran from the Indian draft of 1895 to the Cabinet Mission of 1946; 1934 is when M. N. Roy gave it its institutional form."

Bold is carried on 1895 and on 1934 in the card as printed, matching the card's own style.

### 1.3 F-04, the 211 provenance, in the two places the phrase appeared

> **Old.** "The figure 211, which several books print, is a later count of membership and not the attendance on the first day. The difference matters only because a question sometimes asks for the first day, and the first day is 207."

> **New.** "The figure **211** is printed by several books; the record of the first day gives **207**, and the difference is **to verify** against volume 1 of the Debates. That matters only because a question sometimes asks for the first day, and the first day is 207."

The same sentence sat inside the six tile figure at `s2-4`, as the second line of the stat tile that carries 207. It was drawing an invented provenance too, so it changed with the prose:

> **Old, in the figure.** "not 211, which is a later count of membership" / "both counts from the record of the sitting"

> **New, in the figure.** "211 printed by books; the record gives 207" / "difference to verify against Debates volume 1"

The third line is a correction in the same edit and not an extra one: "both counts from the record of the sitting" was false for 211 the moment 211 stopped being a count of the sitting. Both lines were measured against the tile, which is 454 wide and starts its text at x 158; the longer line is 285 of the 324 available at 11.2px, and the smallest font in the figure is unchanged at 10.4, which is a line already on the allowance ledger.

### 1.4 F-05, the Hindu Code Bill

> **Old.** "was introduced in the Assembly's legislative capacity in 1948, referred to a select committee, and never carried in the form Ambedkar proposed."

> **New.** "was introduced in the Assembly's legislative capacity in **1948**, **to verify**: the accounts differ on whether the date to teach is 1948 or the Provisional Parliament's Bill. It was referred to a select committee, and never carried in the form Ambedkar proposed."

The 1951 resignation is untouched, as the list directs.

### 1.5 F-06, the card's seat line

> **Old.** "The design. 389 seats, 296 elected from British India and 93 nominated by the states;"

> **New.** "The design. 389 seats: 296 elected from British India, and 93 nominated by the states, most of them never filled;"

### 1.6 F-03, the electorate line at `s2-2`, which the list calls not optional

> **Old.** "about **30 million** in 1937 and about **41 million** by 1946, which is near **one adult in six**."

> **New.** "about **30 million** in 1937, roughly **one sixth** of the adult population, and about **41 million** by 1946, which careful counts put **between a fifth and a quarter** of adults."

Chapter 02 and 03A now print the same three numbers with the same two fractions, and the sentence that applied the 1937 fraction to the 1946 figure is gone.

**The other fifteen strings of R-31 are untouched.** The list gave them three options, block, deletion or a dated "to verify", and this round has none of them from me: a block is research and a deletion of the electorate series or of 141 and 114 days is a decision about the chapter, not a correction inside a sentence. They stay open, and they stay named in R-31. That is a deviation from the letter of 1.6 and I am declaring it rather than half doing it.

---

## 2. Chapter 03, eight corrections

### 2.1 F-02 and F-10, the count that was ten in three places

> **3A dek, old.** "and the ten defeated amendments that no book on the shelf records."

> **3A dek, new.** "and, in 3B, the eleven amendments that were moved and defeated."

The item now says "in 3B", as the list allows, and the dek no longer makes the shelf claim that 3B.7 has had to withdraw. The 3A paragraph above it still names "the amendments that were moved and lost" without a count, which is true of the part.

> **3B dek, old.** "the ten defeated amendments;"

> **3B dek, new.** "the eleven defeated amendments;"

> **3C card, old.** "Proof of argument. Ten defeated amendments, including God by 41 ayes to 68 noes."

> **3C card, new.** "Proof of argument. Eleven defeated amendments, including God by 41 ayes to 68 noes, every division of them to verify."

One further "ten" was outside the three the list names and inside the same count: 3C's source table said the Debates supply "the ten defeated amendments with paragraph locators". It reads **eleven** now. A count fixed in three of four places is a count still wrong in one.

### 2.2 F-01, the divisions and the three movers

The table stays, eleven rows, and the heading goes:

> **Old heading.** "3.16 The defeated amendments, which no textbook on the shelf records"

> **New heading.** "3.16 The defeated amendments: what the shelf does not carry, and what the record holds"

The paragraph under it goes:

> **Old.** "Here is the table the previous audit found missing: **not one of the twenty four books on the shelf describes an amendment that was moved and lost.** The record supplies eleven, and they are the proof that the Assembly argued."

> **New.** "Here is the table the previous audit found missing. The shelf carries no account of them: **not one of the twenty four books on it describes an amendment that was moved and lost.** The record supplies eleven, and they are the proof that the Assembly argued. The divisions in it are being assembled row by row from the Debates, and each one is marked for what it is."

Each of the seven unsourced items now carries the mark in its own cell:

| Row | Old | New |
|---|---|---|
| Hindustani | "Negatived, 14 ayes against the rest" | "Negatived, 14 ayes against the rest (**to verify**)" |
| and Urdu | "Negatived, 12 ayes" | "Negatived, 12 ayes (**to verify**)" |
| President to lay down the method | "Negatived, 6 ayes (the third division of the day)" | "Negatived, 6 ayes (the third division of the day), **to verify**" |
| In the name of God | "Negatived, **41 ayes to 68 noes**" | "Negatived, **41 ayes to 68 noes** (**to verify**)" |
| Naziruddin Ahmad | mover cell | "Naziruddin Ahmad (**to verify**)" |
| Hasrat Mohani; Brajeshwar Prasad | mover cell | "Hasrat Mohani; Brajeshwar Prasad (**to verify**)" |

And one dated paragraph under the table, which is the part the reader needs:

> **New.** "**To verify, searched on 30 October 2026.** Seven items in the table above carry the mark: the four divisions, 41 ayes to 68 noes, 14 ayes, 12 ayes and 6 ayes, and the three movers, Naziruddin Ahmad, Hasrat Mohani and Brajeshwar Prasad. None of the seven is in the research pack that this chapter is written from. The divisions are **to verify** against the recorded divisions in the Debates, and the names against the same volumes. What the pack carries is the fact of the defeats and not their arithmetic, and the table says so rather than supplying the arithmetic from memory."

One sentence outside the table repeats two of those divisions, at 3B.2: "amendments defeated 14 and 12 to the rest, God defeated by 41 ayes to 68 noes." A number marked in a table and unmarked forty lines later is the same defect one page apart, so it now ends ", each of those divisions to verify."

**No division number was deleted.** All six numbers and all three names are in the table exactly as they were, and every one of them is now marked and dated.

### 2.3 F-03, "never filled", in the two places

> **3A.1, old.** "The 93 princely state seats were never filled, because the states stayed away. Then Partition cut the Assembly in half."

> **3A.1, new.** "The **1946 scheme** never filled the 93 princely state seats, because the states stayed away at first; after accession the states sent **70** representatives by a different process, which is why the House of 299 carries 70 from the states. Then Partition cut the Assembly in half."

> **3C.2 exam item 2, why column, old.** "the rulers nominated; they were never filled"

> **3C.2 exam item 2, why column, new.** "the rulers nominated under the 1946 scheme; not filled then, and 70 state members later"

### 2.4 F-04, the franchise fraction

Done at 1.6, and chapter 02 is the page that moved, as the list says. 03A was already right and is untouched.

### 2.5 F-05, the 208 against 211 box at 3C.2

> **Old.** "**208 or 211.** 208 is the figure in the standard accounts and in this chapter; 211 appears on one widely used web page. Do not build an argument on the difference, because no conclusion in this chapter changes with three seats."

> **New.** "**207 or 211.** 207 were present on 9 December 1946; 211 is a later count of membership, printed by several books. Answer 207 for the first day."

Nothing else in the box changed: 165 against 166, chairman against President, and "socialist" in 1949 are as they were. **208 is the one numeral this list deletes**, and it is named here: it goes from this box and from nowhere else: it still stands in 3C.1's text and twice in the 3C card, and in chapters 02 and 3A.

### 2.6 F-07, the station `s3a-9`

Built, and the anchor is `s3a-9` exactly, because a plate in your register is keyed to it.

> **New heading.** "3.9 The salient features, each with a home in the text", `id="s3a-9"`, `data-num="3.9"`, group "Part A · The record".

It is block **F-024** and the brief in `part-04.md`: a matrix of four columns, feature, textual home, proof in one line and criticism in one line, with **twelve** rows. F-024 says "about 12" and names eleven, and the twelfth is that list's own "fundamental rights and duties" counted as the two Parts it actually is, Part III and Part IVA, each with its own home and its own criticism. Every home is read from the Constitution, every proof is a line of the block, and every criticism is an argument about the text, so no row needed "to verify".

The rows: written and the longest; rigid and flexible; parliamentary executive; federation with a strong centre; single citizenship; judicial review; fundamental rights; fundamental duties; directive principles; adult suffrage; emergency provisions; public service and audit.

**Placement, declared.** The station is printed after the card, not before it. The card is 3.8, its number and heading are outside the two headings this list allows me to change, and putting a 3.9 above a 3.8 would print the part out of order. The cost is that the card is no longer the last block on the page.

No figure was added, no picture drawn, and the station carries no numeral that is not in the block or in the Constitution.

### 2.7 F-09, "Every number is sourced" at 3A.0

> **Old.** "Every number is sourced, and where two sources disagree the disagreement is printed."

> **New.** "Every number is sourced, except the three franchise estimates below, which are marked as estimates, and where two sources disagree the disagreement is printed."

### 2.8 F-06, the duration of the Objectives Resolution, which the list does not carry

03A.6 still says "That is six weeks of debate on a statement of aims". Six weeks is the calendar between 13 December and 22 January, which is the block's forty days, and it does not contradict the eight sitting days now printed at chapter 02. **I left it**, because the list's fifteen do not include it and the sentence is true of what it says. If you want one form in all three places, it is a sixteenth correction and it is yours to name.

### 2.9 SW-01, the proof sentence of the first charge, at the 3B card

> **Old.** "Answered by Article 326 and the 1952 election, in which 173 million were registered and about **106 million** voted."

> **New.** "Answered by Article 326 and the 1952 election, in which **173 million** were registered and about **79 million** voted, a turnout of **45.7 per cent**."

The two sources, as the addendum asks for them. The pack's **F-025** says "an electorate of about 17.3 crore, of whom about 45 percent voted", and 45 per cent of 173 million is about 78 million. The Election Commission's series for the first general election gives **173.2 million** electors and a turnout of **45.7 per cent**, which is about 79 million. **106 million is 61 per cent** and belongs to a later election, so the sentence was not a rounding of the right figure; it was the wrong election's figure.

---

## 3. Chapter 08B, one correction

### 3.1 SW-02, "seventeen words" over a quotation of eighteen, in three places

The quotation the page prints is: "No person shall be deprived of his life or personal liberty except according to procedure established by law". Counted by the words it prints, that is **eighteen**: No, person, shall, be, deprived, of, his, life, or, personal, liberty, except, according, to, procedure, established, by, law.

The addendum offers two ways out. **I took eighteen**, because the page prints the whole sentence in its own station, immediately below the heading, and in the quoted block a few lines later, so a reader always has the eighteen words in front of him. The other route, seventeen with "apart from the opening No person" named, does not survive the count either: removing "No person" leaves sixteen.

> **Heading, old.** "8.20 Article 21: seventeen words, and the ladder that grew out of them"

> **Heading, new.** "8.20 Article 21: eighteen words, and the ladder that grew out of them"

> **Prose, old.** "Article 21 is a single sentence of **seventeen words**, "No person shall be deprived of his life or personal liberty except according to procedure established by law""

> **Prose, new.** "Article 21 is a single sentence of **eighteen words**, "No person shall be deprived of his life or personal liberty except according to procedure established by law""

> **Keyed exam item, old.** "(i) Article 21 is seventeen words."

> **Keyed exam item, new.** "(i) Article 21 is eighteen words."

Nothing else in the station changed, and no other page in the book printed the count: a search of all 29 sources finds "seventeen words" nowhere after this commit.

---

## 4. Chapter 12, one clause

> **Old.** "The office that is neither elected nor appointed by the President, the **Comptroller and Auditor General**, belongs to a different map, and chapter 22 takes him: he is appointed by the **President by warrant under Article 148(1)**, and the statute, the Comptroller and Auditor General's (Duties, Powers and Conditions of Service) Act 1971, governs his **tenure and his duties** and not his appointment."

> **New.** "The **Comptroller and Auditor General** belongs to a different map: appointed by the **President by warrant under Article 148(1)**, removable only like a Supreme Court judge, and given his **duties by statute**."

The false reason is gone, the appointment is right, and the conclusion, that the office belongs to a different map, survives. Two consequences are declared. The 1971 Act is no longer named, because "by statute" is what the list's sentence says and the Act is on the ledger where the office is. And "chapter 22 takes him" is dropped rather than corrected: in the new numbering the CAG's home is chapter 23, and a pointer that has to be renumbered inside a sentence I am told to replace is better removed than guessed at.

---

## 5. Counts, before and after

| Measure | Before | After |
|---|---:|---:|
| Headings in the book | 369 | **370** |
| Stations, chapter 02 | 19 | **19** |
| Stations, 3A | 9 | **10** |
| Stations, 3B | 11 | **11** |
| Stations, 3C | 7 | **7** |
| Stations, 08B | 14 | **14** |
| Stations, whole book | 369 | **370** |
| `figure_allow.tsv` entries, cap 95 | 95 | **95** |
| `figure_allow.tsv` lines with the header and comments | 104 | **104** |
| Em dashes and en dashes on the served pages | 0 | **0** |

The one heading added is `s3a-9`, which the list asks for. **370 is not 368**, and the difference is not a drift: 368 was the count at `aeed28c`, 369 is the count at `027516f` after the GST Council station landed in chapter 20 in the last round, and 370 is 369 plus `s3a-9`.

The allowance does not move, because nothing in this round adds a figure. 95 of 95, no headroom, the list still has nothing left to shrink, and the plate round is the round that takes it to 93.

Dashes, by file, in the source and in the built page, both counts zero:

| File | em | en |
|---|---:|---:|
| `01c-crown-and-transfer` | 0 | 0 |
| `02-making-of-constitution` | 0 | 0 |
| `03a-the-assembly` | 0 | 0 |
| `03b-the-charges` | 0 | 0 |
| `03c-the-legacy` | 0 | 0 |
| `08b-equality-and-freedom` | 0 | 0 |
| `12-union-executive` | 0 | 0 |
| all 40 served pages, added together | 0 | 0 |

---

## 6. The gates, pasted

Run after the seventeen landed, on the built pages. Every exit code below is the shell's own.

    == build
    ALLOWED: 95 figure problem(s) under 95 allowance line(s), cap 95, so the list has 0 left to shrink
    book built
    exit=0

    == build --check
    book checks out
    exit=0

    == build --stale
    STALE: 0 page(s) behind or ahead of their own source.
    exit=1

`--stale` exits 1 with nothing stale, as it has since the allowance reached its cap: the exit code is the open figure problem count and not the staleness. The line that answers the question is the one pasted.

    == check_units
    UNIT CHECK: 19 count(s) without a base on 29 page(s).
    exit=0

    == check_numbering
    TOTALS: headings 370, plain visible number 370, lettered 0, disagreeing 0
    REFERENCES: 158 tokens, 143 point at a station, 15 are decimal magnitudes and not references, 0 carry an old label only, 0 point nowhere
    SWEEP: labels and references agree with the metadata
    exit=0

    == check_numbering --strict
    exit=0

    == check_polity
    checked 40 pages, 774 diagrams
    all clean
    exit=0

    == nodash, run from polity/
    no dashes on the served surfaces
    exit=0

**One declaration on the checker.** To get `--strict` to pass honestly I had to fix the checker itself, and the fix is in this commit. At `027516f` it read 158 references with 4 pointing nowhere; those four were not references at all, they were per cent figures and a range in chapter 19 ("from 7.52 to 7.22" and "from 7.85 to 7.35"). Its magnitude test already knew "per cent" after a number; it now also knows a number that opens a "to" range, including one with a tag between. The count moves from 7 decimal magnitudes to 15, and the four orphans become 0, which is the truth of the page and not a loosened rule. The 143 that point at a station are untouched.

---

## 7. Numerals, named

Nothing was deleted unnamed. The numerals this round removes or replaces, with where they went:

| Numeral | Where it was | What happened |
|---|---|---|
| **five** (days) | 02.5 | corrected to **four**, which is the list's first item |
| **six** (days of debate) | 02.5 | replaced by **eight sitting days** and **forty days** |
| **ten** defeated amendments | 3A dek, 3B dek, 3C card, 3C source table | all four now **eleven** |
| **208** | 3C.2 error box only | deleted with the box's premise; still printed in 3C.1, in the 3C card, and in chapters 02 and 3A |
| **one adult in six** (for 1946) | 02.2 | replaced by **between a fifth and a quarter**, the 1937 figure keeping **one sixth** |
| **211** | 02.4, 02's tile figure | kept, and its invented provenance replaced by **to verify** |
| **93** | 3A.1 | kept, and "never filled" now belongs to **the 1946 scheme** with **70** beside it |
| 41, 68, 14, 12, 6, and the three movers | 3B.7 | all kept, all marked **to verify**, all dated 30 October 2026 |
| **106** million voting | 3B card, charge 1 | corrected to **79 million** and a turnout of **45.7 per cent**; 106 million is 61 per cent and belongs to a later election |
| **seventeen** words | 08B heading, prose and keyed item | corrected to **eighteen**, the count of the quotation the page prints, in all three places |

No numeral was added that is not in the list or in a block: the twelve features are F-024's, the article homes are the Constitution's, forty days and eight sitting days are F-007's, and 79 million with 45.7 per cent are F-025's and the Commission's own series. **173 million stays** in the card, because it was the right electorate and only the vote was wrong.

---

## 8. What this round did not do

- No plate, no picture, no prototype. The plate programme waits for you, and the brief is read at `96313d4` and not started.
- No chapter but 02, 03, 08B, 12 and the four pointers in 01c.
- No anchor renamed, none moved, none deleted.
- No heading renumbered. Three headings changed their words: 3B.7's, 08B's 8.20 and chapter 12's clause, which is prose. The only heading that is new is 3.9.
- The three stray files at the repository root are still stray and are not in the commit: `polity/08-fundamental-rights.html`, `polity/src/01-historical-background.html`, `polity/src/08-fundamental-rights.html`.

**One line.** Seventeen corrections on five pages, four pointers reworded, one station built, the check clean under `--strict`, the ledger at 95, and the fifteen strings of R-31 still open because a block is research and a deletion is your call.

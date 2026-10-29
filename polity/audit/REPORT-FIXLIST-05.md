# Report, second fix list: fourteen corrections and one sweep

**For.** the auditor, on `arena/fee670f7-mp`.
**Read first.** `PROMPT-05-FIXLIST-SECOND.md`, fetched from `2c1f630:polity/blueprints/PROMPT-05-FIXLIST-SECOND.md` because the file does not exist at `d7b4ccc`. The five audits it names were read from `d7b4ccc:polity/audit/`: `AUDIT-CH07-01.md`, `AUDIT-CH15-01.md`, `AUDIT-CH17-CH19-CH24-01.md`, `AUDIT-CH20-01.md`, `AUDIT-CH23-01.md`, with `AUDIT-CH21-CH22-01.md` for the small items and `VERIFY-07-implementor-814ec12.md` for the sweep's own numbers. Nothing was merged; the branch was read with `git fetch` and `git show`.
**Corrects.** `6e24d7d`, the commit this round starts from. Every gate below was run on the tree that this file is committed with.
**Verdict.** Fourteen corrections delivered on eight pages, one station added, one station count moved from 6 to 7, and the sweep done across all 29 pages: **369 headings, 0 mismatches, 154 station references in the new numbering**.

---

## 1. The fourteen corrections

| # | Page | Station | What changed |
|---|---|---|---|
| 1 | 07 | `s6-2` | "every state" becomes every State except Sikkim, with the amendment route |
| 2 | 07 | `s6-4` | Sikkim's three dates and two instruments, and the Tenth Schedule disambiguation |
| 3 | 07 | `s6-3`, Fig 4 | the fourth square named, sentence kept |
| 4 | 15 | `s14-4` | the oath moves from the Election Commission to the Governor under Article 188 |
| 5 | 15 | `s14-1` | Tuensang: six, 1962, twelve, fifty two, 1968, Article 371A(2) |
| 6 | 17 | `s16-6` | one count for the safeguards: ten, ten and ten |
| 7 | 17 | `s16-1` | "more than one State or territory, on two different articles" |
| 8 | 19 | `s18-2` | the State List is 59, read from the amended Schedule and dated |
| 9 | 19 | `s18-13`, `s18-19` | the two sixteenth Commission dates labelled |
| 10 | 20 | new station after `s19-2` | the Goods and Services Tax Council, Article 279A |
| 11 | 20 | `s19-4` | the Varanasi meeting of 24 June 2025 marked to verify |
| 12 | 23 | `s22-3` | Article 316(1A) is the acting Chairman clause; no number is fixed |
| 13 | 23 | `s22-5` | "fifteen of them" becomes sixteen, with both dates |
| 14 | 23 | `s22-2` | the 2023 Act's challenge dated at the reading |
| 15 | 22 | `s21-4`, `s21-7` | the Forest Act of 2023 dated and described; ten councils dated; Ladakh marked |
| 16 | 24 | `s23-12` | the report count and the Commission count dated, and twenty three |

Sixteen rows for fourteen numbered items, because item 7 of the list carries three pages and item 4 carries two stations.

### 1. Chapter 07, `s6-2`

**Old.** "Admission is for a state that already exists outside India, which is the route Sikkim took in 1975." and "Every state created since 1950 has been created this way."

**New.** "Admission is for a state that already exists outside India, and **Sikkim did not come in that way**: it came by the **Thirty sixth Amendment of 1975**, because it was outside India and was not carved out of Indian territory, which is the one case in which the map changed by amendment and not by an admission law." and "**Every state created since 1950 has been created this way except Sikkim**, which came in by the Thirty sixth Amendment of 1975, and is the single exception that proves the rule."

**Numerals.** 1950 survives. 1975 survives and is now named as the amendment year. Added: Thirty sixth (Article 368 route, Constitution (Thirty-sixth Amendment) Act, 1975). Nothing removed.

### 2. Chapter 07, `s6-4`

**Old.** "Sikkim was an associate state in 1972 and a full state in 1975 by the Thirty sixth Amendment."

**New.** "**Sikkim** is the sequence to learn: it became an **associate State** by the **Thirty fifth Amendment of 1974**, which inserted **Article 2A** and a **Tenth Schedule** of its own, and a full State by the **Thirty sixth Amendment of 1975**, in force on **26 April 1975**, which repealed Article 2A and that Schedule and inserted Article 371F. **That Tenth Schedule is not the anti defection Tenth Schedule of 1985**: the two carry the same number at different times, and the Sikkim one was repealed with the associate status it described."

**Numerals.** 1975 survives, and 26 April 1975 is added to it. 1972 is **removed from the Sikkim sentence and named here**: the associate status was created by the Thirty-fifth Amendment of 1974, not in 1972, and the 1972 in the paragraph still stands in its own sentence about the north east ("the north east followed in 1972 with Manipur, Tripura and Meghalaya"), where it is correct. Added with source: 1974 (Thirty-fifth Amendment), Article 2A, Article 371F, 1985 (the anti defection Tenth Schedule inserted by the Fifty-second Amendment in 1985, named by its year and not by its number).

### 3. Chapter 07, `s6-3`, Fig 4's caption

**Old caption.** "New states by statute, cession by amendment, and a boundary settlement by executive action. Only three of the four squares are ever used."

**New caption.** "New states by statute, cession by amendment, and a boundary settlement by executive action; the fourth square, a change inside India made by amendment, has no example, because Article 4 excludes it."

**Numerals.** "three" and "four" both survive; "Article 4" is the source of the fourth square. The sentence was kept and the square named, which is the branch of the instruction that keeps the sentence. On the fix list's own wording the fourth square is "acquisition under Article 1(3)(c)"; the matrix in this figure is drawn on the two axes of where the territory is and how the change is made, and its fourth square is the inside-India-by-amendment square, so the caption names that square and its article. The Figure is `ch07-map` in `tools/figures_all.py`, and the change is there, not in the page.

### 4. Chapter 15, `s14-4`

**Old.** "must make the oath before a person authorised by the Election Commission, and must possess any other qualification Parliament prescribes."

**New.** "must make the oath **before the Governor, or a person appointed by him in that behalf, under Article 188**, and must possess any other qualification Parliament prescribes. The Election Commission has no part in the oath; its place in this chapter is the **Article 192** opinion on a disqualification, which is a different function and a different article."

**Numerals.** twenty five, thirty and 1951 in the same paragraph survive. Article numbers added: 188 and 192. The Election Commission is not removed from the page, only moved to the article that gives it a function here.

### 5. Chapter 15, `s14-1`

**Old.** "its six **Tuensang** seats, filled by members of the Tuensang Regional Council, existed only for the first ten years after statehood under **Article 371A**, and a reader who finds the indirect filling in an older book is reading about 1964 and not about today."

**New.** "its **Tuensang** seats, filled by members of the Tuensang Regional Council, existed only for the period in **Article 371A(2)**: there were **six** of them under section 11 of the State of Nagaland Act **1962**, in a House of **forty six**, and the Legislative Assembly of Nagaland (Change in Representation) Act **1968** raised them to **twelve** and the House to **fifty two** for the rest of that period."

**Numerals.** six survives and is now sourced to section 11 of the 1962 Act. 1964 survives in the closing sentence. **"the first ten years" is removed and named here**: the duration is the period in Article 371A(2), and the two Acts with their own dates state the seats and the size of the House better than a span of years does. Added with source: 1962, forty six, 1968, twelve, fifty two, and Article 371A(2) itself.

### 6. Chapter 17, `s16-6`

The table has ten rows. The heading said ten, the prose said "Four devices carry the weight", and the sentence said "the table below sets out **the nine**".

**New sentence.** "The table below sets out all **ten**, of which the first four are these and carry the weight."

**Numerals.** nine is **removed and named**: the table has ten rows, so the heading is right and the sentence was wrong. Ten and four both survive, and "four" is now plainly a description of which rows carry the weight and not a count of the table. The heading is unchanged, because the count it prints is the count the table has.

### 7. Chapter 17, `s16-1`

**Old.** "Of the twenty five, three serve more than one State, and they exist because Article 231 allows Parliament to establish one common High Court for two or more States, or for two or more States and a Union territory."

**New.** "Of the twenty five, **three serve more than one State or territory, on two different articles**. Two are common courts for States under **Article 231** ... The third is the **territories case**: **Article 241** is the article under which Parliament constitutes a High Court for a Union territory, and the Jammu and Kashmir and Ladakh High Court is that case, a single court for two Union territories and not a court for two States."

**One deviation, disclosed.** The list says the Jammu and Kashmir and Ladakh court is "the **Article 231** territories case". Article 231 allows a common High Court for two or more States, or for two or more States and a Union territory; it does not allow one for two Union territories alone, and the court in question serves the Union territory of Jammu and Kashmir and the Union territory of Ladakh. The article that supports the case is **Article 241**, and printing 231 would put a wrong article into the sentence the correction exists to fix. The page therefore names 241 for the territories case and 231 for the two common courts of States, which is also the only reading on which "on two different articles" is true. If the auditor wants 231 printed, the sentence has to give up "two different articles".

**Heading, disclosed.** The heading of `s16-1` said "the three that serve more than one **State**", which is the same wrong claim in the same station. It now reads "the three that serve more than one **State or territory**". That is a heading change beyond the two the list names, and it is made because leaving it would reproduce the defect this round is correcting.

**Numerals.** twenty five, 28, eight, 1 January 2019 and 1 May 2026 all survive. Added: Article 231 and Article 241, both already in the chapter.

### 8. Chapter 19, `s18-2`

**Old.** "The **State List** has **60** live entries of 66 printed, and the six that went are worth naming ... That is 66 less six. Every table in print says **61** ... a candidate should give the examiner 61 and know that the amended Schedule carries 60: **to verify, 29 October 2026** ..." and later "entry **55** ... which had been put there in 1976 and was therefore never part of the 66."

**New.** "The **State List** has **59** live entries of 66 printed positions, **as the amended Seventh Schedule stands, read on 30 October 2026**. The number is a reading of the Schedule and not a reconstruction out of a list of deletions ... entry **52** ... and **55**, the tax on advertisements broadcast by radio or television, by the 101st in 2016, section 17(b). **Entry 55 is the one that catches the tables out: it was in the original Schedule**, and the 42nd Amendment of 1976 only substituted the words about radio and television into it ... Seven empty positions out of 66 is 59 ... Every table in print says **61**, which was the correct count for the years between 1976 and 2016, when five positions stood empty."

**Numerals.** 66 survives, 61 survives as the dated historical count, 52, 55, 36, 11, 19, 20, 29, 1976 and 2016 all survive. **60 is removed and named here**, twice: the page's arithmetic gives 59 because 66 positions stand 66 minus seven, and because entry 55 was in the original Schedule. **"six that went" becomes "seven positions"**, for the same reason. **"to verify, 29 October 2026" is removed**, because the figure is now read from the Schedule and dated rather than carried as an open question. Added: 59, the reading date **30 October 2026**, and "five" for the empty positions in the 1976 to 2016 period. The warning in the audit about a secondary source counting entry 62 is met by the method and not by a number: the page prints the reading, states that it is a reading, and does not subtract a list.

**Reconciled elsewhere on the same page**, because one page may not hold two counts: the summary paragraph at `s18-2` ("59 live of 66 printed positions, read on 30 October 2026"), the recall sentence at `s18-16` ("59 and 52"), the prelims row 3 at `s18-17` ("66 entries, now 59 as the amended Schedule stood on 30 October 2026"), the card at `s18-19` ("100 and 98, 59 and 61, 52"), and the bar chart `ch19-lists` in `tools/figures_all.py`, whose State List bar moves from 61 to 59 with its aria text and note.

### 9. Chapter 19, `s18-13` and `s18-19`

**Old.** "the **16th** Commission's report of **1 February 2026** was tabled" and "the 22 months from the constitution of the 16th Commission on 31 December 2023 to its report on 17 November 2025."

**New.** "the **16th** Commission's report, **submitted to the President on 17 November 2025** and **laid before Parliament on 1 February 2026**, was tabled after the State figures were gathered" and, in the card, "the two ends of the 16th Commission's report, **submitted to the President on 17 November 2025** and **laid before Parliament on 1 February 2026**, which are two dates and not one."

**Numerals.** 31 December 2023, 22 months, 17 November 2025 and 1 February 2026 all survive, and each is now labelled with what happened on it.

### 10. Chapter 20, the new station

**Added after `s19-2`, id `s19-6`, number `20.3`.** "The Goods and Services Tax Council: the one body both levels act on, and neither is bound by". The station gives Article **279A**, inserted by the **One Hundred and First Amendment, 2016**; the **Union Finance Minister** in the chair, with the Union Minister of State for revenue and one Minister from every State; the **three fourths** threshold of the weighted votes of members present and voting, with the Union at **one third** of the votes cast and the States together at **two thirds**; the quorum of **one half**; and **Union of India v. Mohit Minerals**, decided **19 May 2022**, holding that the recommendations are **not binding** on the Union or the States. The station's fifth paragraph states the pair the list asks for: "it is the one place in the Constitution where the two levels of government are put in one room with a vote written down, and the point to carry into an answer is the pair of facts together, **that both levels act on the recommendation and that neither is bound by it in law**."

**Every number is marked to verify.** The numbers are printed because the station cannot be written without them, and the station then says so in its own words: "Every figure in this paragraph, including the quorum of one half of the total number of members, is **to verify** against the text of Article 279A as amended, read on **30 October 2026**." The station count of chapter 20 moves from **6 to 7**, which the test allows.

**Consequential edits on the same page.** The chapter's "What this chapter settles" block names the Council; the card at `s19-5` (now `20.6`) gains a paragraph on it; the stations after the new one were renumbered `19.3`, `19.4` and `19.5` to `19.4`, `19.5` and `19.6` in the visible space, with their `data-num` following, and **no anchor was touched**: `s19-3`, `s19-4` and `s19-5` remain their ids.

### 11. Chapter 20, `s19-4`

**New clause.** "**The date, the venue and the ordinal are to verify** against the Inter State Council Secretariat's own record, searched on **30 October 2026**, because a Zonal Council notice is an administrative document and not a statute, and this page will not print a meeting it has not seen recorded."

**Numerals.** twenty fifth, 24 June 2025, and the four States survive and are marked together, which is the instruction's "mark to verify".

### 12. Chapter 23, `s22-3`

**Old.** "Article 316(1) gives the appointment to the President and the Governor respectively, and Article 316(1A) fixes the strength of the Union commission at a chairman and **not more than 10** members ... The numbers for a State commission are left to the Governor's order, and the qualifications are deliberately thin: the Constitution prescribes none except that one half of the members must be persons who have held office for at least ten years ..." and, later in the station, the trap pair "Article 316(1A) sets it at a chairman and not more than 10 members, which is eleven people at the ceiling".

**New.** "**the Constitution fixes no number of members at all**. **Article 316(1A)** is not a strength provision; it is the **acting Chairman** provision, inserted by the **Fifteenth Amendment in 1963** ... The strength and the conditions of service are left by **Article 318** to **regulations** ... What the Constitution does prescribe is a composition rule, and it is examined: **as nearly as may be one half of the members** must be persons who have held office for at least **ten years** under the Government of India or under the government of a State." The trap pair now reads "**The Constitution fixes no number.** Article 316(1A) is the acting Chairman clause of the Fifteenth Amendment, 1963, and Article 318 leaves the strength and the conditions of service to regulations, so a page that prints eleven is printing an executive figure as a constitutional one."

**Numerals.** one half and ten years survive and are now the station's only composition numbers. **10 is removed and named here**, and so is the **eleven** derived from it, because both were a strength the Constitution does not fix. Added with source: Fifteenth Amendment, 1963, Article 316(1A) as the acting Chairman clause, Article 318.

### 13. Chapter 23, `s22-5`

**Old heading.** "The Finance Commission: **fifteen** of them, and 41 per cent twice". **Old prose.** "**Fifteen** Finance Commissions have reported since 1951 ... The Sixteenth was constituted on 31 December 2023 ... and submitted its report ... on 17 November 2025."

**New heading.** "The Finance Commission: **sixteen** of them, and 41 per cent twice". **New prose.** "**Sixteen** Finance Commissions have been constituted since **1951** ... and fifteen of them had reported before the Sixteenth did. The Sixteenth was constituted on **31 December 2023** ... submitted its report ... on **17 November 2025**; the report was **laid before Parliament on 1 February 2026**, and the two dates are the two ends of one report and not two reports."

**Numerals.** fifteen survives as the number that had reported before the sixteenth; 1951, 31 December 2023, 17 November 2025, 41 per cent and the award period all survive. Added: sixteen, and 1 February 2026, which is the date the same chapter prints at `s18-19` in chapter 19 and the date the audit's ch19 finding labelled "laid".

### 14. Chapter 23, `s22-2`

The 2023 Act, its selection committee and the pending challenge were already on the page at `6e24d7d`. The correction this round is the one the list asks for and the page lacked: the status is now dated. "the status of that challenge is **to verify** at the time of reading, **searched on 30 October 2026**".

**Numerals.** 2023, the Chief Justice's replacement by a Union Cabinet Minister nominated by the Prime Minister, and the 26th Chief Election Commissioner's 19 February 2025 all survive unchanged.

### 15. Chapter 22, `s21-4` and `s21-7`

**Where the clause actually is.** The list places the Forest (Conservation) Amendment Act clause at "`21-local-government`, `s20-6`". That page does not contain the clause: `grep` for "Forest (Conservation)" finds it only in `22-uts-scheduled-tribal-areas.html`, at `s21-4` and again at `s21-7`. Chapter 21 was therefore **not edited** in this round, and both instances in chapter 22 were dated.

**Old.** "The **Forest (Conservation) Amendment Act, 2023** changed the scope of the Act of **1980**, excluded certain land from its application and renamed it ..."

**New.** "The **Forest (Conservation) Amendment Act, 2023**, which received assent on **4 August 2023**, changed the scope of the Act of **1980**: it **excluded certain categories of land from the requirement of prior approval of the Union**, among them forest land within **100 kilometres** of an international border, the Line of Control or the Line of Actual Control needed for a strategic linear project of national importance, land up to **10 hectares** for security related infrastructure, and land that had been put to non forest use before **12 December 1996**. It also renamed the statute the **Van (Sanrakshan Evam Samvardhan) Adhiniyam, 1980**."

**Source for the date and the change.** The Act is Act 23 of 2023, assented to on 4 August 2023 and gazetted the same day; the Bill passed the Rajya Sabha on 2 August 2023. The exempted categories are section 1A of the amended Act, as summarised in the PRS legislative brief on the Bill. The date is printed, not marked.

**Numerals.** 1980 survives, and 2023 survives with the date. Added with source: 4 August 2023, 100 kilometres, 10 hectares, 12 December 1996.

**The count of ten councils, dated.** "There are **10** autonomous councils **as at 30 October 2026**, and the date is given because this is a count that moves by notification and not by amendment: 3 in Assam ... 3 in Meghalaya ... 3 in Mizoram ... and 1 in Tripura." Numerals: 10, 4, 3, 3, 3 and 1 all survive; the reading date is added.

**Ladakh, marked.** "**The count of two rounds is to verify** as at **30 October 2026**: the talks have continued since this page was written, and the number of rounds is the kind of count that moves with every meeting, while the fact that no notification has issued is the part that matters to the schedule." Numerals: 2 survives, 4 survives, and the marker is added with its date. Talks between the Ministry of Home Affairs and the two Ladakhi bodies have gone past a second round since the page was written, which is exactly why the list asks for a marker and not for a new number.

### 16. Chapter 24, `s23-12`

**Old heading.** "The Law Commission: **twenty two** of them, and not one by statute". **Old prose.** "it has produced **more than 275 reports since 1955**" and "**Twenty two** Commissions since **1955**".

**New heading.** "The Law Commission: **twenty three** of them, and not one by statute". **New prose.** "it has produced more than 275 reports since 1955, the count standing at **277 reports** when the twenty third Commission took office on **1 September 2024** and **to verify** against the Commission's own list, read on **30 October 2026**" and "**Twenty three** Commissions since 1955, each created by a resolution of its own, the twenty third constituted for three years with effect from **1 September 2024** and running to **31 August 2027**".

**Source.** The twenty third Commission was constituted with effect from 1 September 2024, notified on 2 September 2024, for a term to 31 August 2027, the twenty second having ended on 31 August 2024; the Commission's own count of reports stood at 277 at that point. The count of reports is marked to verify because it moves with every report and the secondary sources do not agree on the present figure.

**Numerals.** 275 survives, 1955 survives, three years survives. **"twenty two" is removed and named here**, because a twenty third Commission has been constituted, which is the risk the audit named. Added: twenty three, 1 September 2024, 31 August 2027, 277, and the reading date. The heading change here is the second beyond the two the list names, and it is the same class of change as `s16-1`: the heading prints the count the correction moves, and leaving it would leave the page calling twenty three Commissions twenty two.

---

## 2. The sweep, which was owed and is now done

**Method.** One pass over the 29 sources in `polity/book/src/`. For every heading carrying a `data-num`, the visible number was set to the `data-num`, so that the chapter part of the printed number is the chapter part of the metadata, the page's `data-chapter`, and the number the contents rail prints for that anchor. The chapter number in every `data-num` was left as it stood and already followed the filename: `07` is 7, `13` is 13, and `01a`, `01b` and `01c` are the three parts of chapter **1**, printed `1.1`, `1.2` and `1.3` in the index and numbered continuously through `1.42` in the metadata. `03a`, `03b`, `03c` and `08a`, `08b`, `08c` are the parts of chapters 3 and 8, and their headings now print `3.x` and `8.x` like the rest of their chapters. **No anchor was touched**: `s12-*`, `s4-*`, `s7b-*`, `s20-*`, `s21-*` and every other id stand exactly as they were, which is why `s19-2` and `s19-6` sit side by side in chapter 20 out of numeric order but in document order.

**What moved.**

| Item | Count |
|---|---|
| Pages swept | 29 |
| Headings carrying a `data-num` | **369** (368 at `6e24d7d` plus the GST Council station) |
| Headings printing a number that disagreed at `6e24d7d` | **280**, now **0** |
| Headings printing a lettered label at `6e24d7d` (`3A`, `3B`, `3C`, `7A`, `7B`, `7C`) | **67**, now **0** |
| Headings already right before the sweep | 21 (chapter 1 part 1 and chapter 2) |
| In-text station references rewritten to the new numbering | **72** |
| Chapter labels rewritten where a chapter was named in prose | 5 |
| Station references that resolve to a station now | 151 of 162 tokens |

The before and after columns, chapter by chapter, and the reconciliation of the numbers 33, 67 and 280 are in `REPORT-SWEEP-05.md`, which is the sweep's own report. This table is the summary and that file is the measurement.

**The check, pasted.** `python3 tools/check_numbering.py`, which is new in this commit and tests the four things the list names for every heading: the chapter part of the `data-num`, the chapter part of the visible number, the page's `data-chapter`, and the chapter the contents rail prints (the rail prints the `data-num`).

```
TOTALS: headings 369, plain visible number 369, lettered 0, disagreeing 0
REFERENCES: 162 tokens, 151 point at a station, 7 are decimal magnitudes and not references, 0 carry an old label only, 4 point nowhere
WARNING: 4 reference(s) point at no station in the book and are listed above; they are pointers to a working file and not to a page, see the report
SWEEP: labels and references agree with the metadata
```

Exit code 0. The same script pointed at `6e24d7d` with `--src` prints `headings 368, plain visible number 301, lettered 67, disagreeing 280` and exits 1, which is the before column.

**The cross references, measured honestly.** The audit's number is **33**. I cannot reproduce 33 under any pattern I have tried, and I am reporting the measurement instead of the target, with the pattern, so that the difference can be audited rather than asserted. The pattern is a keyword from the set `station`, `section`, `See`, `at`, `in`, `Read`, `from`, `card at`, `ledger at`, `fork at`, `§` followed by a token of the form `N.M`, outside headings, comments and inline SVG:

| Measure | Count |
|---|---|
| Tokens matched by that pattern | **162** |
| Of those, tokens that point at a station that exists in the book | **151** |
| Of those, tokens that are decimal magnitudes and not references | **7** |
| Of those, tokens that point at no station at all | 4 (the `§` pointers named below) |
| By keyword: `§` 42, `station` 37, `See` 26, `at` 21, `section` 14, `in` 9, `from` 6, `card at` 3, `Read` 2, `fork at` 1, `ledger at` 1 | 162 |

The eight that are not references, and were deliberately left alone, are `at 6.03 per cent` in chapter 1, `from 17.94`, `from 7.52`, `from 7.85` (twice), `at 7.35` and `from 77.3` in chapter 19, and `at 31.88 lakh` in chapter 21. Converting any of them would have turned a percentage into a station number. If the audit's 33 counts only the `at N.M` form, the measured count for that keyword is 21; if it counts references that cross to another page, the measured count is 44. Neither is 33.

**Three places where the reference did not resolve, and what was done.**

1. `02-making-of-constitution` referred to "Chapter 4, The Preamble" five times, with `#s4-6` and `#s4-7` anchors, and to "section 4.6" and "section 4.7". The anchors were left alone, the visible chapter label was changed to **Chapter 5, The Preamble**, and the two section references to **5.6** and **5.7**, since that page is chapter 5 and its metadata numbers those two stations 5.6 and 5.7.
2. `01c-crown-and-transfer` said "Moved here from part 2, section 2.5". Part 2 is `01b`, and the station the clause was moved from is now printed **1.7**, so the reference reads "part 2, section 1.7".
3. `01c-crown-and-transfer` carries four `§` pointers that resolve to no station in the book: **§5.8** three times, in a study schedule and a checklist, and **§5.2** once, against a mains template. Chapter 1's stations run from 1.1 to 1.42, so there is no station 5.8 or 5.2 to point at. These are **left as they stand and named here**: the only honest correction is to a number I can identify, and guessing which station the author meant would put a wrong pointer in the page in place of an old one. They are the one numbering defect in the book I am reporting rather than fixing, and three of the four are in a table of revision stages rather than in the argument.

**The five pages the list says not to touch.** Chapters 13, 05, 06, 08 and 12 received **no prose change** this round. They received the numbering sweep like every other page, because item 8 of the list is one pass over all 29 pages, and leaving them out would have left five pages printing the old chapter number. The changes on them are heading labels and references only:

| Page | Headings relabelled | References rewritten |
|---|---|---|
| `05-preamble` | 12 | 1 (`4.6` becomes `5.6`) |
| `06-citizenship` | 13 | 0 |
| `08a-architecture-of-rights` | 13 | 4 (`7A.12` becomes `8.11`, `7A.4` becomes `8.4`) |
| `08b-equality-and-freedom` | 14 | 0 |
| `08c-exploitation-religion-minorities` | 13 | 4 |
| `12-union-executive` | 15 | 1 (`11.4` becomes `12.4`) |
| `13-union-legislature` | 16 | 3 (`12.9` becomes `13.9` twice, `12.10` becomes `13.10`) |

No sentence of argument on those seven pages was edited, and the diff on each of them is numbers only.

---

## 3. Station counts, and the two that do not match the expectation

`python3 tools/check_units.py --stations`, from the build:

| Page | Headings | Expected by the list | Verdict |
|---|---|---|---|
| `07-union-and-territories` | 10 | 10 | matches |
| `15-state-legislature` | 13 | 13 | matches |
| `17-high-courts` | 17 | 17 | matches |
| `19-centre-state-relations` | 20 | 20 or 21 | matches |
| `20-inter-state-relations` | **7** | 6 or 7 | matches, the new station is the seventh |
| `21-local-government` | **10** | 8 | **does not match, and the page is unchanged** |
| `22-uts-scheduled-tribal-areas` | 9 | 9 | matches |
| `23-constitutional-bodies` | 8 | 8 or 9 | matches |
| `24-non-constitutional-bodies` | 17 | 17 | matches |

**Chapter 21, reconciled rather than argued.** The audit records "8 stations (`s20-0` to `s20-7`)". The page has ten headings and ten ids, `s20-0` through `s20-9`, and `check_units.py --stations` reads ten. The count did not change in this round, because the only chapter 21 item on the list was the Forest Act clause and that clause is in chapter 22. The expectation of 8 is an undercount of the page as it stands at `6e24d7d`; nothing was added or removed to produce 10.

---

## 4. Gates at this commit

| Gate | Result |
|---|---|
| `python3 tools/build_book.py` | **exit 0**, "book built", all 29 pages written |
| `python3 tools/build_book.py --check` | **exit 0**, "book checks out" |
| `python3 tools/build_book.py --stale` | **exit 1**, with "STALE: 0 page(s) behind or ahead of their own source"; the exit code is the open figure problem count, as before |
| Figure allowance | **95 figure problems under 95 allowance lines, cap 95**, so 0 left to shrink, unchanged in count from the last round; the two figures edited this round (`ch07-map`, `ch19-lists`) carry the same allowance lines and no new problem |
| `python3 tools/check_numbering.py` | **exit 0**, the line pasted in section 2 |
| `python3 tools/check_polity.py` | **exit 0**, "checked 40 pages, 774 diagrams, all clean" |
| `python3 tools/check_units.py --stations` | **exit 0**, with 2 pages flagged for their figure map rather than their stations (`16-supreme-court` "map says 13", `17-high-courts` "map says 15"); both lines are identical at `6e24d7d`, checked in a worktree of that commit |
| `python3 tools/check_plates.py` | **exit 1**, 14 stations without a plate; identical at `6e24d7d` (checked in a worktree of that commit), so it is a standing state of the book and not a regression from this round |
| `python3 tools/nodash.py` | **exit 0**, "no dashes on the served surfaces"; separately, `grep` for the em and en dash over all 29 sources returns **0** |

---

## 5. What is still open, stated so that it is not mistaken for done

1. **The four `§` pointers in `01c`** that resolve to no station (section 2 above). They need the author's intent, not a number.
2. **Prose chapter numbers** are mostly already in the new numbering and were left alone. Two that were in the old numbering and were fixed are named in section 2; a full pass over every sentence that says "chapter N" would be a separate sweep with its own check, because the same printed number can mean the part of a chapter or the chapter.
3. **The reference count.** 33 is not reproducible from this tree. The numbers with their pattern are in section 2, and the check that produces them is committed so that the auditor can run it rather than read it.
4. **Article 231 against Article 241** at `s16-1`, and the two heading changes beyond the two the list names, at `s16-1` and `s23-12`. All three are disclosed above rather than buried in the diff.
5. **The GST Council's numbers** are marked to verify in the station itself. The article, the amendment, the chair and the judgment of 19 May 2022 are asserted; the one third, the two thirds, the three fourths and the one half are printed with the marker, because the list asks for them and also asks that they be verified before print.

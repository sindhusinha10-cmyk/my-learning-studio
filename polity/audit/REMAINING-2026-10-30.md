# The remaining work, measured, 30 October 2026

**Measured at.** `arena/fee670f7-mp` = **`aeed28c`** (moved twice since my last report: `6e24d7d` then `aeed28c`). My branch `arena/edcf8c4f-mp`.
**Method.** The tree extracted from `aeed28c`; every count run against the extraction. For open findings, two tests in sequence: a mechanical one (does the text an audit quoted still appear in **its own** page) and then a read of every hit, because audits quote correct sentences as well as wrong ones. **Blind spot, stated plainly:** a finding that asks for a missing fact leaves no wrong sentence to find, so those are invisible to this test. That is R-25's territory and it is why R-25 stays on the list.

---

## 1. The answer in nine numbers

| Measure | Now | Was at `2c1f630` |
|---|---:|---:|
| Pages built | **29** | 29 |
| Station anchors | **356** | 356 |
| Words served | **232,891** | 232,891 |
| Numbering mismatches | **0** | 280 of 368 |
| Cross references checked | **162** | 33 stale |
| **Open audit findings on live pages** | **15**, on 3 pages | 31 |
| Findings at HIGH or worse, open | **7** | 14 |
| `figure_allow.tsv` lines, cap 95 | **95** | 95 |
| Chapter 02 plates built | **0 of 6** | not planned |

The numbering sweep, the largest single item on the board for a week, **is closed, and closed with a tool**: `tools/check_numbering.py` reports **29 pages, 369 headings, 0 mismatches, 162 cross references**, exit 0.

## 2. What the last round closed, verified item by item

The second fix list asked for fourteen corrections and one sweep. At `aeed28c`, **all seventeen named items are landed** (the fourteen plus the three small ones in its section 7) and so is the sweep, one item by the deletion the list itself permitted:

ch07's Sikkim paragraph now runs Thirty fifth Amendment 1974, Article 2A, its own Tenth Schedule, Thirty sixth Amendment 1975, 26 April 1975, Article 371F, and the clause that this is not the anti defection Tenth Schedule; "every state since 1950 except Sikkim". ch15 has Article 188's oath before the Governor and the Nagaland sequence six, 46, twelve, 52, 1968, 371A(2). ch17 now counts **ten** safeguards in heading, prose and table, and names the J&K and Ladakh court as the **Article 231** territories case. ch19 prints the State List at **59** of 66 printed positions with its reading date, and deleted the "put there in 1976" sentence. ch20 gained the GST Council station: Article 279A, one third, three fourths, Mohit Minerals. ch23 has 316(1A) as the acting Chairman clause, Article 318 leaving strength to regulations, the one half ten year rule, **sixteen** Commissions from 31 December 2023, and the 2023 Election Commissioners Act. ch22 dates the ten councils. ch24 reads **twenty three** Commissions and **277** reports, marked to verify.

Earlier rounds hold too: ch01c's 1919 composition is **104 elected and 41 nominated** in prose, caption and key; ch12's Vice President now carries **fourteen days' notice** under 67(b) and the CAG's **Article 148(1)** appointment; ch12's officeholders are Radhakrishnan from 12 September 2025 and Dhankhar's resignation on 21 July 2025; ch13 teaches the three cut motions **once**; ch14's 2023 majority sentence is gone; ch03's 211 error box in 03A is gone; ch05's "not a source of power" is right; ch11's Article 143 reference is gone; ch08's Shayara Bano carries the 3:2 division by name.

## 3. What is still open: 15 findings on 3 pages

| Page | Finding | The sentence still live |
|---|---|---|
| 02 | **F-01 HIGH** | "**Five days** after the first sitting, on 13 December 1946" (it is four), and "debated for **six days**" against the block's eight sitting days and forty days to adoption |
| 02 | **F-02 HIGH** | the card still opens "the demand ran from **M. N. Roy in 1934**", the error the chapter spends a paragraph correcting |
| 02 | **F-03 HIGH** | **16 unsourced strings**, listed in R-31, including the electorate series and 141 and 114 days |
| 02 | **F-04 MEDIUM** | 211 still explained as "a later count of membership" instead of flagged to verify |
| 02 | **F-05 MEDIUM** | the Hindu Code Bill still dated flat to 1948 |
| 02 | **F-06 LOW** | the card's 296 elected against 93 nominated still omits that most of the 93 were never filled |
| 03 | **F-01 BLOCKER** | the eleven amendment table still prints **41 ayes to 68 noes, 14 ayes, 12 ayes**, and three movers who appear in **no part**: Naziruddin Ahmad, Hasrat Mohani, Brajeshwar Prasad |
| 03 | **F-02 HIGH** | the table has **eleven** rows, the 3A dek, 3B dek and 3C card all say **ten** |
| 03 | **F-03 HIGH** | "the 93 princely state seats were **never filled**" in 03A, and the 3C exam key "93 nominated ... **they were never filled**", against 70 state members in the House of 299 |
| 03 | **F-04 HIGH** | chapter 02 says 41 million is "near **one adult in six**"; 03A says "**between a fifth and a quarter**". Both cannot be right |
| 03 | **F-05 MEDIUM** | the error box still poses "**208 or 211**", a contest no source runs; the real contest is 207 against 211 |
| 03 | **F-07 MEDIUM** | **`s3a-9` is still unbuilt**, though block F-024 and a twelve row brief both exist, and a plate in the other auditor's register is keyed to it |
| 03 | **F-09 LOW** | 3A still says "**Every number is sourced**" over three franchise figures with no source |
| 03 | **F-10 LOW** | 3A's dek advertises the defeated amendments, which live in 3B |
| 12 | **F-03 HIGH, residual** | the false reason is gone, but "the office that is **neither elected nor appointed by the President**, the Comptroller and Auditor General" still sits two clauses before "he **is appointed by the President** by warrant under Article 148(1)" |

**One finding I am downgrading, and it is my own.** Ch03 F-08 said "173 million" had no source. It does: block **F-025** says the 1952 electorate was "about **17.3 crore**", which is 173 million. The audit's point was about token matching, and the entailment is there. It is a citation nit, not a defect, and it comes off the list.

## 4. The production debt, which is now the binding constraint

- **`figure_allow.tsv` is 95 of 95** and may only shrink. Chapter 02 owns **7** of the lines, all of them the same two checks: a non-flow arrow, and one label at **10.4px or 10.5px**.
- **Six chapter 02 plates are planned, none built**, with the ledger arithmetic in `PLAN-CH02-PLATES-01.md`: entry 7 lines, exit 2.
- **87 "to verify" markers in 15 pages**, each a fact waiting on a researcher.
- **24 of 29 pages carry an anchor prefix that is not their chapter number** (`s6-*` sits in chapter 07). The sweep left ids alone on purpose. **Ruling, now made: keep them.** They are ids, they do not print, and renaming 24 pages to fix something no reader sees would put 356 anchors and 162 cross references at risk for nothing. One sentence goes in the standard and the debt is retired rather than paid.

## 5. Research debt

| Ask | State |
|---|---|
| **R-25**, the article sweep | **owed.** Every sentence in the book that names an article or a section, opened and confirmed. Four chapters have already failed on exactly this, and the mechanical test makes it the cheapest high yield item on the board |
| **R-28**, four counts | **answered by the implementor rather than by research.** The State List reading, the Law Commission count, the safeguards count and the sixteenth Commission's dates are now printed with dates. Right text, wrong route: the rule is that an implementor proposes and does not source. **Ratify the four readings in one pass, or the dates come out** |
| **R-29 to R-31** | **owed**, and R-29 and R-30 gate plates 5 and 6 of the chapter 02 programme |

## 6. What is left, by owner

| Owner | Items | What it is |
|---|---:|---|
| **Implementor** | **3** | the third fix list, `PROMPT-07-FIXLIST-THIRD.md`: 15 corrections on 3 pages; then one plate at `s2-2`; nothing else |
| **Researcher** | **4** | R-25; R-29; R-30; ratify or strike R-28's four reading dates |
| **Planner, me** | **2** | the five remaining chapter 02 plates in the order already set; nothing else on the page side until the 15 land |
| **Decided, not owed** | **2** | the numbering sweep, closed with a tool; the anchor convention, ruled: keep |

**In one line: 29 pages, 356 stations, 232,891 words, no numbering error left, 15 findings on 3 pages, one plate, and four research asks.**

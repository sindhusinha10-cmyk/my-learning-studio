# R3 item 2, first half: chapter 24 built, five stations, each inside the band

```
python3 tools/station_words.py 25-regulatory-quasi-judicial --min 350 --max 700
25-regulatory-quasi-judicial: 5 stations, opening block 133 words, stations 3419, page 3552 words (710 per station)
  station      words  heading
  s24-0          651  24.0The map: three terms of art, eight regulators, and the
  s24-1          677  24.1Tribunals: two Articles, one judgment that read them d
  s24-2          694  24.2The regulators in one row each, and the committee of s
  s24-3          697  24.3The independence problem: three levers, one section to
  s24-5          700  24.4Madhya Pradesh: an electricity commission, a revenue b
BAND 350 to 700: 0 station(s) outside it, 5 measured
exit 0
```

Chapter 24 did not exist in the built tree. It is built here, from the old page at
`polity/25-regulatory-quasi-judicial.html` and from the 29 blocks of part 19 that are held for it.
Chapter 26, the second half of this item, is not started.

## Before and after, same counter

The old page is not in `polity/book/src`, so it was measured with the same rules by hand: `<svg>`
stripped, split on `h2`, the block before the first `h2` counted separately.

| Old station | Words | Becomes | Words |
|---|---:|---|---:|
| `meaning`, three terms of art | 135 | `s24-0` the map and the board | 651 |
| `map`, regulators by statute | 47 | `s24-0` and `s24-2` | (in the 651 and the 694) |
| `rbi`, the Bank and the Committee | 188 | `s24-2` the regulators | 694 |
| `tribunals`, the appellate structure | 162 | `s24-1` the tribunals | 677 |
| `issues`, three criticisms | 269 | `s24-3` independence and the fourth branch | 697 |
| `quiz`, five questions | 192 | retired, the items go to chapter 27 | 0 |
| (nothing) | 0 | `s24-5` Madhya Pradesh, the one topic the blueprint marks absent | 700 |
| **stations** | **993** | | **3419** |
| opening block | 73 | | 133 |

Every station is inside 350 to 700. The average is **684** station words a station, and the tool prints
**710**, which divides the page including the 133 word opening block; both are named so the number in this
report can be matched to the line the tool prints. Against a band that ends at 700 this chapter sits at
the top of it rather than at the 550 target, and that is the number to check first if a later round wants
room: 29 words of slack across five stations.

## The eight lines

**1. Round.** R3, item 2, chapter 24 only. New: `tools/figures_ch24.py`, `polity/book/src/25-regulatory-quasi-judicial.html`, this report. Edited: `tools/figures_all.py` (one import), `tools/build_book.py` (one row in the contents). Built: `polity/book/25-regulatory-quasi-judicial.html`, `polity/book/index.html`, `polity/book/read.html`. One commit, parent `c3247f0`.

**2. State, re-run on the built tree.** 31 chapter pages, **381 stations**, **389 figures** on those pages, **93** allowance lines. `check_numbering.py`: **BLUEPRINT RULE 31 of 31** pages print the display number their blueprint states, headings 381, plain visible number 381, disagreeing 0, references 159 tokens of which 0 point nowhere. The new page prints chapter 24 and is named by `24-regulatory-and-quasi-judicial.md`, which states display number 24 and the file `25-regulatory-quasi-judicial.html`.

**3. Stations.** Five, `s24-0`, `s24-1`, `s24-2`, `s24-3` and `s24-5`, labelled **24.0 to 24.4**. The gap at `s24-4` is deliberate: the blueprint's station map lists `s24-0` to `s24-3` and `s24-5`, the research pack's blocks carry `HOME: ch24 s24-0` to `s24-3` and `s24-5` and nothing for `s24-4`, and inventing an id to fill the hole would have been a station with no block behind it. The visible numbers are contiguous, which is what the rail prints, and `check_numbering.py` agrees with all of them.

**4. Produced.** A page, five stations, and **three plates**, each carrying the five slots:

| Plate | Station | Layout | Text nodes | Smallest type |
|---|---|---|---:|---:|
| `ch24-board` | `s24-0` | ledger | 66 | 11.0px |
| `ch24-tribunals` | `s24-1` | matrix | 57 | 11.0px |
| `ch24-levers` | `s24-3` | fork | 34 | 11.0px |

**5. Checkers, run unpiped.**

```
python3 tools/station_words.py 25-regulatory-quasi-judicial --min 350 --max 700   exit 0
python3 tools/build_book.py                                                       exit 0   book built
python3 tools/build_book.py --check                                               exit 0   book checks out
python3 tools/build_book.py --stale                                               exit 1   0 page(s) stale
python3 tools/check_units.py                                                      exit 0   19 count(s) without a base on 31 page(s)
python3 tools/check_numbering.py                                                  exit 0   SWEEP: labels, blueprints and references agree
python3 tools/check_polity.py                                                     exit 0   checked 40 pages, 774 diagrams, all clean
python3 tools/nodash.py                                                           exit 0   no dashes on the served surfaces
```

**6. `tools/figure_allow.tsv`: 93 before, 93 after, none added.** All three plates pass `figcheck` with no problem reported: 66, 57 and 34 text nodes against the plate ceiling of 90, `role="img"`, an aria-label that states the relation, a structural mark on each (`decides` arrow), and 11.0px as the smallest type.

**7. Numbers the plan states that this tree contradicts.**

**a. The blueprint's 1,407 words for this chapter is not the prose count.** Measured by the counter's rules, the old page carries **993** words in its stations and 73 in its opening block. The difference is the text inside its three figures, which the blueprint's builder counted and this counter deliberately does not. The blueprint was not wrong; it counted a different thing, and the two numbers are printed here so the next round does not read the 1,407 as a promise that this chapter grew by less than it did.

**b. The blueprint's carrier plan asks for a Tile, a Matrix, a Ledger and a Fork, in four stations, and this page has three of the four as plates.** The Matrix is `ch24-tribunals`, the Ledger is `ch24-board`, the Fork is `ch24-levers`. The Tile is not drawn as a separate plate because the eight rows of the ledger are the tiles, and a second drawing of eight boxes in a grid would have carried fewer words in more space. That is a departure from the carrier row and it is named here rather than left to be discovered.

**c. The old page's `quiz` station is retired, as the blueprint says, and the five answers are not lost.** Each of the five facts is now prose in the station that owns it: six members and the casting vote at `s24-2`, the 4 per cent target with its band at `s24-2`, the Securities Appellate Tribunal at `s24-1` and `s24-2`, Articles 323A and 323B at `s24-1`, and the statutory character of the securities board at `s24-0` and in the trap box.

**8. Dashes.** 0 em and 0 en in each file this commit touches and in this report.

## Section 2 of the plate standard: the column test

The old page carried three figures, and the tables inside them had four columns each. Every column is
accounted for below.

**Old figure 25.1, the regulators and their statutes.**

| Column | Where it went |
|---|---|
| the regulator | **drawn**, as the row name |
| the statute, and the year | **drawn**, under the row name |
| what it regulates | **drawn**, WHAT IT DID |
| established, seat, seat count, renaming | **drawn**: 1 April 1935, "opened in Calcutta", nationalised 1949, ten members, Hyderabad, "renamed since", "resolution of 1988, Act of 1992", "resolution of 2003, Act of 2013", "Raghavan Committee 2000, constituted 2009" |
| the common pattern, statute then regulator then tribunal then Supreme Court | **drawn**, as the closed line of the plate and as the appeal column of `ch24-tribunals` |

**Old figure 25.3, the tribunal ladder and its table.**

| Column | Where it went |
|---|---|
| the tribunal | **drawn**, as the row name |
| the statute | **drawn**, under it |
| the jurisdiction | **drawn** |
| the appeal lies to | **drawn** |
| the ladder itself, NCLT to NCLAT to the Supreme Court, and DRT to DRAT to the High Court | **drawn** in the appeal column of those two rows, and stated as a route rather than as a list |
| Rojer Mathew, 2019 | **moved into the dashed band** with the reform of 2021, so the two judgments that struck the design down sit together |
| L. Chandra Kumar, 1997 | **drawn**, as the row of the matrix that reads "the door that stays open" |
| the 2021 Act, nine tribunals, four years, 50 per cent | **drawn**, in the same band |

**Old figure 25.2, the Monetary Policy Committee.** This one is not replaced by a plate, and the reason
is stated rather than assumed: the figure was nine numbers about one committee, and a plate of nine
numbers would have been a paragraph in a box. Every column of it is carried in prose at `s24-2`: the six
members, the three from the Bank, the three from the Government, the four year term, the bar on
reappointment, the Governor's casting vote, four meetings a year, minutes in fourteen days, the target of
4 per cent with a band of 2, and the report after three quarters outside the band. **Nothing in that
figure is missing from the page**, and the plate standard's rule, which is about a plate carrying fewer
facts than the table it replaces, is met by carrying them in the station instead.

**Rows grew and the type did not move.** The first draft of `ch24-board` was a name and a statute per
row. The committed version carries WHO, WHAT IT DID and WHY on every row, at 66 nodes against a ceiling
of 90, with the canvas at 1,191 units and the type still at 11px. The `ch24-tribunals` band grew by
three lines when Rojer Mathew and the 2021 numbers went into it, and the canvas grew with it.

## Every fact of the old page, and where it lives now

The test the report owes: no fact deleted. Each line of the old page is placed.

| Old page fact | Now |
|---|---|
| the three terms, regulation prospective, quasi-judicial, tribunal | `s24-0`, three paragraphs |
| RBI Act 1934, the Banking Regulation Act 1949, opened 1 April 1935 at Calcutta, nationalised 1 January 1949 | `ch24-board` row 1 and `s24-2` |
| the Bank as banker, lender of last resort, issuer of currency, regulator of banks | `ch24-board` row 1 and `s24-2` |
| SEBI 1988 resolution, 1992 Act, securities, mutual funds, takeovers, insider trading | `ch24-board` row 2, `s24-0` on the three born outside a statute |
| IRDAI 1999, ten members, Hyderabad, renamed | `ch24-board` row 3 |
| PFRDA 2013, NPS and Atal Pension Yojana, statutory only since 2013 | `ch24-board` row 4 |
| TRAI 1997, tariffs and interconnection, appeals to TDSAT | `ch24-board` row 5 and `s24-2` |
| CCI 2002, anti-competitive agreements, abuse of dominance, combinations | `ch24-board` row 6 and `s24-2` |
| FSDC 2010, executive order, Finance Minister in the chair, all regulators as members, coordination and not regulation, no power over jurisdiction | `s24-3`, last paragraph |
| the common pattern, statute to regulator to tribunal to court | `ch24-board` closing line, `ch24-tribunals` appeal column |
| the MPC, its six members, four year term, no reappointment, casting vote, four meetings, fourteen days, 4 per cent and 2 points, the three quarter report | `s24-2`, three paragraphs |
| the Reserve Bank acting quasi-judicially, an appeal to the Securities Appellate Tribunal, judicial review by the High Courts and the Supreme Court | `s24-2` and `ch24-board` row 1 WHY |
| the tribunal ladder, NCLT, NCLAT, DRT, DRAT, the securities and telecom route | `ch24-tribunals`, five rows |
| Rojer Mathew 2019, the 2017 rules struck down, the Tribunal Reforms Act 2021 | `ch24-tribunals`, dashed band, with the year of the second judgment |
| Union of India v. R. Gandhi 2010, and the line of cases from it | `s24-1`, on the conditions a tribunal must satisfy, and `ch24-tribunals` in the matrix |
| the Tribunal Reforms Act 2021 abolishing the IPAB and the FCAT, and the Madras Bar Association cases | `s24-1` |
| the three criticisms: appointment, accountability, coordination | `s24-3`, three sections, and `ch24-levers` |
| the examination line, that the regulatory state is a delegation of sovereign power | the card, closing line |

Two facts were **added** beyond the old page, both from the pack and both marked: the Madhya Pradesh
station, which the old page did not have at all and the blueprint marks absent, and the two 2026
notifications at `s24-5`, which are printed as **to verify as on 30 October 2026** and not as dates.

## Not started

Chapter 26, the second half of item 2, is untouched. Item 3, the sweep over every figure already built,
is untouched beyond the three plates in this commit, which were built to the five slots rather than
audited against them.

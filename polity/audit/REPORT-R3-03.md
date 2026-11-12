# R3 item 2, second half: chapter 26 built, six stations, all inside the band

```
python3 tools/station_words.py 27-administration-governance --min 350 --max 700
27-administration-governance: 6 stations, opening block 147 words, stations 3953, page 4100 words (683 per station)
  station      words  heading
  s26-0          605  26.0The frame: three layers of administration, and the
  s26-1          641  26.1The All India Services: a resolution in the Upper Hou
  s26-2          690  26.2The reform commissions: two bodies, twenty and fifte
  s26-3          697  26.3Article 310 against Article 311: the pleasure of the
  s26-4          623  26.4Delivery: the counter, the three layers under it, an
  s26-5          697  26.5Madhya Pradesh: five divisions, the collector, and a
BAND 350 to 700: 0 station(s) outside it, 6 measured
exit 0
```

Chapter 26 did not exist in the built tree either. It is built from the old page at
`polity/27-administration-governance.html` and the 23 fact blocks, 3 provisions and 3 judgments that part
19 holds for it. Item 2 is now complete: chapter 24 in `6d272a8`, chapter 26 here.

## Before and after, same counter

| Old station | Words | Becomes | Words |
|---|---:|---|---:|
| `frame`, the four articles | 46 | `s26-0` the frame and the three layers | 605 |
| `structure`, the classes of service | 66 | `s26-1` the All India Services | 641 |
| `reforms`, the commissions | 58 | `s26-2` the reform commissions | 690 |
| `debates`, four questions | 431 | `s26-3` pleasure and protection, and `s26-4` delivery | 697 and 623 |
| `quiz`, five answers | 226 | retired, the items go to chapter 27 | 0 |
| (nothing) | 0 | `s26-5` Madhya Pradesh, the station the blueprint asked for | 697 |
| **stations** | **827** | | **3953** |
| opening block | 59 | | 147 |

The figure in brackets on the tool's summary line is the **page** divided by six stations, so it reads
683; divided by six without the 147 word opening block it is **659**. Both are printed so the number in
the report can be matched to the number in the tool.

## The eight lines

**1. Round.** R3, item 2, chapter 26. New: `tools/figures_ch26.py`, `polity/book/src/27-administration-governance.html`, this report. Edited: `tools/figures_all.py`, `tools/build_book.py`. Built: `polity/book/27-administration-governance.html`, `polity/book/index.html`, `polity/book/read.html`. One commit, parent `6d272a8`.

**2. State, re-run on the built tree.** **32 chapter pages**, **387 stations**, **392 figures** on those pages, **93** allowance lines. `check_numbering.py`: **BLUEPRINT RULE 32 of 32**, headings 387, disagreeing 0, references 159 with 0 pointing nowhere. The new page prints chapter 26 and is named by `26-administration-and-governance.md`, which states display number 26 and the file `27-administration-governance.html`.

**3. Stations.** Six, `s26-0` to `s26-5`, labelled **26.0 to 26.5**. Here the ids and the labels are straight through, because the blueprint's station table gives all six and the pack carries blocks for each.

**4. Produced.** A page, six stations and three plates:

| Plate | Station | Layout | Text nodes | Smallest type |
|---|---|---|---:|---:|
| `ch26-services` | `s26-1` | matrix | 49 | 11.0px |
| `ch26-reforms` | `s26-2` | timeline | 50 | 11.0px |
| `ch26-delivery` | `s26-4` | flow | 53 | 11.0px |

**5. Checkers, run unpiped.**

```
python3 tools/station_words.py 27-administration-governance --min 350 --max 700   exit 0
python3 tools/build_book.py                                                       exit 0   book built
python3 tools/build_book.py --check                                               exit 0   book checks out
python3 tools/build_book.py --stale                                               exit 1   0 page(s) stale
python3 tools/check_units.py                                                      exit 0   19 count(s) without a base on 32 page(s)
python3 tools/check_numbering.py                                                  exit 0   SWEEP: labels, blueprints and references agree
python3 tools/check_polity.py                                                     exit 0   checked 40 pages, 774 diagrams, all clean
python3 tools/nodash.py                                                           exit 0   no dashes on the served surfaces
```

**6. `tools/figure_allow.tsv`: 93 before, 93 after, none added.** All three plates are clean under `figcheck`: 49, 50 and 53 text nodes against the ceiling of 90, a structural mark each, an aria-label that states the relation, and 11.0px as the smallest type.

**7. Numbers the plan states that this tree contradicts.** Two.

**a. The blueprint's 1,288 words is not the prose count, for the same reason as chapter 24.** Measured by this counter the old page is **827** words in its stations and 59 in the opening block; the blueprint's figure includes the text inside its three figures, which the counter strips by design. The blueprint's own station row is also different from its own prose: the row says `debates` is 437 words and `quiz` 230, and the measured page is 431 and 226.

**b. The blueprint lists the district scene as a carrier at `s26-5` and it is not drawn.** The row asks for a Scene of the collector's office, one frame for the police room and one for the collectorate. This round produced no scene, because a scene is a drawn room with named people in it and the pack names no one for it; a scene with invented occupants would have been the one thing the standing rules forbid. What `s26-5` carries instead is the facts the scene was meant to hold: the collector's two roles, the Superintendent of Police's two answers, and the district's three statutory bodies. The carrier is therefore **recorded as not produced**, and it is the one planned carrier in item 2 that is neither built nor replaced by a plate.

**8. Dashes.** 0 em and 0 en in each file this commit touches and in this report.

## Section 2 of the plate standard: the column test

**Old figure 27.1, the four articles and their effect.**

| Column | Where it went |
|---|---|
| the article | **drawn** in `ch26-services` (Article 312) and **in prose** at `s26-3` (Articles 310 and 311) |
| its effect | **drawn**, as WHAT THE TEXT SAYS and WHAT IT PUT IN PLACE |
| the case | **drawn**, in the note band, and **in prose** at `s26-3` with Tulsiram Patel and the three directions of 2013 |

**Old figure 27.2, the classes of service and the Union's authority.**

| Column | Where it went |
|---|---|
| the class, All India, central and State | **drawn**: the three services, the cadre, the State cadre under Article 309 |
| the authority over it | **drawn**, as the deputation rule of 2022 and the cadre line |
| the article | **drawn**, Article 312, and in prose at `s26-0` for Article 309 |

**Old figure 27.3, the reports on reform since 1966.**

| Column | Where it went |
|---|---|
| the year | **drawn** |
| the body and its chair | **drawn**, with Morarji Desai, Veerappa Moily, Surinder Nath and Hota |
| the report | **drawn**, twenty, fifteen, and the first report of 2006 |
| what was implemented | **drawn**, as WHAT HAPPENED on each row, and counted at the foot: four of eight |

**Nothing was dropped from the three old figures.** The fourth row of the third one, the reports after
2010, is carried by the Mission Karmayogi row of 2020.

## Every fact of the old page, and where it lives now

| Old page fact | Now |
|---|---|
| the four articles, 309, 310, 311 and 312, and their effect | `s26-0` on 309, `s26-1` on 312, `s26-3` on 310 and 311, and `ch26-services` |
| Article 311 does not abolish the pleasure, it limits it | `s26-3`, first paragraph and Tulsiram Patel |
| the classes of service, All India, central, State | `s26-0` and `ch26-services` |
| Article 312, the two thirds resolution, the three services, the forest service of 1966 | `ch26-services`, all four rows, and `s26-1` |
| the all India judicial service, inserted in 1976, never created | `ch26-services` row four and `s26-1` |
| the first and second commissions, 1966 and 2005, twenty and fifteen reports | `ch26-reforms` and `s26-2` |
| the Lokpal recommendation and the Act of 2013 | `ch26-reforms` row of 2013 and `s26-2` |
| the Surinder Nath and Hota committees | `ch26-reforms` rows of 2003 and 2004, and `s26-2` |
| Mission Karmayogi, the capacity commission, Karmayogi Bharat, iGOT | `ch26-reforms` row of 2020 and `s26-2` |
| lateral entry, 2018, ten joint secretary posts | `s26-2` |
| the four reforms that became law and the four that did not | `s26-2`, counted, and `ch26-reforms` closing line |
| the citizen's charter, Sevottam, not enforceable | `ch26-delivery` panel and `s26-4` |
| the digital layers, the Lok Seva Kendra, DBT, Aadhaar, the grievance system | `ch26-delivery`, four rows, and `s26-4` |
| the IT Act 2000 and the absence of a Union e governance Act | `ch26-delivery` THE CORRECTION and `s26-4` |
| the State's divisions and districts, the collector | `s26-5` |
| the Public Service Guarantee Act, 2010 | `s26-5`, `s26-4` and the closing line of `ch26-delivery` |
| the five quiz answers | each traced to `s26-1`, `s26-2`, `s26-3` and `s26-4` |

## The two chapters of item 2, side by side

| | Chapter 24 | Chapter 26 |
|---|---:|---:|
| stations | 5 | 6 |
| station words | 3,419 | 3,953 |
| per station, stations only | 684 | 659 |
| outside the band | 0 | 0 |
| plates | 3 | 3 |
| text nodes per plate | 66, 57, 34 | 49, 50, 53 |
| ledger lines added | 0 | 0 |

## Not started

Item 3, the sweep: every figure already built audited against the five slots, with section 2 read first,
and `check_plate_context.py`, which does not exist yet. Six plates in the last two commits were built to
the standard; the other 386 figures on the 32 pages have not been audited against it.

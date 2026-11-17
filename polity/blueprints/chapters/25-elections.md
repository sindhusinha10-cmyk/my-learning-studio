# Chapter 25 · Elections and the RPA

**Display number.** 25  
**Files.** `26-elections-rpa.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 11 stations, 6039 words, 3 figures, counted from the implementor tree at `fee670f7-mp@0511aed` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` carrying `data-nav` is the station unit.

## 1. The promise

How a country of this size votes, who may stand, who may be disqualified, and what the courts added.

## 2. What exists today

6 stations with semantic ids, 1,416 words, coverage 21%.

## 3. Stations measured, and what happens to each

### `26-elections-rpa.html` · 11 stations, 6039 words, 3 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s25-0` | The map: six articles | 434 | 0 | keep |
| 2 | `s25-1` | The two Acts, and the vote | 813 | 1 | keep |
| 3 | `s25-2` | Disqualification | 588 | 0 | keep |
| 4 | `s25-3` | The cases and the petition | 698 | 0 | keep |
| 5 | `s25-4` | The six steps | 995 | 1 | keep |
| 6 | `s25-5` | Madhya Pradesh: 230 seats | 910 | 1 | keep |
| 7 | `s25-20` | The role of regional parties | 287 | 0 | keep |
| 8 | `s25-21` | Voting behaviour | 327 | 0 | keep |
| 9 | `s25-22` | Coalition government | 301 | 0 | keep |
| 10 | `s25-23` | Corrupt practices under the Act of 1951 | 525 | 0 | keep |
| 11 | `s25-24` | Current affairs | 161 | 0 | keep |

### What each semantic id becomes in `26-elections-rpa.html`

| old id | becomes | note |
|---|---|---|
| `framework` | `s25-0 and s25-1` | split: the map and the two Acts |
| `process` | `s25-4` | kept, becomes the machinery Flow |
| `disqualification` | `s25-2` | kept, becomes the Flow |
| `cases` | `s25-3` | kept, becomes the reforms ladder |
| `exam` | retired | items move to Chapter 27 |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

The Representation of the People Acts are named, not taught. Electoral reform commissions, the electoral bond judgment and the criminalisation line are absent.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s25-0` | extend | The map | Tile | the machinery, the statutes and the disqualification routes on one board |
| `s25-1` | extend | The RPA 1950 and 1951 | Matrix | what each Act governs, section by section, and the difference a question tests |
| `s25-2` | extend | Disqualification | Flow | Article 102 and 191, the RPA section 8 line, the Lily Thomas judgment, and the appeal that does not save the seat |
| `s25-3` | extend | The reforms ladder | Ladder | each commission and judgment, from the 1990s to the electoral bond decision of 2024 |
| `s25-5` | extend | Madhya Pradesh elections in fact | Scene | the state's polling and counting, staged in the booth and the counting hall |
| `s25-4` | extend | The election machinery | Flow | the roll, the notification, the nomination, the poll, the count, and where the model code sits |

## 6. Madhya Pradesh

The state's electoral rolls, its turnout and its own commission; MPPSC asks the state machinery.

## 7. Current affairs, two windows

The 2024 bond judgment is the hinge; two windows around it.

## 8. Examination feed

A steady Prelims feeder and a Mains staple on reform.

## 9. Fact register and acceptance

New, about 65 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The disqualification Flow.
- **Phase.** 1.
- **Blocked.** Bare text of the RPA 1950 and 1951.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**7 topics planned, 7 present, 0 absent.**

| topic | home | probe | status |
|---|---|---|---|
| The RPA 1950 and 1951 | `s25-1` | `Representation of the People` | covered |
| Article 324 and the Commission | `s25-0` | `324` | covered |
| Who may stand and who is disqualified | `s25-2` | `disqualif` | covered |
| Corrupt practice and the Lily Thomas line | `s25-2` | `Lily Thomas\|conviction` | covered |
| The election machinery step by step | `s25-4` | `notification\|returning officer` | covered |
| The reforms and the bond judgment | `s25-3` | `electoral bond\|reform` | covered |
| Madhya Pradesh elections in fact | `s25-5` | `Madhya Pradesh` | covered |

## 13. Text plan

The statute, the step, the case. Elections are a procedure before they are a politics.

Teaching stations should run **200 to 380 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 7 | 4 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s25-0` | Tile | the machinery, the statutes and the disqualification routes on one board | tiles |
| `s25-1` | Matrix | the RPA 1950 against the RPA 1951, section by section | matrix |
| `s25-2` | Flow | disqualification from conviction to the appeal that does not save the seat | flow, courtroom frame at the end |
| `s25-4` | Scene | the polling booth and the counting hall, two frames, the Form numbers inside them | police room and counting hall, the constable at the door in frame |
| `s25-3` | Ladder | the reforms from the 1990s to the bond judgment of 2024 | ladder |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 1 | 1 |
| Matrix | 1 | 0 |
| Ladder | 1 | 0 |
| Ruler | 0 | 1 |
| Tile | 1 | 0 |
| Scene | 1 | 0 |
| Other (unclassified) | 0 | 1 |

**Planned but not present anywhere in the chapter: Tile, Matrix, Scene, Ladder.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 26-elections-rpa.html | `elections-rpa-fig-1` | Other | 3 | Fig 1 The two Acts of 1950 and 1951 . The roll on the left, the contest on the right, and  |
| 2 | 26-elections-rpa.html | `elections-rpa-fig-2` | Flow | 4 | Fig 2 Six steps and the panel outside them . Each step names the officer who acts and the  |
| 3 | 26-elections-rpa.html | `elections-rpa-fig-3` | Ruler | 4 | Fig 3 Madhya Pradesh's counts and the arithmetic . Six numbers, each with the instrument t |

## 16. Coverage verdict for this chapter

- Topics: 7 of 7 (100%).
- Carriers planned: 5. Carriers present: 1. Planned but absent: Tile, Matrix, Scene, Ladder.
- Figures in the chapter: 3, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


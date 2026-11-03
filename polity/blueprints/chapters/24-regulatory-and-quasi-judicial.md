# Chapter 24 · Regulatory and Quasi-Judicial Bodies

**Display number.** 24  
**Files.** `25-regulatory-quasi-judicial.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 6 stations, 5286 words, 3 figures, counted from the implementor tree at `fee670f7-mp@0511aed` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` carrying `data-nav` is the station unit.

## 1. The promise

The bodies that regulate markets and decide disputes, and the constitutional problem they pose.

## 2. What exists today

6 stations with semantic ids, 1,407 words, coverage 15%, the lowest measured coverage in the book.

## 3. Stations measured, and what happens to each

### `25-regulatory-quasi-judicial.html` · 6 stations, 5286 words, 3 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s24-0` | The map: three terms | 1328 | 1 | keep |
| 2 | `s24-1` | Tribunals | 1221 | 1 | keep |
| 3 | `s24-2` | The regulators | 722 | 0 | keep |
| 4 | `s24-3` | Independence | 1132 | 1 | keep |
| 5 | `s24-5` | Madhya Pradesh | 725 | 0 | keep |
| 6 | `s24-6` | Current affairs | 158 | 0 | keep |

### What each semantic id becomes in `25-regulatory-quasi-judicial.html`

| old id | becomes | note |
|---|---|---|
| `meaning` | `s24-0` | kept, becomes the map |
| `map` | `s24-2` | kept, becomes the regulator ledger |
| `rbi` | `s24-2` | kept as the first row |
| `tribunals` | `s24-1` | kept, raised to a Matrix |
| `issues` | `s24-3` | kept, becomes the independence fork |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

Tribunals are the constitutional story here and they get one station. The 2021 tribunal reforms and the judgments are absent.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s24-0` | extend | The map | Tile | regulators, tribunals and quasi-judicial bodies on one board with the Act that creates each |
| `s24-1` | extend | Tribunals under Articles 323A and 323B | Matrix | the two Articles, what each allows, the appeal route, and the case on the 2021 Act |
| `s24-2` | extend | Each regulator in one row | Ledger | RBI, SEBI, TRAI, CCI, NHRC's quasi-judicial work, each with the statute, the appointment and the appeal |
| `s24-5` | extend | Madhya Pradesh's regulators and tribunals | Tile | the state electricity, transport and revenue tribunals, named with their statutes |
| `s24-3` | extend | The independence problem | Fork | appointment, tenure, funding: the three levers and the case on each |

## 6. Madhya Pradesh

The state's tribunals and the state electricity and transport regulators; a short but examinable station.

## 7. Current affairs, two windows

Two windows; the tribunal vacancy numbers are dated.

## 8. Examination feed

Prelims on the Articles and the Acts; Mains on tribunals as a fourth branch.

## 9. Fact register and acceptance

New, about 55 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The tribunal Matrix.
- **Phase.** 2.
- **Blocked.** Bare text of the Tribunals Reforms Act.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**6 topics planned, 6 present, 0 absent.**

| topic | home | probe | status |
|---|---|---|---|
| Regulators and quasi-judicial bodies | `s24-0` | `regulator` | covered |
| Tribunals under Articles 323A and 323B | `s24-1` | `323A\|323B` | covered |
| The 2021 tribunals reform | `s24-1` | `2021` | covered |
| The RBI, SEBI, TRAI and CCI as regulators | `s24-2` | `SEBI\|TRAI\|CCI\|Reserve Bank` | covered |
| The independence problem | `s24-3` | `independence\|tenure` | covered |
| Madhya Pradesh's regulators and tribunals | `s24-5` | `Madhya Pradesh` | covered |

## 13. Text plan

Statute, function, independence. Never a list of acronyms.

Teaching stations should run **200 to 360 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 1 | 5 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s24-1` | Matrix | Articles 323A and 323B, the appeal route and the 2021 Act | matrix |
| `s24-2` | Ledger | each regulator in one row: statute, appointment, appeal | ledger |
| `s24-3` | Fork | the three levers of independence and the case on each | fork |
| `s24-5` | Tile | the state's tribunals and regulators | tiles |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 0 | 2 |
| Fork | 1 | 0 |
| Matrix | 1 | 0 |
| Ruler | 0 | 1 |
| Ledger | 1 | 0 |
| Tile | 1 | 0 |

**Planned but not present anywhere in the chapter: Matrix, Ledger, Fork, Tile.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 25-regulatory-quasi-judicial.html | `regulatory-quasi-judicial-fig-1` | Flow | 13 | Fig 1 Eight regulators and the test that sorts them . Eight regulators with the year and t |
| 2 | 25-regulatory-quasi-judicial.html | `regulatory-quasi-judicial-fig-2` | Ruler | 13 | Fig 2 323A against 323B and the five tribunals . The two Articles compared by who may crea |
| 3 | 25-regulatory-quasi-judicial.html | `regulatory-quasi-judicial-fig-3` | Flow | 4 | Fig 3 The three levers and where each fails . Three levers of independence, each with who  |

## 16. Coverage verdict for this chapter

- Topics: 6 of 6 (100%).
- Carriers planned: 4. Carriers present: 0. Planned but absent: Matrix, Ledger, Fork, Tile.
- Figures in the chapter: 3, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


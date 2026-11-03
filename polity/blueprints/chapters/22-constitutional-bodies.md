# Chapter 22 · Constitutional Bodies

**Display number.** 22  
**Files.** `23-constitutional-bodies.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 10 stations, 8832 words, 6 figures, counted from the implementor tree at `fee670f7-mp@0511aed` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` carrying `data-nav` is the station unit.

## 1. The promise

The bodies the Constitution itself creates, and the difference that makes to their independence.

## 2. What exists today

8 stations with semantic ids, 1,578 words, coverage 23%. Seven bodies in eight stations, one of them a map.

## 3. Stations measured, and what happens to each

### `23-constitutional-bodies.html` · 10 stations, 8832 words, 6 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s22-0` | The test that sorts them | 784 | 1 | keep |
| 2 | `s22-1` | Appointment, term, removal | 963 | 1 | keep |
| 3 | `s22-2` | The Election Commission | 1576 | 1 | keep |
| 4 | `s22-3` | The Public Service Commissions | 1570 | 1 | keep |
| 5 | `s22-4` | The CAG and the Attorney General | 1387 | 1 | keep |
| 6 | `s22-5` | The Finance Commission | 1115 | 1 | keep |
| 7 | `s22-20` | Article 335 and the claims to services | 590 | 0 | keep |
| 8 | `s22-6` | Examination relevance | 394 | 0 | keep |
| 9 | `s22-7` | Questions | 297 | 0 | keep |
| 10 | `s22-21` | Current affairs | 156 | 0 | keep |

### What each semantic id becomes in `23-constitutional-bodies.html`

| old id | becomes | note |
|---|---|---|
| `map` | `s22-0` | kept |
| `eci` | `s22-2` | kept, raised to a Ladder |
| `tenure` | `s22-1` | kept, becomes the appointment and removal grid |
| `upsc` | `s22-3` | kept |
| `finance` | `s22-1` | moved inside the grid |
| `ag` | `s22-4` | kept with the CAG |
| `exam` | retired | items move to Chapter 27 |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

Each body needs its appointment, tenure, removal, powers and one record; today most get a paragraph.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s22-0` | extend | The map of seven | Tile | ECI, UPSC, SPSC, Finance Commission, CAG, AG and the others on one board with the Article that creates each |
| `s22-1` | extend | Appointment and removal grid | Matrix | who appoints, what the term is, how removal differs, and which have the judges' protection |
| `s22-2` | extend | The Election Commission | Ladder | Article 324, the multi-member question, the powers, and the case on the appointment Act of 2023 |
| `s22-3` | extend | UPSC and the state commissions | Matrix | the differences a question tests: the SPSC report route, the joint commission, and the ex-officio chairman |
| `s22-5` | extend | Madhya Pradesh's public service commission | Sheet | the state commission's report route and its annual record |
| `s22-4` | extend | The CAG and the AG | Matrix | two offices often confused: duties, tenure, and who they report to |

## 6. Madhya Pradesh

The state's public service commission and its annual report, plus the state's finance commission; a natural MP station.

## 7. Current affairs, two windows

One window; the 2023 appointment law and its challenge are the dated items.

## 8. Examination feed

Prelims on appointment and removal; MPPSC on the state commission.

## 9. Fact register and acceptance

New, about 60 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The removal grid.
- **Phase.** 1.
- **Blocked.** None.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**7 topics planned, 7 present, 0 absent.**

| topic | home | probe | status |
|---|---|---|---|
| The Election Commission | `s22-2` | `Election Commission` | covered |
| The UPSC and the state commissions | `s22-3` | `Public Service Commission` | covered |
| The Finance Commission as a body | `s22-1` | `Finance Commission` | covered |
| The CAG | `s22-4` | `Comptroller` | covered |
| The Attorney General | `s22-4` | `Attorney General` | covered |
| Appointment, tenure and removal compared | `s22-1` | `removal` | covered |
| Madhya Pradesh's public service commission | `s22-5` | `Madhya Pradesh` | covered |

## 13. Text plan

Body by body: who appoints, for how long, how removed, what it can do.

Teaching stations should run **200 to 360 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 3 | 7 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s22-0` | Tile | seven bodies on one board, the Article that creates each | tiles |
| `s22-1` | Matrix | appointment, tenure, removal, and who has the judges' protection | matrix |
| `s22-2` | Ladder | Article 324, the multi-member question, the 2023 appointment Act, the case | ladder |
| `s22-5` | Sheet | the state commission's report route, in the format of the annual report | sheet |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 0 | 2 |
| Matrix | 1 | 1 |
| Ladder | 1 | 0 |
| Ruler | 0 | 2 |
| Tile | 1 | 1 |
| Sheet | 1 | 0 |

**Planned but not present anywhere in the chapter: Ladder, Sheet.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 23-constitutional-bodies.html | `constitutional-bodies-fig-1` | Ruler | 7 | Fig 1 Twelve bodies, and the rule between the two rows . The six groups the Constitution n |
| 2 | 23-constitutional-bodies.html | `constitutional-bodies-fig-2` | Matrix | 2 | Fig 2 The appointment, term and removal grid . Eight offices and five questions, with the  |
| 3 | 23-constitutional-bodies.html | `constitutional-bodies-fig-3` | Tile | 3 | Fig 3 The Commission room: three chairs, one badge that differs . Article 324(1) on the op |
| 4 | 23-constitutional-bodies.html | `constitutional-bodies-fig-4` | Flow | 1 | Fig 4 The Public Service Commission, in five steps . Appointment, term, consultation, repo |
| 5 | 23-constitutional-bodies.html | `constitutional-bodies-fig-5` | Flow | 1 | Fig 5 Two desks: the auditor and the lawyer . The CAG’s report travels to Parliament under |
| 6 | 23-constitutional-bodies.html | `constitutional-bodies-fig-6` | Ruler | 6 | Fig 6 The Finance Commission on a ruler, 1951 to 2026 . The fifth year cycle, the sixteent |

## 16. Coverage verdict for this chapter

- Topics: 7 of 7 (100%).
- Carriers planned: 4. Carriers present: 2. Planned but absent: Ladder, Sheet.
- Figures in the chapter: 6, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


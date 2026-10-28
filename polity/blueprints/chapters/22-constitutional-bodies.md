# Chapter 22 · Constitutional Bodies

**Display number.** 22  
**Files.** `23-constitutional-bodies.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 8 stations, 1578 words, 3 figures, counted from the implementor tree at `arena/fee670f7-mp at 9ec1943` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` with an id is the station unit.

## 1. The promise

The bodies the Constitution itself creates, and the difference that makes to their independence.

## 2. What exists today

8 stations with semantic ids, 1,578 words, coverage 23%. Seven bodies in eight stations, one of them a map.

## 3. Stations measured, and what happens to each

### `23-constitutional-bodies.html` · 8 stations, 1578 words, 3 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `map` | (no data-nav) | 230 | 1 | rebuild: semantic id, no sequence |
| 2 | `eci` | (no data-nav) | 249 | 0 | rebuild: semantic id, no sequence |
| 3 | `tenure` | (no data-nav) | 211 | 1 | rebuild: semantic id, no sequence |
| 4 | `upsc` | (no data-nav) | 150 | 0 | rebuild: semantic id, no sequence |
| 5 | `finance` | (no data-nav) | 183 | 1 | rebuild: semantic id, no sequence |
| 6 | `ag` | (no data-nav) | 145 | 0 | rebuild: semantic id, no sequence |
| 7 | `exam` | (no data-nav) | 221 | 0 | rebuild: semantic id, no sequence |
| 8 | `quiz` | (no data-nav) | 189 | 0 | rebuild: semantic id, no sequence |

### What each semantic id becomes in `23-constitutional-bodies.html`

| old id | becomes | note |
|---|---|---|
| `map` | `s22-0` | kept |
| `eci` | `s22-2` | kept, raised to a Ladder |
| `tenure` | `s22-1` | kept, becomes the appointment and removal grid |
| `upsc` | `s22-3` | kept |
| `finance` | `s22-5` | given its own station, because the page keeps a section for it |
| `ag` | `s22-4` | kept with the CAG |
| `exam` | retired | items move to Chapter 27 |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

Each body needs its appointment, tenure, removal, powers and one record; today most get a paragraph.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s22-0` | new | The map of seven | Tile | ECI, UPSC, SPSC, Finance Commission, CAG, AG and the others on one board with the Article that creates each |
| `s22-1` | new | Appointment and removal grid | Matrix | who appoints, what the term is, how removal differs, and which have the judges' protection |
| `s22-2` | new | The Election Commission | Ladder | Article 324, the multi-member question, the powers, and the case on the appointment Act of 2023 |
| `s22-3` | new | UPSC and the state commissions | Matrix | the differences a question tests: the SPSC report route, the joint commission, and the ex-officio chairman |
| `s22-5` | new | The Finance Commission | Ruler | the fifteen commissions on one rule, the 41 per cent share, and the award periods |
| `s22-4` | new | The CAG and the AG | Matrix | two offices often confused: duties, tenure, and who they report to |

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

**7 topics planned, 5 present, 2 absent.**

| topic | home | probe | status |
|---|---|---|---|
| The Election Commission | `s22-2` | `Election Commission` | covered |
| The UPSC and the state commissions | `s22-3` | `Public Service Commission` | covered |
| The Finance Commission as a body | `s22-1` | `Finance Commission` | covered |
| The CAG | `s22-4` | `Comptroller` | covered |
| The Attorney General | `s22-4` | `Attorney General` | ABSENT |
| Appointment, tenure and removal compared | `s22-1` | `removal` | covered |
| The Finance Commission, drawn as a ruler | `s22-5` | `Finance Commission` | covered |
| Madhya Pradesh's public service commission | `s22-3` | `Madhya Pradesh` | covered by M-001 |

## 13. Text plan

Body by body: who appoints, for how long, how removed, what it can do.

Teaching stations should run **200 to 360 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 8 | 0 | 0 |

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
| Matrix | 1 | 0 |
| Ladder | 1 | 0 |
| Ruler | 0 | 2 |
| Tile | 1 | 0 |
| Sheet | 1 | 1 |

**Planned but not present anywhere in the chapter: Tile, Matrix, Ladder.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 23-constitutional-bodies.html | `constitutional-bodies-fig-23-1` | Ruler | 4 | Fig 23.1 Figure 23.1. The constitutional bodies arranged by function: elections, recruitme |
| 2 | 23-constitutional-bodies.html | `constitutional-bodies-fig-23-2` | Sheet | 1 | Fig 23.2 Figure 23.2. The four safeguards of independence. Independence is secured by four |
| 3 | 23-constitutional-bodies.html | `constitutional-bodies-fig-23-3` | Ruler | 4 | Fig 23.3 Figure 23.3. The two fiscal bodies compared. The Finance Commission is advisory a |

## 16. Coverage verdict for this chapter

- Topics: 5 of 7 (71%).
- Carriers planned: 4. Carriers present: 1. Planned but absent: Tile, Matrix, Ladder.
- Figures in the chapter: 3, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


# Chapter 21 · Union Territories, Scheduled and Tribal Areas

**Display number.** 21  
**Files.** `22-uts-scheduled-tribal-areas.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 5 stations, 1525 words, 2 figures, counted from the implementor tree at `arena/fee670f7-mp at 9ec1943` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` with an id is the station unit.

## 1. The promise

Territory the Union administers itself, and the areas where the Constitution allows a different law.

## 2. What exists today

5 stations with semantic ids, 1,525 words, coverage 18%, the weakest single file in the book.

## 3. Stations measured, and what happens to each

### `22-uts-scheduled-tribal-areas.html` · 5 stations, 1525 words, 2 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `uts` | (no data-nav) | 340 | 1 | rebuild: semantic id, no sequence |
| 2 | `delhi` | (no data-nav) | 300 | 0 | rebuild: semantic id, no sequence |
| 3 | `schedules` | (no data-nav) | 350 | 1 | rebuild: semantic id, no sequence |
| 4 | `tables` | (no data-nav) | 383 | 0 | rebuild: semantic id, no sequence |
| 5 | `quiz` | (no data-nav) | 152 | 0 | rebuild: semantic id, no sequence |

### What each semantic id becomes in `22-uts-scheduled-tribal-areas.html`

| old id | becomes | note |
|---|---|---|
| `uts` | `s21-0 and s21-1` | split: the map and the UT matrix |
| `delhi` | `s21-1` | kept as a row of the matrix, with its own detail |
| `schedules` | `s21-2 and s21-3` | split into the Fifth and the Sixth |
| `tables` | `s21-2` | moved inside the Fifth Schedule grid |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

The Fifth and Sixth Schedules are described in two paragraphs. The 2019 reorganisation changed the map and is not here.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s21-0` | new | The map | Tile | the territories, the two schedules and the special provisions on one board |
| `s21-1` | new | The UT matrix | Matrix | each territory, its legislature or none, its High Court, and the Article that runs it |
| `s21-2` | new | The Fifth Schedule | Matrix | the scheduled areas, the Governor's report, the Tribes Advisory Council, and Paragraph 5 powers |
| `s21-3` | new | The Sixth Schedule | Matrix | the autonomous districts, their councils, and the states that carry them |
| `s21-5` | new | Madhya Pradesh's scheduled areas | Map | the state's scheduled districts drawn, with the Fifth Schedule administration named |
| `s21-4` | new | PESA 1996 | Flow | what the Act extends to scheduled areas and where its rules still wait |

## 6. Madhya Pradesh

The state's scheduled areas and the Fifth Schedule administration; the tribal districts are the examinable core for MPPSC.

## 7. Current affairs, two windows

One window; the 2019 reorganisation items are constitutional facts, so date them.

## 8. Examination feed

Prelims on the two schedules; MPPSC Mains on tribal administration.

## 9. Fact register and acceptance

New, about 55 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The two schedules as two grids.
- **Phase.** 2.
- **Blocked.** Bare text of the Fifth and Sixth Schedules.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**7 topics planned, 5 present, 2 absent.**

| topic | home | probe | status |
|---|---|---|---|
| Union Territories and the Article 239 framework | `s21-1` | `239` | covered |
| Delhi and Article 239AA | `s21-1` | `239AA` | covered |
| The Fifth Schedule and scheduled areas | `s21-2` | `Fifth Schedule` | covered |
| The Sixth Schedule and autonomous districts | `s21-3` | `Sixth Schedule` | covered |
| PESA and the tribal areas | `s21-4` | `PESA` | ABSENT |
| The 2019 reorganisation | `s21-1` | `2019` | covered |
| Madhya Pradesh's scheduled areas | `s21-5` | `Madhya Pradesh` | ABSENT |

## 13. Text plan

The schedule, the area, the exception. Tribal administration is explained through what the Governor may do.

Teaching stations should run **220 to 380 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 5 | 0 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s21-1` | Matrix | every union territory: legislature or none, High Court, the Article that runs it | matrix |
| `s21-2` | Matrix | the Fifth Schedule: areas, report, council, paragraph 5 powers | matrix |
| `s21-3` | Matrix | the Sixth Schedule: districts, councils, the states that carry them | matrix |
| `s21-5` | Map | Madhya Pradesh's scheduled areas on the state map | map with district boundaries |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Matrix | 3 | 0 |
| Ruler | 0 | 1 |
| Sheet | 0 | 1 |
| Map | 1 | 0 |

**Planned but not present anywhere in the chapter: Matrix, Map.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 22-uts-scheduled-tribal-areas.html | `uts-scheduled-tribal-areas-fig-22-1` | Ruler | 5 | Fig 22.1 Figure 22.1. The eight union territories and the form of government in each. Thre |
| 2 | 22-uts-scheduled-tribal-areas.html | `uts-scheduled-tribal-areas-fig-22-2` | Sheet | 1 | Fig 22.2 Figure 22.2. The two Schedules compared. The Fifth Schedule protects the tribal p |

## 16. Coverage verdict for this chapter

- Topics: 5 of 7 (71%).
- Carriers planned: 4. Carriers present: 0. Planned but absent: Matrix, Map.
- Figures in the chapter: 2, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


# Chapter 20 · Local Government

**Display number.** 20  
**Files.** `21-local-government.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 7 stations, 1502 words, 2 figures, counted from the implementor tree at `arena/fee670f7-mp at 9ec1943` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` with an id is the station unit.

## 1. The promise

The third tier: what the 73rd and 74th Amendments created, and what the states did with them.

## 2. What exists today

7 stations with semantic ids, 1,502 words, coverage 22%. 1,600 words for two constitutional amendments and 29 subjects.

## 3. Stations measured, and what happens to each

### `21-local-government.html` · 7 stations, 1502 words, 2 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `history` | (no data-nav) | 243 | 0 | rebuild: semantic id, no sequence |
| 2 | `structure` | (no data-nav) | 216 | 1 | rebuild: semantic id, no sequence |
| 3 | `73rd` | (no data-nav) | 297 | 0 | rebuild: semantic id, no sequence |
| 4 | `74th` | (no data-nav) | 251 | 1 | rebuild: semantic id, no sequence |
| 5 | `pesa` | (no data-nav) | 81 | 0 | rebuild: semantic id, no sequence |
| 6 | `exam` | (no data-nav) | 228 | 0 | rebuild: semantic id, no sequence |
| 7 | `quiz` | (no data-nav) | 186 | 0 | rebuild: semantic id, no sequence |

### What each semantic id becomes in `21-local-government.html`

| old id | becomes | note |
|---|---|---|
| `history` | `s20-0` | content kept, becomes the map |
| `structure` | `s20-1 and s20-2` | split into the 73rd and 74th grids |
| `73rd` | `s20-1` | kept |
| `74th` | `s20-2` | kept |
| `pesa` | `s20-1` | moved inside the 73rd grid as a row |
| `exam` | retired | items move to Chapter 27 |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

It is a skeleton. Panchayati Raj finances, the State Finance Commission and the district planning committees are all absent, and Madhya Pradesh is the state where panchayats have the most examinable record.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s20-0` | new | The map | Tile | urban and rural local government on one board, each with the Article and the schedule |
| `s20-1` | new | The 73rd in one grid | Matrix | Articles 243 to 243O, the compulsory and the optional provisions, the three lists and the 29 subjects |
| `s20-2` | new | The 74th in one grid | Matrix | Articles 243P to 243ZG, the types of urban body, and the twelfth schedule with its 18 subjects |
| `s20-3` | new | The State Finance Commission | Flow | constitution, its report, the action to be taken, and why the money does not always follow |
| `s20-4` | new | District planning | Flow | the Article 243ZD committee, its composition and its actual working |
| `s20-5` | new | Reservation and rotation | Ledger | the SC and ST seats, the chairperson rotation, and the two judgments on it |
| `s20-6` | new | Madhya Pradesh panchayats in fact | Scene | the state's panchayat elections and finance commission awards, staged in the gram sabha room |

## 6. Madhya Pradesh

The state's panchayat elections, its finance commission awards and the district planning committees; MPPSC asks this directly.

## 7. Current affairs, two windows

One window; local government news is institutional.

## 8. Examination feed

A frequent MPPSC Mains question and a steady Prelims feeder.

## 9. Fact register and acceptance

New, about 70 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The two grids, side by side.
- **Phase.** 1.
- **Blocked.** One Madhya Pradesh reference book, which this chapter needs more than any other.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**9 topics planned, 8 present, 1 absent.**

| topic | home | probe | status |
|---|---|---|---|
| The 73rd Amendment: Articles 243 to 243O | `s20-1` | `73rd` | covered |
| The Eleventh Schedule and its 29 subjects | `s20-1` | `Eleventh Schedule\|29 subjects` | covered |
| The 74th Amendment and the Twelfth Schedule | `s20-2` | `74th` | covered |
| The three-tier structure and the gram sabha | `s20-1` | `gram sabha\|Gram Sabha` | covered |
| Reservation of seats and rotation of chairpersons | `s20-5` | `reservation` | covered |
| The State Finance Commission | `s20-3` | `State Finance Commission` | covered |
| District planning committees | `s20-4` | `District Planning` | covered |
| PESA 1996 and the scheduled areas | `s20-1` | `PESA` | covered |
| Madhya Pradesh panchayats in fact | `s20-6` | `Madhya Pradesh` | ABSENT |

## 13. Text plan

Amendment by amendment, schedule by schedule. Numbers belong in the tables, not the prose.

Teaching stations should run **220 to 380 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 6 | 0 | 1 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s20-1` | Matrix | the 73rd: Articles 243 to 243O, compulsory and optional, in one grid | matrix |
| `s20-2` | Matrix | the 74th and the Twelfth Schedule, in one grid | matrix |
| `s20-3` | Flow | State Finance Commission: constitution, report, action taken, and where it stalls | flow |
| `s20-6` | Scene | the gram sabha in session: the open ground, the register, the quorum | session room, open air version, one frame |
| `s20-5` | Sheet | reservation and rotation, by seat and by year | sheet |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 1 | 0 |
| Matrix | 2 | 0 |
| Sheet | 1 | 0 |
| Scene | 1 | 0 |
| Other (unclassified) | 0 | 2 |

**Planned but not present anywhere in the chapter: Matrix, Flow, Scene, Sheet.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 21-local-government.html | `local-government-fig-21-1` | Other | 3 | Fig 21.1 Figure 21.1. The three tiers. Only two tiers are compulsory in every state. The G |
| 2 | 21-local-government.html | `local-government-fig-21-2` | Other | 2 | Fig 21.2 Figure 21.2. The two amendments and their commencement. The Seventy-third Amendme |

## 16. Coverage verdict for this chapter

- Topics: 8 of 9 (89%).
- Carriers planned: 5. Carriers present: 0. Planned but absent: Matrix, Flow, Scene, Sheet.
- Figures in the chapter: 2, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


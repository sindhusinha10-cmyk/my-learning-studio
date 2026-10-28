# Chapter 23 · Non-Constitutional Bodies

**Display number.** 23  
**Files.** `24-non-constitutional-bodies.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 17 stations, 8911 words, 10 figures, counted from the implementor tree at `arena/fee670f7-mp at 9ec1943` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` with an id is the station unit.

## 1. The promise

The bodies the Constitution does not create: what they are, what they can and cannot do, and who holds them.

## 2. What exists today

17 stations with semantic ids, 8,911 words, coverage 55%. The best built of the skeleton files.

## 3. Stations measured, and what happens to each

### `24-non-constitutional-bodies.html` · 17 stations, 8911 words, 10 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `triage` | (no data-nav) | 749 | 1 | rebuild: semantic id, no sequence |
| 2 | `niti` | (no data-nav) | 651 | 1 | rebuild: semantic id, no sequence |
| 3 | `nhrc` | (no data-nav) | 935 | 1 | rebuild: semantic id, no sequence |
| 4 | `shrc` | (no data-nav) | 391 | 0 | rebuild: semantic id, no sequence |
| 5 | `women` | (no data-nav) | 754 | 1 | rebuild: semantic id, no sequence |
| 6 | `cic` | (no data-nav) | 578 | 1 | rebuild: semantic id, no sequence |
| 7 | `cvc` | (no data-nav) | 393 | 0 | rebuild: semantic id, no sequence |
| 8 | `cbi` | (no data-nav) | 676 | 1 | rebuild: semantic id, no sequence |
| 9 | `lokpal` | (no data-nav) | 685 | 1 | rebuild: semantic id, no sequence |
| 10 | `nia` | (no data-nav) | 362 | 0 | rebuild: semantic id, no sequence |
| 11 | `ndma` | (no data-nav) | 460 | 1 | rebuild: semantic id, no sequence |
| 12 | `bci` | (no data-nav) | 330 | 0 | rebuild: semantic id, no sequence |
| 13 | `law` | (no data-nav) | 459 | 1 | rebuild: semantic id, no sequence |
| 14 | `delimitation` | (no data-nav) | 399 | 1 | rebuild: semantic id, no sequence |
| 15 | `mp` | (no data-nav) | 283 | 0 | rebuild: semantic id, no sequence |
| 16 | `live` | (no data-nav) | 439 | 0 | rebuild: semantic id, no sequence |
| 17 | `quiz` | (no data-nav) | 367 | 0 | rebuild: semantic id, no sequence |

### What each semantic id becomes in `24-non-constitutional-bodies.html`

| old id | becomes | note |
|---|---|---|
| `triage` | `s23-0` | kept, becomes the statutory, executive and judicial fork |
| `niti` | `s23-1` | kept, and it carries the bodies made by resolution |
| `nhrc` | `s23-2` | kept |
| `shrc` | `s23-3` | kept in place: the State commission stays a station of this chapter |
| `women` | `s23-4` | kept in place |
| `cic` | `s23-5` | kept |
| `cvc` | `s23-6` | kept |
| `cbi` | `s23-7` | kept |
| `lokpal` | `s23-8` | kept |
| `nia` | `s23-9` | kept |
| `ndma` | `s23-10` | kept |
| `bci` | `s23-11` | kept |
| `law` | `s23-12` | kept |
| `delimitation` | `s23-13` | kept |
| `mp` | `s23-14` | kept and extended to the three state commissions |
| `live` | `s23-15` | kept, becomes the current affairs station |
| `quiz` | retired | items move to Chapter 27, so `s23-16` stays empty until then |

**Why this numbering, and not an earlier one.** An earlier draft of this table moved the State commissions to `s23-18` and pushed the State station to `s23-15`, which left `s23-12` to `s23-14` unused and made every station after `s23-2` one step off the order in which the sections actually stand in `24-non-constitutional-bodies.html`. The page order wins, because the builder places blocks by section and never by rank in a plan. The station ids above now run one to one with the seventeen sections of the page, in the page's own order, and `00-STATION-MAP-ANSWERED.md` records the same numbering.

## 4. What is missing

Mostly polish. The statutory and executive distinction needs to be the spine rather than a note, and the state bodies are thin.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s23-0` | new | Statutory, executive and judicial | Fork | three kinds of body, three kinds of power, one rule for each |
| `s23-3` | extend | The State Human Rights Commission | Ledger | the 1993 Act, the 2019 amendment, the one year bar and the State's own record |
| `s23-4` | extend | The State Women's Commission | Ledger | the 1990 Act, the chair, and what it can and cannot order |
| `s23-14` | extend | Madhya Pradesh's own bodies | Ledger | the State Human Rights Commission, the State Information Commission, the State Women's Commission and the vigilance establishment, with their record |

## 6. Madhya Pradesh

s23-14 is the State station and carries the three State commissions and the vigilance establishment; s23-3 and s23-4 keep the national design of those two commissions, so the reader meets the model before the State's copy of it.

## 7. Current affairs, two windows

Two windows; the CBI consent question and the lokpal record are the recurring items.

## 8. Examination feed

Prelims on which body is constitutional and which is not, a standard trap pair.

## 9. Fact register and acceptance

New, about 60 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** Already largely built; the statutory fork is the addition.
- **Phase.** 2.
- **Blocked.** None.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**10 topics planned, 9 present, 1 absent.**

| topic | home | probe | status |
|---|---|---|---|
| Statutory, executive and judicial bodies | `s23-0` | `statutory\|executive body` | covered |
| NITI Aayog | `niti` | `NITI` | covered |
| The National Human Rights Commission | `nhrc` | `NHRC\|Human Rights Commission` | covered |
| The information commissions | `cic` | `Information Commission` | covered |
| The CVC | `cvc` | `Vigilance` | covered |
| The CBI and consent | `cbi` | `CBI` | covered |
| The Lokpal | `lokpal` | `Lokpal` | covered |
| The NIA | `nia` | `NIA` | ABSENT |
| The NDMA | `ndma` | `NDMA\|Disaster Management` | covered |
| State commissions in Madhya Pradesh | `mp` | `Madhya Pradesh` | covered |

## 13. Text plan

The strongest skeleton: statutory against constitutional, body by body, with the power and its limit.

Teaching stations should run **200 to 380 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 11 | 6 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s23-0` | Fork | statutory, executive and judicial: three kinds of body, three kinds of power | fork |
| `cbi` | Flow | the CBI consent question from state refusal to court | flow |
| `mp` | Scene | the state commissions at work: the office, the complaint counter, the file | fact room, one frame |
| `nhrc` | Ladder | the NHRC's jurisdiction from complaint to recommendation | ladder |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 1 | 0 |
| Fork | 1 | 0 |
| Ladder | 1 | 0 |
| Ruler | 0 | 4 |
| Sheet | 0 | 2 |
| Scene | 1 | 0 |
| Other (unclassified) | 0 | 4 |

**Planned but not present anywhere in the chapter: Fork, Flow, Scene, Ladder.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-1` | Ruler | 16 | Fig 24.1 Figure 24.1. Ladder of instruments. The three columns are ordered by the difficul |
| 2 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-2` | Other | 3 | Fig 24.2 Figure 24.2. Comparison plate. Four attributes separate the two bodies, and the f |
| 3 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-3` | Other | 1 | Fig 24.3 Figure 24.3. Appointment chain and jurisdiction plate. The committee is broad, th |
| 4 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-4` | Ruler | 5 | Fig 24.4 Figure 24.4. Timeline of the four social sector commissions. The gap between 1990 |
| 5 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-5` | Other | 3 | Fig 24.5 Figure 24.5. Process plate. The appeal is the instrument, and the penalty is the  |
| 6 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-6` | Ruler | 5 | Fig 24.6 Figure 24.6. Jurisdiction plate. The two doors are held by different authorities, |
| 7 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-7` | Sheet | 1 | Fig 24.7 Figure 24.7. Jurisdiction plate. The Lokpal may inquire into the conduct of the P |
| 8 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-8` | Sheet | 2 | Fig 24.8 Figure 24.8. Hierarchy plate. The Act places the political authority at the top a |
| 9 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-9` | Other | 1 | Fig 24.9 Figure 24.9. Pipeline plate. The route has four stages and only the last produces |
| 10 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-24-10` | Ruler | 11 | Fig 24.10 Figure 24.10. Timeline plate. Three commissions redrew the boundaries after each |

## 16. Coverage verdict for this chapter

- Topics: 9 of 10 (90%).
- Carriers planned: 4. Carriers present: 0. Planned but absent: Fork, Flow, Scene, Ladder.
- Figures in the chapter: 10, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


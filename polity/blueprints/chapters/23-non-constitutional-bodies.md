# Chapter 23 · Non-Constitutional Bodies

**Display number.** 23  
**Files.** `24-non-constitutional-bodies.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 21 stations, 14301 words, 16 figures, counted from the implementor tree at `fee670f7-mp@0511aed` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` carrying `data-nav` is the station unit.

## 1. The promise

The bodies the Constitution does not create: what they are, what they can and cannot do, and who holds them.

## 2. What exists today

17 stations with semantic ids, 8,911 words, coverage 55%. The best built of the skeleton files.

## 3. Stations measured, and what happens to each

### `24-non-constitutional-bodies.html` · 21 stations, 14301 words, 16 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s23-0` | Three kinds of body | 592 | 1 | keep |
| 2 | `s23-1` | Bodies made by resolution | 611 | 1 | keep |
| 3 | `s23-2` | The National Human Rights Commission | 869 | 1 | keep |
| 4 | `s23-3` | The State Human Rights Commission | 776 | 1 | keep |
| 5 | `s23-4` | Three commissions on one matrix | 772 | 1 | keep |
| 6 | `s23-17` | The National Commission for Protection of Child Rights | 343 | 0 | keep |
| 7 | `s23-18` | The National Commission for Minorities | 304 | 0 | keep |
| 8 | `s23-5` | The information chain | 947 | 1 | keep |
| 9 | `s23-6` | The Central Vigilance Commission | 809 | 1 | keep |
| 10 | `s23-7` | The CBI and the consent door | 825 | 1 | keep |
| 11 | `s23-8` | The Lokpal | 867 | 1 | keep |
| 12 | `s23-9` | The NIA | 740 | 1 | keep |
| 13 | `s23-10` | The National Disaster Management Authority | 657 | 1 | keep |
| 14 | `s23-11` | Who may strike a person off | 653 | 1 | keep |
| 15 | `s23-12` | The Law Commission of India | 657 | 1 | keep |
| 16 | `s23-19` | The ledger of instruments and tenures | 688 | 0 | keep |
| 17 | `s23-13` | Delimitation | 717 | 1 | keep |
| 18 | `s23-14` | Madhya Pradesh's five bodies | 866 | 1 | keep |
| 19 | `s23-15` | Two windows | 1081 | 1 | keep |
| 20 | `s23-16` | Questions | 421 | 0 | keep |
| 21 | `s23-17` | Current affairs | 106 | 0 | keep |

### What each semantic id becomes in `24-non-constitutional-bodies.html`

| old id | becomes | note |
|---|---|---|
| `triage` | `s23-0` | kept, becomes the statutory, executive and judicial fork |
| `niti` | `s23-1` | kept |
| `nhrc` | `s23-2` | kept |
| `shrc` | `s23-18` | state commission, moved to the Madhya Pradesh station |
| `women` | `s23-18` | moved to the state station |
| `cic` | `s23-3` | kept |
| `cvc` | `s23-4` | kept |
| `cbi` | `s23-5` | kept |
| `lokpal` | `s23-6` | kept |
| `nia` | `s23-7` | kept |
| `ndma` | `s23-8` | kept |
| `bci` | `s23-9` | kept |
| `law` | `s23-10` | kept |
| `delimitation` | `s23-11` | kept |
| `mp` | `s23-15` | kept and extended to the three state commissions |
| `live` | `s23-16` | kept, becomes the current affairs station |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

Mostly polish. The statutory and executive distinction needs to be the spine rather than a note, and the state bodies are thin.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s23-0` | extend | Statutory, executive and judicial | Fork | three kinds of body, three kinds of power, one rule for each |
| `s23-18` | extend | The state's own bodies | Ledger | the state human rights commission, the state information commission and the state women's commission, with their record |

## 6. Madhya Pradesh

s23-15 exists and is the strongest MP station in the book; extend it to the three state commissions.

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

**10 topics planned, 10 present, 0 absent.**

| topic | home | probe | status |
|---|---|---|---|
| Statutory, executive and judicial bodies | `s23-0` | `statutory\|executive body` | covered |
| NITI Aayog | `s23-1` | `NITI` | covered |
| The National Human Rights Commission | `s23-2` | `NHRC\|Human Rights Commission` | covered |
| The information commissions | `s23-5` | `Information Commission` | covered |
| The CVC | `s23-6` | `Vigilance` | covered |
| The CBI and consent | `s23-7` | `CBI` | covered |
| The Lokpal | `s23-8` | `Lokpal` | covered |
| The NIA | `s23-9` | `NIA` | covered |
| The NDMA | `s23-10` | `NDMA\|Disaster Management` | covered |
| State commissions in Madhya Pradesh | `s23-14` | `Madhya Pradesh` | covered |

## 13. Text plan

The strongest skeleton: statutory against constitutional, body by body, with the power and its limit.

Teaching stations should run **200 to 380 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 4 | 16 | 1 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s23-0` | Fork | statutory, executive and judicial: three kinds of body, three kinds of power | fork |
| `s23-7` | Flow | the CBI consent question from state refusal to court | flow |
| `s23-14` | Scene | the state commissions at work: the office, the complaint counter, the file | fact room, one frame |
| `s23-2` | Ladder | the NHRC's jurisdiction from complaint to recommendation | ladder |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 1 | 7 |
| Fork | 1 | 0 |
| Ladder | 1 | 0 |
| Ruler | 0 | 7 |
| Scene | 1 | 0 |
| Other (unclassified) | 0 | 2 |

**Planned but not present anywhere in the chapter: Fork, Scene, Ladder.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-1` | Flow | 3 | Fig 1 Three kinds of body, three kinds of power . Constitutional, statutory and executive, |
| 2 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-2` | Flow | 5 | Fig 2 Two desks with no statute behind them . NITI Aayog and the Law Commission, both crea |
| 3 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-3` | Flow | 3 | Fig 3 The human rights commission: reach, and the stamp at the end . Complaint, inquiry, f |
| 4 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-4` | Flow | 3 | Fig 4 The State commission, and the clock at the foot of the ladder . Five rungs from the  |
| 5 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-5` | Ruler | 6 | Fig 5 Three commissions, one answer in the remedy row . The human rights, women’s and back |
| 6 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-6` | Flow | 1 | Fig 6 The information chain, and what the Commission can and cannot do . Four statutory st |
| 7 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-7` | Ruler | 5 | Fig 7 Three that watch, and what each may actually do . The CVC, the CBI and the Lokpal at |
| 8 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-8` | Ruler | 4 | Fig 8 Two doors into a State, and only one of them asks . Consent under section 6 of the 1 |
| 9 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-9` | Flow | 1 | Fig 9 The Lokpal: five clocks and one exception . Complaint, preliminary inquiry, investig |
| 10 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-10` | Ruler | 4 | Fig 10 Two gates at one border: consent asked, and consent not . The CBI’s section 6 door  |
| 11 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-11` | Flow | 2 | Fig 11 The disaster ladder: three authorities and the force at the foot . The national, St |
| 12 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-12` | Other | 3 | Fig 12 The professional councils: the power to disqualify . The Bar Council of India and t |
| 13 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-13` | Ruler | 4 | Fig 13 The Law Commission on a ruler . 1955 to today, with the first resolution, the renew |
| 14 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-14` | Ruler | 9 | Fig 14 Why 2026 is not 2002: the delimitation ruler . The census marks, the two amendments |
| 15 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-15` | Ruler | 4 | Fig 15 Madhya Pradesh’s five bodies, as a ledger . The State commission, the human rights  |
| 16 | 24-non-constitutional-bodies.html | `non-constitutional-bodies-fig-16` | Other | 3 | Fig 16 Two windows, and the source beside each item . The six month and twenty four month  |

## 16. Coverage verdict for this chapter

- Topics: 10 of 10 (100%).
- Carriers planned: 4. Carriers present: 1. Planned but absent: Fork, Scene, Ladder.
- Figures in the chapter: 16, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


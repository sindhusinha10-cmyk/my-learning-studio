# Chapter 22 · Constitutional Bodies

**Display number.** 22  
**Files.** `23-constitutional-bodies.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 8 stations, 1578 words, 3 figures. Counted from the served HTML by `polity/blueprints/build_chapter_blueprints.py`; `h2` with an id is the station unit.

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
| `finance` | `s22-1` | moved inside the grid |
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

## 11. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


# Chapter 25 · Elections and the RPA

**Display number.** 25  
**Files.** `26-elections-rpa.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 6 stations, 1416 words, 3 figures. Counted from the served HTML by `polity/blueprints/build_chapter_blueprints.py`; `h2` with an id is the station unit.

## 1. The promise

How a country of this size votes, who may stand, who may be disqualified, and what the courts added.

## 2. What exists today

6 stations with semantic ids, 1,416 words, coverage 21%.

## 3. Stations measured, and what happens to each

### `26-elections-rpa.html` · 6 stations, 1416 words, 3 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `framework` | (no data-nav) | 116 | 0 | rebuild: semantic id, no sequence |
| 2 | `process` | (no data-nav) | 164 | 1 | rebuild: semantic id, no sequence |
| 3 | `disqualification` | (no data-nav) | 260 | 1 | rebuild: semantic id, no sequence |
| 4 | `cases` | (no data-nav) | 449 | 1 | rebuild: semantic id, no sequence |
| 5 | `exam` | (no data-nav) | 210 | 0 | rebuild: semantic id, no sequence |
| 6 | `quiz` | (no data-nav) | 217 | 0 | rebuild: semantic id, no sequence |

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
| `s25-0` | new | The map | Tile | the machinery, the statutes and the disqualification routes on one board |
| `s25-1` | new | The RPA 1950 and 1951 | Matrix | what each Act governs, section by section, and the difference a question tests |
| `s25-2` | new | Disqualification | Flow | Article 102 and 191, the RPA section 8 line, the Lily Thomas judgment, and the appeal that does not save the seat |
| `s25-3` | new | The reforms ladder | Ladder | each commission and judgment, from the 1990s to the electoral bond decision of 2024 |
| `s25-4` | new | The election machinery | Flow | the roll, the notification, the nomination, the poll, the count, and where the model code sits |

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

## 11. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


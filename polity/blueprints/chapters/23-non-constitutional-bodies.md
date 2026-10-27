# Chapter 23 · Non-Constitutional Bodies

**Display number.** 23  
**Files.** `24-non-constitutional-bodies.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 17 stations, 8911 words, 10 figures. Counted from the served HTML by `polity/blueprints/build_chapter_blueprints.py`; `h2` with an id is the station unit.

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
| `s23-0` | new | Statutory, executive and judicial | Fork | three kinds of body, three kinds of power, one rule for each |
| `s23-18` | new | The state's own bodies | Ledger | the state human rights commission, the state information commission and the state women's commission, with their record |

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

## 11. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.


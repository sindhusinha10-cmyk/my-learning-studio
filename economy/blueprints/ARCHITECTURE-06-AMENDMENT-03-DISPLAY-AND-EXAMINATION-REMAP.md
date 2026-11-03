# Architecture 06 Amendment 03: Display and Examination Remap

**Date:** 3 November 2026
**Branch:** `arena/861081c9-mp`
**Base:** `2d6729eedf14deb0fa4677bee14d0bb2e9fbe214`
**Authority:** Chief Architect ratification, `APPROVED DEFAULT`
**Role:** Auditor 2 control amendment. No production chapter HTML is edited by this amendment.

## 1. Decision executed

| Surface | Ratified home | Unit | Canonical source |
|---|---|---|---|
| Display 01 | National Income Aggregates | `SKU-CH01` | `economy/book/src/01-national-income-aggregates.html` |
| Display 02 | Price Indices and Macro Stability | `SKU-CH02` | `economy/book/src/02-price-indices-and-macro-stability.html` |
| Foundation Primer F00 | Economic Reasoning as planned front matter | No numbered chapter unit in this amendment | Crosswalk and the retained former coverage plan seed |

The former Display 02 national income scope becomes Display 01. The new Display 02 scope comes from `BLUEPRINT-V04-D02-PRICE-INDICES.md`. The former Display 01 Economic Reasoning scope is preserved as Foundation Primer F00. F00 is not a numbered display, is not counted in the 26 display core and is not counted in the 156 numbered stations.

## 2. Frozen counts preserved

| Control count | Position after Amendment 03 |
|---|---:|
| SpecKit units | 44 |
| Kilo unit stories | 199 |
| Reader product stories | 182 |
| Numbered displays in the station universe | 26 |
| Numbered stations | 156 |
| Numbered subtopics | 624 |
| Foundation Primer F00 subtopics preserved outside the numbered universe | 24 |

No persisted SpecKit ledger generator exists in the repository at the Amendment 03 base. The canonical TSV registers were therefore transformed in this single controlled amendment. No parallel registry was invented. The mapping truth is `economy/speckit/ARCHITECTURE-06-AMENDMENT-03-CROSSWALK-01.tsv`.

## 3. Station remap

### Display 01: National Income Aggregates

| New station | Title |
|---|---|
| `E01-S1` | GDP and GVA by production, income and expenditure |
| `E01-S2` | NDP, NNP and per capita income |
| `E01-S3` | Nominal, real, base year and deflator |
| `E01-S4` | Formal, informal and unorganised measurement |
| `E01-S5` | Advance, provisional and revised estimates |
| `E01-S6` | GSDP and district income in Madhya Pradesh |

These six stations and their 24 subtopics were moved from the former `E02` register rows. Their data forms, reader tasks, representation seeds, question duties and asset seeds were carried with them and rebound to the new canonical filename.

### Display 02: Price Indices and Macro Stability

| New station | Title |
|---|---|
| `E02-S1` | Consumer Price Index basket and measurement |
| `E02-S2` | Wholesale Price Index, Producer Price Index and pipeline pressure |
| `E02-S3` | Index of Industrial Production and industrial volume |
| `E02-S4` | Headline, food, fuel and core inflation |
| `E02-S5` | Flexible inflation targeting and the Monetary Policy Committee |
| `E02-S6` | Monetary and fiscal transmission |

Each station has four named subtopics in the crosswalk and in the reseeded subtopic registers. Reseeded means the D1 and D2 seed rows now carry the correct data form, evidence hunt, reader task, mathematics family, fact duty, current watch, representation family and asset seed. It does not mean D1 evidence has been found, D2 has been locked or a station has been built.

### Foundation Primer F00

The 24 former Economic Reasoning subtopics are preserved under `F00-S1` to `F00-S6`, with the same six station groupings:

1. Scarcity, choice and opportunity cost.
2. Demand, supply and elasticity.
3. Market failure, public goods and externalities.
4. The circular flow: households, firms, state and world.
5. Features of the Indian economy.
6. Growth against development and capability.

Every former subtopic has a crosswalk row. A `numbered_display_link` records the principal Display 01 or Display 02 teaching bridge where one exists. `F00_PRIMARY` means the primer remains the controlling home and the topic must not be treated as deleted merely because no numbered station owns it first. A later primer build requires its own unit and product story amendment. Until then, F00 is planned front matter under inventory control.

## 4. Registers synchronised

The amendment synchronises the architecture map, the station coverage ledger, the topic data matrix, subtopic blueprint, representation ledger, question coverage ledger, Mains answer ledger, current coverage matrix, visual density ledger, mathematics coverage ledger, fact and myth coverage ledger, topic research prompts, asset ledger, Omni queue, reader product story ledger, SpecKit unit ledger, SpecKit unit story ledger, RR-17, RR-18 and the two chapter unit specifications.

Historical prompts and progress entries retain the filenames that were true when written. They do not override this amendment.

## 5. Statistical base position

| Series | Current teaching position after Amendment 03 | Legacy treatment |
|---|---|---|
| National Accounts | 2022-23 | 2011-12 only inside a dated bridge |
| CPI | 2024 = 100 | 2012 only inside a dated bridge |
| IIP | 2022-23 | 2011-12 only inside a dated bridge |
| WPI | 2022-23 | 2011-12 only inside a dated bridge |
| PPI | 2022-23 | Earlier experimental or legacy treatment only from the deposited DPIIT method record |

Kilo may draft conceptually with `[DATA: FY24-25 PENDING]` while official releases are deposited and hashed. A pending marker preserves honesty. It does not satisfy a data, current evidence or acceptance gate.

## 6. Official deposit root

`economy/reference/official/` is the canonical root for new official deposits. The contract is `economy/reference/official/README.md`.

`economy/research/` remains the home of inventories and research registers. It is not the storage root. `economy/resource/official/` is superseded for new work. Files already registered under `economy/resource/exam/` remain at their recorded hashed paths until a migration proves the same SHA 256 at a new path.

## 7. Examination source lock split

`SKU-EXAM-01` is now a source lock test only. It passes only when all of the following counted evidence exists:

1. One official syllabus and one official notification for UPSC.
2. One official syllabus and one official notification for MPPSC.
3. One official Prelims paper and one official Mains paper for UPSC.
4. One official Prelims paper and one official Mains paper for MPPSC.
5. One official Prelims key for UPSC and one official Prelims key for MPPSC.
6. For every counted row: an official issuing authority, an official locator, an exact four digit exam year, a document title, an existing deposited file, a matching SHA 256 and a source opened date. A recorded byte count, where present, must match the deposited file.

Coaching compilations, solved paper books, PYQ notes, search results and remembered questions count zero. The checker names every missing minimum category by track, stage and document type. The production year set beyond the minimum lock is fixed from opened notifications; every absent year in that set must be reported in the research return and progress report.

`SKU-EXAM-01` no longer requires a `PYQ_OFFICIAL` question row. `PYQ_OFFICIAL` creation belongs to `SKU-PRELIMS-01`, after the source lock. In that unit, a `PYQ_OFFICIAL` row with no counted official paper path, no question locator or no key locator fails.

## 8. Checker duties added or clarified

The scoped checker now treats the ratified Display 01 and Display 02 homes as canonical for those two displays. A build under another filename does not satisfy the unit when the canonical file is absent or when the station register is pointed away from the ratified home.

For Displays 01 and 02, the checker also fails stale current base treatment and a served station whose source note names only a publisher without an exact release, table, page, paragraph, resolution or legal locator. A visible pending data marker may explain an undeposited value, but it does not convert generic sourcing into a locator for legal, method or institutional claims that can already be cited exactly.

Negative tests cover a wrong canonical filename, a missing station anchor, stale base wording, a generic source locator and a coaching only examination deposit.

## 9. Kilo position after this amendment

Kilo may now rebuild the two existing draft files under their ratified names. The amendment does not increase their status. At the Kilo return last audited, Display 01 had three stations and Display 02 had five stations; neither had the required SVG or table evidence and neither was accepted.

Kilo remains responsible for the source shelf repairs, the duplicate PDF deletion in the tracked tree, OCR and contents mapping, official statistical deposits, official examination deposits, six station rebuilds, calculations, static print proof and a return no higher than `DEV_DONE` or `SUBMITTED FOR AUDIT`.

## 10. Acceptance boundary

This amendment closes the registry conflict that made the ratified filenames unscoreable under `SKU-CH01` and `SKU-CH02`. It also closes the design conflict that forced `PYQ_OFFICIAL` rows at examination source lock.

It does not close any Economy display. No display is `ACCEPTED`, no display is `FINAL` and Volume 4 is not `READY FOR AUDIT`.

# Architecture 06 Amendment 02: SpecKit Units and Missing Carriers

**Date:** 3 November 2026

**Branch:** `arena/861081c9-mp`

**Independent review:** Auditor 1, planner commit `f965a8b760c2989e64af021e69fb1731e6539d0f`

**Review file:** `polity/audit/AUDIT-ECONOMY-ARCH06-INDEPENDENT-01.md` on `arena/edcf8c4f-mp`

**Auditor 1 verdict:** Architecture 06 requires a patch. The schemas, ID spine and four station traces are measured as correct subject to the listed repairs.

**Amendment status:** Control patch issued for independent rerun. This amendment does not accept Architecture 06 and does not authorise chapter prose.

## 1. Decision

Economics production is now divided into 44 individual SpecKit units. Each unit has one specification file, one ledger row, named Kilo user stories, positive and negative tests, human proof, doubt escalation and one return report format.

| Unit class | Count | IDs |
|---|---:|---|
| Control | 1 | `SKU-CTRL-01` |
| Source and examination | 2 | `SKU-SRC-01`, `SKU-EXAM-01` |
| Research and evidence systems | 7 | `SKU-RES-01`, `SKU-DATA-01`, `SKU-MATH-01`, `SKU-TERM-01`, `SKU-FACT-01`, `SKU-CURR-01`, `SKU-SCHEME-01` |
| Visual, question and Mains systems | 3 | `SKU-VIS-01`, `SKU-PRELIMS-01`, `SKU-MAINS-01` |
| Chapter units | 26 | `SKU-CH01` to `SKU-CH26` |
| Generated and reader units | 4 | `SKU-GEN27-01`, `SKU-GEN28-01`, `SKU-BACK-01`, `SKU-BUILD-01` |
| Freeze | 1 | `SKU-FREEZE-01` |

The catalogue is `economy/speckit/UNIT-INDEX-01.md`.

The machine readable unit system is:

- `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`
- `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`
- `economy/work/speckit_unit_check.py`

The existing product story ledger remains authoritative for reader outcomes. It contains 26 chapter stories and 156 station stories. The new unit story ledger contains 199 Kilo implementation stories. The two ledgers answer different questions and must not be added together as completed work.

## 2. Unit contract

Every unit file uses the same twelve sections:

1. Purpose.
2. Scope and IDs.
3. Inputs.
4. Outputs.
5. Kilo user stories.
6. Implementation tasks.
7. Acceptance criteria.
8. Test, rework and retest loop.
9. Negative fixtures.
10. Human proof.
11. Doubt escalation.
12. Return report.

A unit story is not a general instruction. It names a persona, action, benefit, implementation tasks, acceptance threshold, scoped command, negative fixture and human proof.

Kilo works one unit at a time within a lane. Parallel lanes may work on different units only where the unit ledger names them parallel safe and shared file ownership remains with the integration lane.

## 3. Test law

The checker has two modes.

### Design mode

```text
python3 economy/work/speckit_unit_check.py --mode design
```

Design mode proves that the package is internally traceable. It checks unit files, dependencies, product stories, unit stories, scoped commands and negative fixture language. It does not prove that content exists.

### Implementation mode

```text
python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --mode implementation
```

Implementation mode is strict at unit scope. It fails while the unit source, evidence rows, ledger state or generated output is absent. It is the positive acceptance command for an individual Kilo return.

The global command remains regression during production:

```text
python3 economy/work/audit_economy.py --allow-incomplete
```

That command may not be described as a production pass. `SKU-FREEZE-01` binds the strict global audit without the incomplete allowance.

## 4. Story rebinding

Auditor 1 measured one acceptance command across all 182 product stories. That command returned zero on an empty book. Amendment 02 replaces it as follows.

| Story level | Binding |
|---|---|
| Chapter | Scoped chapter unit implementation check, followed by global regression |
| Station | Scoped chapter unit implementation check with the exact station argument, followed by global regression |
| Kilo unit story | Scoped implementation check for its own unit |
| Final freeze | Strict global audit at one pushed commit |

Every product and unit negative test now requires a copied fixture to exit non zero for the stated reason. The main harness treats a vague story command or a negative test without that requirement as a structural failure.

## 5. Number carrier repairs

The number ledger and census are amended in five respects.

### Geography agreement

A computed row fails when its input rows disagree on geography and the computed row lacks an explicit comparison basis. An explicit basis requires a comparison group, a comparability note and a row geography naming every input geography.

A computed row also fails when its single input geography differs from the row geography without that basis.

### Coverage count

One number ID may not cover more visible data values than the number of distinct IDs declared at the covering element. A table must declare its values at cell, row or component level with matching IDs.

### Exemption scope

`data-number-exempt` applies only to the direct text of the element carrying it. Descendant elements require their own number IDs or their own reasoned exemption.

### Visibility

The census now treats controlled small counts, controlled number words and accessible attribute text as potential data values. Human proof remains responsible for runtime generated values and chart geometry drawn without accessible labels.

### Dates and series

Verified number rows require a valid future review date. Verified current rows and current model questions fail after review. `BACK_SERIES_PENDING_DECEMBER_2026` is a valid honest state. A national accounts row may not claim an official linked back series before the December 2026 source state and an opened back series title.

## 6. Vintage amendment

The detailed freeze in `NUMBER-AND-DATA-VALUE-SYSTEM-01.md` now includes WPI and PPI. It records release dates, the previous CPI base, the corrected IIP position and the pending national accounts back series.

The governing official files remain locators until Kilo deposits and hashes them in `SKU-SRC-01`. A locator is not a deposited source.

The priority official pack for Display 02 and Display 07 is:

1. National Accounts 2022-23 release and FAQ.
2. ACNAS material available in place of a confirmed Sources and Methods volume.
3. CPI base 2024 release, FAQ and annexure.
4. IIP base 2022-23 FAQ and release material.
5. WPI and PPI base 2022-23 release of 15 June 2026, including linking factor material.

## 7. Carrier completion

### Mathematics

`MATHEMATICS-COVERAGE-LEDGER-01.tsv` now contains:

- `formula_text`
- `symbol_table`
- `unit_of_result`

A researched derivation row must populate all three. A no derivation row must begin `formula_text` with `NO_FORMULA:` and state the reason.

### Fact check

`FACT-CHECK-LEDGER-01.tsv` now contains `source_page_or_table`. A verdict without a reopenable page or table fails.

### Current evidence

`CURRENT-EVIDENCE-LEDGER-01.tsv` now contains:

- `indicator_or_series`
- `base_year_or_price_basis`
- `series_vintage`
- `release_status`
- `release_date`
- `source_page_or_table`

A policy event may use `NOT_APPLICABLE` only with an explanatory note.

### Representation

`SUBTOPIC-REPRESENTATION-LEDGER-01.tsv` now contains:

- `subtopic_specific_difference`
- `scene_override_reason`
- `d2_lock_status`

All 624 starting rows are explicitly `SEED_NOT_LOCKED`. The starting assignments are hypotheses for D1 and D2. They are not completed visual design.

A D2 locked station must state four distinct subtopic differences. A scene requirement may use an account carrier only with a specific override reason.

### Terms and Hindi

`TERM-AND-GLOSSARY-LEDGER-01.tsv` is the term level carrier. It records English and Hindi definitions, Devanagari, false friends, symbols, formula and number links, source page and proof status.

### Source inventories

Two inventories separate official data sources and examination documents from the book manifest:

- `OFFICIAL-SOURCE-INVENTORY-01.tsv`
- `EXAMINATION-SOURCE-INVENTORY-01.tsv`

Verified official and deposited examination rows are checked against file existence and SHA-256.

### Build provenance

`BUILD-PROVENANCE-LEDGER-01.tsv` records build time, source commit, builder, command, input hashes, output path, output hash, unit IDs and output bytes. A generated file without a provenance row is not a controlled release output.

## 8. Chapter unit shape

Each chapter unit contains a station table generated from the canonical matrix and subtopic blueprint. The table names:

- Six station IDs and titles.
- Twenty four subtopic IDs and titles.
- Data form.
- First evidence to find.
- Reader task.
- Seed master visual.
- Failure mode.

The seed master visual remains a D1 hypothesis. D2 may replace it when the evidence form requires another carrier. The reason is recorded in the representation and asset rows.

Each chapter unit has five Kilo stories:

1. D1 evidence.
2. D2 design lock.
3. D3 chapter and asset build.
4. Current and examination bridges.
5. D4 proof, rework and report.

Display 02 remains the calibration chapter. Other chapter D1 and D2 work may be prepared in lanes. D3 mass prose remains subject to the Display 02 sequence unless the Chief Architect or Auditor 2 issues a narrower written exception.

## 9. Source position at amendment

A fresh branch scan found no additional Economics book on the fetched principal branches. The audited local worktree also contained no unreported Economics deposit.

| Layer | Designed | Evidence backed |
|---|---:|---:|
| Books | 14 manifest rows | 0 deposited |
| SpecKit units | 44 | 1 control unit at implementation pass |
| Kilo unit stories | 199 | 4 control stories at DEV_DONE state |
| Product stories | 182 | 0 accepted |
| Stations | 156 | 0 accepted |
| Subtopics | 624 | 0 at D1 |
| Research requests | 42 | 1 result received, 0 ingested |
| Number rows | Schema ready | 0 |
| Term rows | Schema ready | 0 |
| Chapter drafts | 26 planned | 0 |

Unit counts are design controls. They are not production progress.

## 10. Execution sequence

1. Independent rerun of `SKU-CTRL-01` seeded fixtures.
2. `SKU-SRC-01` and `SKU-EXAM-01` in parallel.
3. `SKU-RES-01` ingestion and Display 02 D1 slice.
4. `SKU-DATA-01`, mathematics, fact, term and current scoped slices for Display 02.
5. Display 02 D2 lock.
6. Display 02 D3 gold calibration.
7. Module opener chapter units in seven lanes.
8. Remaining chapter units in lane order.
9. Prelims, Mains, generated apparatus and reader units.
10. Freeze unit.

## 11. Decisions requested

The Chief Architect is requested to decide the following in writing:

1. Whether Architecture 06, as amended, is accepted as architecture after independent rerun.
2. The named countersigning reviewer with no authorship of Architecture 06.
3. Whether the official priority pack is mandatory before Display 02 D1 acceptance.
4. Whether any manifest amendment is authorised if more than 14 books are deposited.
5. Whether chapter D1 and D2 preparation may proceed in all lanes while D3 remains limited to Display 02.

Silence does not relax the source gate.

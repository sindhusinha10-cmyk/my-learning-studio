# Option B parity fixtures 01

**Prepared by:** Auditor 2, branch `arena/861081c9-mp`

**For:** The Implementor on `arena/fee670f7-mp` and the Planner on `arena/edcf8c4f-mp`

**Planner authority read:** `polity/blueprints/FINAL-IMPLEMENTOR-MASTER-PROMPT.md`, version 2, at planner commit `3745e5b8c023b8f5a15a8a58d3cda302043ae262`

**Implementor base read at design:** `3af77823869c2cc36927024656ba7eed11c199e3`

**Later implementor head docketed in Audit 06:** `7755b4fdb89c57a82c4c765f940cb2c84251236c`

**Scope:** Indian Polity generated Back Matter B.1 to B.4 after Display Chapter 28, Mains Answer Lab.

## Status

This folder is an auditor test packet. It is not production code, not a served page, and not evidence that P41 or P42 is complete.

The miniature generator and reference checker define the behaviour that the production `tools/build_capstone.py` and `tools/check_parity.py` must reproduce. The implementor may copy the test behaviour by path from the Auditor commit named in the return. The implementor must not copy a synthetic fixture fact into a served page.

All names, dates, measures, cases and Article identifiers in the registers are synthetic fixture values. They test transfer only.

## File map

| Path | Purpose |
|---|---|
| `registers/office.tsv` | Miniature canonical source for B.1 office cards |
| `registers/articles.tsv` | Miniature canonical source for B.2 Article index |
| `registers/amendments.tsv` | Miniature canonical source for B.3 amendments register |
| `registers/doctrines.tsv` | Miniature canonical source for B.4 doctrine index |
| `book-src/fixture-stations.html` | Miniature teaching station ID universe |
| `fixture_generator.py` | Deterministic generator for the clean fixture |
| `generated/clean/` | Clean generated output. Every checker run must exit 0. |
| `generated/drifted/` | Deliberately drifted output. Every checker run must exit 1. |
| `expected-drift.tsv` | Mutation and expected failure code map |
| `check_parity_prototype.py` | Reference checker that defines the expected reports |
| `run_fixture_audit.py` | End to end fixture audit used by Auditor 2 |

## Canonical register contract

Each register is tab separated and carries these control columns:

1. `source_row_id`: the stable canonical row identity.
2. `generation_status`: either `included` or `excluded`.
3. `exclusion_reason`: required for every excluded row.
4. `teaching_station_ids`: one or more station IDs, separated by a semicolon.

Each register then carries its part specific fields. A production register also carries the source locator, source class, status and review fields required by its subject schema. Those source truth fields are not removed merely because a generated revision row prints fewer reader fields.

Canonical source IDs must be unique. An included row must name at least one teaching station. An excluded row must say why it is excluded.

## Generated row contract

Every generated body row must expose three machine hooks:

1. `data-source-row-id` on the row element.
2. `data-station-ids` on the row element.
3. `data-field` on each compared cell, with the exact canonical column name.

The fixture table also carries `data-parity-register`. A production design may use an equivalent sidecar or attribute scheme only if the planner amends the fixture contract and every expected failure still has a discriminating test.

Visible page design is not prescribed by this packet. Identity, completeness, field transfer and station resolution are prescribed.

## Planner seven rule mapping

| Planner rule | Fixture proof |
|---|---|
| 1. Read the canonical register and generated file by named path | The reference checker requires explicit register, generated, book source and generator paths and prints each path |
| 2. Fail on a generated row with no source row ID | Drifted office fixture contains a body row with no `data-source-row-id` |
| 3. Fail on a missing source row unless excluded with a reason | Clean fixtures omit one excluded row per register. Drifted office fixture omits included `OFF-FIX-002` and generates excluded `OFF-FIX-003` |
| 4. Fail where a generated date, number, Article, case or status differs | Drifted fixtures mutate a tenure date, Article status and ID, amendment commencement and effect, bench strength and later status |
| 5. Fail where a teaching station ID does not resolve | Drifted office fixture uses `fix-office-404`, which is absent from `book-src/` |
| 6. Print register and generator content hashes | The reference checker prints SHA-256 for the register, generated file and generator |
| 7. Pass one clean fixture and fail one drifted fixture, both committed | `generated/clean/` and `generated/drifted/` cover all four generated parts |

The reference checker also fails duplicate canonical IDs, duplicate generated rows, duplicate generated fields, missing compared fields, orphan generated rows, unknown generation status and excluded rows without a reason.

## Clean fixture expectation

Each part has three canonical rows: two included and one excluded. Each clean generated file therefore has two body rows.

The end to end audit must prove:

1. A fresh run of `fixture_generator.py` reproduces the committed clean files byte for byte.
2. The reference checker exits 0 for all four clean pairs.
3. The reference checker exits 1 for all four drifted pairs.
4. Every expected code in `expected-drift.tsv` appears in the relevant drifted report.
5. Every clean report prints register, generated and generator SHA-256 values.

Run the complete audit from this folder:

```text
python3 run_fixture_audit.py
```

Expected final line:

```text
run_fixture_audit.py: clean pass and drifted failures proved, exit 0
```

## Production adoption rule

P42 is not complete merely because this prototype passes. The production return must show:

1. `tools/build_capstone.py` and `tools/check_parity.py` on the fee branch.
2. The production checker passing these clean fixtures and failing these drifted fixtures, or planner approved equivalents with the same mutation coverage.
3. Production canonical register paths and generated file paths in every report.
4. Register and generator SHA-256 values in every report.
5. A clean regeneration of B.1 to B.4 with zero parity failures after the canonical teaching artefacts exist.

Parity does not prove that a canonical fact is true. It does not prove source quality, rendered legibility, station depth, copy register or human readability. Those remain separate gates.

## Milestone standby protocol

Auditor 2 will audit each pushed implementor milestone against its exact parent and full return commit.

### Workstream 1, Register Scrub

The return must name every changed authored source file, the correct build command for its surface, before and after register rates for all 14 pages, and unpiped exits for the applicable build checks, `check_all.py`, `nodash.py`, `register_check.py --strict` and `check_copy.py`.

### Workstream 2, Figure Rebuilds

The return must keep the figcheck scopes separate, report the rendered counts as occurrences and distinct slugs without interchanging them, and provide the human proof record by figure slug. Hand plates, page plates, room plates, bench plates and storyboards require full size individual review in the return audit.

### Gap milestones

The return must start with `GAP-RECHECK-01.tsv`, the four state classification, the correct home and station ID for every row, and the source pack used for each partial or absent row. A generated revision row never closes a teaching gap.

No milestone receives a score change from a message, a local hash or an unpushed branch. The score changes only after Auditor 2 measures a reachable tree.

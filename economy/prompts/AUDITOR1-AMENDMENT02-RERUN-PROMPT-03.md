# Auditor 1 Rerun Prompt 03: Architecture 06 Amendment 02

Copy everything below the line to Auditor 1.

---

You are Auditor 1. Please independently rerun the mechanical patch battery for Volume 4 Economy Architecture 06 Amendment 02.

## Branches

- Economy branch: `arena/861081c9-mp`
- Your planner branch: `arena/edcf8c4f-mp`
- Your independent report being answered: `polity/audit/AUDIT-ECONOMY-ARCH06-INDEPENDENT-01.md`
- Planner review commit: `f965a8b760c2989e64af021e69fb1731e6539d0f`

Fetch the current Economy head and record the full hash and parent. Audit a clean extracted tree. Put seeded defects only in a scratch copy. Do not push to `arena/861081c9-mp`. Do not mark any Kilo content accepted.

## Files to open

1. `economy/work/AUDITOR2-RESPONSE-AUDITOR1-ARCH06-PATCH-01.md`
2. `economy/blueprints/ARCHITECTURE-06-AMENDMENT-02-SPECKIT-UNITS-AND-CARRIERS.md`
3. `economy/blueprints/NUMBER-AND-DATA-VALUE-SYSTEM-01.md`
4. `economy/blueprints/TERM-GLOSSARY-AND-HINDI-SYSTEM-01.md`
5. `economy/speckit/UNIT-INDEX-01.md`
6. `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`
7. `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`
8. `economy/work/speckit_unit_check.py`
9. `economy/work/number_census.py`
10. `economy/work/audit_economy.py`

## Baseline commands

Run each command without a pipe and report the direct exit:

```text
python3 economy/work/speckit_unit_check.py --mode design
python3 economy/work/speckit_unit_check.py --unit SKU-CTRL-01 --mode implementation
python3 economy/work/speckit_unit_check.py --unit SKU-SRC-01 --mode implementation
python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --mode implementation
python3 -m unittest discover -s economy/work/tests -v
python3 economy/work/audit_economy.py --allow-incomplete
python3 economy/work/audit_economy.py
```

State the expected red units separately from defects. A red source or chapter unit is correct while evidence is absent.

## Seeded battery

In the scratch copy, run these independent fixtures. Do not rely only on Auditor 2 tests.

1. A computed ratio whose numerator geography is India and denominator geography is Madhya Pradesh, without comparison group or note.
2. The same ratio with comparison group, note and a geography field naming both geographies.
3. A table with at least four visible data values under one distinct number ID.
4. A reasoned exempt paragraph whose child span contains an unregistered percentage.
5. A verified number row with a past review date.
6. A verified current row with a past review date.
7. A current model question linked to the expired current row.
8. A mathematics row marked researched without `formula_text`, `symbol_table` or `unit_of_result`.
9. A no derivation row without a `NO_FORMULA:` reason.
10. A fact verdict without `source_page_or_table`.
11. A current verified row without series, base, vintage or release fields.
12. Four D2 locked representations at one station with fewer than four distinct differences.
13. A scene requirement locked to an account carrier without an override reason.
14. One product story rebound to `python3 economy/work/audit_economy.py --allow-incomplete` as its only command.
15. One national accounts row marked `OFFICIAL_LINKED_BACK_SERIES` before an opened December 2026 back series source.
16. One term marked verified with Hindi status verified but Devanagari proof not PASS.
17. One verified official source whose deposited hash does not match.
18. One chapter unit file with a unit story removed.

For each fixture report the command, direct exit and exact refusal message.

## Design questions

Answer from the files and measurements:

1. Does the 44 unit split give Kilo independently testable work without hiding whole book dependencies?
2. Are the 199 Kilo unit stories distinct enough at unit scope, while the 182 product stories remain reader outcomes?
3. Does any chapter unit still treat its seed representation as a locked design?
4. Does the scoped checker refuse an unfinished chapter for evidence reasons rather than only missing prose?
5. Does the vintage section now bind WPI and PPI, CPI base history, IIP release position and the pending national accounts series correctly?
6. Are term, Hindi, official source, examination source and build provenance carriers sufficient as schemas for Kilo to populate?

## Required verdicts

Give separate verdicts for:

1. Control patch closure.
2. SpecKit unit design.
3. Vintage amendment.
4. Architecture 06 as amended.

Use one of these forms for each:

- `CLOSED`
- `PATCH REQUIRED`
- `REJECTED`

For Architecture 06 acceptance, preserve your governance position. If you do not sign final acceptance, state the exact countersigning action still required from the Chief Architect.

Commit your report on `arena/edcf8c4f-mp` at:

```text
polity/audit/AUDIT-ECONOMY-ARCH06-AMENDMENT02-RERUN-01.md
```

Report the full Economy head audited, your return commit and every direct exit.

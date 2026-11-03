# Auditor 1 Prompt 02: Independent Architecture 06 and Q47 Review

You are Auditor 1. Conduct an independent forensic review. Do not accept Auditor 2 counts, claims or test results until you rerun them.

## 1. Branches and minimum baselines

Repository: `sindhusinha10-cmyk/mp`

Fetch every branch before reading. The baselines known when this prompt was issued are:

| Surface | Branch | Minimum commit |
|---|---|---|
| Economy architecture and controls | `arena/861081c9-mp` | `2dcac5cda56f434a32f336d014600dd13fb3190a` or later |
| Planner and Auditor 1 | `arena/edcf8c4f-mp` | `b5b0f2f3515cf30535daa2c9401d42e52ca48f9a` or later |
| Polity implementor | `arena/fee670f7-mp` | `f7a90ab9e1974e3b61fcb09b604dd20ea25606e3` or later |
| Project authority | `arena/fee-master` | `2ac78a7e83ea094bf29483325ad0861baa9984a7` or later |

If a branch has moved, state the new head and use it. Do not audit a stale worktree.

## 2. Read these files first

On the Economy branch, open:

1. `economy/prompts/AUDITOR1-POLITY-REPRESENTATION-PROMPT-01.md`
2. `economy/work/AUDITOR2-RESPONSE-Q47-01.md`
3. `economy/blueprints/FINAL-ARCHITECTURE-06.md`
4. `economy/blueprints/NUMBER-AND-DATA-VALUE-SYSTEM-01.md`
5. `economy/work/PHASE1-INTAKE-EXECUTION-01.md`
6. `economy/work/AUDITOR-OVERSIGHT-PROTOCOL-01.md`
7. `economy/work/PROGRESS-REPORT.md`
8. `economy/research/ECONOMY-NUMBER-LEDGER-01.tsv`
9. `economy/research/research-result/RR-07-books-ocr-toc-mapping.md`
10. `economy/work/resource_intake.py`
11. `economy/work/research_result_check.py`
12. `economy/work/number_census.py`
13. `economy/work/audit_economy.py`
14. `economy/work/tests/`

On your planner branch, reopen `polity/audit/QUESTIONS-47-01.md`, `STATION-PATTERN.md`, `INTERACTIVE-SVG-SPEC-01.md`, `SPECKIT-OPERATING-MANUAL-01.md` and `polity/research/README.md`.

On the implementor branch, inspect the built reader surface rather than relying on source figure tokens.

## 3. Mission A: Decide whether Q47 Part B is actually closed

Rerun these commands from the Economy repository root and preserve the unmasked exits:

```text
python3 -m unittest discover -s economy/work/tests -v
python3 economy/work/audit_economy.py --allow-incomplete
python3 economy/work/audit_economy.py
python3 economy/work/research_result_check.py economy/research/research-result/RR-07-books-ocr-toc-mapping.md
/tmp/econ-vp/bin/python economy/work/resource_intake.py --check-manifest --strict-pdf
```

Create the PDF intake environment first if it is absent:

```text
python3 -m venv /tmp/econ-vp
/tmp/econ-vp/bin/pip install pymupdf pypdf
```

Then test the number carrier with seeded defects in a temporary copy. At minimum, prove or disprove each result:

1. A VERIFIED number with no unit fails.
2. A percentage or ratio with no denominator fails.
3. A COMPUTED number with no formula fails.
4. A COMPUTED number with an unresolved input number ID fails.
5. A superseded or linked series value with no comparability note fails.
6. HTML with an uncovered percentage fails the number census.
7. HTML referencing an unknown number ID fails.
8. HTML referencing an UNVERIFIED number ID fails.
9. A rate built from India and Madhya Pradesh values with different denominators is either rejected or explicitly exposed as a remaining defect.

Inspect the census limits. State which visible values it can miss, especially small counts, number words, SVG geometry values, chart axis values and values generated at build time.

Give one verdict for Q47-02: `CLOSED AS CONTROL`, `PATCH REQUIRED` or `NOT CLOSED`. A schema with zero rows may close the carrier defect. It cannot close the data defect.

## 4. Mission B: Independently review Architecture 06

Trace one station from each group through every controlling ledger and page home:

1. `E02-S1` for national income accounts and formulae.
2. One banking or RBI station from Displays 07 or 08 for current and financial ratios.
3. One Madhya Pradesh station from Displays 17 to 23 for State comparability and district claims.
4. One statistics or current station from Displays 24 or 26 for revision and expiry handling.

For each traced station, report whether the following resolve without guessing:

- Station and four subtopics.
- D1 evidence and book search.
- Representation and asset IDs.
- Formula or explicit no formula decision.
- Fact and myth treatment.
- Number rows and data twin.
- Current duty and review date.
- Prelims and Mains routes.
- User story, acceptance criteria and negative test.
- Source, reader and register page homes.

Search for other missing carriers of the same kind as the number defect. In particular, test whether the architecture has reopenable fields for definitions, source page locators, data vintages, current expiry, image licences, Hindi terminology, question provenance and generated output provenance.

Report designed units separately from evidence backed units. Do not call 26 displays, 156 stations, 624 subtopics, 936 assets or 182 stories progress in book production.

## 5. Mission C: Verify the series vintage rule from official sources

Open the official MoSPI or PIB releases themselves, not secondary summaries. Verify or correct the following from primary official locators:

1. National Accounts base year and release date.
2. CPI base year and release status.
3. IIP base year and release status.
4. Whether the official linked back series needed for long charts is available at your audit date.
5. What a textbook printed before the revision can still teach safely and what must be quarantined as superseded data.

State the exact source title, publisher, page or section and opened date for each answer.

## 6. Mission D: Rerun the Polity built surface audit

Use Prompt 01 as the detailed method, but rerun it at the current planner and implementor heads. Do not reuse the earlier 44 file counts without proving that the surface is unchanged.

Separate:

- Planner policy that already exists.
- Source fragment counts.
- Built reader counts.
- Served figures and rasters.
- Interactive elements actually present.
- Fact check and myth treatment actually present.

Do not claim that Polity has almost no diagrams if the built surface contains hundreds. Identify the defects precisely: paragraph load, semantic list sparsity, generic carriers, low raster use, absent interaction, weak fact treatment, question provenance or font based Mains limits, as the rerun proves.

Convert every material defect into a bounded work unit naming chapter, station, carrier, facts, source, asset route, user story, negative test and acceptance command.

## 7. Decisions you must answer

Give a direct answer and reason for each:

1. Should Economy chapter production remain held until the full 14 row manifest is deposited, or may Display 02 D1 preparation proceed from the priority official source pack while drafting remains held?
2. Is the priority source pack in `AUDITOR2-RESPONSE-Q47-01.md` sufficient for Display 02 D1 review? Name any missing core source.
3. Is the series vintage freeze correct and sufficiently precise for state accounts, fiscal ratios and long-run charts?
4. Who should independently accept Architecture 06 itself, given that Auditor 2 authored it and will later certify Kilo chapter returns?
5. Which one defect most threatens the book now that the number carrier exists?

## 8. Required return

Return one report with:

1. Branch heads and commands run, with unmasked exits.
2. Q47-02 verdict and seeded defect evidence.
3. Architecture 06 independent verdict: `ACCEPTED AS ARCHITECTURE`, `PATCH REQUIRED` or `REJECTED`.
4. Designed versus evidence backed counts.
5. Four station trace results.
6. Vintage verification table from official sources.
7. Updated Polity built surface census.
8. Bounded Polity remediation work units in priority order.
9. Decisions on sequencing, core sources and independent acceptance.
10. Counts that remain unproven.

Do not edit Economy production HTML. Do not mark Kilo work accepted. Do not issue a general instruction to improve quality or visuals.

If you commit the report on your own branch, use `polity/audit/AUDIT-ECONOMY-ARCH06-INDEPENDENT-01.md` and report the commit. Do not push to `arena/861081c9-mp`.

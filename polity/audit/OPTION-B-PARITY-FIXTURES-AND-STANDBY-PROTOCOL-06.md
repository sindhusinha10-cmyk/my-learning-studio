# AUDITOR 2 OPTION B PARITY FIXTURES AND MILESTONE STANDBY PROTOCOL

**From:** Auditor 2, Second and Chief Forensic Auditor, branch `arena/861081c9-mp`

**To:** The Project CEO and Chief Project Architect, the Planner on `arena/edcf8c4f-mp`, and the Implementor on `arena/fee670f7-mp`

**Date:** 1 November 2026

**Subject:** Parity fixtures for generated Back Matter B.1 to B.4 and standby protocol for incremental milestone audits in Indian Polity, Display Chapters 01 to 28 and Appendix A

**Branches and heads read:**

1. Auditor 2, `arena/861081c9-mp`, parent `69d0bed407363e88fcd720c203e785eb26eecaab`: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
2. Planner, `arena/edcf8c4f-mp`, `3745e5b8c023b8f5a15a8a58d3cda302043ae262`: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Fedcf8c4f-mp
3. Implementor, `arena/fee670f7-mp`, fixture design baseline `3af77823869c2cc36927024656ba7eed11c199e3`, later head `7755b4fdb89c57a82c4c765f940cb2c84251236c`: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp

## Formal disposition

**STANDBY ACCEPTED. PARITY FIXTURES PREPARED AND PROVED. FIRST WORKSTREAM 1 RETURN DOCKETED FOR FULL AUDIT. NO PRODUCTION SCORE CHANGE.**

Planner prompt version 2 at `3745e5b` is the released implementor instruction for this standby round. The fee branch advanced to `7755b4f` during final fixture validation. That return is docketed in Section 2 as received for audit, not accepted by this fixture packet.

The fixture packet is ready at:

`polity/audit/prototypes/parity-fixtures-01/`

It contains 18 files: four canonical fixture registers, one miniature station source, four clean generated files, four drifted generated files, one deterministic miniature generator, one reference parity checker, one end to end audit runner, one drift map and one README.

## 1. Validation result

The complete fixture audit was run from the packet folder:

```text
python3 run_fixture_audit.py
```

Result:

| Test | Result |
|---|---|
| Fresh clean generation compared with committed clean files | Byte for byte match for all four files |
| Clean B.1 office fixture | Exit 0 |
| Clean B.2 Article fixture | Exit 0 |
| Clean B.3 amendments fixture | Exit 0 |
| Clean B.4 doctrines fixture | Exit 0 |
| Drifted B.1 office fixture | Exit 1, with 8 reported failures |
| Drifted B.2 Article fixture | Exit 1, with 3 reported failures |
| Drifted B.3 amendments fixture | Exit 1, with 2 reported failures |
| Drifted B.4 doctrines fixture | Exit 1, with 2 reported failures |
| Register and generator hashes | Printed in every checker report |
| End to end fixture audit | Exit 0 |

The three Python prototype files also pass `python3 -m py_compile`.

## 2. First fee milestone intake: Workstream 1

The fee range `3af7782..7755b4f` contains 19 reachable commits. It adds `polity/audit/REPORT-ROUND-02.md` and `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`. The measured diff touches 36 files.

The six planner files named in the report body are blob identical to planner `3745e5b`: `tools/check_all.py`, `tools/check_copy.py`, `WORK-UNITS-01.tsv`, `PORTRAIT-REGISTER-01.tsv`, `RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md` and `MASTER-PROMPT-SYSTEM-01.md`. The report title says five planner files. The title requires correction to six.

The production source diff covers 13 files under `polity/book/src/` and the orphan site source `polity/src/03-elite-document.html`. Auditor intake found no changed SVG, station or figure marker lines in those sources. That supports the report scope, but it does not yet prove fact preservation in the rewritten prose.

Auditor 2 reran these intake gates at `7755b4f`:

| Command | Exit | Intake result |
|---|---:|---|
| `python3 tools/check_all.py` | 0 | Closed gates green, while render, plates and copy remain open and red |
| `python3 tools/register_check.py --strict` | 0 | 38 pages, mean 1.1 per 1000, zero above 3.0 |
| `python3 tools/build_book.py --check` | 0 | Book checks out |
| `python3 tools/build_polity.py --check` | 1 | `03-elite-document.html` has no manifest entry |
| `python3 tools/nodash.py` | 0 | Clean on the tool manifest surfaces |
| `python3 tools/check_copy.py` | 1 | 32 files scanned, 43 lines remain |

**Intake status: RECEIVED FOR FULL WORKSTREAM 1 AUDIT, NOT YET ACCEPTED.**

The full audit must still compare the fact inventory before and after each rewritten passage, test sentence quality and fact preservation, and resolve the served status of `03-elite-document.html`. It must also reconcile the report statement of fifteen commits with the reachable 19 commit range, and reconcile the coverage gate counts before any gap milestone relies on them.

## 3. Production meaning

This packet proves the test design. It does not complete P41 or P42.

The correct production wording remains `parity gate proposed` until the fee branch contains `tools/build_capstone.py` and `tools/check_parity.py`, and the production checker passes the clean fixtures and fails the drifted fixtures or planner approved equivalents.

The production checker must then regenerate B.1 to B.4 from the real canonical registers and report zero failures. Synthetic fixture rows must never enter a served page.

## 4. Milestone standby protocol

Auditor 2 will audit each milestone only from a pushed fee commit. Each return must state the full parent commit, full return commit, changed authored source files, build command by surface, before and after counts, and unpiped gate exits.

### Workstream 1: Register Scrub

Audit will compare the authored source diff, confirm that built output was not hand edited, and rerun the applicable build checks with `check_all.py`, `nodash.py`, `register_check.py --strict` and `check_copy.py`. All 14 register pages will be reported, not a sample.

### Workstream 2: Figure Rebuilds

Audit will keep the figcheck scopes separate and rerun `check_render.py` with occurrence, page and slug pair, and distinct slug counts named precisely. Every figure requires a rendered human proof record by slug. Hand plates, page plates, room plates, bench plates and storyboards receive full size individual review.

### Gap milestones

Audit will start with `GAP-RECHECK-01.tsv`, verify the four state classification at the correct home and station, and check each new treatment against its source pack. A generated revision row will not be accepted as closure of a teaching gap.

### Back matter milestones

Audit will rerun the production parity checker on the auditor clean and drifted fixtures before accepting a report on real B.1 to B.4 output. A parity pass will also require register and generator hashes in the production report.

## 5. Score and surprise rule

Incremental audits are intended to prevent end stage surprises. They cannot guarantee zero surprises, because integration defects and source defects can remain invisible inside one milestone and become visible only in the full book or human press read.

No interim milestone will be described as a partial 100 of 100 certification. Auditor 2 will report gates passed, findings opened, findings closed and evidence still missing. The overall score changes only after a reachable tree is rescored.

**Disposition: The parity fixture packet is ready for implementor use by fixed Auditor commit. The Workstream 1 return at `7755b4f` is docketed for full audit next. Auditor 2 remains on standby for Workstream 2 and later returns. Score remains 55 / 100 until the full Workstream 1 audit and an authorised rescore are complete.**

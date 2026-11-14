# CH02 Handover: Contract Between Auditor Specification and Implementor Code

## 1. Roles and file permissions

| Actor | May write | Must never write |
|---|---|---|
| Second Auditor (this office) | `polity/audit/CH02-*`, `polity/audit/prototypes/`, `polity/work/02/`, `polity/prompts/ch02-*` | Any production chapter HTML, Chapter 01 files, `arena/edcf8c4f-mp` branch |
| Implementor | The four production files (`polity/02-making-of-constitution.html`, `polity/03a-the-assembly.html`, `polity/03b-the-charges.html`, `polity/03c-the-legacy.html`) and shared assets the chapter already uses | Auditor files, the fact register, the representation map, the scoring rubric |
| Editor | Everything, on the record | Undocumented scope changes |

Branch rule for this audit line: work is delivered on `arena/861081c9-mp` only. No direct pushes to `arena/edcf8c4f-mp`.

## 2. What the implementor receives (the complete specification set)

1. `polity/audit/CH02-ROUND-01.md`: scores by category, evidence E1 to E12, patch directives P-01 to P-10.
2. `polity/audit/CH02-REPRESENTATION-REVIEW.md`: panel grammar, conversion rules, three worked examples.
3. `polity/work/02/30-representation-map.csv`: one row per station with panel type, panel specification, priority and probes served.
4. `polity/work/02/29-missed-facts.csv`: 183 probes. The fact column is the teaching requirement. The regex column shows how the auditor will test for it.
5. `polity/work/02/31-clarity-inventory.csv`: every SENT45, PARA90, INVENTORY, UNGLOSS, DASH and ATTRIB instance with file, line and station.
6. `polity/prompts/ch02-unit-of-work.md`, `ch02-scene-system.md`, `ch02-writing-standard.md` and this handover.

If any two documents conflict, the order of authority is: patch directives in Round 01 first, the CSV map second, the prompt suite third. Conflicts are reported to the auditor, not resolved silently.

## 3. What the implementor returns, per tranche

For each tranche (see the unit of work file), the return contains:

1. The patched production files.
2. A tranche note listing, per station: panel built, probes expected to move, sentences split, glosses added. One line per station is enough.
3. The raw outputs of the four verification commands in section 4, run after the tranche.
4. A no fact lost declaration naming any paragraph deleted in full, with the panel cell or residue sentence where each of its facts now lives. Duplicate teaching removed under the file 02 to 03a pointer rule is listed the same way.

## 4. Verification commands (run from the repository root)

```bash
python3 tools/check_polity.py
python3 polity/audit/prototypes/clarity_scan.py . --csv polity/work/02/31-clarity-inventory.csv
python3 polity/audit/prototypes/missed_facts.py .
python3 tools/nodash.py
```

Notes for the runner: `missed_facts.py --detail` prints every probe with its hit count. After a tranche that is expected to move probes, the auditor refreshes the register status column with `python3 polity/audit/prototypes/build_ch02_register.py`. The register is auditor property: the implementor never edits it to make a probe pass. A probe that looks wrongly worded is raised with the auditor and, if upheld, corrected in the open with the round delta noting the change.

## 5. Acceptance criteria for the chapter (all must hold together)

| Test | Round 01 baseline | Acceptance |
|---|---|---|
| `check_polity.py` | 35 pages, 572 diagrams, all clean | All clean (page and diagram counts will grow with new panels) |
| Clarity flags total | 143 | Below 25 |
| SENT45 | 12 | 0 |
| DASH codepoints in the four files | 0 | 0 |
| ATTRIB instances | 4 | 0 (gate G1) |
| UNGLOSS first uses | 68 | 0 |
| Paragraphs over 90 words | 47 | 0 |
| Paragraphs over 45 words | 156 of 229 | Below 60 of the then current paragraph count |
| Probes Absent | 44 | 0 |
| Probes Thin | 43 | Below 10 |
| Probes Worked | 96 | 173 or more of 183 |
| Accuracy defects E2 to E6 | 5 open | All closed (gate G4) |
| Score on the Round 01 rubric | 55.5 of 100 | 90 or more, with gates G1 to G4 all open |

A tranche is rejected, whatever its other gains, if it regresses any Worked probe to Thin or Absent, introduces a dash codepoint, introduces a coaching attribution, or makes `check_polity.py` report a problem. Rejection returns the tranche with line level reasons. It never returns with a request to delete facts to fit a layout.

## 6. Round rhythm

Round 02 opens when the implementor returns Tranche 0 and Tranche 1. The auditor re-runs the harness, re-scores only the categories the tranches touch, and reports in the standing MEASURE, EVIDENCE, DELTA form against the Round 01 opening position. The chapter is signed off in the first round where every acceptance line in section 5 holds at once. Until then the verdict stands as issued in Round 01: Reject, 55.5 of 100, gates G1 and G4 closed.

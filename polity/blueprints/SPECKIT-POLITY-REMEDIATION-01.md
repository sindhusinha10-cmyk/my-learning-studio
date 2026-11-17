# Spec kit, Polity remediation 01

**Owner:** Auditor 1. **Date:** 3 November 2026. **Implementor tree measured:** `arena/fee670f7-mp` at `f7a90ab`. **Planner branch:** `arena/edcf8c4f-mp`.

**This kit replaces nothing and adds no new policy.** It is the working document the standing rule demands when a round has stories, and it exists so that eight repair orders are not loose prose. The rulings it serves are already filed: `R-EX-14` for the scene overlay, `D-16` for human proof by slug, and the Round 47 audit for the Polity surface counts.

## 0. Constitution, seven clauses

1. **A gate must be shown to refuse before it is trusted to pass.** A green exit on a tree that was never able to fail is a bluff.
2. **The gate and the fix have different owners.** Auditor 1 writes the census and runs it. The implementor writes the fix and never edits the census. Round 45 already settled the reason: a gate may not be edited in the commit that turns it green.
3. **Every story carries one command and one negative test.** A story without a command is not a story.
4. **Count on the built surface.** Source tokens, asset files on disk and planned rows are not the book. Only what a reader opens counts.
5. **No image is discarded.** A held raster is served under an overlay or kept as `available`. New scenes are added, never substituted for a photograph that exists.
6. **No page may talk about itself or about the process.** A reader opening a chapter is reading a book, not a build log.
7. **Zero em dashes and zero en dashes**, byte checked, on every file this kit produces.

## 1. The measured position, at `f7a90ab`

Ten checks, all run by one command, all refusing today.

| Code | What it measures | Threshold | Measured | Result |
|---|---|---|---:|---|
| SV01 | station sections with no figure, table or image | 0 | **96**, on 30 pages | FAIL |
| DV01 | station IDs printed twice on one page | 0 | **1** (`s23-17`, `24-non-constitutional-bodies`) | FAIL |
| LS01 | pages over 4,000 words carrying no list | 0 | **26** | FAIL |
| PW01 | pages over 20,000 words | 0 | **2** (`01b` 22,663 and `01c` 75,334) | FAIL |
| IX01 | pages carrying no interactive element | 0 | **44 of 44** | FAIL |
| RF01 | chapter pages serving no raster | 0 | **31**, with 7 distinct rasters on 3 pages | FAIL |
| QP01 | examination items with no provenance label | 0 | **48 rows, 24 unique items** | FAIL |
| FC01 | chapters with no fact or myth block | 0 | **31** | FAIL |
| MD01 | facsimile diagrams below the label floor of 6 | 0 | **12**, each at exactly 4 labels | FAIL |
| SC01 | scene figures breaking the overlay contract | 0 | **7 scenes**, 0 with an overlay, 0 with a legend | FAIL |

Worst page for silent stations: `27-administration-governance`, **10**. Then `13-union-legislature` 8, `26-elections-rpa` 7, `02-making-of-constitution` 6, `17-high-courts` 6, `16-supreme-court` 5.

**The earlier figure of 119 silent sections was measured before the apparatus exemption.** Sections whose nav is `The card`, `Current affairs`, `Questions`, `Mains`, `The exam lens` or `Sources`, and sections under 120 words, are not stations a plate belongs on. Excluding them is honest, not generous: telling the implementor to draw a diagram on a three word card would be waste. **96 is the number that binds.**

## 2. Division of work, five lanes

| Lane | Owner | Stories | State |
|---|---|---|---|
| Gate | Auditor 1 | A-01 to A-03 | **closed**, 18 test cases, one refusal on the real tree |
| Papers | Auditor 1 | A-04 to A-07 | **closed**, kit, ledger, two prompts, one note |
| Repair | implementor | I-01 to I-08 | **open**, 8 stories |
| Image | image generator plus Auditor 1 sign off | O-01 to O-03 | **open**, batch of 8 scenes |
| Decision | Chief Architect | D-01 to D-04 | **open**, asked in `NOTE-TO-CHIEF-ARCHITECT-47-02.md` |

The machine readable version is `polity/audit/USER-STORY-ACCEPTANCE-POLITY-REMEDIATION-01.tsv`, 22 rows and 16 columns: story, lane, owner, priority, chapter, station scope, carrier, facts, source, asset route, user story, acceptance criteria, negative test, command, status, evidence.

## 3. The acceptance command family

```text
python3 tools/census_built_surface.py --root polity/book
```

Nine flags set the thresholds, so the same tool proves the defect on a fixture and the cure on a repaired tree.

```text
--station-silent-max 0        --station-min-words 120
--list-min-words 4000         --page-max-words 20000
--interactive-min-pages N     --raster-pages-min N
--mains-labels-min 6          --scene-facts-min 3
```

Exit codes: **0** every check within threshold, **1** at least one check over, **2** the tree cannot be read. Exit 2 exists so an unreadable archive can never read as a pass.

`--check CODE` narrows the run; `--json` emits machine output; `--list-thresholds` prints all nine.

## 4. Stories, tasks and criteria

Each implementor story is one census code or a pair. The full text of each is in the ledger. The tasks are the same shape in every case, five subtasks, one command each.

| Story | Carrier | Tasks | Acceptance command | Negative test |
|---|---|---|---|---|
| I-01 | figure or table inside 96 silent station sections | census the page; pick the three facts from the section's own prose; draw; place inside the section; rerun | `--check SV01` exit 0 | delete the figure, SV01 must fire |
| I-02 | real lists replacing comma sentences on 26 pages | census; mark the enumerations; convert to `ul` or `ol` with the same words; keep prose for mechanism; rerun | `--check LS01` exit 0 | remove the list, LS01 must fire |
| I-03 | page split for `01b` and `01c` | census; find part boundaries already in the text; split with a contents block; keep every anchor; rerun | `--check PW01` exit 0 | any page over 20,000 words must fire |
| I-04 | one reveal element per page with a print twin | pick a fact already printed; wrap a second view in `details` with `summary`; ensure the print CSS shows it open; rerun | `--check IX01` exit 0 | remove the `details`, IX01 must fire |
| I-05 | served rasters and scene overlays | inventory served rasters; select the 59 available files by station; build the overlay contract; add legend; sign off by slug | `--check RF01 --raster-pages-min 44` and `--check SC01` both exit 0 | a scene with no overlay or a two fact legend must fire |
| I-06 | one provenance label per examination item | list the 24 items; label every one `PYQ_OFFICIAL` with year paper and number, or `MODEL` with trend basis; no paper in the tree means all `MODEL`; rerun | `--check QP01` exit 0 | an unlabelled row must fire |
| I-07 | hand drawn diagram per Mains answer | take the four existing labels as the minimum fact set; draw the mechanism; six labels or more; transcript as text; human sign off | `--check MD01` exit 0 | four labels must fire |
| I-08 | fact card per chapter and one duplicate anchor | pick one documented trap per chapter; open the source; write claim, verdict, evidence, source, page; fix `s23-17` | `--check FC01` and `--check DV01` exit 0 | a card with no page must be refused in review |

## 5. Test and regression plan

| Layer | Command | What it proves |
|---|---|---|
| Unit | `python3 tools/tests/test_census_built_surface.py` | 18 cases: one clean pass, one seeded defect per check, threshold exemptions, isolation, exit 2 |
| Gate on the real tree | `python3 tools/census_built_surface.py --root <implementor book>` | the gate refuses the live book |
| Regression at every return | both of the above, plus `python3 tools/nodash.py` | no cure breaks a neighbouring check and no dash enters |
| Story acceptance | the named `--check` for that story only | one story, one code, one exit |
| Human proof | sign off by slug, per `D-16` | a plate is accepted by a person at rendered measure, never by a lint |

**A story is ticked only after its own check exits 0 and the full run still fails only on stories that are still open.** A cure that turns its check green while turning another red is returned, not accepted.

## 6. Retest log, all four cycles

| Cycle | Command | Result | What it changed |
|---|---|---|---|
| 1 | `test_census_built_surface.py` | **14 cases, 3 failures**, exit 1 | RF01 demanded a raster on a back matter page, which is not a chapter; a missing root exited 1 instead of 2 |
| 2 | same | **14 cases, 0 failures**, exit 0 | RF01 restricted to chapter pages; `CensusError` gives exit 2 |
| 3 | gate on the real tree at `f7a90ab` | **MD01 0 findings** against a book known to hold 12 four label diagrams | a false negative: the Mains sketches are `<div class="fm-sketch">`, not `<figure>`. MD01 now scans every `svg` block, and a regression case was added |
| 4 | both | **18 cases, 0 failures**, exit 0, and **10 checks fail, exit 1** on the real tree | SV01 was demanding a plate on `s20-7 The card`, a three word section. Apparatus sections and sections under 120 words are now exempt, and DV01 was added after the duplicate `s15-16` / `s15-17` showed up. Silent sections moved from 119 to **96** |

**Cycle 3 is the one worth keeping.** The test suite was green and the gate would still have passed a book it was built to refuse. Only running it on the real tree found that. That is the Round 44 rule in practice: the proof is the refusal, not the pass.

## 7. Out of scope for this kit

- No Economy file is touched. Economy is held under the Round 47 decision.
- No new planning document is created beyond this kit, which the story rule requires.
- No chapter file is edited by Auditor 1, ever. Every repair story belongs to the implementor.
- No claim of completion. The only permitted claim on this work is **READY FOR AUDIT**, and that claim cannot be made until all eight repair checks exit 0.

## 8. Open questions

D-01 to D-04 in the ledger, all four stated in `polity/audit/NOTE-TO-CHIEF-ARCHITECT-47-02.md` with the default this office will act on if no answer arrives.

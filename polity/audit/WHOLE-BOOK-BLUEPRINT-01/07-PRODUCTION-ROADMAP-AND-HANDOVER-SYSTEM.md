# Whole Book Blueprint 01: production roadmap and handover system

## 1. Operating principle

No agent should have to infer the repository, branch, file, station, figure or image. Every handover is an addressed packet.

The production unit is one bounded outcome:

- one plate;
- one station conversion;
- one chapter rebalance stage;
- one checker;
- one exam gold proof;
- one ledger migration.

Whole book instructions are architecture only. They are not build prompts.

## 2. Roadmap waves

Planner amendment WB-D16 compresses the original waves 0 to 9 into six rounds. **The first and only production wave authorised from this packet is R3.**

### R3: instruments and truth (authorised)

Eight items, in planner order:

1. Repair `--stale` and prove it in both directions; correct or delete the two surfaces carrying the wrong 18 December 1783 date.
2. Build `tools/check_markers.py`; expand, convert or report the eight unexpanded `<!--PLATE:-->` markers.
3. Delete the elite document row from `tools/build_book.py:130` and `tools/build_polity.py:152`; correct `tools/chapter_data_c.py:197` and `tools/make_prompts.py:54`; extend `check_numbering.py` so a planned row cannot hold another chapter display number.
4. Build `tools/check_render.py`; order the 71 below floor figures by chapter count.
5. Migrate the figure allowance ledger from ordinals to station plus figure slug identity, with a row diff.
6. Build `tools/check_annot.py`; prove it on a plate with a pin stripped of its source.
7. Run `tools/check_plate_context.py --strict` for new plates only until R8 makes it green overall.
8. Build `tools/book_status.py` to generate `polity/audit/GENERATED-STATUS-01.md`; from that commit, reports use generated counts.

The images report is accepted and closed. No further image work sits inside R3. Chapter 02 plate work continues in parallel under its existing programme.

### R4: facsimile proof

One proof sheet under WB-D12. Nothing beyond the proof until it passes the planner five questions.

### R5: Mains method

Build `29a-0` to `29a-3` so readers can use the model pages that follow.

### R6: Mains models

Build the question banks and the 12 practice facsimile models under WB-D10. Expansion to 50 to 70 waits for R-36.

### R7: Prelims bank

Build the ledger first, then the UPSC and MPPSC tracks at the WB-D08 standing default unless the publisher amends the years.

### R8: backfill, plates, scenes and Chapter 01

Backfill drills and skeletons, plate context, scene annotation and names into plates. Chapter 01 surgery sits here and goes last, after R7.

### After R8: whole book measurement

Regenerate status, reconcile links and registers, run print, phone and accessibility passes, and complete the final audit index.

## 3. Dependency map

| Work | Must wait for |
|---|---|
| Bulk plate conversion | Render and plate context checkers |
| Annotated scene sweep | One production proof and annotation checker |
| Chapter 01 split | Fact placement inventory for mega stations |
| Question bank scale | Official source register and gold proof |
| Model answer scale | Facsimile proof and budget checker |
| Content exam migration | Live Chapter 27 or 28 homes |
| Final chapter acceptance | Entailment and perishables state for that chapter |

Work may proceed in parallel only where the dependency is not shared. A prompt must name any parallel branch movement that could change its baseline.

## 4. Address card for every handover

```text
WORK TITLE:
DISPLAY CHAPTER:
REPOSITORY: sindhusinha10-cmyk/mp

SPECIFICATION AUTHORITY:
planner branch: arena/edcf8c4f-mp
planner commit:
planner files and sections:

AUDITOR INPUT:
auditor branch: arena/861081c9-mp
auditor commit:
auditor folder: polity/audit/WHOLE-BOOK-BLUEPRINT-01/
auditor files and sections:

PRODUCTION:
implementor branch: arena/fee670f7-mp
implementor baseline commit:
source page:
station ids:
figure slugs:
figure function files:
layout functions:
image ids and served files:
research parts and blocks:
expected built outputs:

NON GOALS:
files not to touch:
stations not to touch:
facts not to change without research closure:
```

If any line is unknown, write `UNKNOWN: planner to decide`. Do not leave the implementor to guess.

## 5. How the implementor reads specifications

From the implementor checkout:

```bash
git fetch origin arena/edcf8c4f-mp arena/861081c9-mp

git show <PLANNER_COMMIT>:polity/blueprints/<FILE>.md
git show <AUDITOR_COMMIT>:polity/audit/WHOLE-BOOK-BLUEPRINT-01/<FILE>.md
```

For a prototype or asset that must be inspected as files, extract only the named paths to a temporary directory:

```bash
mkdir -p /tmp/spec-read
git archive <COMMIT> <PATHS> | tar -x -C /tmp/spec-read
```

Do not merge the planner or auditor branch. Do not copy a prototype SVG into production. Rebuild production through the production system.

## 6. SVG production route

1. Locate the station in `polity/book/src/<slug>.html`.
2. Locate `<!--FIG:<figure-slug>-->` or insert it for an approved new plate.
3. Locate the function in `tools/figures_all.py` or the chapter figure module.
4. Edit structured data, not built HTML.
5. Call an existing `tools/figkit.py` layout.
6. Register a new function in `FIGS` when required.
7. Build with the production build commands.
8. Render and inspect.
9. Report source, function, built page, nodes, words, smallest rendered type and allowance movement.

A new layout belongs in `tools/figkit.py` only after the planner accepts that existing layouts cannot carry the shape.

## 7. Image production route

1. Search `polity/audit/REPORT-IMAGES-01.md` and the supporting scene registries.
2. Record one decision: no image, existing verified image, or generation brief.
3. For an existing image, cite image ID and served file.
4. For generation, complete the brief in `04-EXPLANATION-AND-VISUAL-INFORMATION-SYSTEM.md`, but do not generate while WB-D07 remains deferred to the publisher.
5. Save the served copy in `polity/assets/img/` as WebP or PNG.
6. Add title, factual caption, alt text and register row.
7. Insert `<!--SCENE:<image-id>-->` only after registration.
8. Build and visually inspect.
9. For annotation, add pin data and static key through the approved production route.

## 8. Implementor return contract

Every return report should include the planner eight line report plus the visual conversion fields below.

| Field | Required |
|---|---|
| Baseline and return commits | Full hashes |
| Files created or edited | Exact paths |
| Stations | Before and after IDs |
| Prose | Words before and after, with command |
| Plate text | Nodes and words before and after |
| Facts | Placement table for moved or replaced facts |
| Claims | `slug / station / block` list |
| Type | Smallest rendered px and command |
| Renders | Desktop, tablet and phone evidence |
| Build | Commands and exits |
| Checkers | Commands and exits |
| Allowance | Before, after and rows retired or added |
| Images | IDs, files, register state and visual inspection |
| To verify | Count and locations |
| Deviations | Every departure from the packet |

## 9. Auditor return contract

The auditor verdict should state:

- commits compared;
- independent commands run;
- station and figure counts;
- fact survival result;
- render result;
- pedagogy result;
- defects by severity;
- exact rework requested;
- whether the next packet may proceed.

Use one of these verdicts:

| Verdict | Meaning |
|---|---|
| PASS | Production may stand |
| PASS WITH CORRECTIONS | Named small corrections required |
| SCOPED PASS | Stated layers pass; named research or later gates remain open |
| HOLD | Do not build the next dependent unit |
| REJECT | The unit must be rebuilt |

## 10. Planner amendment route

The planner response to this packet should be filed on the planner branch. Suggested path:

`polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md`

For each amendment, the planner should provide:

- packet file and section;
- decision;
- exact replacement rule;
- affected rounds;
- whether Auditor 2 must revise the packet;
- whether an implementor prompt may be issued from the amended text.

Auditor 2 then updates this folder by a new commit and records the change in `08-AUDITOR-REVIEW-AND-AMENDMENT-LOG.md`.

## 11. Prompt issuance rule

An implementor prompt may cite this packet only within the authority recorded in the planner review. At this amendment, that authority is R3 only, plus the parallel Chapter 02 programme. It does not include Chapter 27 or 28 production beyond proofs, any new allowance line, annotation work before R3 closes, Chapter 01 surgery before R7, or any report number without its command.

The prompt must not say “follow the blueprint folder” without section references. It must identify the exact chapter row, station list, figure slugs, image decision, research blocks and acceptance commands.

Use `09-IMPLEMENTOR-PROMPT-TEMPLATE.md` as the skeleton.

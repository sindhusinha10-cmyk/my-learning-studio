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

### Wave 0: Freeze the measuring system

**Owner:** implementor, planner acceptance.

Deliver:

- canonical generated status counts;
- slug keyed figure allowance migration plan;
- `check_render.py`;
- `check_plate_context.py`;
- whole book image register design;
- deliberate failure samples for each new checker.

**Exit gate:** two agents running the named commands on the same commit obtain the same counts.

### Wave 1: Truth protection

**Owner:** researcher and implementor, auditor sampling.

Deliver:

- entailment Wave E1 for numbers, dates, cases and absolutes;
- perishables register;
- correction of stale navigation identity;
- visible `to verify` where source closure is pending.

**Exit gate:** high risk claims in the target chapters are verified, corrected or visibly marked.

### Wave 2: Chapter 02 proof sequence

**Owner:** implementor, Auditor 2 return audits, planner rulings.

Deliver:

- plate 1 formal audit closure;
- Chapter 02 plates 2 to 6 under the six tests plus plate context;
- claim lists and render outputs.

**Exit gate:** Chapter 02 demonstrates count, actor, room, ladder and opener forms without allowance growth.

### Wave 3: Visual floor and thin plate rewrites

**Owner:** implementor by chapter packet.

Priority clusters:

1. Chapter 07 Fundamental Rights.
2. Chapter 11 Union Executive.
3. Chapter 23 Non-Constitutional Bodies.
4. Chapter 10 System of Government.
5. Chapter 22 Constitutional Bodies.
6. Chapter 02 and Chapter 18 residual below floor figures.

**Exit gate:** global allowance falls materially from 93 and no target chapter retains a below floor teaching plate.

### Wave 4: Explanation rebalance

**Owner:** implementor by chapter, planner station decisions.

Work:

- split archive and mega stations;
- classify stations;
- enrich thin core stations;
- move fact lists into plates;
- remove prose restatements;
- add worked examples and hand redraw strips.

First structural target: Chapter 01. First thin chapter targets: Chapters 05, 06, 08, 09, 13, 17, 20 and 21.

**Exit gate:** core stations meet class bands or carry planner exceptions; no fact is lost.

### Wave 5: Rooms and annotated scenes

**Owner:** implementor, with planner interactive specification.

Deliver:

- one production annotated scene proof;
- `check_annot.py`;
- Parliament, courtroom, counting hall and collectorate room forms;
- image register migration;
- static key, data twin and print proof.

**Exit gate:** one room and one annotated scene pass visual, keyboard, phone and print audits.

### Wave 6: Whole book plate context backfill

**Owner:** implementor in ranked chapter packets; Auditor 2 measurement and return audits.

Ranking:

1. unsupported printed number;
2. label below rendered floor;
3. plate carrying fewer facts than the table or paragraph it replaced;
4. duplicated teaching;
5. high exam weight station with no useful figure;
6. recoverable allowance lines;
7. cosmetic improvement.

**Exit gate:** every teaching plate either passes context slots or is classified as a deliberately small diagram with a reason.

### Wave 7: Chapter 27 Prelims engine

**Owner:** implementor and researcher.

Stages:

1. Scope and official source acquisition.
2. Ledger and checker.
3. Twenty item gold proof.
4. UPSC track.
5. MPPSC track.
6. Other State commission ledger.
7. Mocks and disputed key page.

**Exit gate:** ledger and served counts agree; zero unofficial silent keys.

### Wave 8: Chapter 28 Mains engine

**Owner:** implementor, planner facsimile proof, auditor review.

Stages:

1. Facsimile proof.
2. Method stations.
3. Ten skeleton gold proof.
4. UPSC bank.
5. Full model set.
6. MPPSC and Hindi set.
7. Theme ledger and last 90 days.

**Exit gate:** model form, word budgets and typed twins pass; no practice prompt is mislabelled as a previous year question.

### Wave 9: Integration and release audit

Deliver:

- content to exam links;
- removal or redirection of migrated exam halls;
- navigation and stale row closure;
- whole book rebuild from a clean tree;
- print, phone and accessibility passes;
- final generated status and audit index.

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

1. Search the visual asset register and scene registries.
2. Record one decision: no image, existing verified image, or generation brief.
3. For an existing image, cite image ID and served file.
4. For generation, complete the brief in `04-EXPLANATION-AND-VISUAL-INFORMATION-SYSTEM.md`.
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

An implementor prompt may cite this packet only after the relevant sections are planner accepted or the prompt itself records the planner amendment.

The prompt must not say “follow the blueprint folder” without section references. It must identify the exact chapter row, station list, figure slugs, image decision, research blocks and acceptance commands.

Use `09-IMPLEMENTOR-PROMPT-TEMPLATE.md` as the skeleton.

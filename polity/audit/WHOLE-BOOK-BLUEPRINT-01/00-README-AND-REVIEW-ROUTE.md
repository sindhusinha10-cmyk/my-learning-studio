# Whole Book Blueprint 01: README and review route

## Status

**Planner reviewed at `4503d8026ff71663bb9ed75b9d9c184f3527d8a4`. Accepted with amendments. Production authority is limited to R3, the eight items in section 5 of the planner review. Chapters 27 and 28 have no production authority beyond their proofs.**

This packet answers four questions for all 28 display chapters:

1. What is missing?
2. What exists but does not yet teach well?
3. How should explanation change from long generic paragraphs to solid, visual, examinable understanding?
4. What exact blueprint should govern the missing chapters and the improvement of built chapters?

It covers the whole book. It is not only a Chapter 02 packet.

## Repository and branch address

There is one GitHub repository:

`https://github.com/sindhusinha10-cmyk/mp`

The work is separated by branch:

| Role | Branch | Authority |
|---|---|---|
| Auditor 2, this packet | `arena/861081c9-mp` | Gap analysis, improvement blueprint, audits, prototypes |
| Planner and Auditor 1 | `arena/edcf8c4f-mp` | Final planning decisions, acceptance, round order |
| Implementor | `arena/fee670f7-mp` | Production source, figure code, images, build and reports |

Branch links:

- Auditor 2: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
- Planner: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Fedcf8c4f-mp
- Implementor: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp

## Measured baseline

This packet was measured from these trees:

| Tree | Commit |
|---|---|
| Planner | `8599999037ea1bdfaa96fd36bc6d79e4ccd2afd3` |
| Implementor | `aa3dbda3ca2615032b71845f2300229f6b895a03` |
| Auditor 2 base before this packet | `d846387294b8638603daaa5784956716bb9746c3` |
| Auditor 2 packet as reviewed | `26a13cc9c8e04b2d97a8a94d3de6db510232293b` |
| Planner review | `4503d8026ff71663bb9ed75b9d9c184f3527d8a4` |
| Implementor remeasurement baseline | `bfe37cd0f64a9b9a11b8caaba10d5bdf72409f03` |

The implementor branch moves quickly. Before any production prompt is issued, the implementor must remeasure the then current implementor head and report the new commit. Every number in a prompt or report must name its command. A prompt that cites a section without the planner and auditor commits is not an instruction.

## Files in this folder

| File | Purpose |
|---|---|
| `00-README-AND-REVIEW-ROUTE.md` | Status, addresses, ownership and review route |
| `01-GAP-ANALYSIS.md` | Measured whole book gap analysis and root causes |
| `02-CHAPTER-BLUEPRINT-MATRIX.csv` | One row for every display chapter, with files, counts, gaps and priority |
| `03-CHAPTER-BY-CHAPTER-IMPROVEMENT-BLUEPRINT.md` | Creative and professional improvement plan for Chapters 01 to 28 |
| `04-EXPLANATION-AND-VISUAL-INFORMATION-SYSTEM.md` | Station pattern, prose rules, SVG rules, image rules and interaction rules |
| `05-MISSING-CHAPTERS-27-28-BLUEPRINT.md` | Full blueprint for the two chapters that do not yet exist as products |
| `06-RESEARCH-AUDIT-AND-QUALITY-GATES.md` | Source, entailment, current affairs, checker and audit system |
| `07-PRODUCTION-ROADMAP-AND-HANDOVER-SYSTEM.md` | Waves, dependencies, handover packets and return contracts |
| `08-AUDITOR-REVIEW-AND-AMENDMENT-LOG.md` | Decision and amendment record for planner review |
| `09-IMPLEMENTOR-PROMPT-TEMPLATE.md` | Exact prompt skeleton to be completed after planner acceptance |
| `10-PROMPT-FOR-PLANNER-AUDITOR-REVIEW.md` | Copy ready review request for the planner and Auditor 1 |

## What "missing chapter" means in this packet

Four different conditions must not be confused:

| Condition | Meaning | Examples |
|---|---|---|
| Missing product | No served chapter exists | Display Chapters 27 and 28 |
| Built but incomplete | A page exists, but planned stations, carriers or layers are absent | Parts of Chapters 01, 03, 05, 06 and 12 |
| Built but thin | A station names a subject without enough mechanism, people, result or worked material | Many stations under 350 measured words |
| Built but overgrown | A station carries several chapters worth of material in one reading unit | Chapter 01 mega stations |

At the measured implementor head, display Chapters 01 to 26 all have production source pages. They occupy 32 source files because Chapters 01, 03 and 07 are split. Display Chapters 27 and 28 are the two missing products.

## Review route

### Completed review

The planner review is filed at `polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md` on `arena/edcf8c4f-mp` at `4503d8026ff71663bb9ed75b9d9c184f3527d8a4`. All eight findings are accepted. Sixteen decisions are recorded in `08-AUDITOR-REVIEW-AND-AMENDMENT-LOG.md`. The first authorised production wave is R3 only.

### Step 1: Publisher sends the review prompt

The completed request is preserved in `10-PROMPT-FOR-PLANNER-AUDITOR-REVIEW.md`. Future packets should replace the auditor commit placeholder with the commit that contains the reviewed folder.

### Step 2: Planner and Auditor 1 review on their own branch

They do not edit this folder. They create their response on `arena/edcf8c4f-mp`, preferably at one of these paths:

- `polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md`
- `polity/blueprints/WHOLE-BOOK-BLUEPRINT-AMENDMENTS-01.md`

Every comment should use this form:

| Field | Required content |
|---|---|
| Finding ID | `WB-REV-001` and onward |
| Auditor file | Exact file and section |
| Decision | Accept, amend, reject or defer |
| Replacement text or rule | Exact wording if amended |
| Evidence | Commit, path, count or source |
| Consequence | Chapter, round, checker or prompt affected |
| Owner | Planner, Auditor 2, researcher or implementor |

### Step 3: Auditor 2 consolidates

Auditor 2 reads the planner response by `git show`, updates this packet or issues version 02, and records every accepted amendment in `08-AUDITOR-REVIEW-AND-AMENDMENT-LOG.md`.

No silent overwrite is allowed. A changed rule must keep its old form, new form, reason and decision owner.

### Step 4: Planner creates the implementor prompt

Only after review does the planner convert the accepted blueprint into a round or chapter prompt. That prompt must cite:

- this repository;
- the planner branch and commit;
- the planner review file;
- this auditor branch and commit;
- this folder and the exact sections used;
- the implementor production branch;
- the exact source files, station IDs, figure slugs, function files and image IDs.

### Step 5: Implementor builds and returns

The implementor works only on `arena/fee670f7-mp`, builds one bounded unit, and returns:

- commit hash;
- report path;
- before and after counts;
- checker commands and exits;
- renders or contact sheets;
- changed source and figure files;
- allowance movement;
- unresolved `to verify` items.

### Step 6: Auditor 2 validates the return

Auditor 2 audits the built tree, not the implementor summary. The verdict is filed on the auditor branch and sent back through the publisher by commit hash.

## Non-negotiables

1. No branch is merged merely to read a specification. Read by `git show` at a named commit.
2. No production HTML is edited on the auditor branch.
3. No planner blueprint is edited on the implementor branch.
4. No fact is deleted for brevity.
5. No new fact appears first inside an SVG or image caption.
6. No raster image carries lettering, dates, numbers or legal claims inside its pixels.
7. No generic paragraph survives merely because it sounds polished.
8. Every number needs a denominator, date or arithmetic home.
9. Every visual must answer a stated learning question.
10. Every current or time sensitive claim needs an as of date and a review trigger.

## Reading order

For a fast decision, read:

1. `01-GAP-ANALYSIS.md`, sections 1 to 4.
2. `02-CHAPTER-BLUEPRINT-MATRIX.csv`.
3. `03-CHAPTER-BY-CHAPTER-IMPROVEMENT-BLUEPRINT.md`, priority chapters only.
4. `05-MISSING-CHAPTERS-27-28-BLUEPRINT.md`.
5. `07-PRODUCTION-ROADMAP-AND-HANDOVER-SYSTEM.md`, sections 1 to 4.

For a full review, read the folder in number order.

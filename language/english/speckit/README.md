# English SpecKit Quickstart

**CURRENT ALLOCATION 03:** The Project Lead now assigns Cline to English and Kilo to all Economy displays. See `book/ai-work-packets/ROLE-ALLOCATION-AND-HANDOFF-03.md`. This supersedes conflicting historical launch ownership below. The Aman production release gate and safe handoff remain in force.
**PRODUCTION HOLD:** Cline can plan and research English now. Served production is held until the independent Aman studies are reconciled and the release gate is issued. See `book/ai-work-packets/roles/CLINE-ENGLISH-PLAN-AND-HANDOFF-02.md`.
This directory is the canonical English SpecKit pack for `language/english/`. It adapts the SpecKit lifecycle to the repository structure and combines it with BMAD role ownership.

## Lifecycle mapping

| SpecKit stage | Canonical file | Owner |
|---|---|---|
| Constitution | `00-CONSTITUTION.md` | Auditor 2 |
| Specify | `01-SPECIFICATION.md` and `USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv` | Auditor 2 |
| Plan | `02-TECHNICAL-PLAN.md` | Auditor 2, checked in Cline Plan Mode |
| Tasks | `03-TASKS.md` and `language/english/work/COMPLETION-BOARD-01.tsv` | Auditor 2 |
| Implement | Cline Act prompts and lane owned files | Cline A or Cline B |
| Validate | `04-TEST-AND-REGRESSION-PLAN.md` | Cline self test, then Auditor 2 |

If a local Spec Kit command is installed, use it only as a reading and checklist aid against these canonical files. Do not let it create a competing unreviewed specification tree. Any generated alternative must be reconciled into this pack by Auditor 2 before implementation relies on it.

## BMAD mapping

- **Analysis:** branch, source, official and production inventory.
- **Planning:** specification, personas, stories and acceptance criteria.
- **Solutioning:** technical plan, file ownership, visual system and data contracts.
- **Implementation:** one ready story or return at a time, with failing check, build, acceptance rerun and regression.

## Start commands

From the repository root on `arena/861081c9-mp`:

```bash
git fetch origin arena/861081c9-mp
git rev-parse HEAD
git rev-parse origin/arena/861081c9-mp
git status --short
python3 language/english/work/speckit_ledger_check.py
python3 language/english/work/speckit_ledger_check.py --selftest
python3 tools/check_english.py
python3 tools/check_english.py --selftest
```

## Cline launch order

1. Cline A opens `language/english/prompts/CLINE-A-PLAN-PROMPT-01.md` in Plan Mode.
2. Cline B opens `language/english/prompts/CLINE-B-PLAN-PROMPT-01.md` in Plan Mode.
3. Auditor 2 or the user reconciles the plans and answers blocking questions.
4. Cline A switches to Act Mode with `CLINE-A-ACT-PROMPT-01.md`.
5. Cline B switches to Act Mode with `CLINE-B-ACT-PROMPT-01.md`.
6. Each lane submits small pushed returns. Auditor 2 gates source and production clusters.

## Status discipline

- `dev_status` belongs to the implementing lane.
- `auditor_status` belongs to Auditor 2.
- `DEV_DONE` means submitted for audit.
- `ACCEPTED` is issued only after Auditor rerun and human proof.
- A blocked story names the missing evidence instead of changing wording to hide the gap.

**Quickstart verdict:** Cline begins with the current Plan and handoff prompt. The earlier A and B prompts remain detailed annexes.

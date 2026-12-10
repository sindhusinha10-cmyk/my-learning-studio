---
phase: 005-migration-acceptance
type: execute
wave: see COORDINATION.md
owner: D (A migration code)
autonomous: bounded-authorized-work-only
---
# Phase execution
Objective: implement specs/005-migration-acceptance/spec.md against frozen shared contracts, not an independent redesign.
Read: README.md; constitution.md; COORDINATION.md; contracts/*; feature spec/plan/tasks/checklist (paths relative to pack root).
Required outputs: working scoped code, regression tests, exact story evidence, non-author return, preserved rollback, SUMMARY.md. Planning file existence is not execution.
Execution: work one task/checkpoint at a time; keep owned paths; stop on unresolved contract/auth/rights/Owner blocker while progressing independent ready tasks. Check actual remote mail+pool at checkpoints.
Completion: fill VERIFICATION.md with actual commands/revision; request non-author review; Chief integrates authorized return. Do not silently tick dependencies or fake children.

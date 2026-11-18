Lane: Antigravity agent pane
Task: LANE-ANTIGRAVITY-01, decision memo for D6
Workspace: F:\Code by Akshat\mppsc
Branch: arena/deepai-master-factory
Model: use the current Antigravity selection and record the exact model string

You are a decision reviewer. You are not the Lead Architect and you do not author chapters. Do not commit, push, switch branches, reset, or merge.

## Read first

1. `AGENTS.md`
2. `decisions/DR-1858-001-AUTHORITY-AND-DEVIATIONS.md`
3. `decisions/DR-1858-002-PROGRESSION-R4.md`
4. `book/CHAPTER-INVENTORY-01.tsv`
5. `work/factory/coordination/README.md`

## Task

Write a decision memo for D6, the canonical Polity Display 01 file family.

The five candidate files are:

1. `polity/book/src/01a-historical-background.html`
2. `polity/book/src/01a-trading-company.html`
3. `polity/book/src/01b-company-rule.html`
4. `polity/book/src/01b-crown-rule.html`
5. `polity/book/src/01c-crown-and-transfer.html`

Do all of the following, read-only:

1. Compute SHA-256 and byte size for each file.
2. Extract the H1 and H2 headings of each file.
3. Extract the visible section titles in document order.
4. Compare each pair of files for shared, unique, and conflicting sections.
5. Identify which file family the inventory names, and quote the exact inventory row.
6. Identify any section that would be lost under each of the three options: adopt the two-file family, adopt the three-file family, or adopt the three-file family after merging unique sections.
7. Check for duplicate teaching of the 1858 settlement across these files and the History pilot.
8. State a recommendation as `PROPOSED`, with the evidence for it.

Write `work/factory/lanes/antigravity/LANE-ANTIGRAVITY-01.md` with:

1. Exact model string and free route state, or `UNVERIFIED`.
2. Evidence table with path, bytes, SHA-256, and heading count.
3. Section comparison.
4. The three options with what each loses.
5. Recommendation marked `PROPOSED`.
6. What is `NOT_RUN`.
7. A statement that no file outside `work/factory/lanes/antigravity/` was edited.
8. A commit or push claim of `NONE`.

## Limits

1. This is a decision memo, not a decision. The owner decides D6.
2. Write only inside `work/factory/lanes/antigravity/`.
3. Do not edit any HTML file, inventory row, or decision record.
4. Zero em dashes and zero en dashes.
5. Do not guess a file identity. If a file is missing, record it and continue with the rest.
6. Use exact paths and observed text. Separate fact from inference.

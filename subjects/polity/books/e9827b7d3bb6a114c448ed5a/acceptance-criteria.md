# Acceptance criteria: 22.)  Polity Part-1  (Vision-2021)

Subject: Polity (polity). Book id: e9827b7d3bb6a114c448ed5a.

Status words are measured from the files on disk and from the tracked subject ledger
`work/subjects/polity/pipeline-state.json`. A status of NOT_RUN means no evidence was found,
not that the check passed.

| Id | Criterion | Source of status | Status |
| --- | --- | --- | --- |
| AC-S0-1 | Source file is present at its recorded path | MEASURED | PRESENT |
| AC-S0-2 | Markdown extraction exists with a SHA-256 | MEASURED | PRESENT |
| AC-S0-3 | Every page is extracted | MEASURED | PRESENT |
| AC-S1-1 | This book is in the subject contents list | MEASURED | PRESENT |
| AC-S1-2 | This book is in the subject skeleton | MEASURED | PRESENT |
| AC-S1-3 | Step 1 TOC and skeleton reports pass for the subject | LEDGER | FAILED |
| AC-S2-1 | Step 2 evidence reports pass for the subject | LEDGER | NOT_RUN |
| AC-S3-1 | Step 3 checker reports pass for the subject | LEDGER | NOT_RUN |
| AC-S4-1 | Step 4 assembly and proof reports pass for the subject | LEDGER | NOT_RUN |
| AC-S5-1 | Owner signs off this exact book revision | OWNER | HELD_FOR_OWNER |

## Measured numbers for this book

- Contents list rows: 69
- Skeleton nodes: 30
- Extracted pages: 0 of 0
- Source bytes: 6340951

## Owner gates

- Step 1 accept_toc: not accepted by an agent. The Owner accepts it in the Step 1 screen.
- Step 5 sign-off: not accepted by an agent. The Owner signs the exact book revision in Step 5.

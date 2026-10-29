# Small prompt: which prompts are current, and which would mislead

**For.** the implementor on `arena/fee670f7-mp`, before R1.
**Time.** One pass, no building.
**Why.** There are **75** prompt files in the repository: **11** live prompts on my branch, **61** under `polity/prompts/`, and **3** in the research pack. At least **eight** still contain strings this book has corrected, so a builder that follows an old prompt will rebuild an error.

---

## Do this, in four steps

1. **List every prompt file** with its last commit and date:
   `git log -1 --format='%ci %h' -- <file>`, for `polity/blueprints/PROMPT-*.md`, `polity/prompts/*.md`, `polity/research/PACK-01/*PROMPT*`.
2. **Grep each one for these superseded strings** and record the file and the line. Every one of them is corrected on the page now, so a prompt carrying it is stale:
   - `106 million` and `seventeen words` (corrected to 79 million and eighteen)
   - `five days after the first sitting` (four days)
   - `six days` of Objectives Resolution debate (eight sitting days)
   - `33 cross references` (the real count is 158 tokens, 143 at stations)
   - `eighteen plate`, `R02-01 to R02-18` as a chapter 02 programme (withdrawn)
   - `11 units` on a `1200` canvas (the floor is 11 px at 980)
   - `s3a-9` described as unbuilt (it is built)
   - `15 figures` or `20 pages with no figure` (the served book has 391)
3. **Write one table**: file, date, status, and what it would cause if followed. Three statuses only: **current**, **superseded** (says something now wrong), **historical** (a record of a past round, correct for its date, not an instruction).
4. **Propose a single index**, `polity/blueprints/PROMPTS.md`, with one line per file: name, date, status, and the round it belongs to. **Do not delete or rewrite any prompt.** History is evidence, and an old prompt that is labelled is safer than a missing one.

## The rule this pass establishes

**A prompt is current only if it is on the list, and the list has one entry per round.** From R1 onward the implementor works from `PROMPT-15`, `PROMPT-13`, `PROMPT-14` and `MASTER-PLAN-GAPS-01`, and from nothing else. Anything not on the list is history.

## Report

One table, the count of files by status, and the proposed `PROMPTS.md` index. No code, no pages, nothing built.

name: current-affairs-sidecar-research
description: Research live/recent affairs in standalone sidecar files without mutating immutable Step 0 books

---

## Purpose
Gather and organize current-affairs material (recent events, scheme updates, judgments) as separate research sidecars, never by editing an immutable Step 0 book.

## When to Use
- Exam prep needs events after the source book date
- Owner asks "what is the latest on X"
- Updating a topic with new developments

## Checklist
- [ ] Confirm the book/Step 0 artifact is immutable: do not edit it
- [ ] Create a sidecar under `work/<slug>/research/` with a clear name and date
- [ ] For each item record: event, date, source URL/title, one-line relevance
- [ ] Prefer official sources (gov, court, PIB, ministry) over blogs
- [ ] Mark each item FRESH (< 30 days), RECENT (< 1 year), or DATED with date
- [ ] Flag anything UNVERIFIED if only one weak source
- [ ] Link sidecar back to the relevant book claim ids
- [ ] Keep ASCII only; no en/em dashes

## Anti-Patterns
- Rewriting book.md to insert new events
- Unsourced "recent development" bullets
- Mixing official and rumor-level sources without labels
- Sidecar without dates - it becomes untrustworthy fast
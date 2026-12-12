# C1-09 Candidate Skeleton Diff to Chief1: polity

Author: Factory System (Phase 2)
Date: 2026-12-12
Status: proposal for Owner/architect review. Nothing here is accepted.

## What this record is

C1-09 asks whether the chapter agrees with the candidate skeleton. That is an explicit
Owner/architect step, so this record states the current skeleton in numbers, lists every
point a reviewer would have to agree or disagree with, and proposes a decision for each.
It is a diff in the sense of "current state versus proposed state", not a line diff against
a Chief1 file, because no Chief1 skeleton file is present on this machine to diff against.

## Current skeleton (work/subjects/polity/step1/skeleton.json)

- Schema `step1.skeleton.v1`, generated 2026-12-08T23:56:00Z
- 4006 nodes from 28 books: 20 at level 1, 966 at level 2, 3020 at level 3
- Kinds: SOURCE_DERIVED 3963, CANONICAL_TOPIC 19, GAP_CANDIDATE 24
- Status: COVERED 3982, GAP 24
- Coverage: 3982/4006 nodes (99.4 percent), 7494/2651 sheets mapped
- acceptance_status PENDING_M4_REVIEW, is_accepted_toc false
- holds HELD_STEP2 and HELD_STEP3, step3_status HELD_STEP3

## Diff points

### D1. Quarantined book nodes still credited

- Current: 89 nodes from `1307f2201fea6637d62961de` carry status COVERED, and all 89
  titles are unreadable mojibake.
- Proposed: refuse all 89 nodes because the book is NOT_USABLE, regardless of the
  legibility detector, and disclose them under C1-08.
- Reviewer decision needed: exclude now, or wait for a clean copy of the book.
- Evidence: `work/subjects/polity/reports/step1/C1-08-UNREAD-REGIONS-DISCLOSURE.md`

### D2. The 24 gap candidates

The 24 gaps split into three groups:

| group | ids | proposed handling |
| --- | --- | --- |
| Boilerplate noise | gap-cd47af6fd4363f72, gap-f3bc17fefadce5eb, gap-423ef7ac485f9b6e, gap-e28809a3784d2e5a (all "Telegram Account : 8368616092"), gap-6ab2b76593f98d39 ("AKS www.aksias.com") | Drop from gaps. These are channel handles, not chapter topics. |
| Real topic with no located range | gap--state-executive ("State Executive") | Keep as GAP. The topic is real and the source range is not located. |
| Contents rows that lost their page range | gap-25ebd9e705082437 to gap-6897af92408c05f9 ("02. Preamble", "03. Fundamental Rights", "9. The Governance System", and the rest of the "D9-D" style rows) | Investigate. These look like printed contents rows whose page labels were mangled into "D<n>-D", so the range was not parsed. They are probably recoverable from the same book, not true gaps. |

The 2026-12-10 runtime validation reports 7 gaps (0.4 percent of 1738). The tracked copy
here reports 24 of 4006. The difference is because the two artifacts were built at
different times from different book sets; this is stated, not reconciled by hand.

### D3. Book set

- Current: 28 books contribute skeleton nodes.
- Earlier TOC build: 41 books had a Step 1 TOC (validation.2026-12-09-PASSED-stale.json).
- Proposed: confirm the intended book set for the skeleton. If more books are intended,
  the skeleton must be rebuilt from the ledgers; if 28 is intended, say so.

### D4. Node count difference

- Tracked skeleton: 4006 nodes.
- Runtime snapshot in validation.json: 1738 nodes.
- Proposed: decide which artifact is canonical for acceptance. Acceptance should read one
  artifact, and this difference should be explained before any TOC is accepted.

### D5. Coverage denominator

- Current sheets coverage: 7494 mapped against 2651 pages (numerator exceeds the
  denominator because one page can hold several mapped regions).
- Proposed: document that the sheet numerator is a count of mapped regions, not a count of
  unique sheets, or change it to unique sheets so the ratio cannot exceed 100 percent.

## What is NOT claimed

- No node was changed by this record. It is a proposal only.
- acceptance_status stays PENDING_M4_REVIEW and is_accepted_toc stays false.
- No Chief1 file was modified, because none is present on this machine.

## Requested Owner decisions

1. D1: exclude the quarantined book from the skeleton now, or wait for a clean copy.
2. D2: drop the boilerplate gaps, keep State Executive, and investigate the mangled
   contents rows.
3. D3: confirm the intended book set.
4. D4: name the canonical skeleton artifact.
5. D5: keep or change the sheets coverage denominator.

## Dash check

This record contains zero U+2013 and zero U+2014.

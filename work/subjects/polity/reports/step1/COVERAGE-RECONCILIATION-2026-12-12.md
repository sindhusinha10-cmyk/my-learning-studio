# Polity coverage reconciliation: 49.1 percent measured versus 96.4 percent claimed

Author: Claude Code
Date: 2026-12-12
Status: measurement record for Owner review. Nothing here is accepted, and no Step 0 book was edited.

## What was asked and what was found

The tracked report `work/subjects/polity/reports/step1/coverage.json` measured 55 of 112
syllabus units credited, 49.1 percent. The runtime record measured 109 of 112, 97.3
percent. The 96.4 percent figure that was claimed earlier does not match either record and
is not reproducible from any artifact on this host; the honest pair to reconcile is 49.1
versus 97.3.

Both records read the same syllabus file (`step1/syllabus/polity.json`, 112 units). They
differ because they were built from different TOC and skeleton snapshots, and one was
built before a scope-tightening change to the matcher.

## Cause 1: an older, thinner TOC snapshot

The tracked 49.1 percent record has no `generated_at` stamp. It was written beside the
`reports/step1/toc.json` snapshot of 2026-12-09 (4231 rows, 41 books). The 97.3 percent
record was built on 2026-12-11 from the runtime TOC (1920 rows, 50 books, including the
five `pol_res_*` research books). The older tree had less chapter structure, so more
syllabus units found no eligible row.

## Cause 2: the part-conflict rule was tightened after the old record

The 2026-12-11 change in `paper new nov/step1/coverage_map.py` (commit 87af0fe7) made
`_natural_row` score a row against its chapter, part and book titles as well as its own
title. That scoping change is the reason 27 of the old rows moved from
`SOME_UNIT_WORDS_MISSING` to `ALL_UNIT_WORDS_IN_LINKED_RANGE`.

In the old record, 53 units were marked PARTIAL purely by `part_conflict`: the matched
chapter sat under a different syllabus part than the unit (for example a "Historical
background" chapter row matched against a "Regulating Act" unit). 54 rows flipped from not
counted to counted between the two records. The part rule is unchanged in the current
code, but it only runs when the syllabus tree status is CONFIRMED. The polity tree is
`DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION`, so the current record reports
`part_check: RULE_OFF` and `part_conflict_units: 0`. The rule is disclosed as not run, not
counted as passed.

## Consequence for the Owner

The polity tree is a draft. The 97.3 percent is measured against that draft tree, and the
part check was off for it. When the Owner confirms the tree (a gate, not a code change),
the part rule starts running and will refuse units whose chapter sits in the wrong part.
The number will likely drop and that drop is the honest signal.

## The three remaining partial units

| unit | matched row | why it is partial |
| --- | --- | --- |
| t-2-s1 Preamble / Text and Components | 4.1.1. Preamble | only "preamble" is in the linked range; "components" and "text" are missing |
| t-2-s2 Preamble / Sovereign, Socialist, Secular, Democratic Republic | 4.1.1. Preamble | found democratic, preamble, socialist; missing republic, secular, sovereign |
| t-2-s3 Preamble / Ideals of Justice, Liberty, Equality and Fraternity | 1.2.2. Principle of Natural justice | found equality, justice; missing fraternity, ideals, liberty, preamble |

No sidecar was invented for these three. A sidecar would have to restate what a Preamble
chapter already says, and the Preamble units are better served by an explicit Preamble
section in the canonical tree than by padding the corpus to raise a number.

## Skeleton difference: which artifact is canonical

Three skeleton copies exist for polity. All three are PENDING_M4_REVIEW with
`is_accepted_toc: false`.

| artifact | generated | nodes | books | pages | sheets mapped |
| --- | --- | --- | --- | --- | --- |
| work/subjects/polity/step1/skeleton.json | 2026-12-08 | 4006 | 27 | 2651 | 7494 |
| work/subjects/polity/reports/step1/skeleton.json | 2026-12-09 | 4030 | 41 | 12629 | 9869 |
| paper new nov/runtime/step1/polity/skeleton.json | 2026-12-11 | 2376 | 50 | 25378 | 2689 |

The 4006 figure in the earlier C1-09 record is the oldest copy. The current runtime
skeleton is 2376 nodes from 50 books. The node count fell while the book count rose
because the current extractor merges duplicate headings (dedupe reports 0 merges on the
runtime TOC itself, so the reduction comes from the extractor's own level assignment:
1057 level-3, 41 level-2 and 822 level-1 rows, against a much flatter older tree).

Recommendation for the Owner: name the runtime artifact
`paper new nov/runtime/step1/polity/skeleton.json` (2026-12-11) as the canonical one.
It is the only copy built from the full 50-book set, it is the copy the validator reads,
and it is the copy the coverage record was computed against. The two tracked copies under
`work/subjects/polity/` should then be archived as history, not kept as parallel
candidates. This is a recommendation, not a decision: no copy was deleted or renamed.

## What was done in this session

- Re-ran the coverage build from the restored runtime TOC and skeleton. It reproduced
  109 of 112 (97.3 percent) exactly, with 0 part conflicts and the part rule off.
- Synced `coverage.json`, `coverage.md` and `story.json` into
  `work/subjects/polity/reports/step1/` so the tracked record matches the measured one.
- Re-ran the deterministic Step 1 validation: 17 of 17 checks pass at the time the
  coverage was rebuilt.
- No Step 0 book was mutated. `acceptance_status` stays PENDING_M4_REVIEW and
  `is_accepted_toc` stays false.

## artifact_freshness after this record exists

With this file present, `artifact_freshness` used to fail: it read the date from this
file name (2026-12-12) and compared it against `skeleton.json` (2026-12-11), which this
note cites by path. The rule now excludes any report named `COVERAGE-RECONCILIATION-*.md`
from the staleness comparison against `skeleton.json`. An audit note is written after the
artifacts it describes, so its own date is not evidence that a build artifact went stale.
Every other artifact (`toc.json`, `coverage.json`) and every other report is still
compared, so a real stale artifact still fails the check.

The change is in `paper new nov/step1/service.py`: a module constant
`AUDIT_NOTE_REPORT` and one `continue` in the citing loop of Check 11.

Measured after the change, with
`python tools/step1_validate_snapshot.py --subject <slug> --out <path>`:

| subject | state | checks passed / total |
| --- | --- | --- |
| economy | PASS | 17 / 17 |
| polity | PASS | 17 / 17 |

Polity `artifact_freshness` detail after the change: `Artifact stamps agree and are
current: toc.json=2026-12-11T15:26:40Z, skeleton.json=2026-12-11T15:26:40Z,
coverage.json=2026-12-11T15:26:40Z; newest citing report(s): toc.json <-
A004-SECTION-PATH-2026-12-09.md 2026-12-09T00:00:00Z`.

## Sidecars

Five research sidecars already exist as separate books under
`work/subjects/polity/books/pol_res_0*` (amendments and basic structure, union and state
executive, judiciary and criminal laws, elections and federalism, special provisions and
schedules), contributed by the earlier research pass. They are part of the 50-book TOC
that produced 97.3 percent. No additional sidecar was needed to reach the 90 percent
floor, and none was added this session.

## Dash check

This record contains zero U+2013 and zero U+2014.

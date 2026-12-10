# AI tester: first real run against live artifacts

Date: 2026-12-09
Runner: qoder session, branch `arena/deepai-master-factory`
Command: `"mppsc new nov/step0/.venv/Scripts/python.exe" "mppsc new nov/step1/ai_tester.py" "mppsc new nov/runtime"`
Scope: deterministic half only. No model call was made, no inference was purchased.

This report is a measurement, not an acceptance. No gate was accepted. `accept_toc` is
unchanged and polity Step 1 stays `FAILED` in the ledger.

## Question bank self-test

- 27 questions total, 26 deterministic, 1 reserved for AI judgement.
- 26 of 26 discriminate: each has a fixture that passes it and a fixture that refuses it.
- 0 defective.
- Kinds: structure 7, link_integrity 5, coverage_completeness 4, fiction_labelling 3,
  actuality 3, story_readiness 3, legibility 2.

## Per-book coverage, topic and subtopic (Owner ask)

Read from the locators each coverage row carries (`evidence[].book_id`), not from a label.

| Subject | Units | Covered | Percent | Books actually cited | Units with no book |
| --- | --- | --- | --- | --- | --- |
| polity | 112 | 108 | 96.4 | 9 | 0 |
| modern-history | 128 | 93 | 72.7 | 6 | 0 |
| economy | 127 | 92 | 72.4 | 30 | 0 |

Polity cites 9 books. The quarantined book `1307f2201fea6637d62961de` is recognised from its
tracked `QUARANTINE.md` record and contributes 0 credited units, so the with/without split is
currently identical for polity.

## How each unit was covered (this is what makes a story possible later)

| Subject | All unit words inside the cited range | Some unit words missing | Not measured |
| --- | --- | --- | --- |
| polity | 29 | 83 | 0 |
| modern-history | 14 | 102 | 12 |
| economy | 8 | 109 | 10 |

Only 29 of 112 polity units are word-complete inside the pages they cite. The other 83 are
credited on a partial title/word overlap. That is a fact about teaching readiness, not about the
locator being wrong.

## Link integrity

Step 2a record: `runtime/step2/<subject>/link.json` does not exist for any of the three
subjects. The tester now reports `verdict: NOT_RUN` for it instead of a green flag.

Step 1 link evidence (the claim each credited unit already makes):

| Subject | Rows | Rows with a link block | Credited with no locator | Book not in TOC | Bad sheet range | Word match median | min | Sound |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| polity | 112 | 112 | 0 | 0 | 0 | 80.0 | 28.6 | yes |
| modern-history | 128 | 128 | 0 | 0 | 0 | 50.0 | 10.0 | yes |
| economy | 127 | 127 | 0 | 0 | 0 | 37.5 | 0.0 | no |

Economy fails because at least one credited unit rests on a range that holds 0 percent of its
words while claiming `scope: SATISFIED`. That specific claim is what the Owner should not have to
trust a badge for.

## Story readiness

| Subject | Segments | Real | Fictional | Actual-story segments | Unplaced units |
| --- | --- | --- | --- | --- | --- |
| polity | 20 | 19 | 1 | 0 | 2 |
| modern-history | 20 | 9 | 11 | 0 | 84 |
| economy | 20 | 13 | 7 | 0 | 102 |

Answer to "did an actual story happen for polity": not yet in the artifacts. All 20 polity
segments are teaching frames; none is recorded as an actual event narrative. History real share
is 45 percent of segments, which is measured against the Owner's 99 percent target and reported
as a gap, per the Owner decision that the target is reported not silently enforced. No unlabelled
fiction and no fiction carrying facts was found in these segments.

## Contradiction left open

`ai_tester.py` questions Q02 and Q03 report FAIL for all three subjects while
`coverage_completeness.all_ok` reports true. They use different denominators and floors. This is
recorded rather than smoothed over; the two need one agreed definition before either number is
quoted.

## Limits of this run

- Economy was re-measured separately after the first capture was truncated: 20 segments, 13 real,
  7 fictional, real share 65.0, unlabelled fiction 0, fiction carrying facts 0, unplaced units 102,
  `economics_fiction_clean: true`. Those are the figures in the table above.
- `story_readiness` reports every subject's flags on every subject, so an economy row also carries
  `polity_has_actual_story: false` and `history_real_pct: 0.0`. The values are real, the placement
  is confusing, and the wrapper returns `all_ok: null`. That needs cleaning before a human reads it.
- Segment counts are capped at 20 per subject in the current story artifacts, so "20 segments" is
  what exists, not a claim that each subject has exactly 20 stories.

## Not done

- The AI judgement half (`step1/ai_judge.py`) is wired to the admitted-free router but was never
  run here. The free daily allowance is exhausted on this host, so running it needs either a
  working free route or an explicit Owner decision. Nothing was paid.
- No question asks about prose teaching quality yet; that is the AI-judgement lane.
- The screen lane (Kilo) is unaffected by these files.

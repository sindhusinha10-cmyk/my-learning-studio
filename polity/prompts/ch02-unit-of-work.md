# CH02 Unit of Work: Station Budgets, Layouts and Sequencing

Authority: `polity/audit/CH02-ROUND-01.md` (scores and patch directives P-01 to P-10), `polity/audit/CH02-REPRESENTATION-REVIEW.md` (panel grammar) and `polity/work/02/30-representation-map.csv` (station map). This file defines how the implementor packages the remediation. It does not authorise any new content direction.

## 1. The unit

One unit of work is one station (one `h2` anchor, for example `s2-7`). A unit is complete only when all six conditions hold inside that station:

1. The panel specified in the representation map is built and passes `tools/check_polity.py`.
2. Every fact in the replaced paragraphs survives, in the panel or in residue prose. The implementor diffs facts, not words.
3. Every probe in the station probes_served column reaches at least Thin, and every P0 probe reaches Worked (two teaching contexts, of which the panel may be one and residue prose or the closing card the other).
4. No sentence in the station exceeds 45 words and no prose paragraph exceeds 90 words.
5. Every tracked technical term carries its bracketed gloss at first use in the station (gloss bank in `ch02-writing-standard.md`).
6. Zero em dash and en dash codepoints, zero coaching attribution strings.

Units are never batched across files. Finish a file, run the full harness, and only then start the next file. Order of files: 03b first (its exemplar table at s3b-7 is the conversion standard and its s3b-2 breach is the worst), then 02 (largest P0 count), then 03a, then 03c (lightest touch).

## 2. Station budget

Target station size is 550 to 900 total words, counted as prose paragraphs plus panel and table text plus figcaptions inside the station. Current prose alone runs 154 to 592 words per station (see the CSV map), and panels now under construction will add 120 to 300 words of structured text per station. The budget therefore disciplines growth in both directions:

| Station type | Total word budget | Prose ceiling | Panel expectation |
|---|---|---|---|
| Narrative and design (most of file 02) | 550 to 750 | 350 words, in paragraphs of 90 words at most | 1 panel, 2 where the map says so |
| Evidence (file 03a) | 550 to 700 | 250 words | 1 panel plus the quantified annotation the map specifies |
| Argument (file 03b) | 650 to 900 | 500 words of protected verdict prose | 1 evidence panel per charge |
| Exam and legacy (file 03c) | 550 to 800 | 300 words | Tables count as panels here |
| Closing cards (s2-18, s3a-8, s3b-10 card, s3c-5) | 300 to 450 | Verdict sentences only | Tile or Ladder per map |

A station that cannot reach 550 total words without padding is reported to the auditor instead of padded. A station that exceeds 900 total words is split only with auditor approval, because station anchors are deep linked from the sidebar navigation of all four files.

Duplication rule: files 02 and 03a currently teach the mandate arithmetic, the committees and the readings twice. After conversion, 03a is the single evidence home for numbers (arithmetic, sessions, amendment counts) and 02 carries the narrative with a one line pointer ("the arithmetic is kept at 3A.1"). Pointers replace repetition. Repetition that remains must add a different fact in each home, or it is deleted and the fact kept once, in 03a. This is the only deletion this programme permits, and it deletes a duplicate, never a fact.

## 3. Standard station layout

Every converted station follows the same vertical order, which mirrors the trigger, mechanism, outcome, exam trap structure in `AGENTS.md`:

1. H2 heading with data-num, data-nav and data-group unchanged.
2. Opening prose pair: trigger paragraph (the crisis or question), at most 90 words.
3. The panel (mechanism made visible), with title, WHAT THIS SHOWS strip of at most two sentences, and numbered figcaption.
4. Outcome prose: what the mechanism produced, at most two paragraphs of 90 words.
5. Exam trap line or short paragraph where the map or the fact register marks a variant (165 against 166, 207 against 211, official against national language). Trap lines state both forms and name the source that settles the pair.
6. Hindi terminology strip where the station introduces examinable terms, following the existing house pattern at station ends.

Existing strong figures stay in place and count toward the panel expectation. The sixteen figure set named as keep or exemplar in the map (among them 02 Figures 1, 5, 6 and 10, 03a Figures 3 and 8, 03b Figures 1 and 3 to 5, 03c Figure 1) may gain annotations but may not be redrawn without auditor approval.

## 4. Sequencing inside the patch programme

| Tranche | Contents | Gate effect |
|---|---|---|
| Tranche 0 | P-01 to P-06 text corrections (attribution line, French practice, Bhopal, 59 days, spine figure text, cross references) | Opens gates G1 and G4. Do this before any panel work. |
| Tranche 1 | The 17 P0 stations in the CSV map | Lands about three quarters of the absent probes. |
| Tranche 2 | The 17 P1 stations, then the 12 P2 stations | Clears the paragraph backlog and the thin probes. |
| Tranche 3 | P-07 sentence splitting sweep and P-09 gloss sweep, verified by re-running the clarity scan | Brings SENT45 to zero and UNGLOSS to zero. |

After each tranche the implementor runs the four harness commands in `ch02-handover.md` and records the outputs. Work stops for auditor review if any tranche makes a previously Worked probe regress, or if `tools/check_polity.py` stops reporting all clean.

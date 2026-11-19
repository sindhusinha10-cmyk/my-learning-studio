# Visual Playbook: SVG and Teaching Graphics

Status: `PROPOSED`. Lane standard from 2026-11-18. It approves nothing.
Applies to: every chapter in History and Polity.
Precedence: `AGENTS.md` section 0 and 1, then the topic charter, then this playbook, then a chapter plan.

## 1. When to use a visual

Use a visual when the learner must **see** one of these relationships and prose forces them to rebuild it in their head:

| Relationship | Signal that prose is weak | Preferred form |
|---|---|---|
| Sequence | The reader keeps reordering steps | Numbered stepper or timeline cards |
| Causal chain | "because" sentences run three clauses long | Left-to-right flow with named bodies |
| Institutional relationship | Two same-named bodies get merged | Two-column matrix, or two panels with place labels |
| Territorial or jurisdictional change | Boundaries matter but are invisible | Static table of units, or an SVG map only with a committed claim for every drawn boundary |
| Comparison | A list of "on one hand" bullets | Comparison table, or the institutional matrix |
| Quantity or proportion | A number without a whole | Bar or seat matrix, only where the packet asserts the figure |
| Decision path | Conditional wording repeats | Branch flow with direct labels |
| Timeline | Dates belong to different instruments | Timeline with instrument labels and attribution |
| Hierarchy | Indentation appears in prose | Tree or radial SVG |

Do not use a visual when:

1. The relationship is a single sentence.
2. The audience would read the twin instead of the figure.
3. The only honest form is a table, and a table is already present.
4. The visual would need an invented boundary, count, or label to look complete.
5. Two figures answer the same reader question. Duplicates are defects.

A text-only decision is valid and must be recorded as `TEXT_ONLY` with a reason. There is no visual quota anywhere in this factory. Coverage is measured by relationships and questions, never by SVG count.

## 2. SVG contract (mandatory for every figure)

1. Static inline SVG. No script, no external asset, no network fetch, no embedded raster, no animation, no font dependency beyond declared generic families.
2. Valid `viewBox`. Width and height are fluid in CSS; the aspect ratio never breaks.
3. `role="img"` with `aria-labelledby` naming a unique `title` ID and a unique `desc` ID. IDs are page-unique and stable.
4. `desc` states the reader question, the row or node count honestly, and the count of bounded or unsupported parts. A figure never claims more backing than it has.
5. Every string inside the SVG appears in the text twin. Nothing appears in the twin that is absent from the SVG except explicit boundary statements.
6. Direct labels. Where a marker carries meaning, the meaning is also written as words next to it.
7. One relationship per figure. A figure that needs two sentences to state its relationship is two figures or a table.
8. Claim binding. Every row, node, or edge carries committed claim IDs in `data-claim`. Only IDs from the topic's committed packet at the named evidence revision. No widening a claim to cover a row it does not assert.
9. Every qualifier that belongs to a claim travels with the visual element that shows that claim.
10. Unsupported content is drawn as a boundary, not as a blank or a guess. Blank reads as "nothing"; the intent is "not asserted here".
11. Greyscale-safe by construction: pattern, shape, dash, and text carry the meaning; hue never does.
12. Microtext floor: 11 px inside the SVG coordinate system for any text that carries meaning. Marker words are not exempt.
12.1 No text may sit directly on a hatch, pattern, or photograph tone. Give every label a clear backing panel, or reduce the pattern beneath it. The test is legibility in a greyscale print proof, not legibility on a backlit screen.
12.2 **Never describe an existing artifact from a plan or from memory.** Every statement about drawn bytes, in a plan, a review, or a verdict, must come from a measurement run at the named hash. The r5 planner asserted that in r4 "all text sits on clear sub-panels"; measurement of the frozen bytes found 9 text lines sitting directly on the hatch strokes across 4 body boxes, with no backing panel anywhere in the figure. A planner's description of bytes is a claim about bytes and stays unverified until measured.
13. Print-safe: the figure fits A4 portrait at 100 percent without clipping, and never splits so that its legend lands on a different page than the rows it explains. If a split is unavoidable, the legend repeats.
14. Colour is permitted only where a colour-blind and greyscale reader loses nothing.
15. Every figure has an acceptance test written before it is built, and the test is runnable by a non-author.
16. A figure is frozen by hash. Any later claim change invalidates the figure approval.
17. The builder never signs its own build. Review happens at the frozen hash by a different task.

## 3. Twin contract

1. Placement: `div class="sr-only visual-twin"` immediately after the SVG, inside the same `figure`.
2. Form: a real `table` with `caption`, `thead`, `tbody`, `th scope="col"`, `th scope="row"`.
3. Column set comes from the charter. For an institutional matrix the columns are: Question, Before, After, Changed or carried over, Source IDs, Qualifier.
4. Row set equals the charter's required rows, in charter order, one body row each. A split row is one row whose cells state the split; it is never padded into fake extra rows.
5. Every cell either matches the drawn label or states the boundary explicitly. Never an empty cell, never a silent dash.
6. `Source IDs` cells carry literal claim IDs, or the literal token `NO_COMMITTED_PACKET_ASSERTS_THIS_ROW` with the nearest account named as nearest only, in parentheses.
7. Qualifier cells carry the exact qualifier wording that travels with the claim: single-secondary, textbook-described, "not the Section 41 rule", "start not dated", customary versus statutory designation, packet-scoped boundary wording.
8. Print behaviour: twins are screen-reader-only in default print. The text-only print edition opts in through `body.print-text-twin`. The lane records both behaviours in every print test.
9. Duplication check: where the SVG `desc` and the twin both speak, decide which is authoritative and record the other as a finding. Never leave double narration unexamined.

## 4. Seven-row matrix rules (the 1858 pattern, generalised)

1. Seven charter rows means seven row bands in one static matrix, in charter order. A five-row figure plus a separate three-row boundary table is a recorded deviation, never compliance, and the requirement is never silently redefined to five.
2. Each band states: row label in charter wording, before cell, after cell, marker cell.
3. Verified rows use the marker grammar in section 5.
4. Rows with no committed assertion use the boundary grammar in section 6 and appear inside the matrix, not outside it.
5. Rows where only one half is asserted use a sub-panel inside the same band. The band label names the asserted half so a reader cannot merge it with another body.
6. After-state-only rows carry no triangle. The marker cell reads the state of the evidence, not an implied change.
7. The `desc` and the caption state the counts separately: verified drawn rows, after-state-only rows, split rows, bounded unsupported rows.
8. The matrix answers exactly the charter viewer question. If a row answers a different question, it belongs in another figure.
9. Every row has an acceptance test a non-author can run.

## 5. Marker grammar (fixed across the factory)

| Meaning | Shape or pattern | Extra rule |
|---|---|---|
| Authority changed | Filled triangle | One row per figure may use it, and only where a before-state is asserted |
| Continuity carried over | Two short bars plus dashed border | Dashed border never appears without the bars or a label |
| Body replaced or created | 45-degree hatch fill plus solid stroke | Hatch never fills a whole area that also carries dense text without a clear sub-panel |
| Financing or non-body fact | Plain box, no hatch, no dash, no marker shape | Marker cell states "after only" plus the reason |
| No verified before-state | Light panel that also carries literal text | Tone is never the only signal; contrast against white is too small to rely on |
| Boundary, not drawn | Double or hatched border strip, no state box | Must be visually unmistakable from every verified cell |

Legend rules: every symbol used appears once in the legend with a text label beside it. The legend chip itself must not depend on tone alone. If a symbol appears once in the figure, prefer a direct label over a legend indirection.

## 6. How an unsupported row must look

1. Same band height and same position discipline as a verified row, so the reader sees it was asked.
2. Border grammar no verified cell uses.
3. Literal label: `UNSUPPORTED - no committed packet assertion`.
4. Sub-line naming the nearest account, phrased as nearest, never as backing.
5. Marker cell: a key that reads `bounded, not drawn`.
6. Twin `Source IDs` cell: the literal token.
7. Wording is packet-scoped. "The committed packet does not assert" is permitted. "The sources are silent", "nothing changed", and "there was no such thing" are forbidden.

## 7. Print and greyscale rules

1. Every figure is judged on an A4 greyscale proof, not on a screen.
2. Distinctions must survive: hatch versus plain versus dashed versus light versus boundary strip.
3. Light-panel versus white contrast is around 1.14, effectively invisible in greyscale. Any light fill must therefore always carry text.
4. Print scale floor 11 px for meaningful text, and the print proof must be read at 100 percent, not zoomed.
5. No figure may break across pages away from its legend.
6. Page break behaviour is checked for orphans and widows around figure headings and captions.
7. Where a wide figure must scroll horizontally, the twin and the table version carry the content, and the scroll cue is visible in print as a note, not as a hidden affordance.

## 8. What must never be drawn

1. A Section 41 rule, edge, arrow, exception, veto, or financial-concurrence link. The only permitted use of the phrase is an explicit negation.
2. Any before-state the packet does not assert, even as a faded box.
3. A territory list, an order of accession, a map boundary, or a transfer arrow without a committed claim for each drawn element.
4. A troop figure, ratio, regiment icon, or army composition not in the packet.
5. A council seat plan, member count, or name list not in the packet.
6. Any merge of the London Council of India with the Governor-General's council in India. Place words are mandatory.
7. A date that only one secondary textbook gives, presented as settled fact. Attribution travels.
8. The imperial title as an 1858 event. The 1861 council reforms as 1858 content. A legal dissolution of the Company in 1858. Self-government or enforceable rights in 1858.
9. A quotation. Until an official text is opened, figures paraphrase at textbook ceiling and say so.
10. Any generated raster, scene plate, illustration, or decorative motif standing in for a required figure.
11. A visual that answers a question nobody asked, or that repeats a relationship already drawn.
12. An empty cell, a placeholder dash, a `TBD`, or a `PASS` written into an artifact.
13. Colour-only encoding, hue-only status, or meaning carried by font weight alone.
14. Any coaching handle, tutoring channel, or exam-compile brand in a source note.

## 9. Planning record schema

Every visual plan record carries: `visual_id`, `reader_question`, `learning_job`, `relationship`, `form`, `source_claim_ids`, `data_rows`, `encoding`, `labels`, `text_twin_outline`, `print_constraints`, `accessibility_checks`, `what_it_must_not_imply`, `acceptance_test`. A plan that cannot state its single relationship in one sentence becomes a table.

## 10. Statuses a visual can honestly hold

`PROPOSED` (a plan exists) `PLAN_APPROVED` (owner authorised the plan) `BUILT` (bytes exist, unsigned) `CHANGES_REQUESTED` `ACCEPTED_FOR_TECHNICAL_CHECK` `TECHNICALLY_CHECKED_PARTIAL` `COVERED` `PARTIAL` `UNSUPPORTED` `ABSENT` `TEXT_ONLY` `NOT_RUN` `BLOCKED` `FROZEN`.

There is no `APPROVED_VISUAL` state produced by the builder. There is no `PASS` produced by a plan. A completed build is not an approved visual, and a visual review is not a release approval.

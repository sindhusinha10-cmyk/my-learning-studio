# Deliverable A: Seven-Row Coverage Verdict, 1858 r4 SVG and Text Twin

Lane: Sub-Architect for Visual and Teaching, SVG coverage line (R-SVG-COVER).
Date: 2026-11-18 (IST)
Type: **Coverage verdict only. Not a release approval, not a redesign, not a gate closure.**
Gate referenced: `G1-1858-A3` (VISUAL).
Verdict: **`COVERAGE_PARTIAL`, gate `G1-1858-A3` remains `BLOCKED`.**
Sibling machine record: `A-coverage-matrix.yaml` (same directory).

## 1. Inputs used

| Input | Role in this audit |
|---|---|
| `work/topics/history-1858/charter.yaml` `visual_obligations` | The requirement: `ONE_REQUIRED_STATIC_MATRIX`, `form: "Static two-column matrix with seven rows required by this charter"`, seven `required_twin_rows`, six `twin_columns`, encoding rules, `mandatory_qualifiers_in_twin`, `uncovered_rows_gap_ref: H1858-G13`. |
| `work/topics/history-1858/content/draft-r4.html` | The audited artifact, read only. |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | Claim-ID cross-check, read only. |
| `work/topics/history-1858/visuals/visual-plan-r5-proposal.yaml` and `.md` | The planner output: per-row coverage, source status, and qualifier language. Used as the row-by-row claim basis. The planner status is `PROPOSED`; nothing in it is an approval. |
| `work/factory/WAVE3-COVERAGE-AUDITOR-BRIEF.md` | Output schema, the 14 audit checks, and hard rules. |
| `work/factory/PILOT-GATE-REVIEW-2026-11-18.md` | Prior A3 position and the planner coverage table this audit re-measured. |
| `work/topics/history-1858/evidence/evidence-packet.yaml`, `gaps.yaml` | Committed-claim boundary and gap state (G09, G13). |
| `decisions/DR-1858-001-AUTHORITY-AND-DEVIATIONS.md` | The deviation on record, D4. |

Not used: the Polity vector store (quarantined).

## 2. Frozen bytes observed

| File | Bytes | CRLF | SHA-256 | Match to register |
|---|---:|---:|---|---|
| `work/topics/history-1858/content/draft-r4.html` | 53,257 | 937 | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` | MATCH |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | 25,399 | 634 | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` | MATCH |

Every finding below binds to these two hashes and to no other revision.

## 3. Structure measured in r4 (measured, not assumed)

Method: Python 3 over `draft-r4.html`, splitting the `<svg>...</svg>`, the `div.sr-only.visual-twin` block, and the `Table 4` block, then counting with regex and string counts.

| Measure | Result |
|---|---|
| `svg` elements in page | 1 |
| `viewBox` | `0 0 960 726` |
| `role="img"` and `aria-labelledby` on the svg | present, labels `fig-1858-matrix-title fig-1858-matrix-desc` |
| `title` and `desc` IDs | `fig-1858-matrix-title`, `fig-1858-matrix-desc`, both unique |
| All `id` attributes in the page | 20 total, 20 unique, zero duplicates |
| SVG row groups | 5: `row-metropolitan`, `row-checking-council`, `row-parliament`, `row-india`, `row-financing` |
| `sr-only visual-twin` blocks | 1 |
| Twin columns (`th scope="col"`) | 6 |
| Twin body rows (`tr data-claim` inside the twin) | 5 |
| Table 4 (`Required comparisons the committed packet does not assert`) rows | 3 |
| Claim IDs carrying `data-claim` inside the SVG | E01, E03, E04, E05, E06, E07, E08, E14 (8 distinct) |
| Claim IDs carrying `data-claim` inside the twin | E03, E04, E05, E06, E07, E08, E14 (7 distinct) |
| String `Territor` or `territor` inside the SVG | 0 occurrences (1 occurrence in Table 4) |
| String `European troop` inside the SVG | 0 occurrences (2 in Table 4) |
| String `Section 41` anywhere in the page | 0 occurrences |
| String `concurrence` in the page | 3 occurrences, all inside negations ("is not stated or drawn") |
| `script` tags | 0 |
| External `src` or `href` URLs | 0 |
| Em dash U+2014 / en dash U+2013 | 0 / 0 |
| Smallest SVG text size | 9.5 px (marker microtext), also 10.5 px |
| Distinctive fills in use | `#ffffff`, `#f2f0e8`, `url(#hatch-1858)`; strokes `#333333`, dashed `stroke-dasharray="7 5"` and `"4 3"`; separators `#999999` |

## 4. Seven-row coverage table

`Row present` means present **inside the figure** (SVG) or inside the adjacent twin. Boundary-table presence is reported separately because the charter asks for one static matrix with seven rows, not a matrix plus an appendix.

| Row | Charter label | In SVG | In twin | In Table 4 | Claim IDs used | Source status at this revision | Coverage | Defect | Required repair for a future r5 | Acceptance test |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | territories | NO | NO | YES | none in figure; Table 4 cites `H1858-E01` as nearest account | `NO_COMMITTED_PACKET_ASSERTS_THIS_ROW` | **UNSUPPORTED** | A charter-required row is absent from the required artifact. Nothing in the figure or twin tells the learner that territories is a row the matrix was supposed to answer. | Draw a full-width boundary panel in row position 1 with the packet-scoped label, a "bounded, not drawn" marker key, and `NO_COMMITTED_PACKET_ASSERTS_THIS_ROW (nearest account: H1858-E01)` in the twin Source IDs cell. Or the owner amends the charter. | `NOT_RUN`: reviewer confirms the band draws no state box, no marker, no territory name, and the twin carries the literal token. |
| R2 | London policy authority | YES (`row-metropolitan`) | YES (row 1) | no | `H1858-E03`, `H1858-E06`, page-level `H1858-E01` on the heading | `SOURCE_VERIFIED` at TEXTBOOK ceiling | **COVERED** | None for coverage. The row is the only triangle row and is honest about before and after. | Keep as drawn. Raise the 10.5 px "changed" label toward the r5 microtext floor. | `NOT_RUN`: reviewer confirms both boxes hatched, the triangle appears on this band only, and `data-claim` carries exactly E03 and E06 on the row. |
| R3 | checking council | YES (`row-checking-council`) | YES (row 2) | no (composition row in Table 4 concerns the Indian council) | `H1858-E04`, `H1858-E05` | `SOURCE_VERIFIED`; E05 single-secondary | **COVERED, qualified** | The row is present but the SVG body carries no E05 marker; the single-secondary qualifier travels only in the note line at y 708 and in the twin. | Keep the row. Put the single-secondary qualifier where E05 content sits, and keep the "fifteen is a textbook description, not a clause" wording verbatim. | `NOT_RUN`: reviewer confirms the before cell reads `Not established in this packet`, the after box names a London body, E05 carries the single-secondary qualifier, no Section 41 text or edge exists. |
| R4 | parliamentary accountability | YES (`row-parliament`) | YES (row 3) | no | `H1858-E03` | `SOURCE_VERIFIED`, after-state only | **COVERED, after-state only** | Honest, but the marker column text ("after state / before unknown") is 9.5 px, the smallest text in the figure. | Keep the row. Raise marker microtext to at least 11 px, re-run the A4 proof. | `NOT_RUN`: reviewer confirms only `H1858-E03` on the row, packet-scoped before wording, no date, section number, or quotation. |
| R5 | European troops | NO | NO | YES | none in figure; Table 4 cites `H1858-E16` as nearest account | `NO_COMMITTED_PACKET_ASSERTS_THIS_ROW` | **UNSUPPORTED** | Second charter row missing from the required artifact. The figure neither shows the row nor admits the gap. | Draw a boundary panel identical in shape and border to R1 so readers learn one boundary grammar, with `NO_COMMITTED_PACKET_ASSERTS_THIS_ROW (nearest account: H1858-E16)` in the twin. Or the owner amends the charter. | `NOT_RUN`: reviewer confirms no numeral or ratio readable as a troop figure, and no claim ID widened to cover the row. |
| R6 | Governor-General in Council | PARTIAL (`row-india`, office only) | PARTIAL (row 4) | YES (composition row) | `H1858-E07`, `H1858-E08` | `PARTIAL_OFFICE_ONLY` | **PARTIAL** | The label "Government in India" does not name the council half of the charter row, so the figure silently answers half the question. The unasserted composition half lives outside the figure. | Keep the office boxes (dashed, two bars) and add a composition sub-panel inside the same band using the R1 and R5 boundary border, labelled `UNSUPPORTED - composition not asserted`, with "in India" repeated. | `NOT_RUN`: reviewer confirms the office boxes carry only E07 and E08, the sub-panel carries the token and no numeral, the Indian council is never called the Council of India, and no date attaches to Canning or the designation. |
| R7 | payment from Indian revenues | YES (`row-financing`) | YES (row 5) | no | `H1858-E14` | `SOURCE_VERIFIED`, after-state only, single-secondary | **COVERED, after-state only** | The SVG row carries `H1858-E14` but not the single-secondary wording; it appears only in the twin Qualifier cell. | Keep the row, keep the "not the Section 41 rule" negation, and carry the single-secondary wording visibly with the financing box. | `NOT_RUN`: reviewer confirms the after box is plain, carries only E14, no edge links it to the council rows, and `Section 41` appears only inside an explicit negation. |

Roll-up: 4 rows `COVERED` (R2, R3, R4, R7, of which three are after-state only), 1 row `PARTIAL` (R6), 2 rows `UNSUPPORTED` and **absent from the required artifact** (R1, R5). The figure has 5 row bands; the charter requires 7. Independently re-measured: see section 12 and `records/P-03-COVERAGE-R4-INDEPENDENT.md`.

## 5. Where the seven relationships actually live

| Relationship | Figure | Twin | Boundary table | Prose | Meets "one static matrix" form? |
|---|---|---|---|---|---|
| territories | no | no | yes | no | NO |
| London policy authority | yes | yes | no | yes | YES |
| checking council | yes | yes | no | yes | YES |
| parliamentary accountability | yes | yes | no | yes | YES |
| European troops | no | no | yes | no | NO |
| Governor-General in Council | half | half | other half | yes | NO |
| payment from Indian revenues | yes | yes | no | yes | YES |

All seven relationships are represented somewhere on the page. The charter obligation is not "somewhere on the page"; it is one static matrix with seven rows. Representation across three structures is the deviation recorded in `DR-1858-001` D4, not compliance.

## 6. Audit-check answers (the 14 checks from the Wave 3 brief)

1. Every charter row in SVG, twin, or deliberate boundary table? **NO.** R1 and R5 appear only in the boundary table; the R6 council half appears in the boundary table while its office half appears in the figure.
2. Is the row represented as change, continuity, or boundary, and is that honest? **YES for drawn rows.** R2 change with triangle, R3 and R4 after-state only with direct labels and no triangle, R6 office continuity with dashed borders and two bars, R7 after-state financing fact with a plain box and no marker. No drawn row overstates.
3. Does the SVG claim a before-state the packet does not assert? **NO.** Three before cells read `Not established in this packet` with a sub-line naming what is missing. No body was invented to fill them.
4. Does the twin carry the same qualifiers as the SVG? **PARTIAL.** The twin carries all six columns and full qualifier prose. The SVG carries the London-versus-India distinction and the "fifteen textbook-described plus eight and seven one textbook" line as two note lines, and its marker microtext abbreviates the rest. Parity of meaning holds; parity of visibility inside the image does not.
5. Does the twin carry source IDs and exact qualifier text? **YES.** Every body row has a Source IDs cell and a Qualifier cell.
6. Is the London Council distinguished from the Governor-General's council in India? **YES.** Row label "Checking council in London", twin qualifier text, SVG note line, plus the Table 4 "Two councils, two different questions" paragraph.
7. Is any Section 41 rule or edge drawn or implied? **NO.** Zero occurrences of the string. All three `concurrence` occurrences are negations. No edge connects the financing row to any council row.
8. Are hatch, dashed borders, triangle, and two bars explained in text and readable in greyscale? **Explained: YES** (legend plus figcaption plus twin cells). **Readable in greyscale: `NOT_RUN` by human review, with one measured risk.** `#f2f0e8` against `#ffffff` is a relative-luminance contrast of 1.14, so a light panel and a white box are nearly identical in tone. r4 survives this only because each light panel also carries the literal text "Not established in this packet" inside it. The textless legend chip for "Light cell" at (318, 642) has no such label and depends on tone alone.
9. Does any row rely on colour alone? **Two spots.** The "Light cell" legend chip, and the plain-versus-hatched difference for the R7 after box, which is carried by an adjacent "after only / no before state / start not dated" label rather than by tone, so the row itself is not colour-dependent.
10. Does the SVG or twin introduce a fact outside the 18 committed units? **NO.** Union of figure and twin IDs: E01, E03, E04, E05, E06, E07, E08, E14. All committed. No E02, E09 to E13, E15 to E18 appears in the figure, which is correct: those belong to the instruments and assurances sections.
11. Does an unsupported row look like a verified row? **Not applicable in r4**, because the two unsupported rows are absent from the figure. This is the core defect: the figure cannot be read as honest about R1 and R5 because it never shows them.
12. Does each row have an acceptance test a non-author could run? **YES, in the planner proposal.** Zero executed. All `NOT_RUN`.
13. Is the `title` and `desc` accurate to the current five-row form? **YES for the artifact, NO for the charter.** The `desc` says "A five row comparison" and explains rows one to five, and the `title` matches the charter `svg_title` exactly. The charter `svg_desc` says "A seven row comparison" and names "accountability, and financing". The frozen desc therefore contradicts the charter text even while it describes r4 correctly. Any r5 must reconcile the two: the charter text or the artifact, never a silent drift.
14. Does surrounding prose correct the visual limits? **YES.** The intro paragraph under the matrix heading explains the triangle, the two bars, and the `Not established in this packet` cells, and Table 4 plus the "Two councils" paragraph carry the R1, R5, and R6-composition limits in prose.

## 7. Marker and greyscale findings

| Item | Observation | Status |
|---|---|---|
| Triangle marker | Legend defines it as "authority changed"; used on R2 only. Shape is unambiguous in greyscale. | MEASURED, present and single-use |
| Two bars | Legend defines "continuity carried over"; used on R6 only. | MEASURED |
| Hatching | 45-degree pattern `hatch-1858`, `#333333` strokes on white; legend "replaced or created body". | MEASURED |
| Dashed border | Used on R6 boxes (`7 5`) and in the legend chip (`4 3`); the legend chip and the body boxes use different dash phases. | MEASURED, minor inconsistency |
| Light panel | `#f2f0e8` with no stroke; carries literal text in body cells; legend chip has no text. | MEASURED, contrast 1.14 against white |
| Text sitting on hatch | **CORRECTED BY INDEPENDENT REVIEW.** My first pass repeated the planner's claim that "all text sits on clear sub-panels, as in r4". The independent coverage lead measured the bytes and found that claim false: 9 text lines across 4 hatched body boxes sit directly on the 1.6 px hatch lines with no backing panel anywhere in the figure (R2 both boxes, R3 after box, R4 after box). | MEASURED, defect; greyscale legibility `NOT_RUN` |
| Boundary panel grammar | **ABSENT from r4.** No border grammar exists yet that means "not drawn, not verified". r5 must introduce one. | REPAIR REQUIRED |
| Marker microtext | 9.5 px and 10.5 px. | MEASURED; print legibility `NOT_RUN` |
| Greyscale proof at print size | No human greyscale review at r5 form. The AUD3 greyscale result in `AUD3-H1858-R4` binds only to the frozen r4 bytes and does not transfer to any r5. | `NOT_RUN` for any future artifact |
| A4 print proof of a seven-band figure | Impossible to assess: no seven-band artifact exists. Overflow risk is real because seven 92 px bands plus header, legend, and notes exceed the r4 canvas of 726 px. | `NOT_RUN` |

## 8. Text-twin parity findings

| Test | Result |
|---|---|
| Twin column set equals the charter `twin_columns` | MATCH, 6 of 6 |
| Twin body-row count equals charter `required_twin_rows` | MISMATCH, 5 against 7 |
| Every drawn string present in the twin | HOLD. Body labels and marker meanings travel. The two SVG note lines are paraphrased in twin qualifier cells rather than reproduced; an AT user hears the qualification, not the identical sentence. |
| Every twin fact cell matches the SVG or is an explicit boundary statement | MATCH for the five rows, with one exception: twin row 4 adds the qualifier sentence "Canning is identified as first Viceroy; no appointment date is inferred", which the SVG after-box does not carry. The addition is a limit statement, not a new fact, and `H1858-E08` is already on the row. |
| Claim IDs | The heading carries `H1858-E01` as page-level context; the R2 row cell wording in the twin matches the SVG boxes. No ID widening found. |
| Unsupported rows look unsupported in the twin | NOT_APPLICABLE, the rows are absent. In r5 the Source IDs cell must carry the literal `NO_COMMITTED_PACKET_ASSERTS_THIS_ROW` token, and the twin must never say "no source". |

## 9. Acceptance-test gaps

1. No acceptance test in `visual-plan-r5-proposal.yaml` has been executed. Every row test and all 7 figure-level tests are `NOT_RUN`.
2. r4 has no per-row acceptance test attached to the frozen artifact itself; the tests exist only in the proposal.
3. There is no recorded non-author run for: marker legibility in greyscale, A4 page-break behaviour for a seven-band canvas, boundary-panel recognisability, twin reading order under a screen reader, or microtext legibility at print size.
4. `H1858-G09` (assistive-technology run) is open, so any statement that the matrix is accessible is `NOT_RUN` at every revision.

## 10. Repair requirements for a future r5 (visual lane content only)

1. One static matrix figure with seven charter row bands in charter order R1 to R7. Not five plus three.
2. R1 and R5 drawn as boundary panels using one shared border grammar, no state boxes, no marker, packet-scoped wording, and the nearest account named as nearest only.
3. R6 split inside one band: office continuity boxes plus a composition boundary sub-panel that repeats "in India".
4. `title` and `desc` state the verified-row count and the bounded-row count separately. The `desc` must not read "seven comparisons" as if all seven were evidence-backed, and the charter `svg_desc` text and the artifact `desc` must be reconciled rather than allowed to drift.
5. Twin becomes seven body rows with the same six columns and the literal `NO_COMMITTED_PACKET_ASSERTS_THIS_ROW` token in the R1 and R5 Source IDs cells.
6. All existing qualifiers preserved verbatim: E05 single-secondary, "fifteen is a textbook description, not a clause", London versus India council, E14 not a concurrence rule, no date for the Viceroy designation, packet-scoped boundary wording.
7. Microtext raised to at least 11 px. Light-panel legend chip gains a text label or a pattern so it is not tone-only. Dash phases unified.
8. No new claim IDs and no new sources. Any r5 diff citing a claim outside the 18 committed units is rejected on sight.
9. Non-author runs recorded as executed results or `NOT_RUN`: greyscale, A4 proof, dash scan, ID uniqueness, `viewBox` validation, twin-to-SVG parity, screen-reader reading order.
10. A3 cannot move while `H1858-G13` and `H1858-G09` are open, whatever is drawn.

## 11. What this verdict does not say

1. It does not approve r4 or any part of it. r4 stays at `TEACHING_AND_TECHNICAL_CLOSED` for the teaching and technical lanes and `BLOCKED` for A3.
2. It does not promote, demote, or reinterpret any claim. Claim status belongs to the source lane and to Auditor 1 at a named evidence revision.
3. It does not authorise a build. An r5 needs owner decision `OD-V1` first.
4. It does not close `H1858-G13`, `H1858-G09`, or gate A3, and it does not touch gates A1, A2, A4, or A5.
5. It does not redefine the seven-row requirement as five rows. Redefinition is an owner charter amendment, recorded as a new decision record.
6. It does not approve release, publication, or navigation registration.

## 12. Corrections after independent review

The independent re-measurement is `records/P-03-COVERAGE-R4-INDEPENDENT.md` and `.yaml` (task `factory-subarch-visual-svg-lead-coverage-A-20261118-d2`). It returned `AGREE` on all seven rows, on the structure table, and on the verdict. It also found one real omission in this document, which is now folded in above and here:

1. **Hatch-under-text defect, added.** The planner text in `visual-plan-r5-proposal.md` section 7 asserts that in r4 "all text sits on clear sub-panels". That assertion is not true of the frozen bytes, and my first pass repeated it instead of measuring it. Nine text lines across four hatched boxes sit directly on the 45-degree hatch strokes with no clear panel behind them. Consequence for r5: the repair list gains a requirement, every text line inside a hatched box needs a clear backing panel, or the hatch weight needs to drop beneath the text. This is a legibility requirement, not a style preference, and it must be verified on the greyscale proof by a non-author.
2. **Method lesson recorded in the playbook.** A planner's description of an existing artifact is a claim about bytes and must be re-measured, never quoted. See `02-VISUAL-PLAYBOOK.md` rule 2.13.
3. One statement in my first pass that the independent lead could not reproduce from bytes alone was a cross-reference to the AUD3 greyscale record. It is a citation of another record, not a measurement, and it stands as a citation only.

## 13. Verdict

`COVERAGE_PARTIAL`. Four charter rows are drawn and honest, one is half drawn, and two are not in the required artifact at all. The seven-row matrix the 1858 charter requires does not exist, and the current form is a recorded deviation, not compliance. **`G1-1858-A3` remains `BLOCKED`** until the owner chooses the evidence route or the charter route for R1, R5, and the R6 composition half, an approved r5 plan and build exist, and a non-author records the greyscale, print, and screen-reader results at that new revision.

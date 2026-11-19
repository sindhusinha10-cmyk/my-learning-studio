# P-03: Independent Re-Measurement of the 1858 r4 Seven-Row Coverage Verdict

Lane: Sub-Architect for Visual and Teaching Systems, SVG coverage line (role R-SVG-COVER).
Date: 2026-11-18 (IST).
Type: Coverage verdict only. Not a release approval, not a claim promotion, not a gate closure.
Gate referenced: `G1-1858-A3` (VISUAL).
Sibling machine record: `P-03-COVERAGE-R4-INDEPENDENT.yaml` (same directory).

Claim under test: `work/factory/subarchitect-visual/deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md`
and `A-coverage-matrix.yaml`, a verdict written by the lane lead without independence.
This record re-measures the bytes from scratch. No number below is copied from that record.

## 1. Frozen bytes observed (STEP 1)

Command used:

```
python -c "
import hashlib
for f in ['work/topics/history-1858/content/draft-r4.html',
          'work/topics/history-1858/content/draft-r4-claims.yaml']:
    b=open(f,'rb').read()
    print(f, len(b), hashlib.sha256(b).hexdigest(), b.count(b'\r\n'))
"
```

Raw output:

```
work/topics/history-1858/content/draft-r4.html 53257 dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b 937
work/topics/history-1858/content/draft-r4-claims.yaml 25399 fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b 634
```

Both SHA-256 values and both byte counts match the frozen register values exactly.
CRLF counts (937 and 634) are consistent with the `-text` preservation decision in
`KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md` section 16 item 12. Measurement proceeds.
Every finding below binds to these two hashes and to no other revision.

## 2. Independent measurements (STEP 2, raw output)

Method: Python string and regex counts over `draft-r4.html` decoded from the frozen bytes.
Regions split on the `<svg>...</svg>` element, the `div.sr-only visual-twin` block, and the
`Table 4` block. First command batch raw output:

```
bytes 53257 sha256 dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b
svg_count 1
viewBox ['0 0 960 726']
role ['img']
aria-labelledby ['fig-1858-matrix-title fig-1858-matrix-desc']
title_id ['fig-1858-matrix-title']
desc_id ['fig-1858-matrix-desc']
id_total 20 id_unique 20 dupes []
svg_row_groups 5 ['row-metropolitan', 'row-checking-council', 'row-parliament', 'row-india', 'row-financing']
twin_blocks 1
twin_cols 6 ['Question', 'Before', 'After', 'Changed or carried over', 'Source IDs', 'Qualifier']
twin_body_rows 5
table4_rows 3
svg_data_claims ['H1858-E01', 'H1858-E03', 'H1858-E04', 'H1858-E05', 'H1858-E06', 'H1858-E07', 'H1858-E08', 'H1858-E14']
twin_data_claims ['H1858-E03', 'H1858-E04', 'H1858-E05', 'H1858-E06', 'H1858-E07', 'H1858-E08', 'H1858-E14']
table4_data_claims ['H1858-E01', 'H1858-E07', 'H1858-E16']
count_page[Territor] 1 | svg 0 | twin 0 | table4 1
count_page[territor] 4 | svg 0 | twin 0 | table4 1
count_page[European troop] 2 | svg 0 | twin 0 | table4 2
count_page[Section 41] 0 | svg 0 | twin 0 | table4 0
count_page[section 41] 0 | svg 0 | twin 0 | table4 0
count_page[concurrence] 3 | svg 0 | twin 2 | table4 0
script_tags_page 0 | script_substr_svg 0
svg_src_href []
svg_url_tokens ['#hatch-1858']
emU2014_page 0 enU2013_page 0
font_sizes_svg [9.5, 10.5, 11.0, 11.5, 12.5, 13.0, 14.0, 20.0]
fills_svg ['#111111', '#333333', '#f2f0e8', '#ffffff', 'url(#hatch-1858)']
dasharrays_svg ['7 5', '7 5', '4 3']
```

Location check for the three `concurrence` occurrences (all are negations): 0 inside the svg, 2
inside the twin, and 1 in the prose paragraph above the figure.

Context lines for the three `concurrence` occurrences (all are negations):

```
CONC: ...A general advisory description cannot be turned into a financial concurrence rule, so this page teaches no...   (prose)
CONC: ...This London council is not the Governor-General's council in India. No financial concurrence rule is stated or drawn.   (twin row 2)
CONC: ...it is not the same thing as a financial concurrence rule, which is not stated or drawn here.   (twin row 5)
```

Context lines for `territor` and `European troop` outside the figure:

```
TERR: Table 3 row header "Princes and territory" and cell "No further territorial expansion"  (not the matrix)
TERR: boundary intro "No territory list, no troop figure and no council composition"
TERR: Table 4 row 1 header "Territories" and cell "which territories moved"
EU:   Table 4 row 2 header "European troops" and cell "no European troop figure, no ratio"
```

Geometry and classification batch raw output (per row group, rect kinds, and every text line
tested for whether it sits on a hatched rect):

```
== row-metropolitan
  rect hatch x=214 y=104 w=310 h=92
  rect hatch x=532 y=104 w=310 h=92
  text on hatch: 'East India Company governing,' 'with the Board of Control' (left box)
  text on hatch: 'Secretary of State for India,' 'a Cabinet minister' (right box)
  claims: ['H1858-E03', 'H1858-E06']
== row-checking-council
  rect light#f2f0e8 x=214 y=202 ; rect hatch x=532 y=202
  text on hatch: 'Council of India, London,' 'fifteen members' '(textbook-described)'
  claims: ['H1858-E04']
== row-parliament
  rect light#f2f0e8 x=214 y=300 ; rect hatch x=532 y=300
  text on hatch: 'Crown government through a' 'Cabinet minister, with' 'responsibility to Parliament'
  claims: ['H1858-E03']
== row-india
  rect solid-white-stroke DASHED x=214 y=398 (stroke-dasharray="7 5")
  rect solid-white-stroke DASHED x=532 y=398 (stroke-dasharray="7 5")
  2 marker bars (fill #333333, 20x5) at x=888
  text on hatch: none
  claims: ['H1858-E07', 'H1858-E08']
== row-financing
  rect light#f2f0e8 x=214 y=496 ; rect solid-white-stroke (no dash) x=532 y=496
  text on hatch: none
  claims: ['H1858-E14']
```

Marker, legend, contrast and parity batch raw output:

```
title_exact_match: True            (svg <title> equals charter svg_title string exactly)
contrast f2f0e8 vs ffffff: 1.14
contrast 333333 vs ffffff: 12.63
triangle paths in svg: 2           (one at x=889 inside row-metropolitan, one at x=18 in the legend)
hatch_rects_total_incl_legend: 5   (4 body boxes + 1 legend chip)
dasharrays: body boxes use "7 5" (x2), legend chip uses "4 3" (x1), so two dash phases exist
twin_row 1 | Metropolitan policy authority | H1858-E03 H1858-E06
twin_row 2 | Checking council in London | H1858-E04 H1858-E05
twin_row 3 | Parliamentary accountability | H1858-E03
twin_row 4 | Government in India | H1858-E07 H1858-E08
twin_row 5 | Payment from Indian revenues | H1858-E14
svg contains 'erritor': False ; svg contains 'uropean': False
```

Text on hatch, measured precisely: 9 text lines sit directly on `url(#hatch-1858)` across 4 body
boxes (2 in row-metropolitan, 1 in row-checking-council, 1 in row-parliament). The pattern is
`#333333` lines, `stroke-width="1.6"`, spacing 7, `patternTransform="rotate(45)"`, over a
`#ffffff` pattern background. No clear or white sub-panel rect is nested behind any of these
text lines anywhere in the figure. The prior verdict did not measure or report this.

## 3. Seven-row coverage table (measured)

`In svg` means inside the figure. `In twin` means inside the `div.sr-only visual-twin` block.
`In Table 4` means the separate evidence-boundary table. Per the charter, `ONE_REQUIRED_STATIC_MATRIX`
with seven rows, only figure and twin placement can satisfy the obligation; Table 4 placement is the
recorded deviation, reported separately.

| Row | Charter label | In svg | In twin | In Table 4 | Claim IDs (measured where found) | Coverage status | Defect | Required repair | Acceptance test |
|---|---|---|---|---|---|---|---|---|---|
| R1 | territories | NO (0 territor strings in svg) | NO | YES (row 1, `data-claim="H1858-E01"`) | none in figure or twin; Table 4 names E01 as nearest account | UNSUPPORTED | A charter row is absent from the required artifact. The figure neither shows the row nor admits the gap in-image. | Draw a boundary panel in row position 1 with packet-scoped wording, no state box and no marker, or take an owner charter amendment. | NOT_RUN: non-author confirms the band draws no box, no marker, no territory name, E01 not widened, twin Source IDs cell carries the literal NO_COMMITTED_PACKET_ASSERTS_THIS_ROW token. |
| R2 | London policy authority | YES (`row-metropolitan`) | YES (row 1) | no | svg group E03, E06; twin row E03, E06 | COVERED | Coverage complete. New measured defect: both 12.5 px text pairs sit directly on the 1.6 px hatch lines with no clear sub-panel; marker label 10.5 px. | Keep the row. Add a clear backing panel behind text on hatch, or lower hatch weight under text; raise marker microtext to at least 11 px. | NOT_RUN: non-author confirms both boxes hatched, triangle appears on this band only, row data-claim is exactly E03 and E06, text remains readable in a greyscale print proof. |
| R3 | checking council | YES (`row-checking-council`) | YES (row 2) | no | svg group E04 only; E05 appears in the figure only on the note line at y=708 (`data-claim="H1858-E04 H1858-E05"`); twin row E04, E05 | COVERED (qualified) | Single-secondary qualifier for E05 travels in the note line and the twin, not at the box carrying the eight-and-seven content; 3 text lines sit directly on hatch. | Keep the row. Place the single-secondary wording with the E05 content, preserve "fifteen is a textbook description, not a clause" wording, back the hatch text with a clear panel. | NOT_RUN: non-author confirms before cell reads "Not established in this packet", after box names a London body, E05 qualifier visible with its content, zero Section 41 strings or edges. |
| R4 | parliamentary accountability | YES (`row-parliament`) | YES (row 3) | no | svg group E03; twin row E03 | COVERED (after-state only) | After-state-only meaning is carried by 9.5 px marker microtext; 3 text lines sit directly on hatch. | Keep the row and the packet-scoped before wording. Raise microtext to at least 11 px; back hatch text with a clear panel. | NOT_RUN: non-author confirms only E03 on the row, packet non-establishment wording, no date, section number, or quotation drawn. |
| R5 | European troops | NO (0 European troop strings in svg) | NO | YES (row 2, `data-claim="H1858-E16"`) | none in figure or twin; Table 4 names E16 (NCERT reconquest wording) as nearest account only | UNSUPPORTED | Second charter row absent from the required artifact. E16 is committed but describes reconquest and coercion, not a troop figure or ratio, so it is correctly kept as nearest-account-only. | Draw a boundary panel matching R1 grammar with packet-scoped wording, or take an owner charter amendment. | NOT_RUN: non-author confirms no numeral or ratio readable as a troop figure appears in the figure and E16 is not widened. |
| R6 | Governor-General in Council | PARTIAL (`row-india`, office only, labelled "Government in India") | PARTIAL (row 4, office only) | YES (row 3, composition, `data-claim="H1858-E07"`) | svg group E07, E08; twin row E07, E08; composition half carries no claim ID | PARTIAL | The charter row names a council; the figure draws only the office (dashed white boxes, two bars), so half the row lives outside the required artifact. Label mismatch means a check by charter label alone would miss the band. | Keep the office boxes. Add a composition boundary sub-panel inside the same band, labelled UNSUPPORTED with the literal token, repeating "in India". | NOT_RUN: non-author confirms office boxes carry only E07 and E08, sub-panel carries the token and no numeral, the Indian council is never called the Council of India, no date attaches to Canning or the designation. |
| R7 | payment from Indian revenues | YES (`row-financing`) | YES (row 5) | no | svg group E14; twin row E14 | COVERED (after-state only) | Single-secondary wording for E14 appears only in the twin Qualifier cell, not with the box. After box is solid white with a stroke and no marker; before cell relies on the 1.14-contrast light fill plus its literal text. | Keep the row and the concurrence negation. Carry the single-secondary wording visibly with the box; give the light-panel distinction a text or pattern signal. | NOT_RUN: non-author confirms after box is plain, carries only E14, no edge links the row to any council row, Section 41 appears nowhere in the file. |

Roll-up, measured: 5 row bands in the svg against 7 required; 4 rows COVERED in the figure (R2, R3,
R4, R7), 1 PARTIAL (R6), 2 UNSUPPORTED and absent from the required artifact (R1, R5); twin has 5
body rows against 7 required twin rows; Table 4 holds the 3 missing placements.

## 4. Audit checks 1 to 14 (Wave 3 brief), each with measured evidence

1. Every charter row in svg, twin, or deliberate boundary table? NO as a single matrix. R1 and R5
   appear only in Table 4 (measured: 0 relevant strings in the svg region); the R6 composition half
   appears only in Table 4. The charter asks for one static seven-row matrix, so placement across
   three structures does not satisfy it.
2. Honest change/continuity/boundary representation for drawn rows? YES. R2 carries the only
   triangle (path at x=889 in row-metropolitan; the other triangle path at x=18 is the legend chip).
   R3 and R4 carry direct "after state / before unknown" labels and no marker. R6 carries dashed
   boxes and the only two-bar marker. R7 carries a plain box with "after only / no before state /
   start not dated" text labels. No drawn row overstates.
3. Does the svg claim a before-state the packet does not assert? NO. Exactly 3 before cells read
   "Not established in this packet" (rows 2, 3, 5 at x=214), each with a sub-line naming the gap.
   The R2 before box text matches committed E06 wording.
4. Does the twin carry the same qualifiers as the svg? PARTIAL. The twin carries full qualifier
   prose in all 5 rows. The svg carries the London-versus-India distinction and the fifteen/eight-and-seven
   qualifier as two 11.5 px note lines; the single-secondary status of E05 and E14 is visible in the
   svg only in the note line, and never beside the E14 box.
5. Does the twin carry source IDs and exact qualifier text? YES. All 6 charter columns measured
   verbatim; every body row has a Source IDs cell and a Qualifier cell.
6. London Council distinguished from the Governor-General's council in India? YES. Row label
   "Checking council in London", box text "Council of India, London,", svg note line
   "The London Council of India is not the Governor-General's council in India.", twin qualifier,
   and the Table 4 section paragraph "Two councils, two different questions."
7. Any Section 41 rule or edge drawn or implied? NO. Measured 0 occurrences of "Section 41" and
   "section 41" in the entire file. All 3 "concurrence" occurrences are negations. The financing
   box has no connecting line to any council band.
8. Hatch, dashed borders, triangle, two bars explained and greyscale-safe? Explained: YES (svg
   legend, figcaption, intro paragraph, twin cells). Greyscale: shape-based markers are safe;
   #f2f0e8 against #ffffff measures 1.14 contrast, so light cells carry tone-only signal at the
   legend chip (rect at x=318 y=642, no stroke), saved in body cells only by their literal text.
   NEW MEASURED RISK the prior verdict missed: 9 text lines sit directly on 1.6 px hatch lines with
   no clear backing panel, a print and greyscale legibility risk. Human greyscale and print review:
   NOT_RUN.
9. Does any row rely on colour alone? NO row does. R7 is carried by explicit text labels, not tone.
   The tone-only spot is the legend "Light cell" chip (1.14 contrast, no stroke, no in-chip text).
10. Does the svg or twin introduce a fact outside the 18 committed units? NO. Measured ID unions:
    svg {E01, E03, E04, E05, E06, E07, E08, E14}; twin {E03, E04, E05, E06, E07, E08, E14}. All are
    committed IDs. Body wording matches packet claim_text (checked against E03, E04, E06, E07, E14).
    E16 appears only in Table 4 as a named nearest account, not as an asserted row.
11. Does the unsupported row look like a verified row? NOT APPLICABLE in r4: no unsupported row is
    drawn. The measured defect is absence from the required artifact, which is a different breach
    (the charter row is invisible inside the figure) and is covered under R1, R5, R6.
12. Does each row have an acceptance test a non-author could run? YES as authored text (planner
    proposal plus section 3 of this record). Executed count: 0. All NOT_RUN.
13. Is title and desc accurate to the current five-row form? YES for the artifact: measured
    `<title>` equals the charter `svg_title` string exactly; `<desc>` opens "A five row comparison".
    NO against the charter text: the charter `svg_desc` reads "A seven row comparison", so the frozen
    desc contradicts the charter obligation while describing r4 honestly. The reconciliation must be
    explicit, never silent drift.
14. Does surrounding prose correct the visual limits? YES. The intro paragraph before the figure
    explains the triangle, the two bars, and the "Not established in this packet" cells; the boundary
    section header reads "Evidence boundary: three comparisons the committed packet does not assert";
    Table 4 and the "Two councils" paragraph carry the R1, R5 and R6-composition limits.

## 5. Comparison with the prior verdict (per row and per figure claim)

| Prior claim | My measurement | Verdict on prior |
|---|---|---|
| R1 territories: UNSUPPORTED, absent from figure and twin, in Table 4 | Identical, measured independently | AGREE |
| R2: COVERED, only triangle row, hatch both boxes, E03+E06 | Identical on coverage and IDs | AGREE, with an addition: prior verdict missed the hatch-under-text finding |
| R3: COVERED qualified, E05 qualifier only in note line and twin | Identical; measured refinement: the row group itself carries only E04, E05 enters the svg only via the y=708 note line | AGREE |
| R4: COVERED after-state only, 9.5 px microtext | Identical | AGREE |
| R5: UNSUPPORTED, absent from figure and twin, E16 nearest account in Table 4 | Identical | AGREE |
| R6: PARTIAL office only, composition in Table 4, label mismatch | Identical | AGREE |
| R7: COVERED after-state only, single-secondary only in twin | Identical | AGREE |
| Prior structure table (1 svg, viewBox 0 0 960 726, role img, aria-labelledby, unique title and desc IDs, 20 unique IDs, 5 groups, 1 twin, 6 cols, 5 twin rows, 3 Table 4 rows, both ID unions, 0 Section 41, 3 negated concurrence, 0 script, 0 external URLs, 0/0 dashes, min font 9.5, 1.14 contrast, dash phases 7 5 and 4 3) | Every item reproduced from the bytes | AGREE |
| Prior statement that AUD3 greyscale results bind only to the frozen r4 bytes and do not transfer | A claim about another record, not about these bytes; not reproducible from the artifact alone; consistent with gap G09 wording | NOT REPRODUCIBLE FROM BYTES (harmless, cited as a record reference) |
| Overall prior verdict COVERAGE_PARTIAL with A3 BLOCKED | Confirmed by independent measurement | AGREE |

The prior verdict is therefore VERIFIED, not overturned. Its one substantive omission is the
measured hatch-under-text risk, added here to the R2, R3 and R4 defects and to check 8.

## 6. Verdict

`COVERAGE_PARTIAL`. Four charter rows are drawn and honest, one is half drawn, and two are absent
from the required artifact; the SVG has 5 bands and the twin has 5 body rows against the charter
requirement of one static matrix with seven rows. This is a coverage verdict only. Gate
`G1-1858-A3` remains `BLOCKED`. The split of five drawn rows plus a separate three-row boundary
table is a recorded deviation (`DR-1858-001` D4), not compliance, and the seven-row requirement
must not be silently redefined; changing it requires an owner charter amendment recorded as a new
decision record. No release is approved, no claim is promoted, and every acceptance test named
above is `NOT_RUN`. This record binds only to HTML SHA
`dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` and claim-map SHA
`fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`.

# Visual Plan r5 Proposal: Seven-Row Institutional Matrix (History 1858)

Status: `PROPOSED`. This is a plan, not an acceptance, not a build, and not a gate closure.
Gate `G1-1858-A3` remains `BLOCKED`. Frozen r4 artifacts are untouched by this document.

Charter: `G1-1858`, `visual_obligations: ONE_REQUIRED_STATIC_MATRIX`, seven required twin rows.
Evidence revision used: `POST_AUDIT_AUD1-H1858-R1` (18 committed units, TEXTBOOK authority ceiling).
Deviation on record: `DR-1858-001` D4 (five verified matrix rows plus a three-row boundary table;
eight placements for seven charter rows because the Governor-General in Council row was split).

## 1. Coverage matrix for the seven charter rows

| # | Charter row | Coverage | Verified claims | Basis of coverage |
|---|---|---|---|---|
| R1 | territories | UNSUPPORTED | none (nearest account H1858-E01) | NO_COMMITTED_PACKET_ASSERTS_THIS_ROW |
| R2 | London policy authority | COVERED | H1858-E03, H1858-E06 | Before and after both asserted; the only triangle row |
| R3 | checking council | COVERED (qualified) | H1858-E04, H1858-E05 | After-state only; E05 single-secondary; before cell not established |
| R4 | parliamentary accountability | COVERED (after-state only) | H1858-E03 | Before route not established in packet |
| R5 | European troops | UNSUPPORTED | none (nearest account H1858-E16) | NO_COMMITTED_PACKET_ASSERTS_THIS_ROW |
| R6 | Governor-General in Council | PARTIAL | H1858-E07, H1858-E08 (office only) | Office continuity verified; composition is NO_COMMITTED_PACKET_ASSERTS_THIS_ROW |
| R7 | payment from Indian revenues | COVERED (after-state only) | H1858-E14 | Single-secondary financing fact; start not dated; never Section 41 |

Summary: five rows drawable with qualifiers (R2, R3, R4, R6 office half, R7); two rows must be drawn
as visibly bounded UNSUPPORTED panels (R1, R5); one row is split (R6). This exactly reproduces,
inside one figure, the placement deviation recorded in DR-1858-001 D4, so the charter count of seven
row bands can be met honestly without claiming seven evidence-backed rows.

## 2. What the frozen r4 SVG currently covers

- Five row bands: metropolitan policy authority (triangle, hatched both sides), checking council
  (light before panel, hatched after box), parliamentary accountability (light before panel, hatched
  after box), government in India (dashed both sides, two bars), payment from Indian revenues (light
  before panel, plain after box, no marker).
- Title, desc, legend and note lines all describe five rows, never seven.
- Two SVG note lines carry the London-vs-India council distinction and the E04/E05 qualifier.
- IDs `fig-1858-matrix-title` and `fig-1858-matrix-desc` are unique; viewBox is valid; the twin
  table has the six charter columns with five body rows.

## 3. What the r4 boundary table currently covers

Table 4 ("Required comparisons the committed packet does not assert") holds three rows outside the
figure: territories (nearest account H1858-E01), European troops (nearest account H1858-E16), and
Governor-General's Council composition (nearest account H1858-E07). It is packet-scoped language:
it says the committed packet does not assert the detail, never that the sources are silent and never
that nothing changed. That scoping must survive verbatim into any r5 row boundary panel.

## 4. Exact repair sequence for a future r5

1. Owner decision first (blocks everything else): choose route (a) or (b) for R1, R5 and the R6
   composition half.
   - Route (a), evidence route: Auditor 1 commits new claim units at a NEW evidence revision for
     territories and European troops (and composition if wanted), each with opened locators and an
     independent opened-source record. Page observations already opened but not committed (GROVER
     PDF 233 / printed 203 and PDF 234 / printed 204, CFR-03) cannot be promoted by authoring alone.
   - Route (b), charter route: the owner amends G1-1858 to omit or formally requalify the two rows,
     recording the amendment as a new decision record.
   Until one route closes, H1858-G13 stays OPEN and A3 stays BLOCKED regardless of drawing work.
2. Author the r5 SVG as ONE static matrix with seven charter row bands in charter order, using the
   layout in section 5. Unsupported bands are boundary panels, not facts.
3. Rewrite the SVG title and desc to state the honest composition: number of verified drawn rows,
   the split row, and the number of bounded unsupported rows. The desc must not say "seven
   comparisons" as if all seven were backed.
4. Rebuild the adjacent sr-only twin as a seven-body-row table with the six charter columns;
   cell text per the YAML text-twin cells. Source IDs cells for R1 and R5 read
   NO_COMMITTED_PACKET_ASSERTS_THIS_ROW with the nearest account named in parentheses only.
5. Keep every existing qualifier verbatim: E05 single-secondary; "fifteen is a textbook
   description, not a clause"; London council versus Governor-General's council distinction; E14 not
   the Section 41 rule; no date for the Viceroy designation; packet-scoped boundary wording.
6. Add no new claim IDs and no new sources. Any r5 diff that cites a claim outside the 18 committed
   units is rejected automatically.
7. Run and record, by a non-author: greyscale render check, A4 print proof at final size, dash-scan
   (zero em-dashes, zero en-dashes), ID uniqueness, viewBox validation, twin-to-SVG cell parity.
   All outcomes are recorded as executed results or NOT_RUN; none may be pre-labelled PASS here.
8. Auditor 2 teaching review and Auditor 1 confirmation of row status at the new evidence revision;
   only then can the main architect decide whether A3 moves from BLOCKED, and only if step 1 closed.

## 5. Proposed layout for one static matrix, seven rows

Canvas: single inline SVG, viewBox 0 0 960 1000 (height estimate for seven 92px bands plus header,
legend and notes; final height set by the author at build time, validated by review).

- Header band: title text, column labels Question / Before 1858 / After 1858 / Marker, rule line.
- Seven row bands in charter order R1 to R7, each 92px tall with a full-width separator:
  - R1 territories: no boxes. One full-width boundary panel across the Before/After columns:
    4px double-style border, dense hatch border strip, centred label
    "UNSUPPORTED - no committed packet assertion". Sub-line: "Nearest account H1858-E01 states a
    transfer of governing authority only." Marker column: a small filled square key
    "bounded, not drawn".
  - R2: hatched before box, hatched after box, triangle plus "changed".
  - R3: light "Not established in this packet" panel, hatched after box "Council of India, London,
    fifteen members (textbook-described)", marker text "after state / before unknown".
  - R4: light panel, hatched after box (accountability route), marker text as in r4 row three.
  - R5 European troops: full-width boundary panel identical in shape and border to R1, so readers
    learn one boundary grammar; label "UNSUPPORTED - no committed packet assertion", sub-line
    "Nearest account H1858-E16 states no figure, ratio or composition".
  - R6 Governor-General in Council: office continuation as dashed before and after boxes with two
    bars ("carried over") in the main columns; directly beneath the after box, inside the same band,
    a narrow composition sub-panel with the same boundary border as R1/R5 labelled
    "UNSUPPORTED - composition not asserted". The band label reads "Governor-General in India (office)"
    and the sub-panel repeats "in India" so it cannot merge mentally with R3's London council.
  - R7: light before panel, plain after box (no hatch, no dash), marker text
    "after only / no before state / start not dated".
- Legend band: triangle, two bars, hatch, dashed, light panel, plus the new boundary-panel key.
- Notes band: the two existing qualifier lines (London versus India council; fifteen textbook plus
  eight-and-seven single secondary) retained verbatim.

How unsupported rows stay visibly non-factual: boundary panels use a border grammar no verified cell
uses (double/hatched frame, no fill box in either state column, a marker key that literally reads
"bounded, not drawn"), every such panel names its nearest account as nearest, and the twin Source IDs
cell carries the literal NO_COMMITTED_PACKET_ASSERTS_THIS_ROW token. A reader who skips the prose
still cannot mistake a boundary panel for an institution.

## 6. Adjacent text-twin structure

- One `div.sr-only.visual-twin` immediately after the SVG, inside the same `figure`.
- `table` with caption naming the figure; `thead` of the six charter columns: Question, Before,
  After, Changed or carried over, Source IDs, Qualifier.
- Seven `tbody` rows with `th scope="row"` row labels in charter order; R6 is one row whose After,
  Changed-or-carried-over and Source IDs cells state the office/composition split, per the YAML.
- Every drawn string appears in the twin; every twin fact cell either matches the SVG or is an
  explicit unsupported statement. No twin cell may contain a fact absent from the SVG.
- `data-claim` attributes carry only committed claim IDs; R1 and R5 body cells carry the nearest
  account IDs with the same non-widening wording used in the frozen Table 4.

## 7. Greyscale and print risks

- Risk: the light "not established" panel fill and the white box may collapse when printed at 120
  dpi. Mitigation: light panels must also carry the literal text "Not established in this packet",
  so fill is never the sole signal.
- Risk: dense hatch on boundary borders vs the 45-degree body hatch could blur at print scale.
  Mitigation: boundary hatch is border-strip only (thin band), never full-area; review must inspect
  the greyscale proof page by page.
- Risk: 9.5px and 10.5px marker microtext (r4 pattern) may be illegible in print. Mitigation: r5
  should raise marker microtext to at least 11px and re-run the A4 proof.
- Risk: seven bands plus legend and notes may overflow one A4 page, forcing a split that separates
  the legend from rows. Mitigation: plan an explicit avoid-break group per band and print-proof the
  result; the split, if unavoidable, must repeat the legend.
- Risk: grey text on hatched fills fails contrast. Mitigation: all text sits on clear sub-panels,
  as in r4; verify in greyscale, not colour.
- Status of all checks: NOT RUN at r5 planning time. r4's executed greyscale and print results bind
  only to the frozen r4 hashes (DR-1858-001 section 7) and do not transfer.

## 8. What must not be drawn

- Any Section 41 rule, edge, arrow, exception or label. The only permitted occurrence of the phrase
  is an explicit negation that this financing fact is not that rule.
- Any territory list, map, transfer arrow or order of accession (R1 is a boundary, not a diagram).
- Any troop number, ratio, regiment icon or army composition graphic (R5 is a boundary).
- Any member count, seat plan or name list for the Governor-General's council in India; the
  four-member observation is not a committed claim.
- Any conflation of the Council of India (London) with the Governor-General's council (India).
- The eight-and-seven selection split drawn as statutory fact; it travels only with its
  single-secondary qualifier.
- Any date for the Viceroy designation, Canning's appointment, the start of revenue financing, or
  the imperial title; no 1861 provision; no Company-dissolution statement.
- Any scene, ceremony illustration or generated image; no image asset may substitute for the SVG
  (Frozen Artifact Register release boundary).
- Em-dashes and en-dashes anywhere; PASS labels for untested items; seven-backed-rows language in
  title, desc, caption or twin.

## 9. Open source gaps and required owner decisions

| Gap | What it blocks in this plan | Owner decision needed |
|---|---|---|
| H1858-G13 | R1, R5 and R6 composition cannot become verified rows | Choose route (a) new committed claims at a new evidence revision, or route (b) charter amendment to omit or requalify rows |
| H1858-G01 | No clause-level wording on the Act; keeps R3 and R7 qualifiers permanent | Supply a provenance-bearing official Act text for Auditor 1 |
| H1858-G02 | Twin qualifiers must keep "described/reported" framing everywhere | Supply a provenance-bearing Proclamation reproduction |
| H1858-G03 | Guarantees the no-Section-41-edge rule stays forever at this revision | Decide whether the negation line stays in the figure notes |
| H1858-G04 | R3 composition stays textbook-described and single-secondary; tenure never drawn | Auditor 1 opens GROVER PDF 230 and 233 together plus primary Act access |
| H1858-G05 | Rights: no quotation may appear in any r5 cell text | Owner rights decision per source |
| H1858-G09 | Screen-reader proof outstanding; A3 and A4 stay open until run | Assign the assistive-technology run or record a waiver decision |
| H1858-G12 | Charter itself unaccepted; an r5 built on an unaccepted seven-row contract can still be blocked retroactively | Owner charter acceptance or amendment |

Gate statement: `G1-1858-A3 = BLOCKED`. This plan is the missing specification, not the repair, and
not the closure. Every acceptance test in the paired YAML is `NOT_RUN`.

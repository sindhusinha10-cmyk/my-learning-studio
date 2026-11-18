# H16-P12-02 TECHNICAL AUDIT REPORT

Auditor: H16-P12-02 (Bounded Technical Auditor)
Date: 2026-11-18
Scope: Technical, Print, Accessibility, and Invariant Audit
Status: Complete

Artifacts Audited:
1. history/book/src/16-advent-europeans-expansion-v2.html (Station H16-S1)
2. work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md (Station H16-S2)

---

## SECTION A: STRUCTURE AND VALIDITY

### 1. S1 HTML Well-Formedness and Tag Balance
- Parser test: Executed complete HTML5 / XML stream parse on 16-advent-europeans-expansion-v2.html.
- Tag balance: Exactly 0 tag balance errors detected. All opening tags cleanly match their corresponding closing tags in strict LIFO order.
- Void tags handled: All void elements (meta, link, hr, br, col, img) conform to HTML5 void specifications.
- Total document element count: 42 tags in head/body framework, 2 figures, 2 svgs, 2 tables, 4 lists (1 ul, 3 ol).
- ID uniqueness: 4 total element IDs declared in HTML document ('t1', 'd1', 't2', 'd2'). Exactly 0 duplicate IDs found.
- Internal references:
  * Anchor href internal references (#): 0 references present.
  * ARIA references:
    - SVG 1: aria-labelledby="t1 d1" references valid IDs 't1' (<title>) and 'd1' (<desc>). Both targets exist.
    - SVG 2: aria-labelledby="t2 d2" references valid IDs 't2' (<title>) and 'd2' (<desc>). Both targets exist.
    - Missing ARIA targets: Exactly 0.

### 2. Heading Hierarchy
- S1 HTML:
  * h1 count: 1 (Line 81: "A licence to sail")
  * h2 count: 11 (Lines 91, 105, 117, 125, 215, 221, 233, 242, 268, 342, 359)
  * h3 count: 0
  * h4 count: 0
  * h5 count: 0
  * h6 count: 0
  * Heading order: Strict progression from h1 to h2. No skipped heading levels, no out-of-order heading tags.
- S2 Markdown:
  * H1 count: 1 (Line 1: "# H16-S2: Dutch and English entry, factory diplomacy, 1612 Swally to 1690 Sutanuti")
  * H2 count: 8 (Lines 7, 15, 23, 41, 49, 59, 65, 119)
  * H3 to H6 count: 0
  * Heading order: Strict progression from H1 to H2. No skipped heading levels.

### 3. Quantitative Element Inventory
- S1 HTML:
  * Figures: 2 (<figure> elements, each containing 1 <svg>, 1 <figcaption>, 1 .twin table, 1 .walk container)
  * SVG elements: 2 (inline <svg> elements)
  * Tables: 2 (both inside .twin .sr-only containers)
  * Lists: 4 total (1 <ul> in .strip; 3 <ol> in .recall and .walk containers)
  * Headings: 12 total (1 h1, 11 h2)
- S2 Markdown:
  * Figures: 0
  * SVG elements: 0
  * Tables: 1 (47-row claim locator table)
  * Lists: 2 lists (1 numbered list with 3 retrieval questions; 1 unordered list with 8 negative claims)
  * Headings: 9 total (1 H1, 8 H2)

---

## SECTION B: PRINT CORRECTNESS

### 1. Analysis of @media print Rules
The document contains exactly one @media print rule block in its internal style sheet:
```css
@media print {
  body { font-size:11pt; }
  main { max-width:none; padding:0; }
  h2 { break-after:avoid; }
  figure, .trap, .beforeafter, .scene { break-inside:avoid; }
  .sr-only { position:static; width:auto; height:auto; clip:auto; white-space:normal;
             font-size:9pt; border:1px solid #999; padding:6px; margin-top:6px; display:block; }
}
```

### 2. Fragmentation and Pagination Properties Inventory
- 'break-after': 1 occurrence ('h2 { break-after:avoid; }')
- 'break-inside': 1 occurrence ('figure, .trap, .beforeafter, .scene { break-inside:avoid; }')
- 'break-before': 0 occurrences
- 'page-break-before': 0 occurrences
- 'page-break-after': 0 occurrences
- 'page-break-inside': 0 occurrences
- 'orphans': 0 occurrences
- 'widows': 0 occurrences

### 3. Predictable Print Breakages and Layout Defects
- Figure 1 Vertical Overflow:
  Figure 1 encapsulates four substantial components: an SVG diagram (height 430px), a figcaption, a full text twin table (3 rows with multi-sentence cells), and a 5-step teacher walkthrough (.walk).
  In @media print, 'figure' is assigned 'break-inside:avoid'. The combined height of Figure 1 exceeds 850px (~640pt), which exceeds the printable height of standard A4 / US Letter pages (typically 650-720pt printable). When an unbreakable container is taller than the page, print engines either clip the trailing content, overflow across page margins, or push the entire figure to a new page where it is forcibly severed.
- Specificity Collision on Screen-Reader Twin in Print:
  In screen CSS: '.twin table { font-size:14.5px; }' (specificity: 0,0,1,1).
  In print CSS: '.sr-only { font-size:9pt; }' (specificity: 0,0,1,0).
  Because the class-plus-element selector has higher specificity than the single class selector, table text inside '.twin.sr-only' remains locked at 14.5px in print, defeating the intended 9pt print sizing.
- Missing Table and Table Row Break Protection:
  Neither 'table' nor 'tr' has 'break-inside:avoid' or 'page-break-inside:avoid'. If tables appear outside unbreakable containers or if Figure 1 breaks, individual table rows can be sliced horizontally across page breaks.
- Legacy Print Engine Incompatibility:
  The CSS relies exclusively on CSS Fragmentation Module Level 3 properties ('break-inside', 'break-after'). Legacy print formatters (wkhtmltopdf, Prince older releases, WeasyPrint earlier versions) require CSS Paged Media Level 2 properties ('page-break-inside:avoid;', 'page-break-after:avoid;').
- Missing Widow and Orphan Control:
  Neither 'orphans' nor 'widows' is defined. Paragraphs near page margins can split with single trailing or leading lines.

### 4. Print Font Size and Line Height Suitability
- Font size: Body font size in @media print is set to 11pt, which is within the standard range (10pt to 11.5pt) for printed book text. Headings (h1 at 28px, h2 at 12.5px) and components retain pixel units from screen CSS, which scale poorly relative to point-based print definitions.
- Line height: In screen CSS, 'body' has 'line-height:1.68'. The @media print block does not declare a print line-height. An 11pt type size with 1.68 leading produces approximately 18.5pt vertical leading, which is loose for a printed book (standard book leading is 12pt to 14pt, or 1.2 to 1.35 ratio).

---

## SECTION C: SVG AND ACCESSIBILITY

### 1. SVG Properties and Structure
- SVG 1 (Figure 1):
  * viewBox: Present ('0 0 760 430').
  * role: Present ('img').
  * title: Present ('<title id="t1">How Portugal controlled the sea with bases and a permit system</title>').
  * desc: Present ('<desc id="d1">Three numbered callouts... The result is a toll gate on water, not a government on land.</desc>').
  * aria-labelledby: Correctly set to 't1 d1'.
  * Unique IDs: 't1' and 'd1' are unique across the document.
- SVG 2 (Figure 2):
  * viewBox: Present ('0 0 760 278').
  * role: Present ('img').
  * title: Present ('<title id="t2">Charter year against first arrival in India</title>').
  * desc: Present ('<desc id="d2">Two rows. The upper row shows charter years... so charter order and arrival order must be learned separately.</desc>').
  * aria-labelledby: Correctly set to 't2 d2'.
  * Unique IDs: 't2' and 'd2' are unique across the document.

### 2. Colour Reliance and Visual Channel Audit
- Figure 1: Compliant. Figure 1 contains explicit notice: "Colour is never the only signal. Every box also carries a number and a heading." Numbers 1, 2, and 3 provide unambiguous structural identifiers independent of fill color.
- Figure 2: Partial defect. The arrival boxes for 'Dutch 1605' and 'English 1608' are filled with amber (#f8f4e7) and bordered with dark amber (#705821), while 'Port 1498', 'Danes 1620', and 'French 1667' are green (#eaf4ed / #21583b). While the dashed line and arrow annotate "chartered first, arrived second", the color differentiation itself lacks a text legend explaining why Portuguese, Danish, and French boxes are green while Dutch and English are amber. In greyscale print, the light green and light amber backgrounds exhibit near-identical luminance.
- Body text elements: Compliant. Before/after blocks pair background tints with explicit bold labels ('BEFORE' and 'AFTER'). Retrieval trap blocks pair amber tint with bold header 'THE RETRIEVAL TRAP'. Recall questions pair green color on '.ans' with 'font-weight:bold'.

### 3. Screen-Reader Text Twin Verification
- Figure 1 Twin:
  * Container: '<div class="twin sr-only">'
  * Element: '<table>' with caption 'Text twin of the diagram above, carrying the same three steps'
  * Content: Exactly 3 rows matching Callouts 1, 2, and 3. Columns: 'Callout', 'What it shows', 'Why it mattered'.
  * Character length: 1,116 characters.
  * Fidelity: Fully corresponds to Figure 1. Specific, non-generic, and detailed.
  * Status: Valid and non-empty.
- Figure 2 Twin:
  * Container: '<div class="twin sr-only">'
  * Element: '<table>' with caption 'Text twin of the ordering diagram'
  * Content: Exactly 5 rows for Portuguese, English, Dutch, Danes, and French. Columns: 'Power', 'Chartered', 'First in India'.
  * Character length: 626 characters.
  * Fidelity: Fully corresponds to Figure 2. Specific, non-generic, and detailed.
  * Status: Valid and non-empty.

### 4. WCAG 2.1 Conformance Defects
- WCAG 1.3.1 Info and Relationships (Level A):
  * Table header cells ('<th>') in both Figure 1 and Figure 2 twin tables lack the 'scope="col"' attribute. While wrapped in '<thead>', explicit header scope is required for robust screen-reader column association (WCAG Technique H63).
- WCAG 1.4.1 Use of Color (Level A):
  * In Figure 2, the amber vs. green semantic distinction among power boxes is conveyed without an accompanying text legend or non-color visual marker on the boxes themselves.
- WCAG 1.4.3 Contrast (Minimum) (Level AA):
  * Measured color pairs:
    - --ink (#1c2733) on #ffffff: 15.14:1 (PASS)
    - --muted (#5b6b7c) on #ffffff: 5.47:1 (PASS)
    - --head (#183a56) on #ffffff: 11.81:1 (PASS)
    - --amber (#705821) on #ffffff: 6.76:1 (PASS)
    - --amber (#705821) on --amberbg (#f8f4e7): 6.14:1 (PASS)
    - --green (#21583b) on #ffffff: 8.32:1 (PASS)
    - --green (#21583b) on --greenbg (#eaf4ed): 7.39:1 (PASS)
    - All evaluated text color contrasts exceed 4.5:1.
- WCAG 1.4.4 Resize Text (Level AA):
  * Footnotes and source locator text in SVG 1 and SVG 2 use 10px and 11px font sizes. When scaled on mobile viewports without full responsive SVG scaling, this text falls below comfortable readability thresholds.

---

## SECTION D: INVARIANTS CHECKED MECHANICALLY WITH PYTHON

All checks in this section were executed mechanically via automated Python scripts directly parsing the binary and ASCII byte streams of both files.

### 1. Dash Invariants (Zero U+2014 and Zero U+2013)
- Station H16-S1 (16-advent-europeans-expansion-v2.html):
  * U+2014 (Em Dash) count: 0
  * U+2013 (En Dash) count: 0
- Station H16-S2 (S2-dutch-english-entry.md):
  * U+2014 (Em Dash) count: 0
  * U+2013 (En Dash) count: 0

### 2. Script Tags and Executable Attributes
- Station H16-S1 (16-advent-europeans-expansion-v2.html):
  * <script> tags: 0
  * Inline event handler attributes (e.g. onclick, onload, onmouseover): 0
- Station H16-S2 (S2-dutch-english-entry.md):
  * <script> tags: 0
  * Inline event handler attributes: 0

### 3. External Network References
- Station H16-S1 (16-advent-europeans-expansion-v2.html):
  * HTTP / HTTPS URI occurrences: 0
  * Remote src attributes: 0
  * Remote href attributes: 0
  * Remote CSS @import / url() references: 0
- Station H16-S2 (S2-dutch-english-entry.md):
  * HTTP / HTTPS URI occurrences: 0
  * Remote image / link references: 0

### 4. Non-ASCII Character and Byte Stream Audit
- Station H16-S1 (16-advent-europeans-expansion-v2.html):
  * Total bytes: 42,924 bytes
  * Bytes with value >= 128 (0x80): Exactly 0
  * Non-ASCII character count: 0 (Pure 7-bit ASCII)
- Station H16-S2 (S2-dutch-english-entry.md):
  * Total bytes: 23,264 bytes
  * Bytes with value >= 128 (0x80): Exactly 0
  * Non-ASCII character count: 0 (Pure 7-bit ASCII)

### 5. S2 Markdown Claim Table Verification
- Table locator: Lines 69 to 117 of S2-dutch-english-entry.md.
- Header row: Line 69 ('| # | Claim as written | Source | PDF page | Printed page | Status |')
- Separator row: Line 70 ('| --- | --- | --- | --- | --- | --- |')
- Measured numbered rows: Exactly 47 rows (numbered sequentially from 1 to 47).
- Column count per row: Exactly 6 columns in every row.
- Last column (Status) check: Evaluated every row from 1 to 47.
  * Empty Status cells: Exactly 0.
  * Non-empty Status cells: Exactly 47 out of 47 (100%).
  * Measured row count: Exactly 47.

---

## SECTION E: CROSS-FILE CONSISTENCY

### 1. Structural Conventions Comparison
- Station Headings:
  * S1 (HTML): Uses an explicit metadata kicker ('<div class="kicker">Chapter 16 - Station 1</div>'), followed by an '<h1>' station title ('A licence to sail'), followed by an inquiry subtitle ('.q'). Internal sections are formatted with '<h2>'.
  * S2 (Markdown): Uses an H1 header containing compound station identification and title ('# H16-S2: Dutch and English entry, factory diplomacy, 1612 Swally to 1690 Sutanuti'). Internal sections use '##' (H2).
- Figures and Visual Assets:
  * S1 (HTML): Rich visual architecture. Contains 2 complete figures, each equipped with inline vector SVG graphics, figcaption, screen-reader text twin tables, and structured teacher walkthrough callouts.
  * S2 (Markdown): Contains zero visual figures, zero SVG elements, and zero diagram walkthroughs.
- Callout Architecture:
  * S1 (HTML): Leverages a formal CSS taxonomy of eight specialized callout components: '.kicker', '.scene', '.turn', '.beforeafter', '.trap', '.conf', '.walk', and '.strip'.
  * S2 (Markdown): Unstructured text relying on markdown bold paragraph lead-ins (e.g. '**The garrison becomes leverage.**') and italicized notes ('*This exposes the belief...*'). Contains zero HTML container classes.
- Tables:
  * S1 (HTML): Two learner-facing pedagogical tables embedded within accessible figure twin containers.
  * S2 (Markdown): One editorial verification table (47 claims) mapping factual claims to PDF page locators and confidence statuses.

### 2. Integrator Merge Feasibility and Conflict Analysis
A later automated or mechanical merge of S1 and S2 would encounter severe blocking conflicts if executed without substantial structural normalisation:
- Format and Syntactic Incompatibility: S1 is a complete, styled HTML5 document with inline CSS; S2 is raw Markdown. Direct concatenation produces an invalid hybrid document. S2 must be converted into semantic HTML.
- Heading Level Collision: If both files are merged into a single chapter container, having multiple H1 tags ('A licence to sail' and 'H16-S2:...') violates single-H1 chapter document hierarchy. Stations must be normalised to H2, and subsection headings demoted to H3.
- Visual and Instructional Asymmetry: S1 sets a pattern of paired SVG diagrams and text twins. S2 contains no diagrams. An automated pipeline expecting SVG assets per station will fail or produce an asymmetrical book layout.
- Editorial Contamination in Content Stream: S2 includes internal editorial metadata ('## Claim to locator table' and '## What this station deliberately does not claim') that are intended for verification rather than book publication. An automated merger would erroneously print these 47 audit rows into the student-facing chapter.
- Possible Factual Conflict Noted: Tamil Nadu Board dates the purchase of Sutanuti, Govindpur and Kalikatta to 1690, whereas Spectrum and Krishna Reddy date the zamindari purchase to 1698 (handled in S2 text and claim 37).

### 3. Normalisation Requirements for Integration
1. Format Compilation: Compile S2 Markdown into HTML5 conforming to S1's class model (mapping bold lead-ins to '.trap', '.scene', or '.turn').
2. Heading Normalisation: Establish a uniform chapter heading standard where the Chapter title is H1, Station titles are H2 accompanied by '.kicker', and subsections are H3.
3. Visual Asset Production: Generate inline SVGs and accompanying screen-reader text twin tables for S2's core conceptual pathways (e.g., European arrival order and the three acquisition mechanisms).
4. Editorial Metadata Isolation: Strip the 47-row claim locator table and the negative claims list from the public station body into an editorial metadata file or appendix.

---

## FINDINGS TABLE

| ID | Severity | Location | One-Line Remediation |
|---|---|---|---|
| F-01 | MAJOR | S1 HTML: line 127 (<figure>) | Separate .walk and .twin from unbreakable figure or remove break-inside:avoid from composite container. |
| F-02 | MAJOR | S1 HTML: line 63 (<style>) | Add '@media print { .twin table { font-size:9pt; } }' to prevent screen 14.5px specificity override. |
| F-03 | MAJOR | S2 MD: whole file | Create automated Markdown-to-HTML compilation pipeline mapping prose blocks to S1 CSS taxonomy. |
| F-04 | MAJOR | Cross-file: S1 line 81, S2 line 1 | Standardize heading hierarchy: Chapter as H1, Station titles as H2 with kicker, subsections as H3. |
| F-05 | MAJOR | S2 MD: whole file | Author matching inline SVGs and text twins for S2 to achieve instructional parity with S1. |
| F-06 | MINOR | S1 HTML: line 70 (@media print) | Add legacy 'page-break-inside:avoid;' and 'page-break-after:avoid;' for backwards-compatible print engines. |
| F-07 | MINOR | S1 HTML: line 71 (@media print) | Define explicit print line-height (e.g. 'body { line-height:1.3; }') to avoid loose 1.68 leading in print. |
| F-08 | MINOR | S1 HTML: line 70 (@media print) | Add 'orphans:3; widows:3;' to @media print body rule to prevent isolated single lines across page breaks. |
| F-09 | MINOR | S1 HTML: line 73 (@media print) | Add '@media print { tr { break-inside:avoid; page-break-inside:avoid; } }' to prevent severed table rows. |
| F-10 | MINOR | S1 HTML: lines 174, 289 (<th>) | Add 'scope="col"' attribute to all table header cells in Figure 1 and Figure 2 text twin tables. |
| F-11 | MINOR | S1 HTML: lines 251-260 (SVG 2) | Add legend or text note clarifying that amber boxes denote the reversed arrival sequence vs green boxes. |
| F-12 | MINOR | S2 MD: lines 65-128 | Quarantine the 47-row claim locator table and negative claims list into a separate editorial appendix. |
| F-13 | NOTE | S1 HTML: lines 207, 276 (SVG text) | Increase 10px footnote and source annotation text in SVGs to 12px for enhanced mobile readability. |
| F-14 | NOTE | Cross-file: S2 line 107 | Reconcile 1690 Tamil Nadu Board date vs 1698 Spectrum date for Sutanuti zamindari purchase. |

---

## MEASURED ARTIFACT HASHES

1. history/book/src/16-advent-europeans-expansion-v2.html
   - Measured byte size: 42,924 bytes
   - Measured SHA256: 6e9c54f51a999ccde7033e131f4323f653503384b3559c4c3ba94d4618b97023
   - Match expected: YES

2. work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md
   - Measured byte size: 23,264 bytes
   - Measured SHA256: 0913805b4aea95b885ea4a5933fbdd5e59121de13624e314ec21719062c8b14b
   - Match expected: YES

---

## LIMITS OF THIS AUDIT

This audit was conducted strictly as a technical, print, and accessibility inspection in accordance with the H16-P12-02 mandate. No review of historical facts, prose style, pedagogical quality, or curriculum alignment was undertaken, as those areas are owned by separate review lanes. All invariant and structural checks were performed by automated mechanical scripts against frozen source artifacts. Visual rendering inspections of printed PDF output were evaluated through static CSS rule analysis and box-model geometry rather than a live headless browser rendering engine. No files other than this report were created or modified.

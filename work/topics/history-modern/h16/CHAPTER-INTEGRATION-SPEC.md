# CHAPTER INTEGRATION SPECIFICATION: H16 PRODUCTION CHAPTER

Author: H16-INT-01 (Integration Design Sub-Agent)
Role: Integration Contract and Architectural Specification
Target Chapter: Module H16 (Advent of Europeans and British Expansion, 1498-1857)
Status: APPROVED INTEGRATION CONTRACT
Date: 2026-11-18

---

## 1. THE TARGET ARTIFACT

### 1.1 Exact File Path
The single production HTML file for the assembled chapter must be written to:
`history/book/src/16-advent-europeans-expansion-v2.html`

The legacy file `history/book/src/16-advent-europeans-expansion.html` (56,420 bytes) remains quarantined in place as unintegrated prior art and must never be merged, edited, or served.

### 1.2 Required Head and Meta Contents
The assembled document must be a self-contained, valid HTML5 file with zero JavaScript, zero external stylesheets, zero external web fonts, and zero remote network references. The document `<head>` must contain:

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 16: Advent of Europeans and British Territorial Expansion (1498-1857)</title>
<style>
/* Base screen and print stylesheet specified in Section 2 and Section 4 */
</style>
</head>
<body>
<main>
<!-- Chapter content with six stations -->
</main>
</body>
</html>
```

### 1.3 The Single-H1 Rule and Heading Hierarchy
- Document Root Heading (H1): Exactly one `<h1>` element is permitted in the entire HTML document. It represents the chapter-level title:
  `<h1>Advent of Europeans and the Expansion of British Power (1498-1857)</h1>`
- Station Titles (H2): Each of the six stations (S1 to S6) is wrapped in a semantic `<section id="station-X">` container and headed by an `<h2>` element. The station heading is preceded by an uppercase metadata kicker:
  `<div class="kicker">Volume 2 History &middot; Module H16 &middot; Station H16-SX</div>`
  `<h2 id="station-X">Station Title</h2>`
  followed immediately by the inquiry question line:
  `<p class="q">Inquiry question...</p>`
- Station Subsections (H3): All internal section headings within a station (which appear as `<h2>` in S1 and `##` in S2 to S6 manuscripts) are demoted to `<h3>`.
- Sub-subsections and Component Headings (H4 or bold label): Deeper groupings within components (such as walkthrough labels, trap titles, before/after labels, and detail strip headings) use `<h4>` or semantic `<b>` block labels. They must never use `<h1>`, `<h2>`, or `<h3>`.
- Outline Navigation Invariant: The document outline must expose exactly one H1 and exactly six H2 headings. A screen-reader user navigating by H2 headings jumps directly across the six stations without traversing intermediate subsections.

---

## 2. THE CLASS AND COMPONENT CONTRACT

The chapter extends the class vocabulary established by S1 (`16-advent-europeans-expansion-v2.html`). Every station must use these exact class names and HTML structures.

### 2.1 Component Vocabulary Table

| Component Name | Primary Class / Tag | Required HTML Structure | Station Usage | Manuscript Mapping Rule |
|---|---|---|---|---|
| Station Container | `<section>` | `<section id="station-X" class="station">` | S1 to S6 | Wraps entire station content |
| Station Kicker | `.kicker` | `<div class="kicker">Volume 2 History &middot; Module H16 &middot; Station H16-SX</div>` | S1 to S6 | Maps from manuscript station header |
| Chapter Title | `<h1>` | `<h1>Advent of Europeans and the Expansion of British Power (1498-1857)</h1>` | Chapter Root | Exactly one per chapter file |
| Station Title | `<h2>` | `<h2 id="sX-title">Station Title</h2>` | S1 to S6 | Demoted from manuscript H1 |
| Inquiry Line | `.q` | `<p class="q">Inquiry question text</p>` | S1 to S6 | Maps from manuscript italic question |
| Section Heading | `<h3>` | `<h3>Section Title</h3>` | S1 to S6 | Demoted from manuscript `##` (H2) |
| Standard Prose | `<p>` | `<p>Prose paragraph text...</p>` | S1 to S6 | Maps from standard markdown paragraphs |
| Scene / Setting Callout | `.scene` | `<div class="scene"><p>Opening historical context...</p></div>` | S1 to S6 | Maps from introductory context blocks |
| Turn Indicator | `.turn` | `<div class="turn">Causal turning point statement</div>` | S1 to S6 | Maps from turning-point paragraphs |
| Before and After Block | `.beforeafter`, `.ba`, `.before`, `.after` | `<div class="beforeafter"><div class="ba before"><b>Before YYYY</b><p>...</p></div><div class="ba after"><b>After YYYY</b><p>...</p></div></div>` | S1 to S6 | Maps from comparative contrast blocks |
| Trap Callout Box | `.trap` | `<div class="trap"><b>MPPSC trap: [Name]</b><p>Common confusion...</p></div>` | S1 to S6 | Maps from warning notes and common traps |
| Recall Review List | `.recall`, `.ans` | `<div class="recall"><ol><li>Question? <span class="ans">Answer text.</span></li></ol></div>` | S1 to S6 | Maps from revision questions |
| Figure Container | `<figure>` | `<figure id="fig-X"><svg>...</svg><figcaption>...</figcaption><div class="twin sr-only">...</div><div class="walk">...</div></figure>` | S1 to S6 | Integrator synthesizes for S2 to S6 |
| Inline Vector Graphic | `<svg>` | `<svg viewBox="0 0 W H" role="img" aria-labelledby="tX dX"><title id="tX">...</title><desc id="dX">...</desc>...</svg>` | S1 to S6 | Mandatory vector diagram per station |
| Figure Caption | `<figcaption>` | `<figcaption>Read left to right. Pedagogical guide.</figcaption>` | S1 to S6 | Explains reading sequence of SVG |
| Screen-Reader Text Twin | `.twin.sr-only` | `<div class="twin sr-only"><table id="twin-table-X"><caption>...</caption><thead><tr><th scope="col">...</th></tr></thead><tbody>...</tbody></table></div>` | S1 to S6 | Non-empty data twin table (>= 3 units) |
| Teacher Walkthrough | `.walk`, `.bt` | `<div class="walk"><b>Teacher's walkthrough: how to read this diagram</b><ol><li><span class="bt">Step.</span> Prose...</li></ol></div>` | S1 to S6 | Five-step structured pedagogical guide |
| Confidence Box | `.conf` | `<div class="conf">Confidence and methodological scope note...</div>` | S1 to S6 | Maps from manuscript confidence notes |
| Detail Strip | `.strip` | `<div class="strip"><h4>Detail strip, recall only</h4><p>...</p><ul><li>...</li></ul></div>` | S1 to S6 | Maps from residual factual recall lists |
| Claim Table | `.claim-table` | `<table class="claim-table"><thead><tr><th scope="col">#</th>...<th scope="col">Status</th></tr></thead><tbody>...</tbody></table>` | S1 to S6 (S2 47 rows) | Maps from manuscript claim locator table |
| Negative Claims Block | `.negative-claims` | `<div class="strip negative-claims"><h4>What this station deliberately does not claim</h4><ul><li>...</li></ul></div>` | S1 to S6 | Maps from negative claim lists |
| Source Citation | `.src` | `<p class="src">Sources: Spectrum 2020, PDF pages ...; Krishna Reddy, PDF pages ...</p>` | S1 to S6 | Standardized source citation line |

---

## 3. THE MARKDOWN TO HTML CONVERSION RULES

To guarantee that two independent workers convert manuscripts S2 to S6 into identical HTML, the following deterministic rules must be followed:

### 3.1 Heading Level Transformation
- Markdown `# Title` -> `<div class="kicker">Volume 2 History &middot; Module H16 &middot; Station H16-SX</div>
<h2 id="station-X">Title</h2>`
- Markdown `## Section` -> `<h3>Section</h3>`
- Markdown `### Subsection` -> `<h4>Subsection</h4>`
- Markdown `#### Sub-subsection` -> `<p class="say">Sub-subsection</p>` or `<b>Sub-subsection</b>`

### 3.2 Inline Formatting and Character Purity
- Bold: `**text**` -> `<b>text</b>`. Do not use `<strong>`.
- Italic: `*text*` -> `<em>text</em>`. Do not use `<i>`.
- Dash and Hyphen Rule: Only ASCII hyphen (ASCII 45, 0x2D, `-`) is allowed. Zero U+2014 (em dash `--`) and zero U+2013 (en dash `-`) are permitted anywhere in the document. Range indicators, compound words, parenthetical clauses, and table separators must use ASCII `-`.
- Straight Quotes: Only straight ASCII single quotes (`'`) and double quotes (`"`) are allowed. Zero curly/smart quotes (U+2018, U+2019, U+201C, U+201D).
- Non-ASCII Restriction: Pure 7-bit ASCII stream throughout (bytes 0 to 127). For bullet points or middle dots, use the standard HTML entity `&middot;` or clean HTML lists `<ul><li>`.

### 3.3 Manuscript Bold Lead-in Mapping
When a markdown paragraph begins with a bold label followed by prose:
- If the bold text represents a mechanism step (e.g. `**A farman grants a right.**`):
  Convert to `<p><b>A farman grants a right.</b> A farman is a written order...</p>`
- If the bold text introduces an MPPSC trap or confusion:
  Convert to `<div class="trap"><b>MPPSC trap: [Label]</b><p>Prose...</p></div>`
- If the bold text introduces a turning point:
  Convert to `<div class="turn"><b>[Label]</b> Prose...</div>`

### 3.4 List and Blockquote Nesting
- Unordered lists (`- item`): Convert to `<ul><li>item</li></ul>`.
- Ordered lists (`1. item`): Convert to `<ol><li>item</li></ol>`.
- Nested lists: The child `<ul>` or `<ol>` must be placed inside the parent `<li>...</li>` tag before the closing `</li>`.
- Blockquotes (`> quote`): Convert to `<div class="scene"><p>quote</p></div>` if contextual, or `<blockquote class="quote"><p>quote</p></blockquote>` if an attributed historical citation.

### 3.5 The Claim Table Conversion Rule
The 47-row claim locator table in S2 must survive conversion into the station HTML in full. Every row must be converted into valid HTML5 table markup.
- Header row: Must include `<thead><tr>` with explicit `scope="col"` on every `<th>`.
- Status column: The sixth column (`Status`) must be non-empty in every row. Valid statuses include: `Stated as supported`, `Partial: [detail]`, `Source conflict; [action]`, or `Inference from claims [X and Y]`.

#### Exact Expected HTML for Claim Table Row (Row 1):
```html
<table class="claim-table">
  <caption>Factual claims and source verification locator table</caption>
  <thead>
    <tr>
      <th scope="col">#</th>
      <th scope="col">Claim as written</th>
      <th scope="col">Source</th>
      <th scope="col">PDF page</th>
      <th scope="col">Printed page</th>
      <th scope="col">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>Dutch company formed 1602; States-General amalgamated trading companies</td>
      <td>Spectrum 2020</td>
      <td>66</td>
      <td>35</td>
      <td>Stated as supported</td>
    </tr>
    <!-- Rows 2 to 47 follow the identical structure -->
  </tbody>
</table>
```

#### Exact Expected HTML for a Trap Callout:
```html
<div class="trap">
  <b>MPPSC trap: charter order versus arrival order</b>
  <p>Do not confuse the royal charter date with first arrival in India. The English East India Company was chartered on 31 December 1600, before the Dutch VOC was chartered in March 1602. However, the Dutch established their first factory at Masulipatnam in 1605, while the English did not reach Surat until Captain Best arrived in 1612 following Hawkins in 1608.</p>
</div>
```

---

## 4. THE PRINT SPECIFICATION

This print specification completely resolves audit findings F-01, F-02, F-06, F-07, F-08, and F-09 through exact CSS declarations.

### 4.1 Page Architecture and Margins
Standard printed page is A4 portrait. Explicit margins and page definitions must be declared:

```css
@page {
  size: A4 portrait;
  margin: 18mm 16mm 20mm 16mm;
}
```

### 4.2 Exact Print Media CSS Block
The following complete CSS block must be included verbatim inside the `<style>` element:

```css
@media print {
  /* F-07: Explicit print body typography and leading */
  body {
    font-size: 10.5pt;
    line-height: 1.35;
    color: #1c2733;
    background: #ffffff;
    /* F-08: Widow and orphan control */
    orphans: 3;
    widows: 3;
  }

  main {
    max-width: none;
    padding: 0;
    margin: 0;
  }

  /* Headings break control */
  h1 {
    font-size: 19pt;
    line-height: 1.2;
    page-break-after: avoid;
    break-after: avoid;
  }

  h2 {
    font-size: 13.5pt;
    line-height: 1.25;
    page-break-after: avoid;
    break-after: avoid;
    page-break-inside: avoid;
    break-inside: avoid;
  }

  h3 {
    font-size: 11pt;
    line-height: 1.3;
    page-break-after: avoid;
    break-after: avoid;
  }

  /* F-01 Resolution: figure is breakable so composite containers >850px do not overflow pages;
     atomic children (svg, .walk) are individually unbreakable */
  figure {
    page-break-inside: auto;
    break-inside: auto;
    margin: 14pt 0;
  }

  svg {
    display: block;
    width: 100%;
    /* F-01 height constraint: ensures SVG never exceeds printable vertical height of A4 */
    max-height: 460pt;
    height: auto;
    page-break-inside: avoid;
    break-inside: avoid;
  }

  figcaption {
    font-size: 8.5pt;
    line-height: 1.2;
    page-break-after: avoid;
    break-after: avoid;
  }

  .walk {
    page-break-inside: avoid;
    break-inside: avoid;
    font-size: 9pt;
    line-height: 1.3;
    margin-top: 6pt;
    padding: 8pt 10pt;
  }

  /* F-02 Resolution: Override screen specificity (0,0,1,1) so twin table text scales to 9pt */
  .twin table {
    font-size: 9pt;
    line-height: 1.25;
    width: 100%;
    border-collapse: collapse;
  }

  .twin.sr-only, .sr-only {
    position: static;
    width: auto;
    height: auto;
    clip: auto;
    white-space: normal;
    display: block;
    margin-top: 6pt;
    border: 1px solid #999999;
    padding: 6pt;
  }

  /* F-06 & F-09 Resolution: Dual modern and legacy page-break properties on tables and rows */
  table {
    page-break-inside: auto;
    break-inside: auto;
    width: 100%;
    border-collapse: collapse;
  }

  tr {
    page-break-inside: avoid;
    break-inside: avoid;
  }

  th, td {
    page-break-inside: avoid;
    break-inside: avoid;
    padding: 4pt 6pt;
  }

  /* Callout box break protection */
  .trap, .beforeafter, .scene, .conf, .turn {
    page-break-inside: avoid;
    break-inside: avoid;
    margin: 10pt 0;
  }

  /* F-12 Resolution: Print styling for claim table */
  .claim-table {
    font-size: 8pt;
    line-height: 1.2;
    margin-top: 10pt;
  }

  .claim-table th, .claim-table td {
    padding: 3pt 4pt;
    border: 1px solid #d7e0e8;
  }
}
```

---

## 5. THE FIGURE SPECIFICATION

Every station must carry at least one visual figure. A visual figure consists of:
1. An inline vector `<svg>` diagram visualizing the station's core causal mechanism.
2. An explanatory `<figcaption>`.
3. A non-empty screen-reader text twin table inside `<div class="twin sr-only">` carrying at least three semantic units.
4. A structured teacher walkthrough (`<div class="walk">`) with five standardized steps: One line, Read, Pitfall, Link, Check.

### 5.1 Station-by-Station Figure Requirements

#### Station H16-S1: A Licence to Sail
- Figure 1 (Existing): Visualizes how Portuguese fortified bases on choke passages (Cochin 1503, Cannanore 1505, Goa 1510, Ormuz, Malacca) combined with the Cartaz permit system to create a naval toll gate. Text twin: 3 callouts.
- Figure 2 (Existing): Visualizes the charter ordering vs first arrival conflict (1600 English chartered vs 1602 Dutch chartered; 1605 Dutch Masulipatnam arrival vs 1608 English Surat arrival). Text twin: 5 European powers.

#### Station H16-S2: Dutch and English Entry, Factory Diplomacy (Closing the Deficit)
- Mechanism Visualized: The Four-Link Spine of Factory Diplomacy juxtaposed with the Three Acquisition Routes.
  * Upper Flow (The Four-Link Spine):
    Link 1: A farman grants a right (Surat 1613, Golconda 1632, Bengal 1651).
    Link 2: The right becomes a factory (warehouse and resident factor, Masulipatnam 1605, Surat 1613).
    Link 3: The factory becomes a fortified factory with licensed walls (Madras Fort St. George 1639, Sutanuti 1696).
    Link 4: The garrison becomes leverage (intended pressure; Hooghly 1686 failed; held forward as debt for S4).
  * Lower Matrix (The Three Acquisition Routes):
    Route 1: Indian Grant (revocable, rent runs upwards: 500 pagodas, Rs 3,000, Rs 1,200; tenant status).
    Route 2: Seizure by Force (tried at Hooghly 1686, failed with expulsion; Nagapatam taken from Portuguese, not Indians).
    Route 3: European Crown Transfer (Bombay 1662/1668 dowry of Catherine of Braganza, 10 pounds/year, no Indian grant to renew).
- Three Required Semantic Units in S2 Text Twin Table:
  * Unit 1 (The Four-Link Spine): Columns for Step Number, Functional Stage, Operational Mechanism, and Historical Verification.
  * Unit 2 (The Three Acquisition Routes): Columns for Route Type, Grantor/Source, Direction of Money Flow (upward rent vs European dowry), and Legal Revocability.
  * Unit 3 (Case-Study Classification Matrix): Six rows classifying Surat (1613), Golconda (1632), Madras (1639), Bombay (1668), Hooghly (1686), and Sutanuti/Fort William (1690-1700).

#### Station H16-S3: Troops for a Throne (1740-1763)
- Mechanism Visualized: The Proxy Succession Leverage Cycle.
  Visualizes how European companies intervened in South Indian dynastic succession (Hyderabad: Nasir Jung vs Muzaffar Jung; Carnatic: Anwar-ud-din vs Chanda Sahib) after 1748. Shows how military victories (Ambur 1749, Arcot 1751) yielded client rulers and revenue assignments rather than sovereign titles. Critically visualizes the naval dependency link: how the British naval command in 1759 severed French supply lines from Bengal, precipitating defeat at Wandiwash (1760) and surrender of Pondicherry (1761).
- Three Required Semantic Units in S3 Text Twin:
  * Unit 1: The Succession Proxy Matrix (Hyderabad and Carnatic rival claimants and European backers).
  * Unit 2: The Proxy Leverage Loop (troops loaned -> ruler installed -> territorial grant ceded -> fiscal insolvency).
  * Unit 3: Sea Power Causal Chain (naval defeat in 1759 as necessary prerequisite to land collapse in 1760-1761).

#### Station H16-S4: The Revenue and the Palace (1756-1772)
- Mechanism Visualized: The Transformation of the Grantor and Reversal of Fiscal Flow.
  Visualizes the transition from tenant paying rent (Rs 3,000) to ruler-maker (Plassey 1757) to revenue collector (Treaty of Allahabad, August 1765). Illustrates the Dual System (1765-1772): Company extracts provincial Diwani (revenues of Bengal, Bihar, Orissa), pays fixed tribute (26 lakh) to Emperor and nizamat allowance to Nawab, pumping the fiscal surplus to finance armies and commercial investments.
- Three Required Semantic Units in S4 Text Twin:
  * Unit 1: The Three Stages of Company Status (Tenant pre-1757, Puppet Kingmaker 1757-1764, Sovereign Diwan 1765).
  * Unit 2: The Fiscal Reversal Flowchart (Tribute upward vs Surplus extraction downward).
  * Unit 3: The Dual Government Responsibility Split (Diwani revenue without civil duty vs Nizamat administration without funds).

#### Station H16-S5: Two Reformed Armies (1767-1819)
- Mechanism Visualized: The Fiscal-Military Endurance Asymmetry.
  Visualizes why European drill, French artillery, and cavalry reforms in Mysore (Haidar Ali, Tipu Sultan, Dindigul arsenal) and the Maratha Confederacy (Mahadji Scindia, De Boigne battalions) could not overcome Company arms. Shows that the deciding variable was sustained credit and regular salary payment funded by Bengal revenues, contrasting with Indian powers' mercenary retinues. Details the sequential partition of Mysore (1769, 1784, 1792, 1799) and Maratha treaty fragmentation (Salbai 1782, Bassein/Surji-Anjangaon 1803, 1817-1818).
- Three Required Semantic Units in S5 Text Twin:
  * Unit 1: Military Modernization vs Fiscal Base Comparison Table (taxation base, regular salary payments, credit access).
  * Unit 2: The Four Mysore Settlements Partition Progression (1769 to 1799).
  * Unit 3: The Maratha Confederacy Signatory Fracturing Progression (1782 to 1818).

#### Station H16-S6: The Treaty and the Annexation (1843-1849)
- Mechanism Visualized: The Extinction of the Grantor and the End of Sovereignty Fiction.
  Visualizes the terminal turn in the chapter arc: the shift from treaty with a surviving ruler (Treaty of Lahore, March 1846: minor Maharaja retained, Resident installed, Kashmir sold, territory ceded) to total annexation without a grantor (Punjab 1849 & Sindh 1843). Completes the six-station arc showing that conquest replaces grant, leaving no Indian sovereign to sign or revoke.
- Three Required Semantic Units in S6 Text Twin:
  * Unit 1: Protected State vs Outright Annexation Structural Comparison.
  * Unit 2: The Two Anglo-Sikh Settlements Contrast (1846 Lahore terms vs 1849 Annexation proclamation).
  * Unit 3: The Master Six-Station Legal Mechanism Synthesis (Permit -> Factory -> Proxy -> Diwani -> Cession -> Annexation).

### 5.2 The Colour Rule
Colour is never the only signal. Every box, arrow, or indicator in an SVG diagram must carry:
1. An explicit numerical identifier (e.g. `1`, `2`, `3`).
2. A distinct text heading (e.g. `1. Stand on the passages`).
3. High contrast text passing WCAG AA (> 4.5:1 ratio).
In greyscale print or for colour-blind learners, all semantic relationships must remain 100% decipherable from the text, numbers, and border styles (solid vs dashed).

---

## 6. THE ACCESSIBILITY CHECKLIST

Before any integrated HTML file is accepted, the integrator must execute and pass every item on this checklist:

- [ ] Unique Element IDs: Every ID in the document must be globally unique.
      SVG titles (`t1`, `t2`, ...), SVG descriptions (`d1`, `d2`, ...), station anchors (`station-1` to `station-6`), figure IDs (`fig-1`, `fig-2`, ...), and table IDs must have zero collisions.
- [ ] SVG Accessible Framing: Every `<svg>` element must carry:
      `viewBox="0 0 W H"`
      `role="img"`
      `<title id="tX">Clear Diagram Title</title>`
      `<desc id="dX">Detailed textual summary of diagram mechanism</desc>`
      `aria-labelledby="tX dX"`
- [ ] Table Header Scoping (Resolving F-10):
      Every table header cell (`<th>`) in both text twin tables and claim tables must explicitly declare `scope="col"` (or `scope="row"` for row headers). Unscoped `<th>` elements are strictly prohibited.
- [ ] Text Twin Fidelity and Completeness:
      Every figure must be accompanied by a `<div class="twin sr-only">` container holding a complete, non-empty `<table>` with a descriptive `<caption>`, structured `<thead>`, and at least three detailed semantic rows or units.
- [ ] The No-Colour-Alone Test (Resolving F-11):
      When styles are rendered in monochromatic greyscale, all diagram categories, sequences, and relationships must be fully readable via numerical labels, headings, and distinct linestyles.
- [ ] Minimum Text Size in Visuals (Resolving F-13):
      All explanatory text, notes, and callouts inside SVG diagrams must use a font size of 12px or larger. Small 10px text is prohibited.
- [ ] Focus and Document Semantics:
      The heading hierarchy must form a strictly ordered outline (single H1 -> station H2 -> subsection H3) without skipped levels.

---

## 7. THE ACCEPTANCE GATES FOR THE ASSEMBLED CHAPTER

Ten mechanical and verifiable acceptance gates govern the acceptance of the integrated chapter. A single failure rejects the build.

- Gate 1: Zero Script Tags and Handlers.
  Mechanical check: `grep -i -c "<script" file.html` equals 0. Inline event attributes (`onclick`, `onload`, etc.) equal 0.
- Gate 2: Zero External Network References.
  Mechanical check: Occurrences of `http:`, `https:`, remote `url()`, or remote fonts equal 0.
- Gate 3: Pure ASCII Byte Stream and Dash Invariant.
  Mechanical check: Python stream verification verifies zero bytes with value >= 128 (pure 7-bit ASCII). Exact count of U+2014 (em dash) is 0; exact count of U+2013 (en dash) is 0.
- Gate 4: Single H1 Heading Invariant.
  Mechanical check: Exact count of `<h1>` tags in the HTML document is 1.
- Gate 5: Six Station Anchors Present.
  Mechanical check: The DOM contains exactly six station section anchors: `station-1`, `station-2`, `station-3`, `station-4`, `station-5`, and `station-6`.
- Gate 6: Complete Figure and Twin Pairing.
  Mechanical check: Every station contains at least one `<figure>`. Every figure contains an inline `<svg>` with `aria-labelledby`, a `<figcaption>`, a non-empty `.twin.sr-only` table with >= 3 semantic units, and a `.walk` container. Minimum figure count for the chapter is 7 (S1 has 2; S2 to S6 have at least 1 each).
- Gate 7: Intact Claim Tables and Verified Row Counts.
  Mechanical check: The claim table for Station S2 contains exactly 47 numbered rows, each with 6 columns, and 100% non-empty Status cells. No claim rows may be quarantined, deleted, or truncated.
- Gate 8: Strict HTML5 Tag Balance and Well-Formedness.
  Mechanical check: Parser stream audit reports 0 unclosed tags, 0 mismatched tags, and strict LIFO compliance.
- Gate 9: Print Media Rules Completeness.
  Mechanical check: CSS contains `@page` with A4 dimensions and `@media print` defining `orphans: 3`, `widows: 3`, `body { line-height: 1.35; font-size: 10.5pt; }`, `tr { break-inside: avoid; page-break-inside: avoid; }`, and `.twin table { font-size: 9pt; }`.
- Gate 10: Contrast and Accessibility Pass.
  Mechanical check: All color pairs achieve contrast >= 4.5:1. All `<th>` cells carry `scope`. Zero duplicate IDs exist.

---

## 8. THE ORDER OF OPERATIONS

The integrator must execute tasks in strict serial sequence. No step may begin until the preceding step's completion criteria are verified.

### 8.1 Step 0: Gating Prerequisites
Verify that Station S1 production HTML and Station manuscripts S2 to S6 are formally accepted by their respective author and reviewer lanes.

### 8.2 Step 1: The Snapshot Rule
Before any editing, merging, or file manipulation begins, the integrator must copy the accepted baseline files into durable snapshot storage under `work/topics/history-modern/h16/snapshots/`:
1. Copy `history/book/src/16-advent-europeans-expansion-v2.html` to `work/topics/history-modern/h16/snapshots/S1-accepted-snapshot.html`.
2. Copy `work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md` to `work/topics/history-modern/h16/snapshots/S2-accepted-snapshot.md`.
3. Copy S3 through S6 manuscripts to corresponding snapshot paths.
4. Calculate and log the SHA256 checksums of all snapshots in `work/topics/history-modern/h16/snapshots/SNAPSHOT-CHECKSUMS.md`.
*Rationale:* An earlier review established that no pre-repair version of S1 survived; a station that cannot be diffed can only be accepted on quoted evidence. Snapshots guarantee diffability and audit durability.

### 8.3 Step 2: Fragment Compilation and Visual Asset Production
1. Convert S2 to S6 Markdown manuscripts into semantic HTML fragments following Section 3.
2. Draft the missing vector SVG diagram, figcaption, screen-reader text twin table (3+ semantic units), and walkthrough for S2 (closing the F-05 deficit) and for S3 through S6.
3. Validate each compiled station fragment against pure ASCII (zero U+2014, zero U+2013).

### 8.4 Step 3: Chapter Assembly and Outline Normalization
1. Assemble the document shell at `history/book/src/16-advent-europeans-expansion-v2.html`.
2. Insert the single chapter `<h1>`.
3. Wrap each station in `<section id="station-X">` with its `.kicker`, demoted `<h2>` title, and `.q` question line.
4. Demote internal section headings to `<h3>`.

### 8.5 Step 4: Styling and Print Rule Integration
1. Consolidate the CSS styles in the `<style>` block.
2. Inject the complete print specification from Section 4.

### 8.6 Step 5: Mechanical Acceptance Testing
Execute automated Python verification script against the assembled file testing Gates 1 through 10. If any gate fails, halt and remediate in place.

### 8.7 Step 6: Handover to Independent Review Lanes
Hand over the verified assembly to the four independent review lanes:
- Technical Reviewer (`H16-RV-TECH-01`)
- Source Fidelity Reviewer (`H16-RV-SRC-01`)
- Teaching and Transfer Reviewer (`H16-RV-TEACH-01`)
- Continuity Reviewer (`H16-RV-CONT-01`)

---

## 9. WHAT YOU ARE NOT SPECIFYING

To ensure that the integrator does not misinterpret deliberate boundaries as omissions, the following items are explicitly not specified in this contract:

1. Station Narrative Prose: This contract does not author or edit historical narratives, explanations, or pedagogical prose. Station text is authored exclusively by station author lanes.
2. Historical Fact Arbitration: This contract does not arbitrate disputed historical dates or facts. Where sources diverge (e.g. 1690 Tamil Nadu vs 1698 Spectrum/Krishna Reddy for Sutanuti zamindari; 1612 vs 1613 for Surat; 1817 vs 1818 for Maratha conclusion), the dual citations and explicit hedges documented in the station manuscripts must be preserved verbatim.
3. Word Ceilings or Text Truncation: This contract does not propose cutting prose to meet an arbitrary word count ceiling. The repository owner has ruled that no word ceiling exists.
4. Legacy File Salvage: This contract does not specify migration from `16-advent-europeans-expansion.html`. That file is quarantined permanently.
5. Visual Artistic Layout Coordinates: This contract specifies viewBox bounds, structural hierarchy, semantic elements, callouts, and twin data requirements, but does not dictate aesthetic pixel coordinates or color palette choices beyond the established CSS tokens.
6. Revision Companion Guide: The quick-revision companion summary is a separate serial deliverable and is not integrated into the production chapter HTML.

---

## 10. DISPOSITION OF AUDIT FINDINGS

This contract accounts for and resolves all findings identified in `H16-P12-TECHNICAL-AUDIT.md`:

| Audit ID | Severity | Disposition | Resolution Mechanism in this Contract |
|---|---|---|---|
| F-01 | MAJOR | ACCEPTED & RESOLVED | Section 4: Figure container made breakable; atomic children (`svg`, `.walk`, `tr`) individually protected. SVG capped at 460pt. |
| F-02 | MAJOR | ACCEPTED & RESOLVED | Section 4: Specificity override resolved with explicit print rule `.twin table { font-size: 9pt; }`. |
| F-03 | MAJOR | ACCEPTED & RESOLVED | Section 3: Comprehensive Markdown-to-HTML compilation contract mapping all manuscript blocks to S1 CSS taxonomy. |
| F-04 | MAJOR | DISAGREED AS DEFECT; ACCEPTED AS MERGE RULE | Section 1: Refuted as a current defect in S1 (S1 has exactly 1 H1). Validated and resolved as chapter integration rule: single H1 for chapter, station titles demoted to H2. |
| F-05 | MAJOR | ACCEPTED & RESOLVED | Section 5: Full figure and text twin specification for S2 (four-link spine and three acquisition routes) and S3 to S6. |
| F-06 | MINOR | ACCEPTED & RESOLVED | Section 4: Legacy `page-break-inside: avoid;` and `page-break-after: avoid;` added alongside CSS Fragmentation Level 3 properties. |
| F-07 | MINOR | ACCEPTED & RESOLVED | Section 4: Explicit print line-height declared (`body { line-height: 1.35; font-size: 10.5pt; }`). |
| F-08 | MINOR | ACCEPTED & RESOLVED | Section 4: Explicit orphan and widow controls declared (`orphans: 3; widows: 3;`). |
| F-09 | MINOR | ACCEPTED & RESOLVED | Section 4: Table row break protection declared (`tr { break-inside: avoid; page-break-inside: avoid; }`). |
| F-10 | MINOR | ACCEPTED & RESOLVED | Section 6: Explicit `scope="col"` required on all `<th>` elements in twin and claim tables. |
| F-11 | MINOR | ACCEPTED & RESOLVED | Section 5 & 6: No-colour-alone invariant enforced; all diagram boxes must carry numbers, titles, and high-contrast labels. |
| F-12 | MINOR | DISAGREED & CORRECTED | Section 2, 3, 4, 7: We reject the recommendation to quarantine or delete the 47-row claim table. Under Teaching Standard 02, claim tables are required evidence instruments; retained intact with 47 rows. |
| F-13 | NOTE | ACCEPTED & RESOLVED | Section 6: Minimum 12px text size enforced on SVG labels and annotations. |
| F-14 | NOTE | ACCEPTED & RESOLVED | Section 9: Disagreement preservation rule enforced; dual citations retained in text. |

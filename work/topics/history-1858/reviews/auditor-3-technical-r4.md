# Auditor 3 - Technical and Print Review - draft-r4

Role: Auditor 3, independent technical and print reviewer. Not the author.
Branch: arena/deepai-master-factory (HEAD 350bdf3b326b92f4402890481fad206a845c2c5c)
Date of run: 2026-11-17 UTC (2026-11-18 local workspace date, IST)
Targets (frozen r4):
- work/topics/history-1858/content/draft-r4.html
- work/topics/history-1858/content/draft-r4-claims.yaml

## 1. Target integrity

| File | Expected SHA-256 | Actual SHA-256 | Status |
|---|---|---|---|
| draft-r4.html | dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b | dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b | MATCH |
| draft-r4-claims.yaml | fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b | fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b | MATCH |

Method: hashlib.sha256 over raw file bytes. Targets are fresh; review proceeded.
Note: the HTML contains CRLF line endings (937). The byte hash above is the
authoritative match against the map's artifact_sha256.

## 2. Dash invariant

Method: Python count of U+2014 and U+2013 over UTF-8 text.
- draft-r4.html: U+2014 = 0, U+2013 = 0. PASS
- draft-r4-claims.yaml: U+2014 = 0, U+2013 = 0. PASS

## 3. HTML structure

Method: Python html.parser walk with void-element awareness.
- Unclosed tags: none. Mismatched close tags: none. PASS
- Duplicate IDs: none (20 IDs total, all unique). PASS
- Exactly one article.topic-page: yes, `<article class="topic-page" data-topic="history-1858">`. PASS

## 4. JS and network dependency scan

Method: regex scan plus Playwright request listener (see check 15).
- `<script>` tags: 0. Inline `on*` handlers: 0. `javascript:` URLs: 0.
- `<link>`: 0. `<img src>`: 0. `@import`: 0. `fetch(` / `XMLHttpRequest`: 0.
- `url(...)` occurrences: 5, all `url(#hatch-1858)`, a same-document SVG
  pattern reference, not a network reference.
- Only `http`-scheme string is the SVG namespace URI
  `http://www.w3.org/2000/svg`, a namespace identifier, not fetched.
- No `href="http..."`. PASS

## 5. SVG figure checks

Method: ElementTree parse of the extracted `<svg>` block.
- XML parse: OK. viewBox `0 0 960 726`. role="img".
- aria-labelledby="fig-1858-matrix-title fig-1858-matrix-desc"; both IDs
  resolve inside the SVG to `<title>` and `<desc>` with substantive text. PASS
- Rows: exactly 5 `<g>` rows (row-metropolitan, row-checking-council,
  row-parliament, row-india, row-financing). PASS
- Triangle paths: exactly 2 total in the SVG, both closed 3-point paths.
  - Path 1 (M889 142 ...) is inside row-metropolitan (row 1 marker).
  - Path 2 (M18 624 ...) is a legend key directly under the SVG root.
  - Rows 2 and 3 (row-checking-council, row-parliament) contain 0 paths. PASS

## 6. Twin table

Method: BeautifulSoup over the body.
- Exactly one `div.sr-only.visual-twin`, adjacent to the SVG inside
  `figure#fig-1858-matrix` (child order: svg, div, figcaption). PASS
- Headers: 6 (`Question, Before, After, Changed or carried over, Source IDs, Qualifier`), matching the map `twin_columns`. PASS
- Body rows: 5, matching the map `twin_rows`. PASS
- Qualifier content present: dual-control-not-statutory wording, textbook
  description caveats, single-source eight-and-seven note, not-the-same-council
  note, no-financial-concurrence note, "Not established in this packet" cells,
  no-concurrence-rule statement. PASS
- Print behavior: the twin is clipped by the print CSS (no `body.print-text-twin`
  class in the artifact); "Text version of the visual" string absent from the PDF
  text layer, so it does not leak into the 8-page print proof. PASS

## 7. Claim map cross-checks

Method: PyYAML load plus regex counts over the HTML bytes.
- data-claim attributes in HTML: 118. Map `counts.data_claim_attributes_total`: 118. MATCH
- Distinct claim IDs used on page: 18. Map declares 18 IDs (H1858-E01..E18).
  18/18 covered, zero orphans in either direction. PASS
- `labelled_non_claim_text`: 7 items, per-item counts sum to 36; map `total` = 36. MATCH
- Map `artifact_sha256` equals the recomputed r4 HTML byte hash. MATCH
- Triangle text: map encoding line "Triangle marks the one compared authority
  change ... Two bars mark continuity." matches the page legend entries
  "Triangle: authority changed" and "Two bars: continuity carried over" and the
  figcaption wording. PASS
- Boundary section heading: map section `evidence-boundary-table` heading
  "Evidence boundary: three comparisons the committed packet does not assert
  (Table 4)" matches the page `h3#boundary-head` "Evidence boundary: three
  comparisons the committed packet does not assert" (the "(Table 4)" suffix is
  map-side locator text). PASS

## 8. Static validator

Command: `python tools/validate_static_topic.py work/topics/history-1858/content/draft-r4.html`
Exit code 0. Exact output:

```
STRUCTURAL_RESULT: PASS
PASS dash invariant: PASS (0, 0)
PASS claim IDs: PASS (18 known IDs)
PASS valid HTML structure and doctype
PASS no script, handler, JS URL, link or external asset
PASS @media print present
PASS SVG count 1; twin count 1; sr-only count 1
PASS claim references 18 of 18 packet IDs
LIMITS machine checks only; facts, teaching, screen reader, visual meaning and print proof are not tested
```

## 9. Fresh A4 PDF

- Browser: Playwright Python, Chromium 143.0.7499.4.
- Load: `file:///F:/Code by Akshat/mppsc deepai/work/topics/history-1858/content/draft-r4.html`
- PDF options: format A4, print_background=True, display_header_footer=False,
  prefer_css_page_size=True (no added header/footer page numbers; confirmed by
  zero ink in the 1.5 cm margin bands on every page).
- Output: `_temp/auditor-3-r4/draft-r4-a4.pdf`
- Page count: 8. Page size: 594.96 x 841.92 pt (A4). File size: 261,153 bytes.
- Result: 8 A4 pages as required. PASS

## 10. Page-by-page raster inspection (PyMuPDF at 120 dpi, greyscale)

Margin-ink check (non-white pixels inside the 1.5 cm page margins): 0 on all 8
pages, so nothing is clipped at any margin.

| Page | Max internal blank band | Tail gap to bottom margin | Notes |
|---|---|---|---|
| 1 | 9.3 mm | 17.6 mm | full |
| 2 | 10.2 mm | 25.6 mm | tail band over 25 mm: recorded |
| 3 | 5.7 mm | 118.3 mm | tail band over 25 mm: recorded (Table 2 kept to next page) |
| 4 | 9.3 mm | 20.3 mm | full |
| 5 | 8.5 mm | 74.1 mm | tail band over 25 mm: recorded (Figure 1 kept to next page) |
| 6 | 0.0 mm | 82.1 mm | tail band over 25 mm: recorded (final page of Figure 1 block) |
| 7 | 8.9 mm | 14.4 mm | full |
| 8 | 12.5 mm | 122.1 mm | tail band over 25 mm: recorded (last page, expected) |

No internal (between-content) blank band exceeds 25 mm on any page. The tail
gaps above are the bottom-of-page whitespace produced by the break-inside:avoid
rules; they are recorded, not classified as clipping.

Whole-on-single-page checks (PDF text-layer search, caption plus first and last
body row must share one page):
- Table 1 (Act vs Proclamation): caption and all rows on page 3. PASS
- Table 2 (promises classified): page 4. PASS
- Table 3 (misreadings): page 5. PASS
- Table 4 (evidence boundary): page 7. PASS
- Table 5 (source register): page 8 (NCERT locator wraps inside its cell due
  to word-break:break-all; all four rows and both page-number cells verified
  on page 8). PASS
- Figure 1: SVG title text, row labels, both legend marker lines, and the final
  figcaption/source-note sentence all resolve on page 6 only. PASS

Quick Recap: 8 items, all on page 7. Item 8 head and tail strings both found on
page 7; the counter glyph "8" was located in the text layer immediately left of
item 8 (x within the circle band); item 8 bottom edge y1 = 792.8 pt against the
printable bottom at 799.4 pt. Item 8 and its numbered circle are fully visible,
not clipped. PASS

DOM overflow check (Playwright, print media, elements with hidden/clip/auto
overflow where scrollHeight > clientHeight, excluding .sr-only): zero
candidates. No static clipping. PASS

## 11. Visual inspection (pages 1, 6, 7, 8)

Method: this reviewer read the 120 dpi greyscale PNGs directly.
- Page 1: title, standfirst, "Start with the puzzle", three-layers list, start
  of "What changed in London" - clean, nothing clipped. PASS
- Page 6: Figure 1 matrix whole; all five rows, marker column, legend with five
  keys, two qualifier lines, figcaption and source note visible; large expected
  tail whitespace below. PASS
- Page 7: Table 4 whole; Quick Recap items 1-8 with numbered circles visible,
  item 8 complete at the foot of the page. PASS
- Page 8: Sources heading, Table 5 whole, closing note complete. PASS

## 12. Greyscale distinguishability matrix (120 dpi PDF raster, page 6)

Sampled patches (mean/std of grey 0-255):
- Light cell fill: 239.0, std 0.0 (uniform) vs plain white 254.0, std 0.0.
  Distinguishable by fill level and by the direct "Not established in this
  packet" label. PASS
- Hatched cell: bimodal texture, mean 206-222, std 44-58, dark line pixels down
  to 74-95. Distinguishable from the uniform light fill (std 0) by pattern. PASS
- Dashed border: dark dashes (min 74) around a white interior; distinct line
  style from the solid borders of hatched/plain boxes. PASS
- Two-bar marker: two dark bars (min 51) vs solid triangle (min 51): distinct
  shapes, both paired with text labels ("Two bars: continuity carried over",
  "Triangle: authority changed"). PASS
No distinction depends on colour alone; every encoding keeps its difference in
greyscale through pattern, line style, shape and direct label. PASS

## 13. Screen reader

Method: DOM order inspection only. The figure is role="img" with resolving
title/desc; the twin table is adjacent in DOM order inside the figure; the
recap circles are CSS counters, so the accessible reading of item numbers
depends on counter support. No real assistive-technology run was performed.
Status: NOT RUN (DOM inspection passed; AT proof outstanding).

## 14. Keyboard

The page contains no interactive controls (0 button/a/input/select/textarea/
iframe/tabindex/onclick). Keyboard operation is therefore not applicable.
No keyboard pass is claimed; this is a "no controls required" finding.
Status: NOT RUN (not applicable).

## 15. Offline load

Method: Playwright Chromium with context offline=True, request listener.
Result: load succeeded; document title correct; body text length 22,518;
SVG rendered (750 x 571 px) with #hatch-1858 pattern present. Requests fired:
1 (the file:// document itself). Failed requests: 0.
Status: PASS

## 16. Build (X12)

This artifact is a static page; there is no dedicated integrated build for it.
The baseline webapp build was not reused as proof. Status: NOT RUN.

## Defects

None found at the technical/print level within the scope tested.

## NOT RUN items and limits

- Screen reader with a real AT (NVDA/VoiceOver) - DOM inspection only.
- Keyboard pass - not applicable (no controls), not claimed as tested.
- Integrated webapp build (X12) - not run for this static artifact.
- This review does not verify factual sourcing (Auditor 1) or teaching quality
  (Auditor 2).
- CRLF line endings noted; byte hash is authoritative and matches.

## Verdict

ACCEPT_FOR_RELEASE_CANDIDATE

Scope statement: this is not release approval. It does not close A1 to A5.
It records only that the frozen r4 technical and print checks above pass on the
8-page A4 proof generated with Chromium 143.0.7499.4.

# Auditor 3 - technical and print review - r2

- Artifact reviewed: `work/topics/history-1858/content/draft-r2.html` (frozen r2)
- Claim map reviewed: `work/topics/history-1858/content/draft-r2-claims.yaml` (frozen r2)
- Reviewer: Auditor 3, independent technical and print reviewer. Not the author.
- Review date: 2026-11-17
- Branch observed: `arena/deepai-master-factory` (git branch --show-current), HEAD `350bdf3b326b92f4402890481fad206a845c2c5c`
- Provenance note: `git status` shows the entire `work/topics/history-1858/` tree as untracked (`??`). The hashes below bind to the working-tree copies, not to a committed blob. No commit, push, branch switch or reset was performed by this review.

## Target hashes (check 1)

Command: `python -c "import hashlib; print(hashlib.sha256(open(f,'rb').read()).hexdigest())"` on both files.

- `draft-r2.html`: `d5aa9ff0049a8fdd534120d4f80b9b45f4f6ae4aa9b23edba9f8e1836846917d` - MATCHES expected
- `draft-r2-claims.yaml`: `6e2b9cf03df6cb21b43df0d851f356f63ed1190aaacdf1ebb633b82559cb2a23` - MATCHES expected

Verdict gate: both targets fresh. Full review performed.

## Check results

### Check 2 - Dash invariant
Method: Python `str.count()` on the decoded files (not regex).
- HTML: U+2014 = 0, U+2013 = 0
- YAML: U+2014 = 0, U+2013 = 0
Result: PASS

### Check 3 - HTML structure
Method: Python regex plus a stack-based `html.parser` walk over the frozen file.
- Starts with `<!DOCTYPE html>`: yes
- `<html lang="en">`: yes
- `<meta charset="utf-8">`: yes
- `article.topic-page`: exactly 1
- IDs: 20 total, 0 duplicates
- Non-void tag balance: 0 unclosed at EOF, 0 mismatched closes, no implicit closes
Result: PASS

### Check 4 - JavaScript and network dependency scan
Method: Python regex scan of the frozen HTML.
- `<script`: 0; inline `on*=` handlers: 0; `javascript:`: 0; `src=`: 0
- `<img|link|iframe|object|embed>`: 0; `@import`: 0; `@font-face`: 0
- `href` attributes: 0 total, therefore 0 external
- CSS `url()`: 5 occurrences, all `url(#hatch-1858)` internal SVG fragment references
- `xmlns="http://www.w3.org/2000/svg"`: 1 occurrence. This is the SVG namespace identifier, resolved by the parser, not a network fetch.
Result: PASS (no network dependencies present; see check 15 for the isolated-load proof)

### Check 5 - SVG matrix
Method: extracted the `<svg>` fragment, parsed it with `xml.etree.ElementTree`, walked groups and shapes.
- Exactly 1 SVG; XML parse succeeded (well-formed)
- `viewBox="0 0 960 726"`: present
- `role="img"`: present
- Unique `<title id="fig-1858-matrix-title">` and `<desc id="fig-1858-matrix-desc">`; `aria-labelledby="fig-1858-matrix-title fig-1858-matrix-desc"` resolves to both
- Five row groups found in document order: Metropolitan policy authority; Checking council in London; Parliamentary accountability; Government in India; Payment from Indian revenues
- Row 2 texts include direct labels "after state" and "before unknown"; row 3 likewise. Both rows state "No triangle is drawn" behavior in the twin and draw none.
- Triangle inventory for the whole SVG: exactly 2 triangle paths - one in row 1 (`M889 142 L898 128 L907 142 Z`) and one legend swatch (`M18 624 ...`). Triangles in rows 2 and 3: 0. No third triangle is drawn in rows 2 or 3.
- Supporting encodings present: hatch pattern `hatch-1858` in defs; light cells `fill="#f2f0e8"` on rows 2, 3 and 5 before-cells; dashed-border rects (stroke-dasharray `7 5` on the row 4 cells, `4 3` on a legend swatch); two solid dark rects forming the two-bar marker in row 4.
Result: PASS

### Check 6 - Visual twin
Method: Python regex extraction of the twin block and its table from the frozen HTML.
- Exactly one `div.sr-only.visual-twin` (1 occurrence of the combined class; 1 `sr-only` element total on the page)
- Adjacency: the twin opens immediately after `</figure>` (0 characters between figure close and twin open)
- Header row: exactly 6 columns - Question, Before, After, Changed or carried over, Source IDs, Qualifier
- Body: exactly 5 rows, each with 6 cells, first cell a row-header `th`
- Required statements observed in twin text:
  - Fifteen-is-textbook-described note: "The size of fifteen is a textbook description, not a clause read from the Act." - present
  - Single-secondary eight-and-seven account: "The initial selection of eight Crown nominees and seven Court of Directors choices is one textbook's account with no second source in this packet." - present
  - Two-councils distinction: "This London council is not the Governor-General's council in India." - present
  - No-financing-start-date limit: "The accounts do not date when this financing began." plus "no start date" qualifier and "not dated" wording - present
  - No-financing-concurrence limit: "it is not the same thing as a financial concurrence rule, which is not stated or drawn here" (row 2 also repeats "No financial concurrence rule is stated or drawn.") - present
Result: PASS

### Check 7 - Claim mapping
Method: Python regex over the HTML compared with the YAML via `yaml.safe_load`.
- `data-claim` attributes in HTML: 118; `counts.data_claim_attributes_total` in YAML: 118 - match
- Tokens across attributes: 203, resolving to 18 unique IDs, all within `H1858-E01..H1858-E18`
- Unknown IDs (used but not in packet): none
- Orphan IDs (in packet but never used): none; YAML `claim_ids_used_in_page` = 18 agrees
- `labelled_non_claim_text`: item counts 1+6+4+5+6+13+1 = 36; stated `total` = 36 - match
Result: PASS

### Check 8 - Static validator
Command: `python tools/validate_static_topic.py work/topics/history-1858/content/draft-r2.html`
Exact output (exit code 0):

    STRUCTURAL_RESULT: PASS
    PASS dash invariant: PASS (0, 0)
    PASS claim IDs: PASS (18 known IDs)
    PASS valid HTML structure and doctype
    PASS no script, handler, JS URL, link or external asset
    PASS @media print present
    PASS SVG count 1; twin count 1; sr-only count 1
    PASS claim references 18 of 18 packet IDs
    LIMITS machine checks only; facts, teaching, screen reader, visual meaning and print proof are not tested

Stated limits (recorded verbatim above): the validator self-declares it does not test facts, teaching, screen reader, visual meaning or print proof.
Result: PASS

### Check 9 - Print export
Method: fresh export with Playwright Python, Chromium executable `C:/Users/Aksha/AppData/Local/ms-playwright/chromium-1200/chrome-win64/chrome.exe`, browser version 143.0.7499.4. Loaded the frozen file with `file:///`, set `emulate_media('print')`, called `page.pdf(format='A4', print_background=True, display_header_footer=False, margin=0)` so the document's own `@page { size: A4; margin: 1.5cm }` governs. No existing PDF was reused. Output: `_temp/auditor-3/draft-r2-a4.pdf`.
- Browser version: Chromium 143.0.7499.4
- Page count: 8
- Page size: 210.2 x 297.3 mm each (A4)
- File size: 259,814 bytes
- No header/footer was added by the exporter; the HTML contains no page numbers and none appear in the PDF.
Result: PASS (export performed as specified)

### Check 10 - Page-by-page print inspection
Method: rendered every PDF page at 110 dpi with PyMuPDF to `_temp/auditor-3/pages/p01.png..p08.png`; measured text-block and vector extents against the 15 mm content box (15 to 195 mm horizontal, 15 to 282 mm vertical); raster row-ink analysis for internal white gaps; located every table caption, header row and last row by text search.
- Clipping/overflow: 0 overflowing text blocks on any page. Text extents stay within 15.1 to 195.2 mm horizontally and 15.5 to 278.4 mm vertically across all 8 pages (right-edge values near 195 mm are the page-container border and table rules, not text).
- Table placement (caption and full body on one page):
  - Table 1 (Act and Proclamation compare): page 3, caption and last row on page 3
  - Table 2 (Reported Proclamation statements): page 4, caption and last row on page 4
  - Table 3 (Common misreadings): page 5, caption and last row on page 5
  - Table 4 (Required comparisons): page 7, caption and last row on page 7
  - Table 5 (Source register): page 8, caption and all 4 body rows on page 8
  - The sr-only twin table does not appear in the print output (search for its caption string returns nothing on any page), as required.
- No table header is separated from its body: every printed table is wholly on one page, so header/body separation cannot occur; no page begins with a repeated header row.
- Captions and source notes: Figure 1 caption and source note fully on page 6 (ink bottom 214 mm, inside margin); Table 5 closing note fully on page 8; no caption or source note cut off.
- Large white gaps: raster analysis found no internal gap over 25 mm on any page. Bottom-of-page slack (content end to bottom margin): page 3 ends at 177 mm (about 105 mm blank, roughly 37 percent of the content column), page 5 at 222 mm (about 60 mm), page 6 at 214 mm (about 68 mm), page 8 at 173 mm (last page, about 109 mm). These are page-break-avoidance slack, not defects; recorded for completeness.
Result: PASS

### Check 11 - Actual visual inspection
Method: the reviewer directly read the rendered PNG images of page 6 (matrix page), page 1 (first content page) and page 8 (last content page) from `_temp/auditor-3/pages/`.
- Page 6 observed: matrix renders whole with all five rows, marker column, legend, two note lines, figure caption and source note; no overlap, no clipping, text legible at 110 dpi; single triangle only in row 1 marker column; two-bar marker only in row 4; dashed borders only on row 4; light before-cells on rows 2, 3 and 5.
- Page 1 observed: title, lede, rule, section headings and paragraphs render cleanly inside margins.
- Page 8 observed: Sources heading, Table 5 with all rows inside margins, closing note complete.
Result: PASS (visual inspection performed on rendered images, not inferred from text extraction)

### Check 12 - Greyscale
Method: page 6 re-rendered at 120 dpi, converted to a luminance image (`_temp/auditor-3/p06-grey.png`) with Pillow; region statistics sampled and the greyscale image read directly by the reviewer.
- Hatch cells: diagonal stripe pattern visible in greyscale (region min 17, max 255, std 50.2), clearly distinct from flat fills
- Dashed border: dashes visible against solid rules on the same page
- Light cell `#f2f0e8`: flat pale panel, distinguishable from both the striped hatch cells and the white cells
- Two-bar marker: two solid dark bars visible
- Triangle marker: solid dark triangle visible
- No meaning depends on color alone: every marker row also carries a text label ("changed", "carried over", "after state / before unknown", "after only / no before state / start not dated") and the legend names each encoding in words.
Result: PASS (observed on a rendered monochrome image, not claimed from CSS)

### Check 13 - Screen reader
Method: static DOM inspection only. Reading order in document order: h1, six content sections, h2 "Who held authority: the institutional matrix", figure with SVG (role=img, aria-labelledby title+desc), then the adjacent sr-only text twin carrying the full table content including Source IDs and qualifiers; then remaining sections and Sources. Structure is suitable for linear reading.
No real assistive-technology run (NVDA, JAWS, VoiceOver) was performed.
Result: NOT RUN (AT pass cannot be claimed from DOM inspection)

### Check 14 - Keyboard
Method: static scan plus rendered-page observation.
- 0 anchors with href, 0 button/input/select/textarea, 0 tabindex, 0 interactive roles. The page is pure prose plus one static figure; no control is required to read it, so tab traversal has nothing to operate.
No live keyboard-traversal session was recorded.
Result: PASS for "no controls required for reading" (static observation); no keyboard-interaction claim is made because there is nothing to interact with.

### Check 15 - Offline
Method: actual network-isolated load. Playwright Chromium with a route handler that aborts every non-`file:` request and logs it. Loaded the frozen file.
- Non-file requests attempted: 0
- Page rendered: title read back, 1 SVG present, body innerText 22,361 characters
Result: PASS (observed isolated load, not inferred)

### Check 16 - Build
The static page is not integrated into the webapp; nothing in this review tests an integrated build.
Result: X12 NOT RUN for the static page. The separate baseline build observation is not reused as an integrated build result.

## Verdict

ACCEPT_FOR_RELEASE_CANDIDATE

Rationale: all 16 checks either passed with recorded method and observed result, or are explicitly marked NOT RUN with the reason. No defect was found in the frozen r2 target.

## Defects

None. No exact-defect list applies; nothing in this review requires an HTML or claim-map change.

## Observations (non-blocking)

1. The entire `work/topics/history-1858/` tree is untracked in git on `arena/deepai-master-factory`. The hashes bind to working-tree copies. A commit of the artifacts and reviews would make the frozen revision reproducible. This is a process observation, not an artifact defect, and committing was out of scope for this review.
2. Page-break slack: pages 3, 5 and 6 end well above the bottom margin (37, 21 and 24 percent blank respectively at the foot) because whole-figure and whole-table avoidance is enforced. Acceptable for a proving slice; worth noting if the page is later lengthened.

## What remains NOT RUN

- Check 13: screen-reader pass with a real assistive technology (only static DOM reading-order inspection was done).
- Check 16: integrated webapp build (X12) - the static page is not integrated; not tested.
- Keyboard: no live traversal recorded; only the static fact that the page has no controls.

## Limits of this review

- Machine checks here are not factual certification, not teaching-quality certification, not a screen-reader certification, not a greyscale certification beyond the single rendered matrix page, and not a print-quality certification for other paper sizes or other printers.
- This review is not release approval. It does not close A1 to A5.
- Print proof is specific to Chromium 143.0.7499.4 A4 output with print backgrounds on; other engines may paginate differently.
- Greyscale observation covered the matrix page only.
- Reviewer wrote only this file; all temporary output lives under `_temp/auditor-3/`.

# Phase P12 Print & Accessibility Audit Report

**Target File:** `history/book/src/16-advent-europeans-expansion-v2.html`
**Audit Date:** 2026-11-18
**Auditor:** Kilo (Technical Verification & SVG Specialist)

---

## 1. @media print CSS Coverage & Page-Break Rules

### Findings: ✅ PASS

| Rule | Status | Evidence |
|------|--------|----------|
| `@media print` block present | ✅ | Lines 66-73 |
| Body font-size adjusted for print | ✅ | Line 67: `font-size:11pt` |
| Main container max-width removed | ✅ | Line 68: `max-width:none; padding:0` |
| Heading break-after:avoid | ✅ | Line 69: `h2 { break-after:avoid; }` |
| Figure break-inside:avoid | ✅ | Line 70: `figure, .trap, .beforeafter, .scene { break-inside:avoid; }` |
| Screen-reader only content revealed for print | ✅ | Lines 71-72: `.sr-only` reset to visible |

**Assessment:** Print CSS is comprehensive. All major content containers have appropriate `break-inside:avoid` to prevent awkward page breaks. The `.sr-only` content (text twins) becomes visible in print, ensuring accessibility parity.

---

## 2. Zero Inline JavaScript / DOM Runtime Logic

### Findings: ✅ PASS

| Check | Status | Evidence |
|-------|--------|----------|
| `<script>` tags | ✅ None found | Full file scan |
| Inline event handlers (`onclick`, `onload`, etc.) | ✅ None found | Full file scan |
| `javascript:` URLs | ✅ None found | Full file scan |
| Dynamic DOM manipulation | ✅ None found | No JS at all |
| `document.write` / `eval` / `Function` constructor | ✅ None found | No JS at all |

**Assessment:** The file is pure static HTML/CSS/SVG. No JavaScript of any kind is present. This satisfies the Book-Only Scope Invariant requiring zero JavaScript runtime logic.

---

## 3. SVG Semantic Accessibility Audit

### SVG 1: "How Portugal controlled the sea with bases and a permit system" (Lines 137-181)

| Accessibility Feature | Status | Evidence |
|----------------------|--------|----------|
| `role="img"` | ✅ | Line 138 |
| `aria-labelledby` referencing title + desc | ✅ | Line 138: `aria-labelledby="t1 d1"` |
| `<title>` element with descriptive text | ✅ | Line 139: `id="t1"`  -  "How Portugal controlled the sea with bases and a permit system" |
| `<desc>` element with full description | ✅ | Line 140: `id="d1"`  -  detailed 3-callout description |
| Text twin (`.sr-only` table) | ✅ | Lines 183-193  -  complete tabular equivalent |
| Colour not sole signal | ✅ | Line 180: "Colour is never the only signal. Every box also carries a number and a heading." |
| Figure + figcaption | ✅ | Lines 137-182 |

### SVG 2: "Charter year against first arrival in India" (Lines 275-312)

| Accessibility Feature | Status | Evidence |
|----------------------|--------|----------|
| `role="img"` | ✅ | Line 276 |
| `aria-labelledby` referencing title + desc | ✅ | Line 276: `aria-labelledby="t2 d2"` |
| `<title>` element | ✅ | Line 277: `id="t2"`  -  "Charter year against first arrival in India" |
| `<desc>` element | ✅ | Line 278: `id="d2"`  -  explains the two-row comparison and the dashed line trap |
| Text twin (`.sr-only` table) | ✅ | Lines 314-326  -  complete tabular equivalent |
| Figure + figcaption | ✅ | Lines 275-313 |

**Assessment:** Both SVGs are fully accessible. Each has:
- Explicit `role="img"`
- `aria-labelledby` pointing to both `<title>` and `<desc>`
- Descriptive `<title>` and comprehensive `<desc>`
- Visible `.sr-only` text twins that become visible in `@media print`
- Figure/figcaption wrappers

---

## 4. Zero-Dash Compliance Audit

### Search Results: ✅ PASS

**Search performed:** Regex scan for `\u2014` (em-dash) and `\u2013` (en-dash) across entire file.

| Character | Count | Locations |
|-----------|-------|-----------|
| Em-dash ( -  / \u2014) | 0 | None |
| En-dash (- / \u2013) | 0 | None |

**Manual verification of dash-like characters found:**
- Line 15: `border-bottom:2px solid var(--head);`  -  CSS property, not prose
- Line 20: `border-left:4px solid var(--head);`  -  CSS property
- Line 238: `<b>Before 1498</b>`  -  HTML tag attribute
- Line 237: `<b>After 1515</b>`  -  HTML tag attribute
- Line 304: `stroke-dasharray="5 4"`  -  SVG dash pattern (valid, not prose dash)
- Line 310: `spacing is not to scale`  -  word "spacing", not dash character
- Various hyphens in dates (1600-1602, 1605-1608)  -  standard ASCII hyphen `-` (U+002D), permitted

**Assessment:** Zero em-dashes and zero en-dashes in prose content. All dashes are either ASCII hyphens (permitted) or SVG stroke patterns (technical, not prose). Compliance achieved.

---

## 5. Additional Structural Checks

| Check | Status | Notes |
|-------|--------|-------|
| Hierarchical headings (h1 > h2) | ✅ | Single h1 at line 81; multiple h2 sections |
| Print-safe units (pt, px for borders) | ✅ | Print media uses 11pt; borders in px |
| No external font dependencies that could fail | ✅ | Uses system font stack: Georgia, "Times New Roman", serif |
| Viewport meta tag | ✅ | Line 5 |
| UTF-8 charset | ✅ | Line 4 |
| Semantic HTML5 elements | ✅ | main, figure, figcaption, ol, ul, table |
| Source citations with PDF/printed page mapping | ✅ | Consistent throughout (PDF page = printed page + 31) |

---

## 6. Summary Verdict

| Audit Pillar | Result |
|--------------|--------|
| Print CSS & Page Breaks | ✅ PASS |
| Zero JavaScript | ✅ PASS |
| SVG Accessibility | ✅ PASS |
| Zero-Dash Compliance | ✅ PASS |
| Structural Integrity | ✅ PASS |

**Overall: ✅ ALL CHECKS PASSED**

The file `history/book/src/16-advent-europeans-expansion-v2.html` is compliant with Phase P12 requirements for print readiness, accessibility, and pedagogical architecture standards.
# A11Y-SCOPE-MATRIX: H20 and H21 Staging Candidates

Feature: F-ACCESSIBLE-RELEASE
Prepared by: implementation sub-agent (static analysis only)
All numbers below were measured in this session on branch `arena/deepai-master-factory`
in repo `F:/Code by Akshat/mppsc deepai`. No file outside `work/features/F-ACCESSIBLE-RELEASE/a11y/` was modified.

## 0. Candidate identity and hash verification

| Candidate | Path | Size (bytes) | Expected sha256 (as first briefed) | Measured sha256 | Verdict |
|---|---|---|---|---|---|
| H20 | `work/topics/history-modern/legion/staging-h20/h20-staging.html` | 170160 | `a5845432fb7a5e088fd7bbb734528e7400141394fc6c907360d14a0fc1374de4` | `a5845432fb7a5e088fd7bbb734527e7400141394fc6c907360d14a0fc1374de4` | **BRIEF ERROR, CORRECTED** |
| H21 | `work/topics/history-modern/legion/staging-h21/h21-staging.html` | 113668 | `28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49` | `28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49` | MATCH |

H20 resolution: the worker first reported a MISMATCH, which was correct against the brief. The
parent then re-measured with `sha256sum` and `stat` and found the file untouched since
2026-11-19 06:12 with 170160 bytes, and that the briefed expected value was mistyped by the parent
at one hex digit, position 25, `8` where the file has `7`. The measured value
`...b734527e...` is authoritative. The mismatch is a briefing error, not file drift, and this
record keeps both values rather than erasing the mistake.

Commands used:
```
sha256sum work/topics/history-modern/legion/staging-h20/h20-staging.html
sha256sum work/topics/history-modern/legion/staging-h21/h21-staging.html
wc -c <same paths>
```

## 1. Actual observed structure (measured, both files)

| Property | H20 measured | H21 measured |
|---|---|---|
| `html lang` attribute | `lang="en"` (line 2) | `lang="en"` (line 2) |
| viewport meta | present (line 5) | present (line 5) |
| `<section>` elements | 12 | 12 |
| Headings total | 100 | 65 |
| Heading levels | h1:1, h2:12, h3:87 | h1:1, h2:12, h3:52 |
| Heading level jumps (>1) | 0, sequence starts at h1 | 0, sequence starts at h1 |
| `<table>` | 10 | 9 |
| `<caption>` | 6 (tables #7-#10 have none) | 9 (all tables captioned) |
| `<th>` elements | 33, all 33 carry `scope` | 36, all 36 carry `scope` |
| `<thead>` elements | 10 | 9 |
| `scope=` attribute total | 33 | 36 |
| `<svg>` figures | 3, all `role="img"` + `aria-labelledby` to existing title/desc ids | 2, all `role="img"` + `aria-labelledby` to existing title/desc ids |
| `<figure>`/`<figcaption>` | 3 / 3 | 2 / 2 |
| SVG `<desc>` inside figures | 3 | 2 |
| Text twin blocks, class containing "twin" | 3x `class="twin"` + 3x `class="twin-label"` (6 elements) | 2x `class="svg-twin"` |
| Elements with class containing "sr-only" | 0 (`.sr-only` rule exists in CSS line 40 but no element uses it) | 0 (same pattern) |
| `<img>` elements | 0 | 0 |
| `<script>` tags | 0 | 0 |
| Inline `on*` handlers | 0 | 0 |
| `tabindex` attributes | 0 total, 0 positive | 0 total, 0 positive |
| Focusable interactive elements (a[href], button, input, select, textarea, iframe, object) | 0 | 0 |
| Landmark elements | header:1, footer:1, main:0, nav:0, aside:0; no `role=` landmark equivalents (only `role="img"`) | header:1, footer:1, main:0, nav:0, aside:0; no `role=` landmark equivalents |
| `@media print` blocks | 1 | 1 |
| Pagination declarations (base CSS + print block combined) | break-after:8, break-inside:6, break-before:2, page-break-after:4, page-break-inside:3, page-break-before:1 | break-after:8, break-inside:14, break-before:2, page-break-after:4, page-break-inside:7, page-break-before:1 |

### Corrections to the "existing facts" stated in the task brief (H20)

| Brief claim | Measured | Verdict |
|---|---|---|
| 10 tables | 10 | Confirmed |
| 3 svg figures | 3 | Confirmed |
| 100 headings at levels 1 to 3 | 100 (h1:1 + h2:12 + h3:87) | Confirmed |
| 43 `th` elements | **33** `th` elements; the count 43 equals 33 `th` + 10 `thead` and is produced by a naive `<th` prefix grep | **CORRECTED** |
| 33 `scope` attributes | 33, and every one of the 33 `th` has `scope` | Confirmed |
| 4 tables without caption | 4 (the last four tables, inside `<section id="h20-companion">`, lines 830-866) | Confirmed |
| 0 `main` elements | 0 | Confirmed |
| 3 visible text twin blocks using class "twin" | 3 elements with `class="twin"` (plus 3 `class="twin-label"` wrappers) | Confirmed |
| H20 sha256 | see section 0: single-digit mismatch against the brief | **DISCREPANCY, unresolved** |

## 2. Risk matrix

Status vocabulary: PLANNED (a method is defined but not yet executed) or NOT_RUN
(nothing was executed for this row in this session). No row below is marked passed.

| Area | Risk | Evidence from file | Representative sections | Planned method | Environment required | Status |
|---|---|---|---|---|---|---|
| Heading order | Low on static read: sequence starts at h1, zero level jumps, only h1/h2/h3 used; risk remains that visual hierarchy implies a different logical order | H20: 100 headings, 0 jumps. H21: 65 headings, 0 jumps (`static_a11y_h20.txt`, `static_a11y_h21.txt`) | H20 `#h20-bridge` through `#h20-companion`; H21 all 12 sections | Screen reader headings list (Narrator headers view or NVDA elements list) and compare to printed outline | Real AT runtime | NOT_RUN |
| Landmarks | Both files have header and footer but **no `main`**, no nav/aside, no `role=main`. A reader cannot jump to chapter content by landmark; 12 `<section>` elements without `aria-label`/`aria-labelledby` are not exposed as regions | H20 and H21: `<main>` count 0, `role=` values only `img` | Whole document both files; page top `<header>` and `<div class="container">` wrapper | Add `<main>` (or `role="main"`) around `.container` content, consider labelling sections into regions; verify with AT landmark/region list then re-run static check | Browser + AT for verification | PLANNED (fix direction proposed; verification NOT_RUN) |
| Keyboard focus order | Zero focusable elements in either document (no links, buttons, inputs, tabindex). Nothing to tab through, so no trap is possible today, but there is also no in-page skip link; positive risk is that future edits add `tabindex>0` | H20/H21: `tabindex` total 0, focusable elements total 0, `<a href>` 0 | Body of both files | Keyboard-only traversal with Tab/Shift-Tab to confirm document reading order matches DOM order once any interactive element is added; browser caret browsing (F7) review | Real browser (Chrome/Edge binaries present) | NOT_RUN |
| Table header semantics | Header cells themselves are clean: every `th` has `scope` (33/33 H20, 36/36 H21), every table has `thead`. Remaining gap: 4 H20 tables have **no `caption`**, so a screen reader announces a caption-less table with no context | H20: `TABLES_WITHOUT_CAPTION: 4 indexes: [6,7,8,9]`; H21: 0 | H20 `#h20-companion` (tables at lines 830, 842, 850, 858: leads, numbers, people, non-claims registers) | Add `<caption>` to the 4 tables (or confirm deliberate); verify table navigation with AT row/column header announcement | Real AT runtime | PLANNED (fix direction proposed; NOT_RUN otherwise) |
| SVG accessible name + text twin | Structurally the strongest area: every svg has `role="img"` plus `aria-labelledby` pointing at an existing `<title id=...>` and `<desc id=...>`; every figure also has a visible text twin and a `<figcaption>`. Residual risks: aria-labelledby resolution, and twin class naming is inconsistent (`twin`/`twin-label` in H20 vs `svg-twin` in H21), so downstream tooling keyed on one class will miss the other | H20: 3/3 svg named, twin = 3x `class="twin"`. H21: 2/2 svg named, twin = 2x `class="svg-twin"`. Verified ids `fig-h20-1..3-title/-desc` and `fig-h21-1..2-title/-desc` exist | H20 lines 138, 417, 639; H21 lines 99, 378 | Browser accessibility-tree inspection (Chrome DevTools A11y pane / Edge Accessibility Insights) to confirm computed name; AT reading of each figure plus twin | Real browser (available) + AT for reading test | NOT_RUN |
| Contrast | Static reading of CSS shows dark-on-light pairs (`#1F2937` on `#FFFFFF`, `#78350F` on `#FEF3C7`, `#4B5563` on `#FFFFFF`, footer `#6B7280` on `#FFFFFF`, kicker `#6B7280` on `#FFFFFF`). Small gray text (`#6B7280`, `#9CA3AF` dashed border, `.gap-register`) is the plausible AA-fail zone for 0.74-0.78rem text. **No ratio was computed in this session** | H20 CSS lines 9-40 (`color:` declarations); H21 same stylesheet block | Page header `.kicker`/`.meta-strip`, `footer`, `.gap-register` both files | Automated contrast ratio computation over every fg/bg pair, then axe-core or Lighthouse audit pass | Node/Chrome headless or an audit extension | NOT_RUN |
| Mobile layout | viewport meta present; `.container { max-width: 760px }` with fluid svg (`width:100%`); tables are `width:100%` with `font-size:0.82rem` and up to 5 columns, so narrow-viewport horizontal overflow of wide tables is unproven, not disproven | `<meta name="viewport">` line 5; table CSS block; H21 svg viewBox `0 0 739 700` | Data tables in H20 `#h20-cdm`, `#h20-act1935`; H21 widest 5-column tables | Render at 360px and 412px viewport widths in Chrome/Edge, check horizontal scroll and tap-target absence; no reflow tooling executed | Chrome/Edge binaries (both present) | NOT_RUN |
| Print pagination | One `@media print` block per file with dual modern+legacy break rules; `.gap-register` forced to a new page; tables/figures/twins `break-inside: avoid`. Risk: a full `avoid` on tall 5-column tables can push large blank areas, and print output was never produced from these two staging files | `@media print` at line 41 H20; break property counts in section 1 | H20 T-05, T-08 tables; both `.gap-register` blocks | Print-to-PDF from Chrome/Edge headless, inspect page count and orphan headings; a PDF proof exists elsewhere in the feature dir but was not tied to these two hashes | Chrome/Edge binaries (present) | NOT_RUN |

## 3. Environments available vs required

Verified in this session (exact commands and results):

```
$ ls "/c/Program Files/Google/Chrome/Application/chrome.exe"
/c/Program Files/Google/Chrome/Application/chrome.exe        <- EXISTS
$ ls "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe <- EXISTS
$ ls "/c/Program Files/NVDA"                    -> No such file or directory
$ ls "/c/Program Files (x86)/NVDA"              -> No such file or directory
$ ls "/c/Program Files (x86)/freedomscientific" -> No such file or directory
$ ls "/c/Program Files/freedomscientific"       -> No such file or directory
$ ls "/c/Windows/System32/Narrator.exe"
/c/Windows/System32/Narrator.exe                             <- EXISTS (OS component)
$ where narrator
C:\Windows\System32\Narrator.exe
```

| Environment | Needed for | Availability |
|---|---|---|
| Static text/regex analysis (Python 3.13.5) | structure matrix, static checks | Available, used |
| Chrome binary | a11y tree, contrast, mobile render, print-to-PDF | Present, **not exercised in this session** |
| Edge binary | same as Chrome, Windows-native | Present, **not exercised** |
| Narrator | real screen reader runs | Binary present, but launching a GUI screen reader requires an interactive desktop session and speech output; not started, not exercised: **NOT_RUN** |
| NVDA | real screen reader runs | **Not installed** (all four standard install roots checked) |
| JAWS | real screen reader runs | **Not installed** (both Freedom Scientific roots checked) |
| axe-core / Lighthouse | automated audit | Not installed; installs are prohibited by task rules: **NOT_RUN** |

## 4. Scope statement

This matrix establishes observed static structure and planned methods only. It contains
no pass/fail grade and no claim that any requirement is met. Everything requiring a
runtime (AT, keyboard human, audit tool, rendered print proof) is NOT_RUN or PLANNED
above. See `KEYBOARD-AT-RUN.md` for the executed static commands and their results.

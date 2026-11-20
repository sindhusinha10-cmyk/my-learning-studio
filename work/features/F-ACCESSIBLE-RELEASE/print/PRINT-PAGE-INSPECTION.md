# PRINT-PAGE-INSPECTION: h20-staging.html Real PDF Export

Worker: bounded test sub-agent (print/PDF verification).
Branch: arena/deepai-master-factory. No commits, no pushes, no branch switches, candidate HTML untouched.
All artifacts written only under `work/features/F-ACCESSIBLE-RELEASE/print/`.

## 1. Candidate identity (Step 1, verified)

| Field | Value |
|---|---|
| Path | `F:/Code by Akshat/mppsc deepai/work/topics/history-modern/legion/staging-h20/h20-staging.html` |
| Byte size | 170,160 bytes (ls -la, stat -c %s) |
| sha256 | `a5845432fb7a5e088fd7bbb734527e7400141394fc6c907360d14a0fc1374de4` |

## 2. Print command and export (Step 2, RUN)

Browser binaries verified present with `ls` before use:
- `C:/Program Files/Google/Chrome/Application/chrome.exe` (exists, 4,723,864 bytes)
- `C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe` (exists, 5,072,712 bytes)

Exact command executed (Git Bash):

```
"C:/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="F:/Code by Akshat/mppsc deepai/work/features/F-ACCESSIBLE-RELEASE/print/h20-print.pdf" \
  "file:///F:/Code by Akshat/mppsc deepai/work/topics/history-modern/legion/staging-h20/h20-staging.html"
```

- Exit code: 0
- stdout (`chrome-print-stdout.txt`, 0 bytes): empty. The "552870 bytes written to file" line was emitted on stderr by this Chrome build and is captured in `chrome-print-stderr.txt`.
- stderr (`chrome-print-stderr.txt`, 441 bytes), verbatim:
  - `File C:\Users\Aksha\AppData\Local\Google\Drive\user_...\apdfllckaahabafndbhieahigkjlhalf_live.crx ... does not exist or is not readable.` (unrelated Chrome extensions registry noise)
  - `552870 bytes written to file F:/Code by Akshat/mppsc deepai/work/features/F-ACCESSIBLE-RELEASE/print/h20-print.pdf`
- Edge retry: NOT NEEDED (Chrome succeeded on the first attempt; retry logic was conditional).

### Export artifact identity

| Field | Value |
|---|---|
| Path | `F:/Code by Akshat/mppsc deepai/work/features/F-ACCESSIBLE-RELEASE/print/h20-print.pdf` |
| Exists | Yes |
| Byte size | 552,870 bytes |
| sha256 | `51f2c581cee6ce22e8d22b934e65399924ac1d01ae94debf9d30d33eb759b740` |

## 3. Tooling check (Step 3, actual probe results)

| Tool | Status | Evidence |
|---|---|---|
| PyMuPDF (`import fitz` via Anaconda `python`) | AVAILABLE, used for all inspection | probe printed `fitz-py ok` |
| `python3` (PATH entry) | BROKEN | Windows Store alias, exit code 3, "Python was not found" |
| `pdftotext` | NOT INSTALLED | `which` finds nothing |
| `pdfinfo` | NOT INSTALLED | `which` finds nothing |
| `pdfimages` | NOT INSTALLED | `which` finds nothing |

Inspection scripts retained in this directory: `inspect_pdf.py` (page metrics) and `inspection.json` (raw machine-readable output). All numbers below come from those actual extractions. No installs were performed.

## 4. Page-level inspection table (real, 40 pages)

PDF page size: 612 x 792 pt (US Letter) on every page. Extracted with PyMuPDF.

Column notes:
- "Chars": non-whitespace text characters extracted from the page. Text present on all 40 pages.
- "Imgs": embedded raster images. Zero on every page: all figures are vector drawings plus selectable text (good for print).
- "Vec paths": vector drawing objects (table rules and SVG paths).
- "Band words": word bounding boxes inside a 36 pt (0.5 in) band measured from the page edges. Context: this document's content column spans x 27.8 to 584.3 pt, so side-band hits are the layout's own 0.386 in margins, NOT overflow: no word on any page crosses outside the page rectangle (verified per-page min/max coordinates; max x = 584.3 on all pages, min x = 27.8).
- "Top/Bottom": y of first/last text block, in pt from page top (page height 792).
- "Flag": raw script flag before manual adjudication. The heuristic `figure_page` (vec paths > 60) is a FALSE POSITIVE on pages 2, 9, 37, 38, 40 (dense table rules); the real figure pages are 6, 20, 30 per the verified mapping in section 5. Only the bottom-band entries B16 (page 32) and B18 (page 35) are genuine proximity signals.

| Page | Chars | Imgs | Vec paths | Band words | Top/Bottom (pt) | Flag (raw) |
|---|---|---|---|---|---|---|
| 1 | 1105 | 0 | 3 | 27 | 28.7 / 340.6 | side/top band only |
| 2 | 2505 | 0 | 140 | 36 | 29.6 / 753.8 | T-01 table rules |
| 3 | 4095 | 0 | 1 | 95 | 29.4 / 753.1 | layout margins |
| 4 | 3484 | 0 | 2 | 81 | 29.4 / 734.3 | layout margins |
| 5 | 2506 | 0 | 1 | 67 | 29.4 / 500.3 | layout margins |
| 6 | 2238 | 0 | 20 | 0 | 46.9 / 563.0 | clean; FIGURE 1 page |
| 7 | 2424 | 0 | 12 | 9 | 36.2 / 748.6 | minimal band |
| 8 | 3669 | 0 | 3 | 71 | 29.4 / 740.3 | layout margins |
| 9 | 2757 | 0 | 89 | 55 | 29.4 / 756.1 | T-02 table rules |
| 10 | 3369 | 0 | 2 | 74 | 29.4 / 727.6 | layout margins |
| 11 | 3136 | 0 | 48 | 55 | 29.6 / 723.8 | T-03 table rules |
| 12 | 3711 | 0 | 1 | 71 | 30.2 / 715.6 | layout margins |
| 13 | 3542 | 0 | 2 | 74 | 29.7 / 741.1 | layout margins |
| 14 | 3700 | 0 | 2 | 85 | 29.4 / 735.1 | layout margins |
| 15 | 3797 | 0 | 1 | 87 | 29.4 / 746.3 | layout margins |
| 16 | 3567 | 0 | 1 | 80 | 29.4 / 644.3 | layout margins |
| 17 | 3555 | 0 | 2 | 67 | 29.7 / 737.3 | layout margins |
| 18 | 3560 | 0 | 1 | 84 | 29.4 / 699.1 | layout margins |
| 19 | 2156 | 0 | 1 | 45 | 30.2 / 406.6 | layout margins |
| 20 | 1622 | 0 | 30 | 7 | 30.2 / 451.3 | clean; FIGURE 2 page |
| 21 | 2875 | 0 | 6 | 28 | 36.2 / 633.1 | minimal band |
| 22 | 2781 | 0 | 56 | 48 | 29.6 / 703.6 | T-04 table rules |
| 23 | 3401 | 0 | 49 | 41 | 29.7 / 756.1 | T-05 table rules |
| 24 | 3916 | 0 | 1 | 85 | 29.4 / 746.3 | layout margins |
| 25 | 3849 | 0 | 2 | 82 | 29.4 / 735.8 | layout margins |
| 26 | 3944 | 0 | 1 | 78 | 30.2 / 728.3 | layout margins |
| 27 | 3615 | 0 | 2 | 74 | 29.4 / 753.8 | layout margins |
| 28 | 3983 | 0 | 1 | 89 | 29.4 / 752.3 | layout margins |
| 29 | 2779 | 0 | 1 | 68 | 29.4 / 507.1 | layout margins |
| 30 | 1867 | 0 | 47 | 0 | 46.9 / 488.0 | clean; FIGURE 3 page |
| 31 | 3064 | 0 | 12 | 28 | 36.2 / 750.1 | minimal band |
| 32 | 3759 | 0 | 1 | 105 | 29.4 / 761.3 | BOTTOM BAND: 16 words below y=756 |
| 33 | 2589 | 0 | 2 | 60 | 29.4 / 587.3 | layout margins |
| 34 | 2790 | 0 | 99 | 16 | 30.2 / 738.8 | T-08 table rules |
| 35 | 3205 | 0 | 8 | 73 | 29.4 / 761.3 | BOTTOM BAND: 18 words below y=756 |
| 36 | 1021 | 0 | 1 | 29 | 29.4 / 231.1 | layout margins |
| 37 | 3396 | 0 | 80 | 10 | 30.2 / 748.3 | gap table A, part 1 of 2 |
| 38 | 2371 | 0 | 79 | 6 | 35.3 / 562.6 | gap table A, part 2 + table at line 842 |
| 39 | 2190 | 0 | 49 | 8 | 30.2 / 507.6 | table at line 850 |
| 40 | 3208 | 0 | 66 | 32 | 30.2 / 738.5 | table at line 858 |

Page count: 40. Every page contains extractable text (1,021 to 4,095 chars). No raster images anywhere. No word crosses outside the page rectangle on any page (checked min/max word coordinates per page), so the PDF itself shows NO hard clipping.

## 5. HTML structure to PDF page mapping (Step 4)

10 `<table>` elements and 3 `<svg>` elements located by grep in the candidate (878 lines total). Mapping method: distinct caption text, header word sequences, and SVG-internal `<text>` label strings were searched in the PDF's per-page extracted text. This is a VERIFIED mapping by unique-string match, not a line-position estimate. The line-fraction estimate (line/878 x 40 pages) was computed as a cross-check and agrees with every verified hit; no mapping below relies on the estimate.

| HTML element | HTML lines | PDF page(s) | Mapping basis | Status |
|---|---|---|---|---|
| Table T-01 | 64 to 83 | 2 | caption "Table T-01..." + header "Event Function" | VERIFIED |
| SVG Figure H20.1 | 138 to 231 | 6 | internal labels "Three campaigns, three added instruments" + figcaption | VERIFIED |
| Table T-02 | 265 to 278 | 9 | caption "Table T-02..." + header "Function Date Object" | VERIFIED |
| Table T-03 | 300 to 308 | 11 | caption "Table T-03..." + header "Body Date What it actually decided" | VERIFIED |
| SVG Figure H20.2 | 417 to 503 | 20 | internal label "Five waves, five typed exits" + figcaption | VERIFIED |
| Table T-04 | 520 to 529 | 22 | caption "Table T-04. The Award and the Pact by the numbers" + cells "Depressed class electorates" | VERIFIED |
| Table T-05 | 541 to 549 | 23 | caption "Table T-05..." + header "Provision Status The machinery behind it" | VERIFIED |
| SVG Figure H20.3 | 639 to 754 | 30 | internal label "The national record and the Madhya Pradesh record, 1915 to 1942" + figcaption | VERIFIED |
| Table T-08 | 802 to 816 | 34 | caption "Table T-08..." + header "Phase Dates and their functions" | VERIFIED |
| Gap table A (no caption) | 830 to 840 | 37 AND 38 | header "Why it did not survive checking" occurs once on p37 and once on p38 | VERIFIED, SPLIT |
| Gap table B (no caption) | 842 to 847 | 38 | header sequence "Row What is claimed Status The source that would settle it" | VERIFIED |
| Gap table C (no caption) | 850 to 856 | 39 | header "Why it is refuted" | VERIFIED |
| Gap table D (no caption) | 858 to 867 | 40 | header "Row What was printed What remains open" | VERIFIED |

All three SVG figures render as vector paths plus selectable text on clean pages (6, 20, 30) with zero band words and full figures contained well inside the page.

## 6. Defects found (concrete, page-level)

Severity counts: 1 medium, 3 low, 2 informational. No hard clipping detected in the PDF.

1. MEDIUM, pages 37 to 38: Gap register table A (HTML lines 830 to 840, 7 data rows) is SPLIT across a page boundary despite `table { break-inside: avoid }`. Evidence: its header "Row / What is claimed / Why it did not survive checking / The source that would settle it" is extracted once on page 37 and once on page 38, so Chrome broke the table and repeated the header row. Rows continue across the break; no row content was lost (all row ids traceable), but the split violates the author's own pagination intent.
2. LOW, page 32: 16 words sit below the 756 pt line (last text bottom 761.3 pt, only 30.7 pt / 0.43 in from the paper edge). Inside the PDF this is not clipped, but it falls inside the 0.5 in unprintable band of many desktop printers, so bottom glyph descenders on that page may trim in physical output.
3. LOW, page 35: same signal, 18 words below the 756 pt line (last text bottom 761.3 pt). Same physical-printer trim risk.
4. LOW, systemic (all 40 pages): the print layout's side margins are 27.8 pt (0.386 in) left and right (content spans x 27.8 to 584.3 of 612), because the print CSS sets `.container { max-width: none; padding: 0 }` and Chrome's default print margin applies. Text is symmetric and not clipped, but 0.386 in is below the common 0.5 in trim-safe recommendation for perfect-bound or trimmed print.
5. INFO, pages 37 to 40: row ids in the first column of the gap tables (example: "H20-M-019") soft-wrap into three stacked fragments ("H20-", "M-", "019") because the column is narrow. Verified at word-geometry level: every fragment is present at x 35.2 on the same row band, so this is cosmetic wrapping, NOT content loss or clipping.
6. INFO, prose flow: 8 mid-sentence page breaks detected by tail/head continuity heuristic (2 to 3, 3 to 4, 8 to 9, 9 to 10, 14 to 15, 15 to 16, 17 to 18, 23 to 24). These are normal justified-text pagination with no orphaned headings observed at those breaks.

## 7. Repaired-page retests

NONE. Per instructions the candidate HTML was not modified and no repairs were attempted, so there are no retest rows in this report.

## 8. NOT_RUN / not verified

- Edge retry print: NOT_RUN (skipped by design: Chrome exited 0 and produced the artifact on the first attempt).
- `pdftotext`, `pdfinfo`, `pdfimages` based inspection: NOT_RUN (binaries not installed on PATH; PyMuPDF was used instead, and its own `pdfinfo`-class metadata came from the real page geometry it reported).
- `python3` alias inspection: NOT_RUN via that binary (it is the broken Microsoft Store alias, exit 3); Anaconda `python` succeeded instead.
- Physical printer sheet output: NOT_RUN (no printer hardware; "print" here means the real PDF export plus programmatic page inspection).
- Human visual page review / raster diffing: NOT_RUN (inspection is text-geometry and vector-object extraction only; conclusions about clipping rest on word bounding boxes staying inside the page rectangle, not on eyeballed renders).
- Pass/fail verdict on the print surface: DELIBERATELY NOT ISSUED. This report gives counts and concrete defects only.

## 9. Files created by this worker (all inside the output dir)

- `PRINT-PAGE-INSPECTION.md` (this file)
- `h20-print.pdf` (export artifact, 552,870 bytes)
- `chrome-print-stdout.txt` (0 bytes)
- `chrome-print-stderr.txt` (441 bytes)
- `inspect_pdf.py` (inspection script)
- `inspection.json` (machine-readable page metrics and continuity findings)

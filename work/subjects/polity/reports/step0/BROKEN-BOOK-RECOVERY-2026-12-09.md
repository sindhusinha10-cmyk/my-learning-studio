# Broken book recovery check: polity book 1307f2201fea6637d62961de

Date: 2026-12-09. Research and measurement only. Read-only except this file.

## Answer

No route available on this machine today recovers readable Hindi from this book without installing new software. The book must be excluded or re-sourced.

## 1. Source PDF

Found, exactly one copy:

- Path: `C:\Users\AkshatSinha\Documents\avd\mppsc avd\polity\resource\JN Pandey - constitution (JN Pandey) (Z-Library).pdf`
- Size: 4462951 bytes
- sha256: `25d86f1f3c7f9723771fbe396cab1682506bbadf2281226ec2861cd1995c95d1`

All 234 PDFs in the workspace were hashed; only this file matches. The path and byte size come from `mppsc new nov/runtime/step0/catalog.json` (its `missing` flag is meaningless: 228 of 230 entries carry it while the files exist). `mppsc new nov/runtime/step0/runs/1307f2201fea6637d62961de` is empty. `runtime/step2/books/1307f2201fea6637d62961de/state.json` records no source path, edition or hash. `work/subjects/polity/books/1307f2201fea6637d62961de/step0_meta.json` records the markdown hash `2850cf0b...`, not a PDF hash. No ledger records a PDF hash.

## 2. Structure

550 pages, not encrypted, Producer `www.ilovepdf.com`, ModDate 2020-06-29. Document root is stripped to `/Type` and `/Pages`: no `/Outlines`, `/StructTreeRoot`, `/Metadata`, `/Names`, `/Lang`, so no bookmark text to recover headings from.

Pages carry real embedded text, they are not scans: 67 image XObjects on 7 of 550 pages; the other 543 pages have none.

12 distinct fonts. Body fonts are Type1/CFF subsets `CJBJNI+XpressChanak`, `CJBJNJ+XpressChanakBold`, `CJBJOJ+XpressChanakItalic`, plus Palatino-Roman, Times-Roman, Times-Italic, Times-Bold and four small TrueType subsets.

Every font that has a ToUnicode CMap has zero targets in U+0900 to U+097F (63, 62, 54, 4, 12, 1, 1 targets). The XpressChanak CMap maps codes 0x02 to 0x0A onto U+2211, U+221E, U+F8FF, U+03C0, U+25CA, U+2248, U+0394, U+221A, U+220F, and the FontDescriptor `/CharSet` lists only Adobe Latin and symbol glyph names. Glyph names and CMap were rewritten together, so the code-to-Devanagari mapping is destroyed at both layers. The outlines are still Devanagari; nothing in the file names them.

## 3. Extraction routes and Devanagari counts

Sample pages 0, 2, 10, 25, 50, 100, 200, 300, 400, 486, 549:

| Route | Characters | Devanagari |
| --- | --- | --- |
| pypdf 6.1.1 | 20472 | 0 |
| pdfminer.six 20260107 | 22799 | 0 |
| pdfplumber 0.11.11 | 20718 | 0 |
| pdfminer.six, all ToUnicode removed, `/Differences` plus Adobe Glyph List fallback | 22799 | 0 |

The fourth route returned the same length as the ToUnicode route, which shows the CMap is only a mirror of the glyph names and carries no extra information.

Full document, pypdf, all 550 pages: 1097086 characters, 0 Devanagari, 0 pages with Devanagari, 4 empty pages.

## 4. Feasibility

Nothing installed here can decode this. The only remaining routes need new software, which requires Owner approval:

- An OCR engine (tesseract binary plus a Devanagari traineddata, or easyocr) to read the rendered glyph outlines.
- PyMuPDF (`fitz`), to test whether its font handling reaches a different mapping; unlikely, since the glyph names themselves are wrong.
- The original XpressChanak font, which would let the preserved `/Widths` array be matched back to glyphs.

## 5. Five worst other books at junk rate 0.3 percent or above

From `work/state/book_text_audit.json`, excluding this book. My junk counts match the audit exactly. All junk is U+F0B7, a Symbol-font bullet, and it sits entirely in body lines. None of the five threatens the tree.

| Book id | Subject | Audit junk pct | Junk chars | Junk in heading lines | Heading lines |
| --- | --- | --- | --- | --- | --- |
| 2855738033c454c9a7d95851 | economy | 1.034 | 107 | 0 | 15 |
| 3ec62f742ee8b0830e682a86 | economy | 0.749 | 172 | 0 | 31 |
| 7dbfe5c6fb01acaeb0ee1f81 | economy | 0.749 | 172 | 0 | 31 |
| 1c532ba42e484d1ec8c57813 | economy | 0.716 | 178 | 0 | 25 |
| bd05aaffdd5972a1d34daaab | economy | 0.708 | 78 | 0 | 18 |

## Where the 86 mojibake headings live

`mppsc new nov/book_md/1307f2201fea6637d62961de.md` has 551 markdown heading lines and none of them contains junk. The 86 mojibake tree headings are in `work/subjects/polity/step1/skeleton.json`, which holds exactly 86 junk strings.

## Not run and not determined

- No OCR was run: there is no `tesseract` binary on PATH, and `easyocr` and `fitz` are not importable.
- No software was installed and no network call was made.
- The cp10000 / mac_roman / cp1252 / latin-1 / cp437 / cp866 re-decode was not repeated; it was already ruled out by the requesting agent.
- Not determined: whether a pre-2020 copy of this PDF exists outside this workspace, and what the original XpressChanak encoding was.
- A scan of every page object for Devanagari found 17 apparent hits; all are byte-alignment artifacts of decoding binary content streams as UTF-16BE (for example the bytes `6a 0a` reading as U+0955). The same streams decoded as UTF-8 contain zero Devanagari.

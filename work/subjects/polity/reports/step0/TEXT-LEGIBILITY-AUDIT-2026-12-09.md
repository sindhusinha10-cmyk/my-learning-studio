# Text legibility audit of the extracted books, 2026-12-09

Requested by the Owner after a screenshot of `http://127.0.0.1:8089/#/step1?subject=polity` showed
unreadable headings such as `¬⁄U ÷Ê⁄UÃ ∑§Ê ŸÊªÁ⁄U∑§ ‚◊¤ÊÊ ¡Ê∞ªÊ`, each with a green Pass badge.
Every number below was measured on this host on 2026-12-09 by the agent recording it. Nothing here
is a claim about scholarly quality; it is a claim about bytes.

## What the corruption is not

- Not a browser or page encoding problem. `GET /api/step1/state?subject=polity` returns
  `Content-Type: application/json; charset=utf-8`, 2,419,505 bytes, and the first nodes come back as
  clean English: "Historical Background and Making of the Constitution", "Preamble", "Salient Features
  of the Constitution", "Fundamental Rights". The UI chrome renders correctly on the same page.
- Not a fixable mis-decode. Round-tripping a garbled heading through `cp10000`, `mac_roman`, `cp1252`,
  `latin-1`, `cp437` and `cp866` and re-reading as UTF-8 produced no Devanagari in any case. The
  garbage is already in the extracted text.
- The signature is real though: codepoints `U+F8FF` (Apple logo, private use), `U+2211`, `U+25CA`,
  `U+2044`, `U+2DC`, `U+201A`, `U+0152`, `U+0178`, `U+0192`, `U+02C7`. `U+F8FF` exists only in the Mac
  Roman family, which says the text layer of that PDF was mapped through a broken or absent ToUnicode
  CMap during extraction, on a Hindi book.

## Measured, per artifact

| artifact | measure | value |
| --- | --- | --- |
| `runtime/step1/polity/skeleton.json` | nodes | 4030 |
| | headings failing the legibility test | 86 |
| | of those, status `COVERED` | 86 (100 percent) |
| `runtime/step1/modern-history/skeleton.json` | nodes | 2253 |
| | headings failing the legibility test | 0 |
| `runtime/step1/economy/skeleton.json` | nodes | 1526 |
| | headings failing the legibility test | 0 |
| `runtime/step1/polity/coverage.json` | units | 112 |
| | units `COVERED` in the live artifact | 108 |
| `runtime/step1/modern-history/coverage.json` | units, covered | 128, 93 |
| `runtime/step1/economy/coverage.json` | units, covered | 127, 92 |

## Measured, per book

Scanned all 226 files in `book_md/`, the corpus the locator reads body headings from, plus the 171
smaller `runtime/step2/books/<id>/book.md` files.

| book | bytes | latin letters | Devanagari letters | junk glyphs | junk rate |
| --- | --- | --- | --- | --- | --- |
| `book_md/1307f2201fea6637d62961de.md` | 1105940 | 89847 | 0 | 193520 | 17.498 percent |

That one book is the source of the 86 garbled polity headings. A Hindi book extracted into 193,520
junk characters and zero real Devanagari is not a book the pipeline can teach from, and it currently
contributes 86 Pass badges.

- 36 of 226 books carry a junk rate of 0.3 percent or higher. Next worst after the Hindi book are
  `2855738033c454c9a7` at 1.034 percent, `7dbfe5c6fb01acaeb0` and `3ec62f742ee8b0830e` at 0.749 percent,
  `1c532ba42e484d1ec8` at 0.716 percent. Most of these are small files where a few decorative glyphs
  dominate the rate, so they need triage, not the same verdict as the Hindi book.
- 52 of 226 books contain more than 500 genuine Devanagari characters. Correct Hindi extraction is
  therefore achievable in this repository; the broken book is a per-PDF text-layer failure, not a
  global encoding setting.

## Detector used

A heading fails the test when it contains two or more characters that are either in the junk set above
, in the Unicode private use area `U+E000` to `U+F8FF`, or `U+FFFD`. A book's junk rate is junk
characters divided by total characters. Machine-readable per-book output:
`work/state/book_text_audit.json`, 226 entries with file, junk percentage, latin, Devanagari, junk
count and bytes.

## Limits of this audit, stated plainly

- The threshold is a heuristic. It catches broken text layers and decorative glyphs; it does not
  prove a heading is meaningful, and it can pass a heading that is real but useless, such as "0" or
  "1. Introduction".
- I attributed the Hindi book to polity through the 86 headings. I did not finish mapping the other
  35 flagged books to a subject: my first attempt compared a path-prefixed key against a bare book id
  and matched nothing, and I did not re-run it. Do not read "0 garbled headings" for modern-history
  and economy as "those books are clean"; it means no heading in their skeleton tripped the detector.
- The live `coverage.json` for polity still reports 108 of 112 units covered. freebuff's committed
  measurement in `dd4b29ae` reports 55 of 112 with the part rule on. So the screen the Owner is
  looking at is not the newest run. That is a separate defect from the corruption and is recorded
  here so nobody quotes 108 as current.

## Why no existing check caught this

The checks that run today count things: dash scan (`tools/nodash.py`), link audit, row and node
totals, the C1 checklist, `G-COV-1` against a 90 percent floor, and `step1/validator_guard.py` story
gates. None of them asserts that a heading is readable text in a script the reader can read. A
garbage heading is a non-empty string, so it satisfies every structural test on offer and then earns
coverage from a title match. This is the missing gate, and it must fail closed: a heading that does
not pass legibility cannot be credited, cannot be badged Pass, and cannot be silent.

## Correction and deeper finding, same day, after the recovery probe

The audit above called the broken book a Hindi book. That was wrong, and the correction matters because
it changes what a fix looks like.

- The source is `polity/resource/JN Pandey - constitution (JN Pandey) (Z-Library).pdf`, 4462951 bytes,
  sha256 `25d86f1f3c7f9723771fbe396cab1682506bbadf2281226ec2861cd1995c95d1`, 550 pages, not encrypted,
  Producer `www.ilovepdf.com`, ModDate 2020-06-29. It is an English polity book. Its text layer was
  destroyed by a PDF re-encode, not by a missing Hindi font.
- The fonts are Type1 or CFF subsets of XpressChanak. Every ToUnicode CMap has zero targets in the
  Devanagari range and the CharSet lists only Adobe Latin and symbol glyph names. The glyph names and
  the CMap were rewritten together, so the mapping is gone at both layers.
- Measured on eleven sampled pages plus the whole document: pypdf 20472 characters with 0 Devanagari,
  pdfminer.six 22799 with 0, pdfplumber 20718 with 0, pdfminer.six with ToUnicode removed and Adobe
  Glyph List fallback 22799 with 0. Whole document through pypdf: 1097086 characters, 0 Devanagari,
  0 pages carrying any. No route available on this machine recovers the text.
- The only remaining routes need the Owner's approval to install software: an OCR engine with trained
  data, PyMuPDF, or the original XpressChanak font to match the preserved Widths. A cleaner copy of the
  same book would also solve it and needs no install.
- Deeper defect, and the reason quarantine alone is not the fix: the 86 garbled titles are not in the
  markdown as headings. That book has 551 heading lines and all 551 are clean, because they are the
  extractor's own markers such as `## Page 1`. The garbled strings appear in the markdown body, and
  the skeleton builder promoted body lines to headings for a book that has no real heading structure.
  So the pipeline is inventing headings out of unreadable body text, and crediting them.

## The other flagged books are not a tree problem

Sampled the five worst remaining books, all in economy: `2855738033c454c9a7d95851` with 107 junk
characters, `3ec62f742ee8b0830e682a86` and `7dbfe5c6fb01acaeb0ee1f81` with 172 each,
`1c532ba42e484d1ec8c57813` with 178, `bd05aaffdd5972a1d34daaab` with 78. Their junk is `U+F0B7`, a
single symbol codepoint, and it sits entirely in body lines with zero occurrences in headings. The
tree is unaffected. Full probe report: `work/subjects/polity/reports/step0/BROKEN-BOOK-RECOVERY-2026-12-09.md`.

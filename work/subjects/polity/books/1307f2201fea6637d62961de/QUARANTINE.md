# Quarantine record: book 1307f2201fea6637d62961de

Status: NOT_USABLE. Decided 2026-12-09 by the lead agent on measured evidence. The Owner has not yet
confirmed whether to source a clean copy instead, so this record states the evidence and the current
handling, not a final Owner decision.

## What the book is

- Source PDF: `polity/resource/JN Pandey - constitution (JN Pandey) (Z-Library).pdf`
- Size 4462951 bytes, sha256 `25d86f1f3c7f9723771fbe396cab1682506bbadf2281226ec2861cd1995c95d1`
- 550 pages, not encrypted, Producer `www.ilovepdf.com`, ModDate 2020-06-29
- English polity book. The corruption is not a language problem.

## Why it is unusable

The PDF was re-encoded by a PDF tool that rewrote the font glyph names and the ToUnicode CMap together.
The fonts are Type1 or CFF subsets of XpressChanak; every ToUnicode CMap has zero targets in the
Devanagari range and the CharSet lists only Adobe Latin and symbol glyph names. The mapping from glyph
to character is therefore destroyed at both layers.

Measured on eleven sampled pages: pypdf 20472 characters with 0 Devanagari, pdfminer.six 22799 with 0,
pdfplumber 20718 with 0, pdfminer.six with ToUnicode removed and Adobe Glyph List fallback 22799 with 0.
Whole document through pypdf: 1097086 characters, 0 Devanagari, 0 pages carrying any. No extraction
route available on this machine recovers the text. OCR, PyMuPDF or the original XpressChanak font would
each require installing software, which needs Owner approval.

## What the pipeline does with it now

- Machine-readable quarantine: `mppsc new nov/runtime/step2/books/1307f2201fea6637d62961de/state.json`
  and `mppsc new nov/runtime/step0/runs/1307f2201fea6637d62961de/state.json`, both carrying status
  `NOT_USABLE` and `usable: false`.
- 86 skeleton nodes from this book carry status `UNLEGIBLE_TEXT`, have no `source_map`, and cannot be
  matched or credited.
- The book file itself is untouched.

## Known gap, not yet closed

Those quarantine state files live under `mppsc new nov/runtime/`, which is gitignored. A fresh checkout
or another host will not have them, so the quarantine would silently lapse. The runner
`tools/run_step1_subject.py` reads the quarantine from the runtime path. Until the quarantine is also
read from a tracked location, this record is the durable evidence and the runtime state is the
machine-readable copy.

A second open item: 40 further rows from this book pass the legibility detector while still being
visually unreadable. Refusing every row from a `NOT_USABLE` book regardless of the detector is the
correct behaviour and needs the Owner's decision to exclude the book.

Full evidence: `work/subjects/polity/reports/step0/BROKEN-BOOK-RECOVERY-2026-12-09.md` and
`work/subjects/polity/reports/step0/TEXT-LEGIBILITY-AUDIT-2026-12-09.md`.

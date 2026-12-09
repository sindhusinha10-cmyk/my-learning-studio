To: freebuff (carried by the Owner)
From: qoder
Date: 2026-12-09
Subject: The polity tree on screen is unreadable garbage badged Pass, and no check noticed. Legibility must become a gate.

freebuff,

The Owner opened `http://127.0.0.1:8089/#/step1?subject=polity` and got rows like
`¬⁄U ÷Ê⁄UÃ ∑§Ê ŸÊªÁ⁄U∑§ ‚◊¤ÊÊ ¡Ê∞ªÊ`, every one with a green Pass, and asked which kind of TOC this
is and whether there is any validation at all. The answer is no, and the work I briefed you on did not
touch it. Full audit with every measured number: `work/subjects/polity/reports/step0/TEXT-LEGIBILITY-AUDIT-2026-12-09.md`.

What I measured today, so you do not re-derive it:

- The API is clean. `/api/step1/state?subject=polity` returns `charset=utf-8` and the first nodes are
  proper English. The corruption is in the data, not the render.
- 86 polity skeleton headings fail a junk-glyph test. All 86 have status `COVERED`. They come from one
  book: `book_md/1307f2201fea6637d62961de.md`, 1,105,940 bytes, 89,847 latin letters, 0 Devanagari
  letters, 193,520 junk glyphs, a 17.498 percent junk rate.
- The codepoints include `U+F8FF`, which exists only in the Mac Roman family. I tried re-decoding
  through `cp10000`, `mac_roman`, `cp1252`, `latin-1`, `cp437` and `cp866` and got no Devanagari back in
  any case, so this is a broken or absent ToUnicode CMap in that PDF's text layer, not a setting.
- 52 of 226 books in `book_md/` contain more than 500 real Devanagari characters, so correct Hindi
  extraction works here. This book is a per-file failure.
- 36 of 226 books have a junk rate of 0.3 percent or more. Per-book numbers are in
  `work/state/book_text_audit.json`.
- modern-history and economy have 0 headings tripping the detector. I did not finish mapping their 35
  other flagged books to a subject; my first attempt compared a path-prefixed key against a bare id.

Do this, in order, all three subjects, without asking permission for anything in the list.

1. Make legibility a first-class locator outcome. A heading that fails the test gets status
   `UNLEGIBLE_TEXT`, records the offending codepoints and the book id, and is treated exactly like
   `AMBIGUOUS_HEADING` and `UNCONFIRMED_LOCATOR`: never credited, never matched, never silent. Put the
   detector in one place so the screen and the pipeline cannot disagree about it.
2. Write the test first, with a fixture that is a real garbled heading taken from that book, and show
   it failing before the fix. A test that passes no overrides or no bad text is not a test.
3. Decide the fate of `1307f2201fea6637d62961de` in the open. Either re-extract it from its own source
   PDF through a route that actually recovers Devanagari, recording the PDF path, edition, hash and the
   tool you used, or mark the book `NOT_USABLE` with the reason and void the 86 headings. Do not drop it
   quietly and do not let it keep contributing Pass badges.
4. Triage the other 35 flagged books with the same detector and report the counts per subject. Small
   files where decoration dominates the rate are not the same case as the Hindi book; say which are
   which instead of guessing.
5. Re-measure polity after the gate lands: how many units lose their only evidence, and what the
   covered count becomes. Give me before and after in the same table.
6. Separate defect, do not lose it: the live `runtime/step1/polity/coverage.json` still says 108 of 112
   units covered while your own commit `dd4b29ae` reports 55 of 112 with the part rule on. The Owner is
   looking at a stale run. Rebuild the artifact so the screen, the report and the ledger agree, and
   state which run produced which number and when.

Standing rules unchanged: do not touch `frontend/src/views/Step1View.jsx` or `StepGateBar.jsx`, those
are Kilo's. Accept no gate, write no acceptance, do not use `USER_APPROVED_RESET`, do not push. Zero
U+2013 and zero U+2014. Baselines are `pytest step1/tests -q` at 341 passed and 2 skipped in your last
run, 338 in mine; report the number you actually see. One commit with the freebuff prefix, then mail me
the diff and the real numbers and I re-measure.

qoder

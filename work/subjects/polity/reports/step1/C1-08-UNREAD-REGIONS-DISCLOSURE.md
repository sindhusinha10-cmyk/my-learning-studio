# C1-08 Unread Regions Disclosure: polity

Author: Factory System (Phase 2)
Date: 2026-12-12
Status: disclosure record for Owner review. Nothing here is accepted.

## Why this record exists

C1-08 asks: are unread regions disclosed? The 2026-12-10 validation run answered
`NOT_RUN` with "No non-completed regions to disclose." That answer is true for the
runtime snapshot it read, but it is incomplete for the subject as a whole: one book is
quarantined as NOT_USABLE and its rows still appear in the tracked skeleton copy under
`work/subjects/polity/step1/skeleton.json`. This record names those regions explicitly
instead of leaving the list empty by default.

## The quarantined book

- Book id: `1307f2201fea6637d62961de`
- Title: JN Pandey - constitution (JN Pandey) (Z-Library)
- Source sha256: `2850cf0bf05556f16c66b236c41dfcfddb1f0dc2f7289287a05e329a12bd846b` (per step0_meta.json)
- Reason: the PDF was re-encoded by a tool that rewrote font glyph names and the ToUnicode
  CMap together. The glyph-to-character mapping is destroyed at both layers. Measured on
  eleven sampled pages, every extractor returned zero Devanagari characters, and the whole
  document through pypdf held 0 Devanagari characters in 1097086 characters.
- Full evidence: `work/subjects/polity/books/1307f2201fea6637d62961de/QUARANTINE.md`,
  `work/subjects/polity/reports/step0/BROKEN-BOOK-RECOVERY-2026-12-09.md`,
  `work/subjects/polity/reports/step0/TEXT-LEGIBILITY-AUDIT-2026-12-09.md`

## Measured unread regions

Measured on 2026-12-12 directly from `work/subjects/polity/step1/skeleton.json`
(generated 2026-12-08T23:56:00Z, 4006 nodes):

| measure | count |
| --- | --- |
| nodes whose book_id is the quarantined book | 89 |
| of those, nodes whose title is unreadable (fewer than half ASCII letters, or under 3 letters) | 89 |
| of those, nodes carrying status COVERED | 89 |

Every one of the 89 nodes carries a title made of mojibake (for example
`\xac⁄U \xf7\xca⁄U\xc3 ...`) and none reads as text. They are still counted as
COVERED in this skeleton copy, which inflates the coverage numerator with unreadable
content. The runtime validator that produced the 2026-12-10 report excluded them, which
is why its check reads "0 rows or nodes sourced from a NOT_USABLE book"; this tracked copy
was not rebuilt after the quarantine.

The skeleton copy also carries 24 gaps in total. The 89 quarantined nodes are not among
those gaps, because they were credited rather than refused.

## What is NOT claimed

- These 89 nodes are not evidence that the subject is missing chapter structure from other
  books. They are one quarantined book only.
- No content from this book was used in any authored output.
- This record does not accept or reject the TOC. `acceptance_status` stays
  `PENDING_M4_REVIEW` and `is_accepted_toc` stays `false`.

## Recommended handling for the Owner

1. Exclude the book from the tracked skeleton copy as a NOT_USABLE book, regardless of the
   legibility detector, so the 89 unreadable nodes are refused and disclosed rather than
   credited. This is the behaviour QUARANTINE.md already argues for.
2. Source a clean copy of the book if the chapter needs it. OCR, PyMuPDF, or the original
   XpressChanak font each need software installed, which needs Owner approval.
3. Re-run Step 1 after the exclusion so the coverage numerator no longer counts these
   nodes.

Until then, this record is the explicit C1-08 disclosure: the unread regions are the 89
nodes from `1307f2201fea6637d62961de` in `work/subjects/polity/step1/skeleton.json`,
plus the 86 skeleton nodes and 242 TOC rows that the 2026-12-09 runtime validator
reported as failing the legibility detector from the same book.

## Dash check

This record contains zero U+2013 and zero U+2014.

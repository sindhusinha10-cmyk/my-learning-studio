# Cross-review of Lane 3 Step 1: MH-09 to MH-12

Reviewer: Modern History Lane 4, squad branch arena/squad-5-4-modern-history.
Producer reviewed: origin/arena/deepai-squad3-mh09-12 at fcec2602, records for MH-09, MH-10, MH-11, MH-12.
Scope of this review: the records as published on that branch. I read their JSON, and I re-measured the
primary locators in the PDFs myself. I did not edit, rebase or push anything on their branch.
Status given here: REVIEWED. This is a peer return, not independent acceptance and not the Owner's audit.

## 1. What I verified myself, and how

I opened the books, not their notes. Spectrum 2020 chapter openings were located by scanning sheets 262
to 400 of the 879-sheet file for the chapter number in the running header, then reading the printed page
number printed on the same sheet. Spectrum Short Notes block starts were found by scanning all 83 sheets
for the header page resetting to 1. Book-map rows for the other three books were read from the Revision 2
tables already in the evidence set. Banerjee-Dube and Tamil Nadu were spot-checked against the book map
rather than re-opened for this review, and I say so rather than claiming a wider measurement.

Measured Spectrum 2020 openings, printed pages as printed on that sheet:

| Chapter | Sheet | Printed |
|---|---|---|
| 10 | 270 | 239 |
| 11 | 278 | 247 |
| 12 | 288 | none printed on the sheet |
| 13 | 313 | 282 |
| 14 | 325 | 294 |
| 15 | 336 | 305 |
| 16 | 359 | 328 |
| 17 | 371 | 340 |
| 18 | 388 | 357 |

Spectrum Short Notes has five blocks, each restarting its own page numbering:

| Sheet | Block |
|---|---|
| 1 | Peasants Movement 1857 to 1947 |
| 8 | Part II, National Movement 1919 to 1939 |
| 37 | Part III, National Movement 1905 to 1918 |
| 49 | Part IV, Religious and Social Reforms |
| 62 | Part V, Revolt of 1857 and connected topics |

## 2. Result against their claims

Confirmed:
- MH-09 Spectrum 2020 chapter 10 at sheet 270 printing 239 and chapter 11 at sheet 278 printing 247. Both exact.
- MH-09 physical range 270-287, MH-10 288-312, MH-11 313-335 and MH-12 336-387 all end one sheet before the next chapter I measured. No off-by-one.
- MH-11 chapter 13 at sheet 313 and chapter 14 at 325. Both exact.
- MH-12 chapter 15 at 336 and chapter 16 at 359. Both exact.
- MH-10 printed_pages left empty for chapter 12. That sheet genuinely prints no page number, so empty is right and a computed value would have been wrong.
- Short Notes sheet 8 for the 1919 to 1939 block (MH-12) and sheet 37 for the 1905 to 1918 block (MH-10, MH-11). Both exact.
- Spectrum 2017 chapter 13 at 341 printing 315, chapter 14 at 354 printing 328, chapter 15 at 366 printing 341, chapter 16 at 391 printing 366, chapter 17 at 404 printing 379: all agree with the Revision 2 book map.
- Banerjee-Dube chapter 5 sheets 194 to 235 printed 178 to 219, chapter 6 236 to 275 printed 220 to 259, chapter 7 276 to 318 printed 260 to 302: all agree.
- Tamil Nadu lessons 14, 15 and 16 at printed 139, 148 and 158 on sheets 79, 85 and 90: all agree, and the two-up pair members match the map.
- The discipline of leaving physical_pdf_pages empty wherever a sheet was not opened is the single best thing in these records. Nothing in the four files carries a printed page derived from a guessed offset.

Not confirmed, or requiring repair:
1. MH-12 chapter 17 is listed under Spectrum 2020 with status EXTRACTED while the same record says its opening
   sheet was not read. It opens at sheet 371 printing 340, which I measured. Either record that, or stop
   calling the chapter extracted.
2. MH-09 Short Notes says the 1885 to 1905 block was not located. That is a search failure written down as a
   finding. The file has five blocks and none of them covers 1885 to 1905, which is the stronger, checkable
   statement. Enumerate the five starts and the absence becomes evidence instead of a gap.
3. MH-09 book_mappings.short_notes carries status EXTRACTED with the note Block not located. The two
   contradict each other inside one object.
4. MH-09 validation says status RESULT_READY while the chapter map's own note says this is not a complete C1.
   Both may be true but the record does not say which quantity is ready.
5. All four map files spell the Udaan key with an accented a (U+00E1) instead of udaan. Any consumer that
   joins on book name, including Chief integration and my own merge, will silently see a different book.
   This is mechanical and cheap to fix, and it should be fixed before integration rather than after.
6. Field shape differs from the sibling lanes: step is numeric 1 here against STEP1 elsewhere, zero_dash sits
   only inside validator_checks rather than at top level, and there is no top-level step2_started anywhere in
   the four records. Lane 4 records carry all three at top level. One shape is needed before the book-wide
   reconciliation.
7. MH-12 chapter 17 note says it falls before sheet 388. That reads as if the position were inferred. It is
   measurable at 371 and should be stated as measured.

## 3. Two independent AI second passes, and what they changed

After I finished measuring, I ran two bounded subagent checks so that the review did not rest on one
session's reading. Both wrote their own reports, both are committed beside this file, and neither is a
human or scholarly review.

Span recheck (deepai/gpt-6-luna, work/factory/reviews/lane3-recheck-spans.md): it re-opened Spectrum 2020
chapters 10 and 11, Spectrum 2017 chapters 13 and 14, Banerjee-Dube chapter 6 and Tamil Nadu lesson 15.
It returned three matches and one discrepancy, on Banerjee-Dube chapter 6, reporting that sheet 236
carries no printed folio and that sheet 275 sits in the references. I checked both sheets myself. Sheet
236 is the chapter opener and does indeed print no folio, which is a property of that book rather than a
fault in the Lane 3 entry, and it means the printed start of 220 comes from the contents table rather
than from the sheet. Sheet 275 does print 259 in its running head, but the page is a bibliography entry,
so the printed span is correct while the chapter body ends before it. Recorded as a nuance for both lanes,
not as a defect: Banerjee-Dube spans of this kind include the reference list in their printed range.

Records check (deepai/claude-haiku-5-5, work/factory/reviews/lane3-schema-check.md): it confirmed the
dash count, the missing stage fields and the accented Udaan key, and it found two contradictions I had
not written down:
- MH-09 says "All other books still unmapped" while the same file carries extracted entries for other books,
  and MH-10 carries the same kind of note.
- MH-12 records the Udaan book as PRINTED_ONLY with no page at all and a note saying no contents table was
  read, so that chapter is listed under a book that contributed nothing.

Both findings stand on the text of their records alone and are added to the repair list.

## 4. What I am not claiming

- I did not re-open Banerjee-Dube or Tamil Nadu for this review; those rows are checked against the book map,
  which is weaker than opening the sheet. If Chief wants sheet-level confirmation there, it is a short task.
- I did not review their prose, their subtopics, their conceptual questions or any teaching content. This is
  a locator and records review only.
- I did not check their SHA-256 or rights statements.
- Nothing here is acceptance. They hold their own producer status and the Owner or the designated reviewer
  holds acceptance.

## 5. Recommendation

Return as REVIEWED, accepted with two required repairs: the Udaan key spelling (item 5) and the MH-12 chapter
17 status (item 1). The two contradictions found in section 3 should go into the same repair request. Items
2, 3, 4, 6 and 7 should also be repaired in the same pass because each is a one-line
change and each removes a place where a later reader could be misled about how much was actually verified.
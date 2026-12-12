# Modern History Step 0: root-cause diagnosis (measured 2026-12-07)

Status: diagnosis only. No fix applied yet. Written so the finding survives a chat reset.

## The question the Owner asked

Why is Step 0 still 'not done' while we are working on Step 1? Nothing we did should reset work, and a new AI must not start from zero.

## Short answer

Step 0 is not done because of two real, named books, not because of lost work. Earlier reports understated this by saying the blocking book had 'no transcript'. That was wrong, and the correction is below.

## What is actually true right now

Measured from mppsc new nov/runtime/step0/book_md_index.json and runtime/step0/runs:

- 26 catalog books map to Modern History.
- 25 of 26 have a book.md on disk.
- 24 of 26 have a passing Step 0 validation record.
- Step 0 verdict is therefore FAILED. It is not a lost-work problem; it is two specific books.

## Blocker 1: c38db46907ebdd9b78be7d9d (Vision_2021_Modern_History)

The transcript DOES exist. It is run directory 44b05656ca68852fa67d9cc5, book.md of 1,000,373 bytes, titled Vision_2021_Modern_History_unlocked.

The saved validation record understates it. That record says blocked_reason NOT_COMPLETED and deterministic.status NO_RUN with the note 'Original PDF is encrypted; output not produced'. The file on disk contradicts that note: the transcript was produced.

The saved index does not list this book at all, so Step 0 cannot see the transcript. The title matcher in book_index_loader._match_book_id does resolve 'Vision_2021_Modern_History_unlocked' to c38db46907ebdd9b78be7d9d correctly when called directly (verified). So the matcher is not the fault. The saved index is simply stale with respect to the repair code.

Resolution (2026-12-12): the encrypted original (d4d12604517e87b077bf3ebe) is quarantined in work/state/book_md_index.json with status QUARANTINED_ENCRYPTED and md_ready false. The AESv2 (R=4, P=-1852) user password could not be opened with an empty password by pypdf, qpdf or pdfinfo, so no in-place decrypt is claimed. The usable source is the already extracted unlocked transcript (44b05656ca68852fa67d9cc5, 245 pages, COMPLETED), which stays in the modern-history set. Nothing was deleted; the Owner may supply an unencrypted copy to lift the quarantine.

## Blocker 2: b20525439a15ce8107181afe (Modern_History_10000_MCQs)

The transcript exists: run directory 358f9779be2cd3358aa64b4f, book.md of 449,100 bytes, plus pages.json (26,720 bytes), 145 PDF sheets.

It is filed under subject 'history', not 'Modern History', so it never appears in the Modern History book set and never receives a Modern History validation record (validation_reports/b20525439a15ce8107181afe.json does not exist).

Its book.md header also says Status: GENERATED_UNREVIEWED, which means the text is extraction evidence and not reviewed content.

## The actual defect in the repair code

File: mppsc new nov/step0/book_index_loader.py, function _apply_runtime_runs.

At the point where a run matches a book that the index already lists, the function does this:

    stale = by_id.get(book_id)
    if stale is not None and str(stale.get('md_path') or '') and Path(str(stale.get('md_path'))).is_file():
        continue

That guard skips the book whenever a valid md_path already exists. It repairs a book that has NO transcript, but it never repairs a book that HAS a transcript filed under the WRONG subject. That is exactly blocker 2.

## Second contributing defect

Catalog entries in runtime/step0/catalog.json carry only id, title, path, relative_path, root, bytes, language and missing. They carry NO subject field.

So the subject of a book discovered from a run directory cannot come from the catalog. It comes from the stale index row, which is absent for a book the index never listed. Every subject correction therefore has to be resolved by the caller that knows the subject, not by the catalog.

## Why 226 run directories still look unresolvable

Run directory names are run ids, never book ids. Any diagnostic that assumes a run directory is named after its book will report zero matches and wrongly conclude '44 linked run directories cannot be resolved'. The truthful number, measured with the real matcher, is 182 resolved and 44 unmatched, and every one of those 44 is a Polity or Constitution title with no Modern History catalog row. That is correct refusal to guess, not a bug.

## What would make Step 0 honest and complete

1. Repair the subject of an already-listed book when a run directory proves a different subject. Do not skip on the md_path guard; only skip when subject and md_path both already agree.
2. Resolve the subject for run-discovered books without a catalog subject field, using the subject of the catalog row plus any explicit subject evidence, never a guess from a path fragment.
3. Re-run Step 0 validation after the repair so both blockers either close with a passing record or stay FAILED with a current reason.
4. Keep generated-at timestamps and hashes in the report so the next session can tell a fresh measurement from a stale one.

## What must NOT happen

- Do not mark Modern_History_10000_MCQs as reviewed or passing while its own header says GENERATED_UNREVIEWED. Either review it or report it as extracted-but-unreviewed.
- Do not relabel Vision_2021_Modern_History as complete while its validation record says NO_RUN. Regenerate the record against the transcript that now exists.
- Do not reset the pipeline state for the subject. Progress recorded for Step 1 stays recorded.

Zero U+2013 and U+2014 in this file.

## Test-suite failures in Step 0 (measured 2026-12-07, two independent runs)

python -m pytest step0 -q from 'mppsc new nov' gives 145 passed, 2 failed, 3 skipped in about 258 seconds. Both failures were reproduced by two separate lanes, so neither is a fluke.

### Failure A: step0/test_server_routes.py::test_step2_ai_place_and_step3_to_step5_routes

An HTTP read timeout on the step2 AI-place route. The server log shows POST /api/step2/ai-place returning 200, then GET /api/step2/proposals returning 200, then the client socket times out. This failure predates today's work and reproduces with the Step 0 report files reverted. It is owned by the step2/server lane, not by Step 0 content.

### Failure B: step0/test_converter_inventory.py::ConverterInventoryTests::test_failure_state_ocr_unavailable

This is a WRONG TEST FIXTURE, not a product bug. Evidence:

- The test builds its scanned page with Image.new('RGB', (100, 100), 'white') and saves it as a PDF. That page is blank white.
- worker._inspect_slice classifies pages at worker.py line 515 to 518. A page with no native text and a near-white render becomes route BLANK_CANDIDATE, not OCR.
- Measured with the real renderer: a blank white page gives nonwhite ratio 0.0 (blank_render True, so BLANK_CANDIDATE). A page with black bars on white gives 0.318697 (blank_render False, so OCR).
- Because the page routes BLANK_CANDIDATE, needs_ocr at worker.py line 1306 is empty, so pick_engine at line 1333 is never called, so the OCR-unavailable error the test expects is never raised. The job correctly completes.

The product behaviour is right. A blank page is not an OCR page. The test needs a fixture with visible marks so the page routes to OCR, then the language check in pick_engine (line 1147 to 1151) will raise and the job will end ERROR.

### Failure was NOT caused by test isolation

Running the test alone still fails (1 failed, 1 error), and running it after a sibling test in the same class also fails. So this is deterministic, not ordering dependent.

## Honest Step 0 verdict as of this measurement

FAILED. Real blockers: c38db46907ebdd9b78be7d9d has no index entry and no current validation record even though its transcript exists at run 44b05656ca68852fa67d9cc5; b20525439a15ce8107181afe has a transcript but is filed under subject 'history' and carries a stale record saying 'No book.md'.

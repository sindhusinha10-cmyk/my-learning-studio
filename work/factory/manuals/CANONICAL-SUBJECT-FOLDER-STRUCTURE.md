# Canonical Subject & Book Folder Structure (Step 0 to Step 5)

Purpose: Eliminate gitignored `runtime/` drift between machines (AVD vs. Chief1) by keeping all canonical per-subject artifacts, transcripts, and per-step reports under one predictable, tracked structure.

Zero U+2013 / U+2014 dashes.

---

## Directory Layout

```text
work/subjects/<subject_slug>/
  books/<book_id>/
    book.md                 # Step 0 transcript (linked from mppsc new nov/book_md/<book_id>.md)
    pages.json              # Step 0 page accounting
    step0_meta.json         # Source SHA-256, status, method (native / OCR / encrypted)
  step1/
    toc.json
    skeleton.json
    coverage.md
    GAPS.md
  step2/
    passages/
    our-data.json
  step3/
    chapters/
    exam_companion/
    svgs/
  step4/
    assembled/
    print_proof.pdf
  reports/
    step0/ ... step5/
      implementation.json
      testing.json
      validation.json
      allure.html
```

## Rules
1. Never store raw copyrighted PDFs or secrets inside `work/subjects/`.
2. Each step's `reports/stepN/` holds the 3 required gate artifacts (`implementation.json`, `testing.json`, `validation.json`) plus `allure.html`.
3. `Step N+1` remains locked for `<subject_slug>` until all 3 reports in `reports/stepN/` pass.

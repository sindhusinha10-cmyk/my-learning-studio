name: step1-toc-coverage
description: Extract table of contents, map chapter coverage, verify no source pages are orphaned

---

## Purpose
Build the authoritative TOC from quarantined OCR and prove every source page maps to exactly one planned section (coverage), or explicitly to "front/back matter" / "dropped" with reason.

## When to Use
- Step 1 pipeline after Step 0 quarantine is signed
- Coverage audit before Step 2 claims start
- Re-running after OCR corrections

## Checklist
- [ ] Parse TOC pages from OCR text (chapter numbers, titles, page numbers)
- [ ] Normalize titles (ASCII only, no en/em dashes)
- [ ] Build page-range map: each section owns [start_page, end_page]
- [ ] Assert ranges are contiguous and non-overlapping
- [ ] Account for every source page: mapped, front matter, back matter, or dropped (with reason)
- [ ] Emit `toc.json` and `coverage-report.json`
- [ ] Gate `step1_accept_toc` stays PENDING_M4_REVIEW until Owner signs

## Anti-Patterns
- Silently dropping pages without a recorded reason
- Overlapping ranges (two sections claim the same page)
- Reordering chapters to "fit" a template
- Accepting TOC without page-level coverage proof
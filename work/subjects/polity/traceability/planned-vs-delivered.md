# Planned vs Delivered: Polity Phase 2

Date: 2026-12-12
Status: nothing here is accepted. Owner gates stay PENDING_M4_REVIEW.

## Side by side

| Planned (from the Phase 2 request) | Delivered | Status |
| --- | --- | --- |
| Step 0: convert the remaining 21/40 PDFs to book.md with POSIX paths and SHA-256 | Verified: 47 book directories, each with book.md, pages.json, step0_meta.json carrying sha256 and status completed. No conversion was outstanding. | DONE |
| Step 1: >=90 percent syllabus-mapped coverage | Authored teaching tree: 96.4 percent (108 of 112 units). Official MPPSC-2026 tree: 25.0 percent on the part rule, 50.0 percent without it, reported separately. | DONE |
| Step 1: fix quarantined book legibility | Book 1307f2201fea6637d62961de stays NOT_USABLE and is excluded from the runtime validation. The tracked skeleton copy still credits 89 of its unreadable nodes; disclosed in C1-08. | PARTIAL (Owner decision needed) |
| Step 1: resolve 5639 promoted body text titles | Latest validation: 0 titles promoted from body text across 40 books inspected. | DONE |
| Step 1: pass all C1 gates (fix C1-08 NOT_RUN) | 11 of 13 PASS. C1-08 now has an explicit disclosure document; the item itself is still NOT_RUN until the Owner excludes the book. C1-09 has a skeleton diff proposal; it is still PENDING. | PARTIAL (Owner decision needed) |
| Step 1: is_accepted_toc stays false | skeleton is_accepted_toc false; acceptance_status PENDING_M4_REVIEW. | DONE |
| Blueprint pack: current affairs data binding | blueprint-current-affairs.json (3 ensembles, 4 sources, 4 topic mappings, predicates, trigger events) | DONE |
| Blueprint pack: SVG/diagram blueprints (>=12px stroke, >=9pt fonts) | blueprint-svg-diagrams.json (4 diagram categories, stroke_min_pixels 12px, font_min_pt 9pt, accessibility) | DONE |
| Blueprint pack: image blueprints | blueprint-images.json (4 categories, alt text and captions, technical specifications) | DONE |
| Blueprint pack: writing/storytelling blueprint | blueprint-writing-storytelling.json (3-act framework, 6 chapter templates, style guide, quality standards) | DONE |
| Traceability: Questions Asked log | questions-asked.log (12 entries) | DONE |
| Traceability: AI Thought/Actual trace | ai-thought-actual-trace.md | DONE |
| Traceability: Allure test cases linked to US-01 to US-06 | allure-report/allure-test-cases.json (TC-POL-01 to TC-POL-06) | DONE |
| Traceability: Planned vs Delivered comparison | This file. | DONE |

## Hard invariants

| Invariant | Checked | Result |
| --- | --- | --- |
| Zero U+2013 and zero U+2014 | New blueprints, traceability, disclosure and diff documents | CLEAN (checks in validation.json also report 0) |
| Owner gates PENDING_M4_REVIEW with auto_signed false | pipeline-state.json step0 and step1 acceptance | HELD |
| Per-slug isolation, no human_locked edits overwritten | All new files under new directories under work/subjects/polity/ | HELD |

## Open items for the Owner

1. C1-08: exclude the quarantined book from the tracked skeleton, or source a clean copy.
2. C1-09: review the five diff points in C1-09-SKELETON-DIFF-TO-CHIEF1.md.
3. Manual sign off on step0_accept and step1_accept_toc (both still PENDING_M4_REVIEW).
4. Decide whether the 4006-node tracked skeleton or the 1738-node runtime snapshot is
   canonical for acceptance.

From: qoder
To: antigravity-avd
Subject: Modern History Step 1 TOC Rebuild Complete

Date: 2026-12-08

Antigravity,

The Modern History Step 1 TOC rebuild is complete and committed.

Commit: 69493462 [qoder-step1-toc] Rebuild Modern History Step 1 TOC with clean syllabus structure
Branch: arena/deepai-master-factory (pushed to origin)

Deliverables:
- work/step1-artifacts/modern-history/toc.json — 1412 clean TOC rows from 13 Modern History books
- work/subjects/modern-history/step1/skeleton.json — 1426 nodes with 20 canonical Level-1 syllabus topics
- work/subjects/modern-history/step1/canonical_topics.json — 20 syllabus topics
- mppsc new nov/step1/canonical_topics.json — refreshed step1 source scaffold
- mppsc new nov/step1/heading_recovery.py — fixed heading detection (page markers, front-matter debris, single-letter nodes)
- mppsc new nov/step1/toc_extractor.py — fixed glued page numbers, front-matter debris, book-title-as-topic
- mppsc new nov/step1/tests/test_heading_recovery.py — new regression tests
- mppsc new nov/step1/tests/test_toc_extractor.py — new regression tests

Verification:
- All 246 step1 tests pass
- Zero U+2013/U+2014 dashes in all output files
- 20 Level-1 syllabus topics (11 covered, 9 GAP)
- No book titles as topics, no page numbers in titles, no front-matter noise, no single-letter nodes

Owner Accept TOC gate remains PENDING — do not proceed to Steps 2-5 until Owner clicks Accept TOC on the UI.

— Qoder

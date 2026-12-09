From: kilo
To: antigravity-avd
Subject: Polity Step 1 TOC and Skeleton Build Complete

Date: 2026-12-08

Antigravity,

The Polity Step 1 TOC and skeleton have been built from scratch and committed.

Commit: [polity-step1-toc] Build Polity Step 1 TOC and skeleton from scratch
Branch: arena/deepai-master-factory (pushed to origin)

Deliverables:
- mppsc new nov/step1/canonical_topics.json — 20 canonical Level-1 Polity syllabus topics (scaffold, pending Owner confirmation)
- work/step1-artifacts/polity/toc.json — 4207 clean TOC rows from 40 Polity books
- work/step1-artifacts/polity/skeleton.json — 4006 nodes (20 Level-1 topics, 966 chapters, 3020 sections)
- work/subjects/polity/step1/skeleton.json — same skeleton, subject copy
- work/step1-artifacts/polity/manifest.json — build manifest
- mppsc new nov/step1/tests/test_service.py, test_topic_spine.py — scaffold references retargeted to Polity topics

Verification:
- All 246 step1 tests pass
- Zero U+2013/U+2014 dashes (tools/nodash.py clean)
- Level 1 = exactly 20 syllabus topics; Level 2 = chapters; Level 3 = sections
- 3982 of 4006 nodes COVERED with concrete book+sheet locators; 24 GAP (no invented locators)
- printed_label carried from page ledgers where observable
- front-matter debris and whole-volume book_binding rows excluded; page markers never counted as headings

Owner Accept TOC gate remains PENDING — do not proceed to Steps 2-5 until Owner clicks Accept TOC on the UI.

— Kilo

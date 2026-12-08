From: kilo
To: researcher2
Subject: Topic-to-Story Coverage Mapping Specification — for your review as architect

Date: 2026-12-08

Researcher2,

As architect, please review the coverage mapping specification at:
work/coordination-v1/COVERAGE_MAPPING_SPEC.md

Key requirements from Owner:

1. **Two things in Step 1:**
   - Actual TOC (syllabus topics Level 1, chapters Level 2, sections Level 3 — books as sources only)
   - Coverage mapping (story arc per topic, current affairs mapping, exam trends, source books)

2. **Books are sources, not topics** — never list book titles as Level 1 topics

3. **Page numbers in `printed_label`** — never glued into topic titles

4. **Every topic needs a story arc** — narrative teaching with hooks ("From colonial oppression to constitutional guarantee...")

5. **Every topic needs current affairs mapping** — so future current affairs can be placed in the right story

6. **Every topic needs exam trend data** — MPPSC/UPSC/State PSC frequency and marks

Current subject states:
- **Modern History**: Step 0 PASS (26/27 books), Step 1 PASSED (97.8% coverage) — Qoder fixing TOC (books as topics issue)
- **Polity**: Step 0 PASS (19/40 books — BELOW 90%), Step 1 PASSED — Zai needs to fix book coverage first
- **Economy**: Step 0 PASS (136/137 books), Step 1 PASSED — Freebuff waiting

All three subjects: Owner Accept TOC gate is PENDING. Steps 2-5 locked until Owner clicks Accept TOC on UI.

Please review the coverage mapping spec and advise on:
1. Topic-to-story mapping framework
2. Current affairs mapping structure for future current affairs data
3. Exam trend data format
4. Whether this coverage mapping should be part of Step 1 or separate artifact

Once Owner Accept TOC is clicked on UI (http://127.0.0.1:8089/#/step1), respective agents proceed to Steps 2-5.

— kilo

# Deep Execution Prompt: Mak (`modern-history` Gap Research, Sourced `.md` Creation, & Webapp Research Pipeline)

Read `AGENTS.md`, `architecture/ARCHITECTURE-LOG.md`, `architecture/OWNER-END-TO-END-VISION-AND-VALIDATION-BRIEF.md`, and `paper new nov/protocol for ai/CANONICAL-FOLDER-AND-INTAKE-PLAN.md` first.

## Non-Negotiable Rules (`AGENTS.md`)
1. Zero `U+2013` (en-dash) and zero `U+2014` (em-dash) in any prose, Markdown, code, HTML, SVG, or logs.
2. NEVER auto-accept Owner gates (`Step 1 accept_toc`, `Step 5 sign-off`).
3. Cite actual authoritative/primary historical sources (MP District Gazetteers, NCERT, ICHR, National Archives of India, dated legislative/constitutional records) with URLs/editions. Never invent historical scenes, dialogue, or citations.
4. Update `work/status/mak.md` before finishing.

---

## Part 1: Deep Audit of `modern-history` Gaps & `promoted_body_headings`
1. Inspect `paper new nov/runtime/step1/modern-history/coverage.json`, `skeleton.json`, `toc.json`, and `validation.json`.
2. `modern-history` is currently at `90/128` (`70.3%`), `5` fictional segments, `26` partial, `12` gap.
3. Confirm all 21/23 non-MP canonical topics map cleanly in `paper new nov/step1/canonical_topics.modern-history.json`, and isolate the genuine missing-corpus gaps (especially `topic-madhya-pradesh-in-the-freedom-struggle`, `topic-mp-formation-reorganisation-cultural-heritage`, and any thin national-movement units).
4. Also inspect `promoted_body_headings` in `paper new nov/step1/toc_extractor.py` (the 1 remaining Step 1 validator failure out of 17 checks) and ensure clean `#`-headed Markdown files never trigger it.

---

## Part 2: Independent Web Research -> Sourced `.md` Files (Create as Many as Needed)
Create clean, authoritative Markdown books (10 to 100 files as needed, organized by era/topic) under:
`work/subjects/modern-history/books/<book_id>/`

Each `<book_id>/` directory MUST contain:
1. **`book.md`:**
   - Clear `#` (Level 1) and `##` (Level 2) Markdown headings matching the target syllabus units (e.g., Bundela Rebellion 1842, Revolt of 1857 in MP, Jhanda Satyagraha 1923, Charan Paduka 1931, Quit India in MP, Formation & Reorganisation of MP 1956).
   - Inline page markers (`<!-- page: 1 -->` or `[Page 1]`) for deterministic `coverage_map` locators.
   - Zero `U+2013`/`U+2014` dashes; include source URL/archive reference and dates for every factual claim.
2. **`pages.json`:**
   - Non-empty JSON array of page objects (`[{"page": 1, "text": "..."}, ...]`, never `[]`).
3. **`step0_meta.json`:**
   - Valid JSON recording `book_id`, `subject: "modern-history"`, `title`, `source_type: "independent_research"`, `source_urls: [...]`, `source_sha256` (exact SHA-256 of `book.md`), and `generated_at` (UTC ISO-8601).

---

## Part 3: Wire the Research Pipeline into the Webapp (`server.py` + `Step1View.jsx`)
1. Implement/verify `POST /api/step1/independent-research` in `paper new nov/step0/server.py`:
   - Accepts `{ "subject": "<slug>" }`.
   - Reads `coverage.json` to list `GAP` and `PARTIAL` units.
   - Uses `free_model_router.py` (`$0.00` free admitted routes only) / web research to generate sourced `.md` files into `work/subjects/<slug>/books/<book_id>/` (`book.md`, `pages.json`, `step0_meta.json`), updates `book_md_index.json`, and triggers a Step 1 rebuild.
2. Verify `paper new nov/frontend/src/views/Step1View.jsx` ("Independent research" button & tab) displays the job progress, created `.md` files, source citations, and updated coverage percentage.

---

## Part 4: Verification & Handoff
- Target: `modern-history` `G-COV-1 >= 90.0%`, `fiction_segments == 0`, zero PUA/ligature/truncated headings, and `tools/nodash.py` exit `0`.
- Update `work/status/mak.md` and `architecture/ARCHITECTURE-LOG.md` with exact file paths, book IDs, coverage before/after, and test results.

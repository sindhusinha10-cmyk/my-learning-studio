# Deep Execution Prompt: Aniket (`economy` Gap Research, Sourced `.md` Creation, & Webapp Research Pipeline)

Read `AGENTS.md`, `architecture/ARCHITECTURE-LOG.md`, `architecture/OWNER-END-TO-END-VISION-AND-VALIDATION-BRIEF.md`, and `paper new nov/protocol for ai/CANONICAL-FOLDER-AND-INTAKE-PLAN.md` first.

## Non-Negotiable Rules (`AGENTS.md`)
1. Zero `U+2013` (en-dash) and zero `U+2014` (em-dash) in any prose, Markdown, code, HTML, SVG, or logs.
2. NEVER auto-accept Owner gates (`Step 1 accept_toc`, `Step 5 sign-off`).
3. Cite actual official/authoritative sources (MP Economic Survey, RBI, MOSPI, Census of India, NITI Aayog, Union/MP Budget, NABARD, Ministry of Agriculture/MSME/Power) with exact URLs and publication dates. Never fabricate statistics or citations.
4. Update `work/status/aniket.md` and `paper new nov/testing/reports/BUGS-AND-FIXES.md` before finishing.

---

## Part 1: Deep Audit of `economy` Gaps & `promoted_body_headings`
1. Inspect `paper new nov/runtime/step1/economy/coverage.json`, `skeleton.json`, `toc.json`, and `validation.json`.
2. List every `PARTIAL` and `GAP` unit (`economy` is currently `97/127` = `76.4%`, `2` fictional segments, `20` partial, `10` gap).
3. Fix any remaining matcher/alias misses in `paper new nov/step1/canonical_topics.economy.json` (blocking single-stopword false positives and MCQ option lines).
4. Isolate all genuine missing-corpus gaps, especially the 10 Madhya Pradesh units:
   - `t-22-s1` to `t-22-s5`: MP Land Use, Rainfed Farming & Cropping Pattern; Major Food & Cash Crops; Irrigation Potential, CAD & Groundwater; Procurement, MSP & Food Security; Livestock, Dairy, Fisheries & Minor Forest Produce in Tribal Economy.
   - `t-23-s1` to `t-23-s5`: MP Mineral Deposits; Mining & Environmental Limits; Industrial Regions, Centres, Parks & Investment Zones; SME Promotion & Self-Employment; Power Generation, Transmission & DISCOM Performance.

---

## Part 2: Independent Web Research -> Sourced `.md` Files (Create as Many as Needed)
Create clean, authoritative Markdown books (10 to 100 files as needed, organized by topic/unit) under:
`work/subjects/economy/books/<book_id>/`

Each `<book_id>/` directory MUST contain:
1. **`book.md`:**
   - Clear `#` (Level 1) and `##` (Level 2) Markdown headings matching the target syllabus units (so `toc_extractor.py` extracts real headings without triggering `promoted_body_headings`).
   - Inline page markers (`<!-- page: 1 -->` or `[Page 1]`) so `pages.json` and `coverage_map` have valid sheet locators.
   - Zero `U+2013`/`U+2014` dashes; include source URL, organization, and date for every factual claim.
2. **`pages.json`:**
   - Non-empty JSON array of page objects (`[{"page": 1, "text": "..."}, ...]`, never `[]`).
3. **`step0_meta.json`:**
   - Valid JSON recording `book_id`, `subject: "economy"`, `title`, `source_type: "independent_research"`, `source_urls: [...]`, `source_sha256` (exact SHA-256 of `book.md`), and `generated_at` (UTC ISO-8601).

Index all new `.md` books via `tools/rebuild_book_md_index.py` so `md_ready: true` is set only on books with non-empty `pages.json` and real text.

---

## Part 3: Webapp Research Pipeline Wiring (Coordinate with Mak)
Ensure the research-to-MD pipeline works end-to-end in **Learning Studio** (`paper new nov/step0/server.py` + `paper new nov/frontend/src/views/Step1View.jsx`):
1. Clicking **Independent research** in `Step1View.jsx` calls `POST /api/step1/independent-research` with `{ "subject": "economy" }`.
2. Backend scans `coverage.json` for `GAP` and `PARTIAL` units, runs bounded research via `free_model_router.py` (`$0.00` free admitted routes only), writes sourced `book.md` + `pages.json` + `step0_meta.json` into `work/subjects/economy/books/<book_id>/`, updates `book_md_index.json`, and triggers a Step 1 rebuild.
3. UI **Independent research** tab displays the researched `.md` files, source URLs, and updated coverage percentage.

---

## Part 4: Verification & Handoff
- Target: `economy` `G-COV-1 >= 90.0%`, `fiction_segments == 0`, zero PUA/ligature/truncated headings, and `tools/nodash.py` exit `0`.
- Update `work/status/aniket.md` and `architecture/ARCHITECTURE-LOG.md` with exact file paths, book IDs, coverage before/after, and test results.

# Status: aniket

**Last Updated (UTC):** 2026-12-11T08:50:00Z
**Branch:** `arena/deepai-master-factory`

## Completed Work
- **Economy & Subject Corpus Audits:**
  - Audited `economy` Step 1 (`136` books, `1,625` TOC rows: `1,317` `COVERED`, `196` `UNCONFIRMED_LOCATOR`, `102` `AMBIGUOUS_HEADING`, `10` `GAP`; `1,602` skeleton nodes with `1,580` covered and `22` gaps; `127` syllabus units with `92` covered, `25` matcher/alias `PARTIAL` misses, `10` MP `GAP`s, and `7` `fiction_segments` in `coverage.json`).
  - Audited `polity` (`40` books, `1,860` TOC rows: `1,488` `COVERED`, `236` `UNCONFIRMED_LOCATOR`, `132` `AMBIGUOUS_HEADING`, `4` `GAP`; `1,738` skeleton nodes with `1,731` covered and `7` gaps; `96.4%` syllabus coverage, `0` fictional segments) and `modern-history` (`26` books, `1,590` TOC rows: `1,114` `COVERED`, `271` `UNCONFIRMED_LOCATOR`, `192` `AMBIGUOUS_HEADING`, `13` `GAP`; `1,599` skeleton nodes with `1,562` covered and `37` gaps; `70.3%` syllabus coverage).
  - Audited `geography` (`35+` book folders in `work/subjects/geography/books/`) and `science` (`3` book folders in `work/subjects/science/books/`): verified `pages.json` files are `2`-byte empty (`[]`) and `reports/step1/validation.json` reports `NOT_RUN` (`testing.json` and `implementation.json` are `2`-byte `{}`).
  - Reviewed `architecture/BUGS-AND-FIXES.md` (`B-001` through `B-012`), `paper new nov/step3/writer.py`, `paper new nov/step5/acceptance_gate.py`, `paper new nov/frontend/src/views/LineageView.jsx`, `paper new nov/testing/integration/test_pipeline_e2e_modern.py`, and latest `step2`/`step3`/`step4` validation reports.
- **Step 1 TOC Quality & Guard Implementation (Uploaded & Re-Applied in Google Drive):**
  - `paper new nov/step1/legibility.py`: https://drive.google.com/file/d/1i-3c7qTq7N1VBa_sFqFKlmqMykpsD0GI/view?usp=drivesdk (`normalize_heading`, `has_pua_or_ligature`, `is_truncated_or_prose_heading`, `join_multiline_comma_headings`, `dedup_numbered_headings`)
  - `paper new nov/step1/topic_spine.py`: https://drive.google.com/file/d/1NHPSIen_D1XD9mKJROmtFBIJ7JiGkQCM/view?usp=drivesdk (optional `aliases` support and `_word_boundary_slug` for `_topic_id`)
  - `paper new nov/step1/validator_guard.py`: https://drive.google.com/file/d/1t-LOx7PgfZcRPLJocX-f0CMyZO151sZH/view?usp=drivesdk (added `G-LEG-PUA-NFKC`, `G-LEG-TRUNC`, `G-CANON-SLUG` gates)
  - `paper new nov/step1/canonical_topics.modern-history.json`: https://drive.google.com/file/d/19TRuEGpT-3jVrJG86smYs5YCF7FfVB7Q/view?usp=drivesdk (fixed 5 GAP topic aliases and clean slug `topic-formation-reorganisation-and-cultural-heritage`)
  - `paper new nov/step1/toc_extractor.py`: https://drive.google.com/file/d/1-o_b4ONmZ7itFbuDPHD90OYklxVHUyXv/view?usp=drivesdk (wired `normalize_heading`, `join_multiline_comma_headings`, `is_truncated_or_prose_heading`, `dedup_numbered_headings`)
  - `paper new nov/step1/skeleton_builder.py`: https://drive.google.com/file/d/1J-B7UrsYmwETEZoCdDwS7ri79hRKMA4y/view?usp=drivesdk (wired `normalize_heading` in `_clean`)
  - `paper new nov/step1/topic_dedup.py`: https://drive.google.com/file/d/1AdD7qcReFo53QdYCsIwNHTEBDBv9A75C/view?usp=drivesdk (wired `normalize_heading` in `strip_dot_leader`)
  - `paper new nov/step1/tests/test_mak_step1_guards.py`: https://drive.google.com/file/d/1uu7vaO25rD7tTCfhCaF7mnIdFhCa4O_L/view?usp=drivesdk
  - `tools/step1_validate_snapshot.py`: https://drive.google.com/file/d/1AlUg-899C-SEVH53UyUksZ-eY4_5dsGT/view?usp=drivesdk (`17` total checks)
- **Port 8089 Unification & Neon/Drive Scaffolding (Uploaded & Re-Applied in Google Drive):**
  - `paper new nov/step0/config.py`: https://drive.google.com/file/d/1QfDgB6yqMpGIxxT26ni2mDK2ZjuElNYz/view?usp=drivesdk (`LEARNING_STUDIO_PORT=8089`)
  - `paper new nov/step0/server.py`: https://drive.google.com/file/d/181ck4AI_itPYHr0JWngcGPJFb6BqRTqh/view?usp=drivesdk (default `--port` updated to `8089`)
  - `db/migrations/001_init.sql`: https://drive.google.com/file/d/1e9rBWtZq_YFrE_yj0WZhGBDJvztH3Ijq/view?usp=drivesdk (with `owner_only_accept` and `private_sources_only` constraints)
  - `tools/drive_sync.py`: https://drive.google.com/file/d/1rj30K_dla88qe-ZCsh2v7Bzwl5eLrDd7/view?usp=drivesdk (dry-run-first, blocks raw copyrighted PDFs)
  - `architecture/ARCHITECTURE-LOG.md`: https://drive.google.com/file/d/1E31le_1YIjwOYGJnHMBIKrXcOJIvYcPw/view?usp=drivesdk
- **Backup & Hygiene:** Moved all replaced/reverted/duplicate files and 5 obsolete `economy` items to `mppsc/_gemini_backup/can be delete/` (https://drive.google.com/drive/folders/1qAAnggehreMq58OvGGnNC9Dc7EhEEiQl).
- **Verified Counts:**
  - `4/4` unit tests in `test_mak_step1_guards.py` passed; `config.LEARNING_STUDIO_PORT == 8089`, `drive_sync.is_eligible_output`, and real-data PUA/ligature/comma-join/dedup wiring tests passed.
  - `14/14` Drive-uploaded files passed Python `py_compile` / `json.loads` validation and `0` U+2013/U+2014 dashes check.

## Remaining / Next
- **Code & Regression Blockers (Critical):**
  - Fix `B-007` and `B-008` in `paper new nov/step3/writer.py` (restore `B-002`..`B-005`, print palette `--print-palette-bg`/`--print-palette-text`, 6th `storytelling_teaching_style` checker, and preserve `<title>`/`<desc>` in `_render_timeline` and `_render_infographic`).
  - Fix `step3` validation failures (`exam_companions_present` missing for `sample_chapter.html`/`test-001.html`, `non_author_critique` status `None`), `step4` `pdf_proof` (`book_proof.pdf` 0 page objects), and `test_pipeline_e2e_modern.py:182-183` (inline `.exam-companion-boundary` fixture).
  - Fix `B-009`, `B-010`, `B-011` in `paper new nov/frontend/src/views/LineageView.jsx` and `B-012` in `tools/rebuild_book_md_index.py` (stub `geography`/`science` `book.md` marked `md_ready: true` with `2`-byte empty `pages.json`).
  - Add `canonical_topics.{geography,science}.json`, expand `economy` aliases (`25` `PARTIAL` units), and reduce `UNCONFIRMED_LOCATOR` / `AMBIGUOUS_HEADING` TOC rows across `polity` (`368`), `modern-history` (`463`), and `economy` (`298`).
- **Missing MP-Specific Source PDFs:**
  - `geography` (`35+` stub books) and `science` (`3` stub books) lack extracted `book.md` / `pages.json` content; `economy` lacks Madhya Pradesh economy source PDFs (`10` MP `GAP` units `t-22-s1`..`t-23-s5`).
- **Local Sync & GitHub Push:** Sync Google Drive changes to local `arena/deepai-master-factory`, run `tools/run_step1_subject.py` + `tools/step1_validate_snapshot.py` + `pytest` + `tools/nodash.py`, then `git add`, `git commit`, and `git push`.

## Owner Gates
- `Step 1 accept_toc`: `PENDING`
- `Step 5 sign-off`: `PENDING`

# .studio/NORTH-STAR.md - Immutable Universal Book Studio End-Goal Anchor

Read at startup by every coding agent (Kilo, Aniket, Qoder, Researcher 2, and background workers) in both `mode="book"` and `mode="webapp"`.

## End Goal
Build a fast, calm, commercial-grade **Universal Book Studio** (Competitive Exams, Technical Books, General Non-Fiction, Current Affairs) producing bookstore-ready Digital & Print PDFs plus a clean read-only `story_seed.json` export for our future separate Cartoon/Video Studio Webapp.

## Six Non-Negotiable Invariants
1. **Manual Owner Gates Forever:** `step0_accept`, `step1_accept_toc`, `pilot_calibration` (Step 2.5), and `step5_signoff` stay `PENDING_M4_REVIEW` until explicitly signed by the Owner (`auto_signed: false`). AI and tests may FLAG or BLOCK, never APPROVE.
2. **Single Active DB Outside Drive Sync:** SQLite WAL (`runtime/factory.db`, strictly outside Google Drive sync) locally OR Neon Postgres when `NEON_DATABASE_URL` is set. Never dual-write.
3. **Zero Forbidden Dashes & Zero Banned Templates:** `0` `U+2013` (en-dash), `0` `U+2014` (em-dash), `0` `.phase-trigger` / `.phase-mech` / `.phase-mechanism` / `.phase-outcome` / `.phase-trap` templates.
4. **Freedom in Form, Rigor in Outcomes (`TEACHING-STANDARD-02.md`):** Composable Style Packs and visuals serve the Topic Goal Charter; never enforce rigid beat or visual quotas. Zero invented historical quotes/scenes.
5. **Commercial Media Safety:** Real-First waterfall (`REAL_ARCHIVAL` -> `DATA_SVG` -> `AI_GENERATED_IMAGINATION` with mandatory disclosure). Never crop or mask third-party copyrighted stock/publisher logos - reject and replace.
6. **Human-Edit Protection & Per-`<slug>` Isolation:** Never overwrite `human_locked: true` Owner edits; never write to legacy global `runtime/step2/subject/our_data.json` or `runtime/step3/chapters/` paths.

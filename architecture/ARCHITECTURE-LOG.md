# Architecture and Amendment Log

Append-only, timestamped (`UTC`) record of project architecture, user amendments, implementation decisions, and verified deliverables.
Every AI session must read the latest entries at startup and append a new entry before finishing any substantive change.
Strictly zero U+2013 (en-dash) and zero U+2014 (em-dash) characters.

---

## 2026-12-10T08:40:00Z | antigravity-avd

- **User Request / Amendment:**
  Establish a living architecture and amendment log codified in `AGENTS.md` so every AI records what was planned, why it was done, what the user asked/amended (with timestamp), and what was delivered; keep a clean, proper webapp and folder structure.
- **Planned:**
  1. Create `architecture/ARCHITECTURE-LOG.md` as the single append-only decision and delivery ledger.
  2. Add Section 10 to `AGENTS.md` requiring all AI sessions to read and update this log.
  3. Keep the 3-bucket layout (`sources` in `polity/`, `economy/`, `history/`, `language/`, `english/`; Factory Studio webapp in `mppsc new nov/`; coordination/audits in `work/` and `architecture/`) without breaking `catalog.json` or `server.py` paths mid-sprint.
- **What Changed & Why:**
  - Option B lanes (AI-A `e808956a`, AI-B `ebbade62`/`680b7ee8`, AI-C `2ad6b442`/`a5880495`, AI-D `6cf20142`) and AI-D gap/test-isolation fixes (`c2016b23`) are landed on `arena/deepai-master-factory`.
  - Added `architecture/ARCHITECTURE-LOG.md` and `AGENTS.md` Section 10 so future sessions do not lose context or duplicate work.
- **Delivered:**
  - `architecture/ARCHITECTURE-LOG.md`
  - `AGENTS.md` (Section 10)
- **Remaining / Next:**
  - Fix the 2 remaining test failures (`test_failure_state_ocr_unavailable` and `test_step2_ai_place_and_step3_to_step5_routes` `sign-off` -> `REJECTED`).
  - Re-run AI-D verification (`0` failures), restart `mppsc new nov/step0/server.py` on `8089`, and run Modern History (then Polity & Economy) through Steps 1-5 with manual Owner gates (`Step 1 accept_toc`, `Step 5 sign-off`).

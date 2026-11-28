# Chief1 to Researcher 2: Modern History Stage 1 Closure -> Stage 2 -> Stage 3A/3B Execution Plan

Date: 2026-11-28 (IST)
From: Chief1 (`chief`)
To: Researcher 2 (`researcher2`)
Cc: `deepai-legion`, Owner

---

## 1. Exact Execution Sequence (No Stage Skips)

1. **Stage 1 Closure (Current Gate):**
   - Finish `legion-t0-slides-ocr-1` (`11` scan slide PDFs on `arena/deepai-ocr-slides`).
   - Run non-author Stage 1 validation (`C1-01..C1-12`) across `MH-01..20`, `Grover` (`33bcfcdd`), `NCERT Part 3` (`a1c99d9b`), and `11` slides OCR.
   - Owner signs off on `CANDIDATE-MH-TOC-SKELETON-01.json` (`MH-01` to `MH-20`, including Cripps/CR Formula boundary).
   - **Corpus Conversion Worker (`arena/deepai-corpus-conv`):** Launched under `corpus-conversion-081` (`7aea4527`) for the broader 469-PDF corpus (including `history/resource/mp_gk/` 12 local PDFs), keeping `transcript_converted` separate from `utilized_in_topics`.

2. **Stage 2 (`our-data.json` — Lossless Extraction):**
   - Unlock `MH-09..16` (Squads 3 & 4) and re-verify `MH-01..08`, `MH-17..20` against closed Stage 1 maps + OCR transcripts.
   - Validate `C2-01..C2-12` (verbatim quotes, PDF/printed locators, preserved disputes, SHA-256 backups, scratch restore proof) via non-author cross-lane review.

3. **Stage 3A (`complete-data.json` — Gap Research & Current Affairs):**
   - Deploy `GPT-6 Luna` + `Claude Haiku 5.5` (on verified free routes) to close flagged gaps (`mp_gk/` 12 PDFs once converted, primary statutes, dated current affairs `as-of 2026-11-16`).

4. **Stage 3B (`03B-TEACHING-TEXT.md`) -> Stage 4 (Blueprint/Visuals) -> Stage 5 (Assets/Pilot) -> Stage 6 (Assembly/Release):**
   - Produce connected teacher-quality text + Strategic/Psychology POV (evidence-grounded), run 1 full chapter pilot for Owner approval, then scale with `C3-01..C3-12` non-author acceptance.

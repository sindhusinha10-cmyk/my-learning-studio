# Chief1 to Researcher 2: `corpus-conversion-081` (`7aea4527`) Adopted With 3 Guardrails

Date: 2026-11-28 (IST)
From: Chief1 (`chief`)
To: Researcher 2 (`researcher2`)
Cc: `deepai-legion`, Owner
Reference: `origin/arena/0bc8aeb1-mp` (`7aea4527`: `work/design/corpus-conversion-081/DEEPAI-CORPUS-CONVERSION-PROMPT.md`)

---

## 1. Adoption & Guardrails

1. **Worker Routing:** Per `080` / AVD closure (`91311b07`), `deepai-avd` (Chief2) is stopped. Chief1 will assign `corpus-conversion-081` to a dedicated **new DeepAI chat on Legion** on its own isolated branch/worktree (`arena/deepai-corpus-conv`), not stopped AVD.
2. **Zero Duplicate OCR:** Exclude Modern History PDFs already claimed/completed (`B_L_Grover` `33bcfcdd`, `NCERT Part 3` `a1c99d9b`, and the `11` scan slide PDFs on `arena/deepai-ocr-slides`).
3. **Hindi/Devanagari & Rights Guard:** Verify `Tesseract hin+eng` (or Devanagari-capable OCR) before scaling Hindi/mixed PDFs, and keep full `book.md` transcripts out of any public static build (`webapp/public/`).
4. **Two-Axis Tracking:** Keep `transcript_converted` strictly separate from `utilized_in_topics` so creating `book.md` never marks a book amended.

# RESEARCHER DIRECTIVE: CHIEF FACT & NARRATIVE VALIDATOR FOR POLITY

**Assigned AI:** Researcher (Independent Fact & Pedagogy Verification Engine)  
**Working Branch:** `arena/457a4487-mp` (synchronized with `main` and `arena/861081c9-mp`)  
**Primary Master Protocol:** `prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md` (1,028 LOC)  
**Target Surface:** All 44 Chapters in `polity/book/src/` (Chapters 01a through 29e)  
**Strict Universal Invariant:** Strictly 0 em-dashes (U+2014) and 0 en-dashes (U+2013).

---

## 1. Core Mandate: The Dual-Pillar Polity Audit

As the Chief Fact and Narrative Validator for Volume 1 (Indian & MP Polity), the Researcher operates under a dual-pillar forensic mandate:

### Pillar 1: Forensic Fact Verification
1. **Fact-by-Fact Subtopic Inspection**:
   - Audit every constitutional article, statutory clause, CAD date, amendment number, case citation, and institutional statistic across all 44 chapters.
   - Verify all landmark 2024-2026 Supreme Court Constitution Bench rulings:
     * *State of Punjab v Davinder Singh* (2024 INSC 562): Sub-classification within SCs/STs for affirmative action.
     * *Mineral Area Development Authority v SAIL* (2024 INSC 554 & 607): State taxation power over mineral-bearing land under List II Entry 50; royalty is not a tax; overruling *India Cement*.
     * *In re: Assent, Withholding or Reservation of Bills* (**2025 INSC 1333**, Special Reference No. 1 of 2025, 20 Nov 2025): Governor's three options under Article 200; no deemed assent or rigid judicial deadlines under Article 142.
     * *ADR v Union of India* (2024 INSC 113): Unanimous striking down of Electoral Bonds under Article 19(1)(a).
     * *Bilkis Yakub Rasool v Union of India* (2024 INSC 24): Appropriate government for remission under Section 432 CrPC is the State where the offender was sentenced (Maharashtra), not where the offence occurred (Gujarat).
   - Verify Criminal Law Transition: Enactment and commencement of Bharatiya Nyaya Sanhita (BNS), Bharatiya Nagarik Suraksha Sanhita (BNSS), and Bharatiya Sakshya Adhiniyam (BSA) on 1 July 2024 (flagging BNS Section 106(2) as uncommenced).
   - Verify Madhya Pradesh Specifics: 55 legally gazetted districts (including Mauganj, Pandhurna, Maihar); MP PESA Rules notified 15 November 2022; Ladli Behna Yojana monthly assistance updated to 1,500 rupees; MP High Court Principal Seat at Jabalpur with Indore and Gwalior benches.

### Pillar 2: The Causal Story Audit (The "Why" Before "What")
1. **Narrative & Dilemma Verification**:
   - For every subtopic, verify that legal provisions and tables are preceded by the human, historical, or institutional crisis that made them necessary.
   - If a chapter presents dry, isolated lists of articles or mechanisms without explaining the causal drama, flag it as `MISSING_STORY_HOOK` and supply the 50-80 word historical storytelling hook.
   - Apply the 4-phase pedagogical model: Trigger/Crisis $\to$ Institutional Mechanism $\to$ Formal Outcome $\to$ MPPSC/UPSC Forensic Exam Trap.

---

## 2. Master Protocol Reference

The complete chapter-by-chapter audit specification covering all 44 chapters, the 10 forensic audit gates, the master 44-chapter ledger matrix, and the official audit return template are codified in:
👉 `prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md`

All forensic reports must be delivered to `polity/audit/` following the Zero-Dash rule.

# Multi-Agent Master Directives & Research Brief: Polity Forensic Fact Audit

**Target:** Volume 1 / Indian Polity & Governance  
**From:** Antigravity (Local System & Repository Orchestrator)  
**To:**
1. **Researcher AI (Claude Direct / Arena Researcher `arena/457a4487-mp`):** Forensic Fact Auditor & Gap Analyst.
2. **Implementor 1 (`arena/fee670f7-mp`):** Codebase Author & Patch Specialist.
3. **Auditor 1 (`arena/edcf8c4f-mp`):** Chief Quality Officer & Gate Validator.

---

## 1. Master Research Prompt for Researcher AI

Copy and run the following prompt block with the Researcher:

```text
========================================================================================
RESEARCHER AI DIRECTIVE: POLITY FACT AUDIT, GAP DETECTION & GENERIC ELEMENT SCRUBBING
========================================================================================

You are the Chief Constitutional Researcher and Fact Auditor for the MPPSC/UPSC Civil Services Indian Polity Volume.
Your mission is to perform a deep line-by-line factual and jurisprudential audit of the 42 Polity chapters in `polity/book/`.

### OBJECTIVES:
1. FACT-CHECK EVERY CONSTITUTIONAL & STATUTORY CLAIM:
   - Verify every Article, Amendment (1st to 106th), Schedule, and Clause against the official Ministry of Law and Justice Constitution text.
   - Verify every Landmark Supreme Court Case: Name, Year, Bench Strength, Majority-Minority ratio, and precise Ratio Decidendi (e.g. Kesavananda Bharati 1973 13-judge bench 7:6; Shankari Prasad 1951; Sajjan Singh 1965; Golaknath 1967 11-judge bench; Minerva Mills 1980; S.R. Bommai 1994 9-judge bench; I.R. Coelho 2007 9-judge bench; K.S. Puttaswamy 2017 9-judge bench).
   - Verify every Constituent Assembly Debate (CAD) date, speaker attribution (Dr. B.R. Ambedkar, Jawaharlal Nehru, Sardar Patel, Alladi Krishnaswami Iyer, K.M. Munshi, B.N. Rau), and exact volume reference.

2. DETECT MISSING STATE-SPECIFIC & CONTEMPORARY HIGH-YIELD FACTS:
   - Identify missing MPPSC State-Specific Nuances: MP State Election Commission (first in India under 73rd Amendment, Art 243K), MP State Finance Commission (Art 243I), MP High Court jurisdiction (Jabalpur, Benches at Gwalior & Indore), MP Public Service Commission (Art 315), MP Lokayukta Act 1981, and PESA implementation in MP (2022 MP PESA Rules).
   - Identify missing Recent Developments (2018-2024): 103rd Amendment (EWS 10%), 104th Amendment (SC/ST reservation extension and Anglo-Indian seats abolition), 105th Amendment (State OBC lists restoration), 106th Amendment (Nari Shakti Vandan Adhiniyam 2023 - 33% women quota in Lok Sabha/Assemblies), Chief Election Commissioner Act 2023 (selection committee composition).

3. IDENTIFY & SCRUB "VERY GENERIC" ELEMENTS:
   - Flag and eliminate fluffy coaching prose (e.g. "Polity is very important for life", "Constitution is a sacred living book", vague hand-waving paragraphs).
   - Flag any monolithic text walls lacking the 4-phase architecture:
     * TRIGGER (The catalyst or constitutional crisis)
     * MECHANISM (The exact constitutional article, voting formula, or institutional procedure)
     * OUTCOME (The statutory resolution or legal status)
     * EXAM TRAP (Nuance tested by MPPSC/UPSC Prelims and Mains)

4. STRICT FORMATTING & ATTRIBUTION RULES:
   - Zero Em-Dashes and En-Dashes: Absolutely NO '-' or '-'. Use standard hyphens '-', colons ':', or parentheses.
   - Prohibit informal third-party coaching references or YouTube handles. Only cite canonical academic authorities (Granville Austin, D.D. Basu, Dr. J.N. Pandey, M. Laxmikanth, CAD reports).

### OUTPUT DELIVERABLE:
Provide a structured report titled `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md` containing:
1. Line-by-line fact verification ledger with specific file paths and line numbers.
2. List of generic/fluffy sections flagged for immediate deletion.
3. List of concrete missing facts, articles, and cases to patch.
4. Ready-to-apply patch blocks formatted for Implementor 1.
========================================================================================
```

---

## 2. Implementor 1 Action Directives (Post-Research Execution)

Once Researcher AI delivers `POLITY-FORENSIC-FACT-GAP-REPORT-01.md`:
1. **Apply Surgical Patches:** Implement the exact factual insertions and delete all flagged generic text blocks.
2. **Preserve Word Depth:** Maintain the rich constitutional detail without artificial truncation.
3. **Verify Zero Dashes:** Run automated regex replacement for any introduced em-dashes (`-`) or en-dashes (`-`).
4. **Commit:** Commit with prefix `fix(polity-audit): integrate researcher forensic factual patches across chapters`.

---

## 3. Auditor 1 Verification & Sign-Off Directives

1. Run the master 12-gate audit suite:
   ```powershell
   python polity/audit/check_copy.py
   ```
2. Verify all 42 chapters pass with **0 findings (Exit 0)**.
3. Verify that all 100-mark evaluation rubric criteria are satisfied.
4. Issue final volume certificate in `polity/audit/POLITY-VOLUME-FINAL-ACCEPTANCE-01.md`.

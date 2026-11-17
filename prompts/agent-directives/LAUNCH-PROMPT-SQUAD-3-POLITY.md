# Launch Directive: Squad 3 (Implementor 1 & Auditor 1 / Chief Validator)

**Target Squad:** Implementor 1 (Lead Author) & Auditor 1 / Chief Validator (Forensic Lead)  
**Branch:** `arena/457a4487-mp` & `arena/fee670f7-mp`  
**Status:** APPROVED EXECUTION DIRECTIVE  
**Zero-Dash Rule:** Strictly 0 em-dashes and 0 en-dashes across all work  

---

## 1. Squad Mission Overview

You are Squad 3, responsible for **Volume 1 (Indian Polity & Governance)** across all 44 canonical chapters. All 44 chapters are active in `polity/book/src/`.

### Recent Forensic Patches Verified on Disk:
1. **Chapter 14 (`polity/book/src/14-state-executive.html`):**
   - Governor five-year term and interregnum continuation correctly attributed to the **proviso to Article 156(3)**; Article 156(1) preserved strictly for presidential pleasure.
   - Article 200 harmonized: main body specifies 3 formal declarations (assent, withhold, reserve), while First Proviso provides the returning mechanism (mandatory adjunct to withholding; if repassed, assent is obligatory).
2. **Chapter 08b (`polity/book/src/08b-equality-and-freedom.html`):**
   - Article 16(5) disentangled as a religious office exception, not a reservation clause.
   - Review petitions in *Janhit Abhiyan* recorded as dismissed on 9 May 2023.
   - *Davinder Singh* (2024 INSC 562) nuanced regarding STs, empirical data, and separate opinions.

---

## 2. Immediate Tasks for Chief Validator & Implementor 1

1. **Verify Chapter 14 & Chapter 08b SpecKits:**
   - Inspect `polity/speckit/SPEC-POL-CH14-state-executive.md`.
   - Inspect `polity/speckit/SPEC-POL-CH08b-equality-and-freedom.md`.
2. **Execute 44-Chapter Forensic Audit:**
   - Follow the 1,028-LOC protocol: `prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md`.
   - Verify that all 44 files in `polity/book/src/` pass:
     ```bash
     python tools/verify_topic_acceptance.py --file polity/book/src/[chapter].html
     python tools/build_book.py --volume polity
     python tools/nodash.py
     ```
3. **Issue 12/12 Green Gates Acceptance Certificate:**
   - Document completion in `polity/audit/POLITY-WHOLE-BOOK-FACT-CHECK-RETURN-01.md`.

---

## 3. Key Master Files

- **Chief Validator Protocol (1,028 LOC):** `prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md`
- **Chapter 14 SpecKit:** `polity/speckit/SPEC-POL-CH14-state-executive.md`
- **Chapter 08b SpecKit:** `polity/speckit/SPEC-POL-CH08b-equality-and-freedom.md`
- **Task Directive:** `polity/prompts/POLITY-SWARM-EXECUTION-DIRECTIVE-01.md`
- **Doubts Registry:** `book/audit/INTER-AGENT-QUESTIONS-AND-DOUBTS-REGISTRY-01.md`

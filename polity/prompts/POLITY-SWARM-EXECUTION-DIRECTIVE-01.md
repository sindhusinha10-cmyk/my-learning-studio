# Task Directive: Polity Squad (Implementor 1 & Auditor 1 / Chief Validator)

**Squad Branch:** `arena/457a4487-mp` & `arena/fee670f7-mp`  
**Governing Document:** `book/audit/SWARM-OPERATING-CHARTER-AND-ROLE-ALLOCATION-01.md`  
**Status:** ACTIVE PRODUCTION DIRECTIVE  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Squad Mission Overview

The Polity Squad oversees the finalization and certification of **Volume 1 (Indian Polity & Governance)** across all 44 canonical chapters.

## 2. Immediate Tasks

### Task 1: Verify Applied Forensic Patches
1. Confirm Chapter 14 patches in [`polity/book/src/14-state-executive.html`](file:///f:/Code/by/Akshat/mppsc/polity/book/src/14-state-executive.html):
   - Article 156(3) proviso cited for Governor 5-year term and interregnum continuation.
   - Article 200 reconciles the 3 substantive declarations with the First Proviso returning mechanism.
2. Confirm Chapter 08b patches in [`polity/book/src/08b-equality-and-freedom.html`](file:///f:/Code/by/Akshat/mppsc/polity/book/src/08b-equality-and-freedom.html):
   - Article 16(5) disentangled as a religious office exception, not a reservation clause.
   - Janhit Abhiyan review petitions recorded as dismissed on 9 May 2023.
   - Davinder Singh (2024 INSC 562) nuanced regarding STs, empirical data, and separate opinions.

### Task 2: Execute Whole-Book Forensic Verification
- Execute the 44-chapter verification using [`prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md`](file:///f:/Code/by/Akshat/mppsc/prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md).
- Verify that all 44 files in `polity/book/src/` pass:
  ```bash
  python tools/build_book.py --volume polity
  python tools/nodash.py
  ```
- Issue the final 100/100 12-Gate Acceptance Certificate.

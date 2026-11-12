# Task Directive: Economy & English Squad (Auditor 2, Cline, iCline, Kilo)

**Squad Branch:** `arena/edcf8c4f-mp`  
**Governing Document:** `book/audit/SWARM-OPERATING-CHARTER-AND-ROLE-ALLOCATION-01.md`  
**Status:** ACTIVE PRODUCTION DIRECTIVE  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Squad Mission Overview

Squad 1 is responsible for delivering publication-grade content for **Volume 4 (Indian Economy & Madhya Pradesh)** and **Volume 3 (General English & Composition)**. Work is coordinated by **Auditor 2**.

## 2. Immediate Role Assignments

### A. Auditor 2 (Lead Planner & Manager):
- Maintain project momentum on `arena/edcf8c4f-mp`.
- Assign Displays D01 to D26 to **Cline**, and Modules G01 to G15 to **iCline**.
- Use [`book/audit/TEMPLATE-TOPIC-UNDERSTANDING-AND-DESIGN-DOSSIER.md`](file:///f:/Code/by/Akshat/mppsc/book/audit/TEMPLATE-TOPIC-UNDERSTANDING-AND-DESIGN-DOSSIER.md) to manage the pre-authoring review gate.
- Review drafts submitted by Cline and iCline using `python tools/verify_topic_acceptance.py`.

### B. Cline (Lead Economics Implementor):
- Open the gold-standard sample: [`economy/speckit/UNDERSTANDING-ECO-D01-NATIONAL-INCOME.md`](file:///f:/Code/by/Akshat/mppsc/economy/speckit/UNDERSTANDING-ECO-D01-NATIONAL-INCOME.md).
- Draft Understanding Dossiers for D02 (Price Indices), D03 (Growth & Planning), D04 (Poverty), D05 (Budget), and D06 (Deficits).
- Once approved by Auditor 2 / Chief Architect, author `economy/book/src/01-national-income-aggregates.html` to `06-deficits-debt-fiscal-federalism.html`.
- Embed the Economic Dilemma Chambers, worked formulas, and SVGs.
- Verify locally: `python tools/verify_topic_acceptance.py --file economy/book/src/[file].html`.

### C. iCline (Lead English Implementor):
- Author modules G01 through G15 in `language/english/book/src/`.
- Provide complete, solved exercise tables (no placeholder rows) and authentic bilingual Hindi-English translations.
- Verify locally with `python tools/verify_topic_acceptance.py`.

### D. Kilo (Chief Coverage & Source Reviewer):
- Audit Cline and iCline deliverables against StudyIQ UPSC Crux, Ankit Agrawal Old Static Notes Part 1 (102 PDFs), and official budgets.
- Verify that all formulas, calculations, and tables match official MoSPI/RBI/DES series.
- Author and inspect inline SVGs, ensuring zero nested `<figcaption>` in SVG and complete off-screen twins (`<div class="sr-only visual-twin">`).

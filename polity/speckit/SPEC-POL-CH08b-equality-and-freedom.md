# SPEC-POL-CH08b: Fundamental Rights: Equality and Freedom

**Volume:** Volume 1 (Indian Polity & Governance)  
**Chapter:** 08b (`polity/book/src/08b-equality-and-freedom.html`)  
**Assigned Implementor:** Implementor 1  
**Assigned Auditor:** Auditor 1 / Chief Validator  
**Status:** APPROVED REFERENCE TOPIC SPECIFICATION  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Canonical Metadata & Station Ledger

- **Canonical File Path:** `polity/book/src/08b-equality-and-freedom.html`
- **Word Budget:** 3,500 words across equality and freedom stations (`s7b-1` to `s7b-12`).
- **Key Constitutional Clauses Covered:**
  - Article 14: Equality before law & Equal protection of laws.
  - Article 15: Non-discrimination; 15(3) women/children; 15(4) & 15(5) educational reservations; 15(6) EWS 10%.
  - Article 16: Public employment; 16(2) seven grounds; 16(4) backward classes; 16(4A) SC/ST promotion; 16(4B) carry forward; 16(5) religious office exception; 16(6) EWS 10%.
  - Article 19: Six democratic freedoms & reasonable restrictions under 19(2) to 19(6).
  - Article 20: Protection in respect of conviction (ex-post facto, double jeopardy, self-incrimination).
  - Article 21: Protection of life and personal liberty; substantive due process; Maneka Gandhi 1978.
  - Article 21A: Right to education (86th Amendment 2002).
  - Article 22: Preventive detention safeguards.

---

## 2. Mandatory Jurisprudential Rulings

1. **Indra Sawhney (1992):** 50% ceiling on backward class reservation under 16(4); creamy layer exclusion; no reservation in promotions.
2. **77th & 85th Amendments:** Added Article 16(4A) permitting reservation in promotion with consequential seniority for SCs and STs; upheld in *M. Nagaraj* (2006) and clarified in *Jarnail Singh* (2018).
3. **81st Amendment:** Added Article 16(4B) creating carry-forward unfilled vacancies exception to 50% ceiling.
4. **Janhit Abhiyan (2022):** 3:2 majority upheld 103rd Amendment EWS 10% quota outside 50% ceiling. **Review petitions dismissed on 9 May 2023**.
5. **State of Punjab v. Davinder Singh (2024 INSC 562, 1 August 2024):** 6:1 majority overruled *E.V. Chinnaiah* (2005); held States may sub-classify SCs and STs for preferential reservation based on empirical data.

---

## 3. Binary Acceptance Criteria (AC-1 to AC-8)

- [x] **AC-1:** Zero-dash check: 0 em-dashes and 0 en-dashes (`python tools/nodash.py`).
- [x] **AC-2:** Station anchors present: `s7b-1` through `s7b-12` in DOM.
- [x] **AC-3:** Static HTML only: Zero `<script>` tags, pure CSS.
- [x] **AC-4:** Statutory precision: Article 16(5) separated as religious office exception; EWS review dismissal dated 9 May 2023; Davinder Singh 2024 detailed.
- [x] **AC-5:** Date anchoring: All judgment dates explicitly recorded.
- [x] **AC-6:** SVG XML well-formedness verified with zero nested `<figcaption>`.
- [x] **AC-7:** Screen-reader text twin present for all visuals.
- [x] **AC-8:** Automated gatekeeper exits 0: `python tools/verify_topic_acceptance.py --file polity/book/src/08b-equality-and-freedom.html`.

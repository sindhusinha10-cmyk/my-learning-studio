# SPEC-POL-CH14: State Executive (Governor, Chief Minister & Council of Ministers)

**Volume:** Volume 1 (Indian Polity & Governance)  
**Chapter:** 14 (`polity/book/src/14-state-executive.html`)  
**Assigned Implementor:** Implementor 1  
**Assigned Auditor:** Auditor 1 / Chief Validator  
**Status:** APPROVED REFERENCE TOPIC SPECIFICATION  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Canonical Metadata & Station Ledger

- **Canonical File Path:** `polity/book/src/14-state-executive.html`
- **Word Budget:** 3,400 words across 9 stations (`s13-1` to `s13-9`).
- **Station Mapping:**
  1. `s13-1`: Constitutional Headship & Article 153 to 155 appointment.
  2. `s13-2`: Conditions of Office, Article 156(3) Term & Interregnum Proviso.
  3. `s13-3`: Article 200 Assent: Tripartite Declarations & The First Proviso.
  4. `s13-4`: Article 201 Presidential Reservation & Federal Balance.
  5. `s13-5`: Article 163 Discretionary Powers & Ministerial Aid and Advice.
  6. `s13-6`: Article 161 Clemency vs Article 72 Death Sentence Carve-Out.
  7. `s13-7`: Article 213 Ordinance Making Power & Satisfaction Standard.
  8. `s13-8`: Madhya Pradesh Raj Bhavan Record & High Court Case Law.
  9. `s13-9`: Current Affairs Windows & Model PYQ Retrieval Bank.

---

## 2. Mandatory Statutory Precision Clauses

1. **Article 156 Decomposition:**
   - 156(1): Governor holds office during pleasure of President.
   - 156(2): Resignation addressed to President.
   - 156(3): Subject to clause (1), holds office for 5 years.
   - 156(3) Proviso: Notwithstanding term expiration, continues until successor enters office.
2. **Article 200 Decomposition:**
   - Main Body: 3 substantive choices (Assents, Withholds assent, Reserves for President).
   - First Proviso: Returning non-money bill for reconsideration. Withholding cannot be silent or absolute; if repassed, assent is mandatory (Special Reference No. 1 of 2025; State of Punjab 2023).
   - Second Proviso: Mandatory reservation for bills derogating from High Court powers.
3. **Article 161 vs Article 72:**
   - Governor cannot pardon a death sentence (exclusive to President under Article 72).

---

## 3. Binary Acceptance Criteria (AC-1 to AC-8)

- [x] **AC-1:** Zero-dash check: 0 em-dashes and 0 en-dashes (`python tools/nodash.py`).
- [x] **AC-2:** Station anchors present: `s13-1` through `s13-9` in DOM.
- [x] **AC-3:** Static HTML only: Zero `<script>` tags, zero canvas, pure CSS.
- [x] **AC-4:** Statutory precision: Article 156(3) proviso and Article 200 first proviso exact.
- [x] **AC-5:** Date anchoring: MP Governor Mangubhai C. Patel dates explicitly anchored.
- [x] **AC-6:** SVG XML well-formedness verified with zero nested `<figcaption>`.
- [x] **AC-7:** Screen-reader text twin present for all visual figures.
- [x] **AC-8:** Automated gatekeeper exits 0: `python tools/verify_topic_acceptance.py --file polity/book/src/14-state-executive.html`.

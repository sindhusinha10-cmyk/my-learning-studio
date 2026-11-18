# Phase 2 Plan: Topic H17
# Colonial Administrative & Territorial Machinery (1772-1856)

**Phase ID:** 02-colonial-administration-machinery  
**Goal:** Deliver Chapter H17 end-to-end through all 21 stops into the Next.js WebApp with green build and A4 print verification.  
**Invariants:** Zero Em/En-Dashes (0 dashes), Zero Inline Citation Spam, Smart Friend Voice.

---

## Wave 1: Visual Production and Claim Ledger Initialization
- **Task 1: Initialize Claim Ledger & Evidence Table**
  - Path: `work/topics/history-modern/h17/audits/H17-CLAIM-EVIDENCE-TABLE.md`
  - Seed all factual claims across S1 to S6 (Charter acts, Governor-Generals, Treaties, Central India Agency details).
- **Task 2: Construct 4 Vector SVGs (Kilo)**
  - `history/assets/svg/svg-h17-s1-expansion-policies-stepper.svg`
  - `history/assets/svg/svg-h17-s2-subsidiary-alliance-matrix.svg`
  - `history/assets/svg/svg-h17-s3-administrative-pillars-pyramid.svg`
  - `history/assets/svg/svg-h17-s4-central-india-agency-map.svg`
  - Requirements: Pure XML, WCAG 2.1 AA high contrast, zero dashes, accompanied by HTML text twin tables.

## Wave 2: Manuscript Authoring & Assembly (DeepAI & Researcher 2)
- **Task 3: Author Stations S1 through S6**
  - Station S1: Ring Fence Policy & Warren Hastings (1772-1785).
  - Station S2: Subsidiary Alliance of Lord Wellesley (1798-1805).
  - Station S3: Policy of Paramountcy & Lord Hastings (1813-1823).
  - Station S4: Doctrine of Lapse of Lord Dalhousie (1848-1856).
  - Station S5: Administrative Machinery: Civil Services, Police, Judiciary.
  - Station S6: Central India Agency (1854) & Princely States of MP.
- **Task 4: Master Assembly**
  - Path: `history/book/src/17-colonial-administrative-machinery.html`
  - Causal Spine Table at chapter open.
  - Zero inline citation spam.
  - BY HAND Answer Engine (6 x 5-markers, 6 x 11-markers).
  - 20 historical scene plate slots.

## Wave 3: WebApp Mounting & Automated Verification
- **Task 5: Next.js WebApp Mount**
  - Path: `webapp/src/app/subject/[subject]/chapters/17/page.tsx`
  - Dynamic route resolution and navigation.
  - `@media print` A4 proof testing.
- **Task 6: Verification & Gate Sign-Off**
  - Python zero-dash verification: 0 em/en dashes.
  - Next.js production build: `npm run build` exits with code 0.
  - Forensic Gate F evaluation: 100/100 score.

# Phase 1 Plan: Topic H16 End-to-End Delivery
# Advent of Europeans and British Territorial Expansion (1498-1849)

**Phase ID:** 01-advent-europeans-expansion  
**Goal:** Deliver the complete, unified, visual-first chapter H16 across all six stations, fully assembled in HTML and mounted into the Next.js WebApp with verified print capability.  
**Invariants:** Zero-Dash Invariant (0 em-dashes, 0 en-dashes). Zero Inline Citation Spam. 100% Fact Completeness.

---

## Wave 1: Visual Production and Manuscript Assembly

### Task 1: Construct Remaining Vector SVGs
- **Target Files:**
  - `history/assets/svg/svg-h16-s3-carnatic-wars-stepper.svg` (The Three Carnatic Wars 1746-1763)
  - `history/assets/svg/svg-h16-s4-bengal-diwani-flow.svg` (Plassey, Buxar & the Dual Government Diwani Pipeline)
  - `history/assets/svg/svg-h16-s5-mysore-maratha-matrix.svg` (Mysore Rockets & Maratha Subjugation with Mahidpur 1817)
  - `history/assets/svg/svg-h16-s6-annexation-frontiers.svg` (Sindh 1843 & Punjab 1849 Frontiers)
- **Specifications:**
  - ViewBox `0 0 960 480` or `0 0 1000 700`.
  - High contrast (minimum 4.5:1), pure inline vector XML, zero `<script>` tags.
  - Strictly 0 em-dashes and 0 en-dashes.
  - Semantic text twin table (`.twin.sr-only`) accompanying each graphic.

### Task 2: Master Manuscript Assembly and Prose Sanitization
- **Target File:** `history/book/src/16-advent-europeans-expansion-v2.html`
- **Actions:**
  - Inject the 6-line Causal Spine Table (`Demand`, `Actor`, `Forum`, `Instrument`, `Outcome`, `Gap`) at the chapter head.
  - Sanitize Stations S1 to S4: remove all 81 instances of `(PDF page X)` and defensive editorial disclaimers (*"Spectrum describes this as..."*, *"Krishna Reddy supplies..."*, *"My inference, marked..."*).
  - Integrate Station S5 manuscript (Mysore, Marathas, Battle of Mahidpur 1817, Treaty of Mandasor 1818).
  - Integrate Station S6 manuscript (Sindh 1843, Sikh wars, Lahore Durbar 1849).
  - Embed all 6 vector SVGs with 2-line visual keys.
  - Embed slots for the 20 historical scene plates (Omni Flow).
  - Append the BY HAND Answer Engine for all six stations (5-marker and 11-marker model answers with 45-second margin sketches and 60-word note cards).

---

## Wave 2: WebApp Mounting and Automated Verification

### Task 3: Next.js WebApp Mount
- **Target File:** `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx`
- **Actions:**
  - Connect the static HTML reader directly into the dynamic route `/subject/history/chapters/16`.
  - Provide interactive tab navigation for Stations S1 through S6.
  - Embed SVG graphics and scene plate previews.
  - Configure `@media print` CSS for seamless A4 paged layout with `break-inside: avoid` on figures and answer cards.

### Task 4: Automated Verification Suite
- **Checks:**
  - `nodash.py` scan: 0 em-dashes, 0 en-dashes.
  - Citation scan: 0 inline parenthetical PDF citations.
  - Next.js production build: `npm run build` exits with code 0.
  - Forensic Gate F evaluation: 100/100 score.

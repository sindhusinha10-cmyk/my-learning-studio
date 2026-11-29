# Master Question and Placement Register (Step 0 to P16)

Purpose: One authoritative map of all decided questions across implementation, blueprints, visuals, teaching style, and independent validation, showing **where each question lives** and **who owns it**.

Zero U+2013 / U+2014 dashes.

---

## 1. Step 0: Source Library, Inventory & Deterministic Conversion
- **Where it lives:** `mppsc new nov/protocol for ai/STEP0-VALIDATION-PROTOCOL.md`, `mppsc new nov/CHIEF-WEBAPP-BUILD-AND-UI-BRIEF.md` (R2-093), `R2-096`
- **Owner:** Chief1 / Step 0 Backend & UI Implementor; Independent Validator (Kilo / Researcher2)
- **Core Questions:**
  1. What is the exact registered-source denominator (distinct editions, SHA-256, page count, aliases separated)?
  2. Which existing `.md` / `.txt` transcripts are already bound to an exact source vs. unverified/orphan/wrong-source?
  3. Are native extraction (`pypdf`), local OCR, and error/blocked states (`BLOCKED_ENCRYPTED`) reported honestly without false completion?
  4. Do `step0/test_step0.py` and `step0/test_browser.cjs` pass on the integrated app?

---

## 2. Step 1 (`P0`-`P2.5`): Source Ingestion, Mapping & TOC Skeleton
- **Where it lives:** `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` (`C1-01` to `C1-12`), `01-SOURCES-AND-SKELETON.md`
- **Owner:** Lane Producers (Squads 1-5); Independent Cross-Lane Reviewer; Owner (TOC sign-off)
- **Core Questions:**
  1. Is every PDF inventoried with exact title, edition, SHA-256, and page count (`C1-01`..`C1-04`)?
  2. Are OCR-pending and encrypted PDFs (`Vision_2021`) flagged explicitly rather than silently skipped?
  3. Is `CANDIDATE-MH-TOC-SKELETON-01.json` reconciled across all books and awaiting explicit Owner TOC approval (`C1-09`..`C1-11`)?

---

## 3. Step 2 (`P3`): Coverage, Cognitive Gap Analysis & `our-data.json`
- **Where it lives:** `07-STAGE-CRITERIA-REGISTER.md` (`C2-01` to `C2-12`), `02-EXTRACTION-AND-OUR-DATA.md`
- **Owner:** Lane Producers (HELD until Step 1 closes); Independent Validator
- **Core Questions:**
  1. Are all claims extracted with true source locators (no assumed page offsets)?
  2. Are missing contexts, regional/MP perspectives, and conflicting accounts flagged (`C2-08`)?
  3. Are all Step 2 outputs marked `HELD` until Step 1 independent review + Owner TOC sign-off close?

---

## 4. Step 3 (`P4`-`P9`): Blueprints, Visual Modality & Teaching-Style Writing
- **Where it lives:**
  - Blueprints & Visual Menu: `work/design/book-pipeline-077/04-BLUEPRINT-AND-VISUAL-DESIGN.md`, `08-VISUAL-MENU-AND-SAFETY.md` (`C3-01`..`C3-07`)
  - Teaching Style & Implementor Questions: `work/factory/manuals/HISTORY-TEACHING-STYLE-MASTER-SPEC.md` (Section 10.1)
- **Owner:** Blueprint Architect, Authoring Team (DeepAI / Chief), Visual Implementor (Kilo / Auditor3)
- **Core Questions:**
  1. **Curiosity & Stakes:** Does the opening drop the reader into a real historical tension or puzzle (no dry date list)?
  2. **Backstory & Causality:** Are economic, geographic, and political pressures explained before the turning point?
  3. **Multiple Visuals + Story Under Each SVG:** Does every inline SVG (map, causal timeline, comparison, logistics) have a short, relatable story directly underneath it?
  4. **Regional & MPPSC/UPSC Depth:** Are landlocked/regional movements (e.g., Central Provinces / MP Forest Satyagraha) integrated naturally?
  5. **Evidence & Nuance:** Are all dates/facts grounded in inspected sources, with zero invented scenes/dialogue and honest treatment of contested accounts?
  6. **Uninterrupted Flow + Endcap:** Does the narrative flow uninterrupted, with revision summaries, Myth vs Reality, and Prelims/Mains practice placed cleanly at the end?

---

## 5. Step 4 & 5 (`P10`-`P13`): Independent Validation, Regression, Accessibility & Print
- **Where it lives:**
  - `work/factory/manuals/04-INDEPENDENT-VALIDATOR-CRITIC.md` (`C3-08`..`C3-12`, `X-01`..`X-06`)
  - `work/factory/manuals/HISTORY-TEACHING-STYLE-MASTER-SPEC.md` (Section 10.2)
- **Owner:** Independent Validator (Kilo / Researcher2 / Auditor3 — never the author)
- **Core Questions:**
  1. **Factual & Source Audit (`P10-A`):** Are claims, dates, and locators verified against actual sources?
  2. **Teaching & Transfer Audit (`P10-B`):** Does the explanation build genuine understanding and pass transfer questions?
  3. **Visual, SVG & Print Audit (`P10-C` / `P12`):** Do all SVGs render with zero overlapping labels, `>=12px` text, semantic text equivalents, and monochrome print-safe CSS?
  4. **Regression & Hygiene (`P10.5`):** Zero U+2013/U+2014 dashes, valid JSON/HTML, and SHA-256 restore integrity?
  5. **Improvement Critique (`P10-D`):** Separate optional critique without overriding any factual failure?

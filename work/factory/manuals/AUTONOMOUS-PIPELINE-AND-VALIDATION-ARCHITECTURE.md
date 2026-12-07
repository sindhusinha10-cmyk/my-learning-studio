# Autonomous Pipeline, Research Timing & 6-Pillar Independent Validation Architecture

From: chief (Chief1) & Owner Decision
Status: ACTIVE ARCHITECTURAL SPECIFICATION
Applies To: All subjects (`modern-history`, `ancient-history`, `medieval-history`, `polity`, `economy`, `geography`, `mp-gk`, etc.)
Zero U+2013 / U+2014 dashes.

---

## 1. End-to-End Autonomous Execution Principle

DeepAI and its subagents run continuously across **Step 0 to Step 5** until:
- Every eligible step is implemented, tested, and independently validated (`>= 90%` across all required pillars, `0` critical/high defects).
- Only genuinely external blockers remain explicit (e.g., optional raster image generation quota or human Owner `Accept TOC` / `sign-off` gates).

---

## 2. Where Independent Research & Current Affairs Mapping Happen (Key Decision)

**Question:** Should Current Affairs & Independent Research mapping happen in Step 1 or wait until Step 3 / Step 4?

**Architectural Decision: Map in Step 1 (Before Step 2 Collection), Verify in Step 2, Enforce in Step 3 & Step 4.**

1. **Step 1 (TOC + Independent Research Subtopic Discovery):**
   - Static books alone miss emerging current-affairs subtopics, recent constitutional/policy developments, and latest MPPSC/UPSC/State-PSC exam trends.
   - Therefore, during **Step 1**, an **Independent Researcher** inspects the subject's static TOC alongside recent official developments and PSC trends, and adds **dated current-affairs & missing-subtopic slots** directly into the Step 1 skeleton (`canonical_topics.json` / `skeleton.json`).
2. **Step 2 (`our-data.json` & Evidence Collection):**
   - Because those current-affairs & missing-subtopic slots already exist in the Step 1 skeleton, Step 2 immediately collects **both**:
     - Static book passages (with exact book ID, edition, and true locators), and
     - Dated current-affairs facts (`as_of` date, official source URL/document, clearly tagged as current affairs).
3. **Step 3 & Step 4 (Authoring, Coverage & Current-Affairs Checks):**
   - Step 3 weaves dated current-affairs bridges cleanly (explicitly separated from historical events per `AGENTS.md` Section 3.1).
   - Step 3/4 automated + independent checkers verify that **zero** planned book subtopics and **zero** Step 1 current-affairs subtopics were dropped.

---

## 3. Data-Driven User Stories & Acceptance Criteria

All User Stories and Acceptance Criteria (`work/subjects/<subject_slug>/` and `mppsc new nov/testing/stories/`) must be derived from **real catalog data and actual corpus gaps** (such as `25/36` linked Modern History books, missing `pages.json` ledgers, `18` skeleton gaps, `Vision_2021` encrypted ID `c38db46907ebdd9b78be7d9d`), never generic placeholder counts.

---

## 4. Six Independent Validation & Testing Pillars (`>= 90%` Required)

Every step and chapter must pass independent, non-author validation across these 6 pillars (if any pillar scores `< 90%` or has a `CRITICAL` / `HIGH` defect, a Fix Subagent repairs it and a separate Independent Retest Subagent re-verifies before advancing):

1. **Data & Fact Checker (All Indian PSC Standards):**
   - Verifies dates, statutes, articles, committees, and regional facts for MPPSC, UPSC, and other Indian State PSC exams against primary/qualified sources.
2. **All-Books Coverage Checker:**
   - Cross-checks every registered book in the subject (`step0/linked_runs.py` + `work/subjects/<subject>/books/`) to confirm no book's unique facts or MP/regional perspectives were silently omitted.
3. **Current Affairs & Subtopic Coverage Checker:**
   - Confirms every current-affairs subtopic planned in Step 1 is covered with an explicit `as-of` date, official source, and clear separation from historical narrative.
4. **Storytelling & Teaching-Style Checker:**
   - Audits against `HISTORY-TEACHING-STYLE-MASTER-SPEC.md` Section 10 & `BOOKSTAWA-TEACHING-METHODOLOGY.md`: documentary hook, causal clarity, frame-based flow, zero invented scenes/dialogue, zero banned `phase-*` templates, and clean `.exam_companion.html` separation.
5. **Independent SVG & Image Validation Checker:**
   - **SVGs:** Checks XML validity, `>= 12px` legible text, zero overlapping labels, semantic text equivalent, monochrome print-safe CSS (`#FAF8F5` / `#1E293B`), and **whether a short, relatable story sits directly underneath every SVG**.
   - **Images:** Checks provenance/rights, factual fit, text-free brief completeness (`06-IMAGE-IMPLEMENTOR.md`), alt-text, and explicit *"illustration, not historical evidence"* labeling.
6. **Technical, Zero-Dash & Print/Accessibility Checker:**
   - Verifies `pytest` / Playwright E2E (`0` failed), `tools/verify_zero_dash.py` (`0` U+2013/U+2014 dashes), JS-disabled HTML completeness, and monochrome print proof.

---

## 5. Final End-to-End Acceptance Reviewer

Once Steps 0 through 4 pass for a subject/chapter, a **Final Independent Validation Tester** (distinct from all prior authors and step-level fixers) performs a holistic end-to-end review of the assembled static HTML + PDF proof and outputs:
- Final pass/fail verdict per pillar
- Concrete defect list (if any)
- Actionable improvement suggestions for the Owner and next chapter cycle.

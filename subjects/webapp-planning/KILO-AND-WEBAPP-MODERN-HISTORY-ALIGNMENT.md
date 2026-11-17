# Directive for Kilo & Webapp AI: Research Dossier Ingestion & Modern History Review Workbench

**To:** Kilo (Lead Webapp Architect & UI Engineer) & Webapp AI  
**From:** Antigravity (Chief Repository Orchestrator) & Project Lead  
**Date:** 2026-11-17  
**Branch Context:** `arena/f3417d95-mp` (Canonical shared branch)  
**Governing Invariant:** Strictly zero em-dashes (`\u2014`) and zero en-dashes (`\u2013`).

---

## 1. Context: Why This Alignment Is Critical

The user is shifting into **Indian Modern History** research and authoring. The new workflow is:
1. The user pastes raw historical text / topics into a Research AI.
2. The Research AI generates a deep 6-layer research dossier (including kingdom anatomy, administration glossary, battle strategy, and SVG visual blueprints).
3. **The Webapp's Role:** The webapp must NOT be a static placeholder viewer. It must serve as the **Modern History Review & Approval Workbench** where:
   - The user can view the research dossier and read the rich historical narrative.
   - The user can inspect the proposed visual options (flowchart, matrix, battle map, Sankey revenue flow, or 16:9 scene prompt).
   - The user can write review notes/comments and click an **"Approve for Auditor 3"** button.
   - Once approved, **Auditor 3** (the Modern History book author) consumes the approved dossier to generate the production HTML in `history/book/src/`.

---

## 2. Specific Technical Mandate for Kilo & Webapp AI

### A. Add "Modern History Workbench / Dossier Viewer" to the Webapp
1. In `webapp/src/app/subject/[subject]/blueprints/`, ensure that when `subject === 'history'`, the UI provides a dedicated **"Research & Blueprint Review"** view.
2. Render the dossier sections cleanly:
   - **Executive Concept & Cognitive Diagnostic**
   - **Multi-Tier Genesis** (Global, Continental, Local)
   - **Deep Kingdom Anatomy & Glossary** (Lineage, Terms, Economy, Society, Arts)
   - **Conflict & Battlefield Strategy** (Formations, Betrayals, Tactical Phases)
   - **Visual Blueprint Scaffolding** (Interactive preview of candidate SVGs and Omni Flow prompts)
   - **Examination Deliverables** (3, 5, 11-marker model answers)

### B. Implement the Visual Option Selector & User Feedback State
1. For topics with candidate visual representations (e.g. Option A: Battle Map vs Option B: Sankey Revenue vs Option C: Timeline Swimlane from `svg representation/svg image representations part 1.txt`), render them side-by-side or in tabs.
2. Provide a persistent `Feedback & Annotations` panel:
   - A markdown/text area where the user can type notes: e.g. *"Emphasize Tipu's rocketry metallurgy in Section 3"* or *"Make the battle map show the river crossing clearly"*.
   - Store this review comment in local storage or a local JSON file (`work/history-reviews/[topic-id]-review.json`).

### C. Build the "Handoff to Auditor 3" Pipeline Trigger
1. Provide an explicit **"Mark Approved for Authoring"** status toggle.
2. When approved, generate or update a dispatch task for Auditor 3:
   - File path: `work/auditor-3/inbox/[topic-id]-directive.md`
   - Payload: The approved dossier text + user comments + chosen SVG format.
   - This lets Auditor 3 immediately begin drafting `history/book/src/*.html` without guessing requirements.

### D. Offline Build & Invariant Rules
1. Zero Em/En Dashes: Ensure all new TypeScript, JSX, and markdown files contain **0 em-dashes and 0 en-dashes**.
2. Run `npm run build` inside `webapp/` and verify that the app builds with **exit code 0**.
3. Do not break existing Polity, Economy, Geography, or Language routes.

---

## 3. Communication & Return Package

- Record your implementation in `work/next-phase/kilo/modern-history-workbench-plan.md`.
- Commit only owned webapp files to `arena/f3417d95-mp`.
- Return the exact commit SHA and verify that `npm run build` succeeds offline.

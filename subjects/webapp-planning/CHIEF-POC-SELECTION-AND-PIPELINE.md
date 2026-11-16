# Chief Architect POC Selection & Multi-Subject Verification Blueprint

**Branch**: rena/f3417d95-mp  
**Author**: Chief Orchestrator & Systems Architect  
**Purpose**: Define concrete, compact Proof-of-Concept (POC) topics across all target subjects to test the complete end-to-end pipeline (Textbook Extraction -> Research -> Blueprint -> Webapp -> Interactive Verification).  
**Zero-Dash Status**: Certified (0 em-dashes, 0 en-dashes).

---

## 1. Core POC Objectives

1. Verify that the webapp engine renders content across diverse subject domains (Polity, History, Economy, Geography, and Language) seamlessly.
2. Maintain high pedagogical fidelity without generating bloated chapters. Each POC covers **1 compact chapter / 2 focused topics** extracted directly from canonical reference sources into light, standalone test dossiers.
3. Strict Provider Constraint: Rely exclusively on free-tier community models (Kilo Auto Free Gateway, OpenRouter free models, Cloudflare Workers AI free tier). Zero paid API calls (NVIDIA NIM trial key preserved for emergency; no paid spend).

---

## 2. Subject POC Topic Selections (Chief Curated)

| Subject | Compact POC Topic / Subtopics | Canonical Reference Source | Why Selected |
| :--- | :--- | :--- | :--- |
| **Polity** | **Preamble & Philosophy of the Constitution**<br>Topic 1: Sovereign, Socialist, Secular, Democratic, Republic<br>Topic 2: Justice, Liberty, Equality, Fraternity & 42nd Amendment | M. Laxmikanth (Ch. 4) + CAD debates (Objective Resolution Dec 13, 1946) | High-yield conceptual anchor; ideal for testing interactive breakdown and term definitions in webapp. |
| **History** | **Revolt of 1857 in Central India (MP Focus)**<br>Topic 1: Outbreak & Leaders (Rani Laxmibai, Tatya Tope, Raja Shankar Shah)<br>Topic 2: Administrative Impact & Queen Victoria Proclamation 1858 | NCERT Modern India (Bipan Chandra) + Standard MP GK Archives | Compact, vivid regional narrative; tests SVG battle maps, timeline steppers, and MPPSC state exam traps. |
| **Economy** | **Inflation Dynamics & Monetary Policy**<br>Topic 1: Types of Inflation (Demand-Pull vs Cost-Push) & Measurement (WPI vs CPI)<br>Topic 2: RBI Policy Tools (Repo, Reverse Repo, CRR, SLR) | Ramesh Singh / StudyIQ Crux (Economy resources in repo) | Tests numeric formulas, visual monetary transmission mechanisms, and economic flowchart displays. |
| **Geography** | **Physiographic Divisions of Madhya Pradesh**<br>Topic 1: Central Highlands (Malwa Plateau & Bundelkhand)<br>Topic 2: Narmada-Son Valley & Satpura-Maikal Range | Standard MP Geography Reference Docs | Tests geographic regional comparisons, topography SVG visual cards, and soil/drainage matrices. |
| **Language (English)** | **Voice & Tense Transformations in Official Correspondence**<br>Topic 1: Active to Passive Voice Conversion in Governance<br>Topic 2: Tense Consistency & Precise Précis Rules | Standard General English Administrative Guides | Tests linguistic rules, side-by-side transformation cards, and error-spotting interactive widgets. |

---

## 3. Delegation Directives for Cline (Source Extractor & Dossier Builder)

Cline is tasked with generating the compact source packets:
1. Locate reference materials inside the repository (e.g., polity/resource/, history/resource/, economy/resource/).
2. Extract the designated 2 topics per subject into clean, markdown dossiers (or compact PDFs if requested):
   - Scope: 400 to 600 words per topic.
   - Required sections: Trigger (Context), Institutional Mechanics (Rules/Facts), Outcome (Analysis), and MPPSC Exam Traps.
3. Strictly enforce the Zero-Dash rule (0 em-dashes, 0 en-dashes).
4. Save extracted packets to subjects/<subject>/poc/ with commit SHA and source page citations.

---

## 4. End-to-End Pipeline Verification Criteria

Once the webapp (webapp/) is fully booted, each subject POC must verify:
- **Reader Display**: Markdown renders without layout shift; typography is clean.
- **Visual Twin**: Static SVG / Flowchart displays with proper caption and fallback text.
- **Interactive Retrieval**: Subtopic route (/subject/<subject>/blueprints/<id>) resolves without 404s.
- **Offline Integrity**: 100% buildable and viewable without active external network dependencies.

# Master Specification: Topic Blueprint Architecture and Multi-Agent Swarm Operating Protocol
# Authority: MPPSC Publication Repository Consensus
# Reference: book/audit/MASTER-BLUEPRINT-AND-SWARM-OPERATING-SPEC-01.md
# Punctuation Invariant: Strict Zero-Dash (0 En/Em Dashes)

================================================================================
PART 1: THE CORE CONVERSATION RECORD AND FORENSIC DIAGNOSIS
================================================================================

1.1 Historical Context and the Breakdown of Previous Builds
In previous development sprints across the repository, the multi-agent swarm accumulated over 326,000 words across 42 Polity chapters, yet the resulting material suffered from severe structural and pedagogical failures:
1. Complete Visual Starvation: Out of 32 core substantive teaching chapters in Polity, 27 chapters contained zero inline SVGs and zero visual figures. Students faced massive walls of unbroken legal text (ranging from 5,000 to 56,000 words) with no visual scaffolding.
2. Rigid Monolithic Formulas: The agents forced heterogeneous historical transitions, administrative bodies, and constitutional provisions into a single repetitive template (such as forced courtroom trials or mechanical checklists), destroying the natural logic of the subject.
3. Superficial Exam Trap Radars: Generic warning widgets occupied critical space instead of delivering deep, verifiable statutory and gazette evidence.
4. False Blueprints: Previous blueprints merely listed file headings, lines of code, and generic labels rather than acting as true architectural schematics.

1.2 The True Definition of a Topic Blueprint
As established in this review, a true pedagogical blueprint is NOT a table of contents, a file inventory, or a generic chapter outline. A blueprint is the complete, rigorous, step-by-step teaching and visual script for a topic:
- If a topic is given (e.g. The Regulating Act of 1773, The Cabinet Mission Plan, Article 21 Due Process, or MP PESA Rules 2022):
  1. Exhaustive Fact Ledger: Every historical date, official statute title, section number, monetary figure, committee vote, seat allocation, case citation, and primary gazette locator must be inventoried. Nothing is left as an approximation.
  2. Cognitive Sequence and Data Arrangement: The exact step-by-step sequence through which raw research is arranged so that a student moves effortlessly from the root historical/constitutional trigger to the legal machinery, the institutional crisis, and the modern constitutional output.
  3. Visual Scaffolding (SVGs and Images): Exactly where each inline SVG and image appears, what specific visual elements it contains, and how it directly explains the concept so text is not doing all the heavy lifting.
  4. Contemporary Legal Evolution (2022 to 2024): Pinned primary gazettes, recent statutory amendments, and Supreme Court judgments connecting historical provisions to living governance.
  5. MPPSC Examination Execution Blueprint: Model answers calibrated to the official examination pattern (3-markers, 5-markers, 11-markers) with rapid 45-second diagram sketches.

================================================================================
PART 2: THE 7-STEP MULTI-AGENT FACTORY PIPELINE
================================================================================

To eliminate hallucinations, circular revisions, and scope fatigue, all chapter creation across all subjects (Polity, History, Economy, English) must strictly follow this sequential 7-step assembly line:

```
[Step 1: Topic Decomposition] 
       │
       ▼
[Step 2: Deep Blueprint Creation] 
       │
       ▼
[Step 3: Peer AI Review & Refinement] 
       │
       ▼
[Step 4: Auditor Forensic Sign-Off] 
       │
       ▼
[Step 5: Visual Prompts & Asset Generation] ──> (Agents build inline SVGs; Omni creates scenes)
       │
       ▼
[Step 6: Data Assembly & Content Production] ──> (Deep explainability inspired by best coaching notes)
       │
       ▼
[Step 7: Final AC Verification & Acceptance]
```

Step 1: Topic and Subtopic Decomposition
- Take each chapter and decompose it into distinct, bite-sized atomic subtopics (target 500 to 800 words per subtopic part).
- Identify the core learning question for each subtopic part.

Step 2: Deep Topic Blueprint Creation
- The assigned authoring agent drafts the complete blueprint following the 7-Stage Blueprint Template:
  * Stage 1: Exhaustive Fact Ledger and Primary Locators.
  * Stage 2: Step-by-Step Data and Research Arrangement.
  * Stage 3: Step-by-Step Inline Static SVG Specification (with sr-only visual-twin).
  * Stage 4: Omni Flow 16:9 Historical Scene Prompt (zero typography, period-accurate).
  * Stage 5: Station 5: Verified Current Affairs (2022 to 2024 primary gazette/judgment).
  * Stage 6: State-Specific Madhya Pradesh Governance Nuances.
  * Stage 7: MPPSC Master Answer Lab (3, 5, 11-marker models with 45-second sketches).

Step 3: Peer AI Review and Collaborative Refinement
- The blueprint is shared with peer agents across branches.
- For example, Implementor 1 creates the Polity blueprint; Kilo and Cline review it to improve the visual scaffolding, add relatable real-world analogies, and ensure deep explainability inspired by the best coaching standards (StudyIQ evolutionary steppers, Bookstawa visual maps, Dr. Ankit Agrawal analogies, Aman Vashist syntax trees).

Step 4: Auditor Forensic Audit and Acceptance Criteria Sign-Off
- The Auditor agent (Auditor 1 for History, Auditor 2 for Economy, Auditor 3 for Modern MP, Chief Auditor for Polity) reviews the blueprint against primary sources and strict Acceptance Criteria (AC).
- The blueprint must receive formal auditor approval before a single line of production chapter text or HTML is written.

Step 5: Visual Engineering First (SVGs and Omni Flow Images)
- Before writing extensive text, the visual scaffolding must be engineered:
  * Static Inline SVGs: Created directly by the agents (Kilo, Cline, Implementor 1) with clean coordinates, high-contrast palette, and accessible `<div class="sr-only visual-twin">` text twins.
  * Historical Scene Plates: Created via Omni Flow from pre-formulated prompts with strict period accuracy (e.g. 1931 Swaraj Charkha flag for 1946 events, zero text inside imagery).

Step 6: Data Assembly and High-Explainability Chapter Writing
- The authoring agent writes the full production chapter in `src/`, integrating the approved data, visual SVGs, and scene plates.
- Content must be written with the highest explainability: concepts explained through everyday analogies, historical drama, and structured decision trees rather than unbroken walls of text.

Step 7: Final Acceptance Criteria Verification and Branch Merge
- The complete chapter is verified against the 12 technical repository gates:
  * `python tools/nodash.py` (Must return 0 en/em dashes).
  * Syntax checkers (`check_polity.py`, `check_chapter.py`, `check_english.py`).
  * Unit tests and regression fixtures.
- Once verified, the feature branch is merged into the central hub.

================================================================================
PART 3: BRANCH AND AGENT ALLOCATION MATRIX
================================================================================

To maintain branch hygiene and prevent git conflicts, responsibilities are partitioned as follows:

1. Chief Antigravity Hub (`arena/861081c9-mp`):
   - Central repository orchestrator, git merge coordinator, and CI/CD test runner.
   - Hosts master blueprint registers, StudyForge orchestrators, and verified fact caches.

2. Implementor 1 (`arena/fee670f7-mp`):
   - Lead author for Indian Polity & Governance.
   - Owns Step 1 (Decomposition) and Step 2 (Blueprint Creation) for Chapters 01a to 27.

3. Kilo and Cline (`arena/861081c9-mp`):
   - Technical Visual Engineers and Co-Authors.
   - Own Step 5 (Inline SVG creation with accessible twins) across all zero-SVG chapters.
   - Enhance pedagogical explainability, integrate everyday analogies, and run economy/english acceptance suites.

4. Central Researcher 1 (`arena/457a4487-mp`):
   - Primary Gazette and Archival Fact Locker.
   - Validates contested statutory dates, numbers, judgments, and MP government notifications (e.g. MP PESA Rules 2022, 16th FC S.O. 5533(E), Ladli Behna orders).

5. Omni Flow (Master Scene Plate Generator):
   - Generates 16:9 historical scene plates and institutional engravings.
   - Enforces strict period garments, zero typography, and historical flag accuracy.

6. Auditor Squad (Auditor 1, Auditor 2, Auditor 3):
   - Forensic auditors who verify blueprints and chapter outputs against primary sources and enforce the Zero-Dash rule.

================================================================================
PART 4: NON-NEGOTIABLE REPOSITORY INVARIANTS
================================================================================

1. Strict Zero-Dash Invariant:
   - ZERO em-dashes (Unicode U+2014) and ZERO en-dashes (Unicode U+2013).
   - Use standard hyphens, colons, semicolons, parentheses, or structured bullet lists.
   - Enforced by `tools/nodash.py` on all code, markdown, and HTML.

2. Static Publication Scope:
   - Pure HTML5 with @media print CSS.
   - ZERO JavaScript or dynamic DOM logic carrying teaching content.
   - Every page must be 100 percent complete with JavaScript disabled and must render cleanly to PDF and paper print.

3. Total Abolition of Exam Trap Radars:
   - Eradicate all superficial warning boxes.
   - Replace with Station 5: Deep Contemporary Evolution & Current Affairs (2022 to 2024 primary gazette and statutory analysis).

4. Canonical Attribution Only:
   - Sourced exclusively from official Constituent Assembly Debates, Gazette of India, Supreme Court law reports, and standard academic authorities (Dr. B.R. Ambedkar, Granville Austin, D.D. Basu, Dr. J.N. Pandey, M. Laxmikanth).
   - Prohibit citing or referencing third-party coaching handles or informal internet sources.



================================================================================
PART 5: DEFINITIVE USER DIRECTIVES AND OPERATIONAL MANDATES
================================================================================

Ratified on 13 November 2026:
1. Blueprint Format:
   - Formatted in both Markdown (.md) dossiers in `polity/blueprints/` and interactive HTML dashboards as applicable.
2. Granularity and Efficiency:
   - Every atomic sub-topic has its own dedicated blueprint.
   - One AI authors the blueprint, peer agents refine it, auditor validates it against facts and acceptance criteria, and implementation proceeds immediately without bureaucratic stalling.
3. Unconstrained Explanatory Freedom:
   - No forced or rigid templates. The authoring AI decides the best pedagogical vehicle dynamically for each specific topic (historical narratives, actual incident breakdowns, relatable everyday analogies, visual timelines, dilemma chambers).
4. Swarm Roaming Allocation:
   - Chief Antigravity, Kilo, Cline, and iCline possess cross-branch roaming authority to assist, review, code SVGs, and merge code across all branches.
   - Specialist agents (Implementor 1 on `arena/fee670f7-mp`, Auditor 1 on `arena/edcf8c4f-mp`, Auditor 3 on `arena/74dbb66f-mp`, Researcher 1 on `arena/457a4487-mp`) remain anchored to their assigned branches.
5. Visual Diversity:
   - Total visual freedom: Deploy single high-impact scene plates, multiple visual scenes where warranted, technical inline SVGs, infographics, comic narrative panels, and tactical storyboards.
6. Deep Current Affairs (2020 to 2024 and Beyond):
   - 2020 to 2024 major incidents covered.
   - 2024 onwards covered in exhaustive, granular detail.
   - Current affairs must be treated as a substantive standalone topic with full statutory sections and ratio decidendi, not generic summaries.
7. Mains Exam Priority:
   - Heavy focus on detailed Mains answer models (for UPSC and State PSCs) covering the complete syllabus with reproducible diagrams ready for the exam hall.
8. Natural Curriculum Progression:
   - No dictating or asking which topic to pick. Work proceeds in natural syllabus order, beginning with the foundations of Constitutional History in Chapter 01.

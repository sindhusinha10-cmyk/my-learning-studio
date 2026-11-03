# Repository Agent Operating Rules & Multi-Agent Architecture

## 0. Book Only Scope Invariant
- The MPPSC Book is a static publication project governed by `book/BOOK-ONLY-REALIGNMENT-01.md` and inventoried in `book/CHAPTER-INVENTORY-01.tsv`.
- Never create or extend Three.js, WebGL, GLB, GLTF, FBX, OBJ, Blend, mascot, character rig, skeletal rig, animation, video, interaction visualizer or application engine work for the book.
- The canonical digital book surface is static HTML with `@media print` CSS and a PDF proof. No JavaScript runtime logic or dynamic DOM interaction may carry teaching content.
- Every teaching visual must be a static table, list, timeline, flowchart, mind map, graph, SVG figure or print safe illustration. Every teaching page must remain complete with JavaScript disabled and must carry its content to print.
- This section supersedes any older instruction that calls for an interactive visual component.

## 1. Strict Source & Attribution Invariant
- **Strictly Prohibited**: Never mention, cite, reference, or borrow phrasing from any third-party YouTube channels, unverified online tutoring channels, or informal coaching handles (such as "Bookstawa" or similar). 
- **Canonical Sources Only**: All legal, constitutional, and historical data must be derived exclusively from:
  1. The Constituent Assembly Debates (CAD) official reports.
  2. The Constitution of India (Official Ministry of Law and Justice publication).
  3. Canonical academic authorities: Dr. B.R. Ambedkar's writings, Granville Austin (*The Indian Constitution: Cornerstone of a Nation*), D.D. Basu (*Introduction to the Constitution of India*), Dr. J.N. Pandey (*Constitutional Law of India*), and M. Laxmikanth (*Indian Polity* 7th/8th Edition).
  4. Standard State PSC and UPSC archives (MPPSC past 15-year papers, Ghatna Chakra, standard reference compilations).
- **Proactive Sanitization**: If any legacy draft, prompt, or test file mentions third-party channels or YouTube handles, agents must immediately scrub them and replace them with standard canonical references.

## 2. Punctuation Invariant: Zero-Dash Rule
- **Zero Em-Dashes and En-Dashes**: Never use the em-dash character (`—`) or en-dash character (`–`) in any prose, markdown, or HTML copy. 
- Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet points instead.

## 3. Pedagogical Architecture & Presentation
- **No Monolithic Paragraph Walls**: Never present complex legal or historical phases as unbroken walls of text. Every phase must be subdivided into:
  - **Trigger** (The crisis or historical catalyst)
  - **Mechanism** (The institutional rule, seat formula, or legal machinery)
  - **Outcome** (The formal resolution or constitutional output)
  - **Exam Trap** (Nuances and pitfalls specifically tested by MPPSC / UPSC)
- **Visual-First Layouts**: Every stage must be accompanied by explicit visual scaffolding:
  - Static numbered process steppers and timeline cards.
  - SmartArt style SVG diagrams (radial trees, flowcharts, seat matrices).
  - High-fidelity historical scene cards with callouts for key figures and institutional settings.
  - Exam-practical hand-drawn style diagrams (45-second ballpoint sketches for 5-marker and 11-marker answer writing).
- **Hierarchical Headings**: Headings must be assertive, distinct, and cleanly tiered (H1 for chapter, H2 for major institutional modules, H3 for statutory mechanisms, H4 for specific exam clauses).

## 4. Multi-Agent Pipeline & Collaboration Protocol

To eliminate circular revisions, hallucination, and scope fatigue, all chapter creation follows an automated 5-step multi-agent factory:

```
[Step 1: Python Extraction] ──> [Step 2: Claude Research] ──> [Step 3: Arena Blueprint] ──> [Step 4: Antigravity Assembly] ──> [Step 5: Arena Validation]
  (Antigravity scans PDFs)         (Fills Gaps & MP nuance)      (Structures Parts & SVGs)     (Builds HTML & Image links)        (Audits & Scores 100/100)
```

### Agent Division of Labor:
1. **Antigravity (Local System & Repository Orchestrator)**:
   - Writes and executes Python extraction scripts across reference PDFs in `polity/resource/`.
   - Compiles raw textbook data into a single consolidated Markdown dossier per chapter (`01-raw-extracted-sources.md`).
   - Acts as the central Git synchronization hub across all Arena AI branches, ensuring conflict-free merges and consistent repo state.
   - Compiles final HTML pages, integrates SVG diagrams, links visual assets from `image repo/`, and enforces styling.
2. **Agent 1: Claude Direct Chat (Research & Gap Extraction Engine)**:
   - Receives raw extracted textbook dossiers.
   - Conducts targeted research: finds missing subaltern/tribal revolts, state-specific MPPSC facts, landmark Supreme Court judgments, CAD debates, and contemporary constitutional developments.
   - Outputs structured supplementary research (`02-supplementary-research.md`).
3. **Agent 2: Arena AI Architect (Structuring & Blueprint Specialist)**:
   - Consolidates raw extractions with Claude's supplementary research.
   - Subdivides the chapter into modular parts (target ~550 words per part).
   - Specifies visual blueprints for each sub-topic: which concept requires an SVG flowchart, a static numbered stepper, an 11-marker hand-drawn diagram, or a 16:9 historical scene plate.
   - Outputs the master chapter blueprint (`03-chapter-blueprint.md`).
4. **Agent 3: Arena AI Validator (The Chief Auditor)**:
   - Conducts independent forensic audits of generated chapters against primary sources and PDF page numbers.
   - Enforces strict compliance with the Zero-Dash rule, canonical attribution, and the 6-pillar jurisprudential model.
   - Issues a definitive 100-mark evaluation scorecard with line-by-line patch directives.
5. **Image Generation (Omni Flow & Antigravity Fallback)**:
   - Master scene prompts are executed via Omni Flow.
   - Prompts strictly mandate: zero typography/text inside images, period-accurate garments and flags (e.g. 1931 Swaraj Charkha flag for 1946 events), and vintage political cartoon engraving style.
   - Antigravity serves as fallback generator and image patcher when models introduce historical anachronisms.

## 5. Git and Branch Hygiene
- Do not create superfluous batch files or run hanging background loops.
- Arena AI agents work across feature branches; Antigravity pulls remote branches, verifies integrity, resolves merge conflicts, and maintains clean synchronization with `origin/arena/fee670f7-mp`.
- Master blueprints, gap analyses, and prompts reside in `polity/prompts/`.
- Generated visual assets reside in `image repo/` and `polity/assets/img/`.
- Rendered production textbook modules reside in `polity/book/`.

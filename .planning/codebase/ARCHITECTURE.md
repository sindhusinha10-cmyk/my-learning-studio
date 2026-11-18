<!-- refreshed: 2026-11-18 -->
<Architecture>
**Analysis Date:** 2026-11-18

## System Overview

```text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                 CONTROL & REVIEW PLANE                                 │
│                                                                                        │
│   Next.js 14 WebApp (`webapp/`)              FastAPI Service Bridge (Port 8095)        │
│   - Curriculum Dashboard: `src/app/`         - Backend stats & pipeline status         │
│   - POC Topic Viewer: `src/app/subject/`     - Polity knowledge search: `polityApi.ts` │
│   - Monaco Editor & ReactFlow Blueprints     - Next.js Proxy Rewrites (`next.config.js`)│
└───────────────────────────────────────────┬────────────────────────────────────────────┘
                                            │ Dispatches / Inspects
                                            ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              EVIDENCE & INQUIRY PLANE                                  │
│                                                                                        │
│   Authoritative Shelf (`polity/resource/`, `history/resource/`)                       │
│   - Primary CAD, Constitution of India, Laxmikanth, NCERT, Spectrum, Bipan Chandra    │
│                                           │
│   Dual-Layer RAG Engine (`architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md`)│
│   ├── Layer A: Recall Index (SQLite FTS5 lexical search & candidate retrieval)         │
│   └── Layer B: Verification Layer (Physical PDF page + printed page locator check)    │
│                                           │
│   Atomic Claim Ledgers & Packets (`work/topics/<topic_id>/evidence/`, `work/researcher-2/`)
└───────────────────────────────────────────┬────────────────────────────────────────────┘
                                            │ Supplies Verified Evidence
                                            ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                          PRODUCTION PIPELINE & REVIEW PODS                             │
│                                                                                        │
│   StudyForge Production Line (S0-S8) (`tools/pipeline.py`, `polity/PIPELINE.md`)       │
│   [S0 Input] -> [S1 Extract] -> [S2 Analyse] -> [S3 Split] -> [S4 Blueprint]           │
│         -> [S5 Approval Gate] -> [S6 Generate] -> [S7 Validate] -> [S8 Export]        │
│                                                                                        │
│   Multi-Agent Review Pods (`book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md`)  │
│   - Researcher 1 (Curriculum & Questions)  │  - Auditor 1 (Source & Locator Fidelity)  │
│   - Researcher 2 (Evidence & Claims)       │  - Auditor 2 (Cognitive Transfer Probes)  │
│   - Implementor 1 (HTML/SVG Authoring)     │  - Auditor 3 (Technical & Accessibility)  │
└───────────────────────────────────────────┬────────────────────────────────────────────┘
                                            │ Compiles & Verifies
                                            ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                       PUBLICATION PLANE (CANONICAL BOOK SURFACE)                       │
│                                                                                        │
│   Static Multi-Volume Books (`[volume]/book/src/` -> compiled `[volume]/book/`)        │
│   - Volume 1: Polity & Governance (`polity/book/src/`)                                 │
│   - Volume 2: History of India & MP (`history/book/src/`)                              │
│   - Volume 3: General English (`language/english/book/src/`)                           │
│   - Volume 4: Economy of India & MP (`economy/book/src/`)                              │
│                                                                                        │
│   Format Contract (`book/BOOK-ONLY-REALIGNMENT-01.md`):                                │
│   - Pure HTML5 + `@media print` CSS + PDF Proof                                        │
│   - ZERO client-side JavaScript for teaching content                                   │
│   - Accessible Visual Twins (`<div class="sr-only visual-twin">`) beside all SVGs      │
│   - Strict Zero-Dash Invariant (0 em-dashes, 0 en-dashes)                              │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

## Component Responsibilities

| Component | Responsibility | File |
|-----------|----------------|------|
| Book Builder & Compiler | Compiles `[volume]/book/src/*.html` into distribution `[volume]/book/*.html`, runs Zero-Dash scanner, and verifies print CSS | `tools/build_book.py` |
| Pipeline Orchestrator | Enforces StudyForge S0-S8 stage gating (`analyze`, `split`, `blueprint`, `approve`, `status`, `validate`) | `tools/pipeline.py` |
| Zero-Dash Validator | Scans files and trees for forbidden Unicode dashes (`\u2014`, `\u2013`), enforcing standard hyphens, colons, or parentheses | `tools/nodash.py` |
| SVG Visual Kit | Generates standardized, accessible, print-ready SVG diagrams across 9 relational archetypes (ladder, flow, timeline, tree, matrix, etc.) | `tools/figkit.py` |
| Reference Shelf Auditor | Cross-examines drafted chapters against reference shelf PDF locators to ensure 100% statutory and factual coverage | `tools/audit_books.py` |
| Master Unified Architecture | Master contract governing the sovereign multi-subject OS, data contracts, Dual-Layer RAG, and quality review pods | `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md` |
| Book Realignment Directive | Mandatory constitutional directive mandating static HTML/print surface and eliminating 3D/animation/WebGL scopes | `book/BOOK-ONLY-REALIGNMENT-01.md` |
| Chapter Inventory Register | Authoritative tracking ledger for all chapters across all four volumes with commit and audit states | `book/CHAPTER-INVENTORY-01.tsv` |
| 21-Phase Protocol Standard | Complete 21-stop production pipeline and 5 question flows (Flow G, S, C, T, B) governing chapter authoring | `work/MASTER-UNIFIED-PHASE-PROTOCOL.md` |
| Historical Lessons Dossier | Forensic analysis of past pipeline failure modes (ocean-boiling, fake page math, template traps, circular waiting) | `work/FACTORY-LANDSCAPE-AND-LESSONS-LEARNED.md` |
| WebApp Dashboard & Monitor | Next.js App Router client dashboard monitoring volume progress, backend stats, and free AI model router | `webapp/src/app/page.tsx` |
| WebApp Subject Router | Subject-level routing adapter resolving canonical topic IDs and syllabus hierarchies | `webapp/src/app/subject/[subject]/page.tsx` |
| WebApp POC Topic Viewer | Client view rendering multi-subject proof-of-concept topics with Zero-Dash compliance | `webapp/src/app/subject/[subject]/poc/[topicId]/page.tsx` |
| Backend Integration Bridge | Client/Server HTTP adapter connecting Next.js to FastAPI Polity server on port 8095 | `webapp/src/lib/polityApi.ts` |
| Multi-Subject POC Registry | Static catalog of POC curriculum topics across Economy, Geography, History, Language, and Polity | `webapp/src/lib/subjectPocData.ts` |
| Reverse Proxy Rewrites | Next.js configuration proxying `/api/polity/*` and `/polity-book/*` to backend daemon | `webapp/next.config.js` |
| History Volume Blueprint | Architecture, module breakdown (H01 to H28), and acceptance criteria for Volume 2 | `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md` |
| Polity Pipeline Specification | Operational specification for StudyForge flow on Indian Polity | `polity/PIPELINE.md` |

## Pattern Overview

**Overall:** Three-Plane Decoupled Architecture with Sovereign Topic Packs and Stage-Gated Multi-Agent Verification

**Key Characteristics:**
- **Decoupled Planes of Execution:** Clear isolation between the Evidence Plane (Python / local PDF extraction / SQLite FTS5), Control Plane (Next.js 14 / TypeScript / FastAPI), and Publication Plane (Pure Static HTML5 / Print CSS).
- **Zero-JS Static Publication Invariant:** The digital book surface has zero JavaScript runtime dependencies for curriculum delivery. Content, visuals, tables, and exam traps are fully readable and printable offline.
- **Dual-Layer RAG Separation:** Lexical/vector retrieval (Layer A) is strictly separated from factual verification (Layer B). A search score or high ranking never establishes truth without physical page inspection.
- **Stage-Gated Authoring (No Approved Blueprint, No Prose):** Production cannot jump from topic list to prose drafting. Every unit passes from source analysis (S2) to part splitting (S3) to visual blueprint (S4) to explicit approval (S5) before writing begins.
- **Strict Independence of Pod Roles:** Authors never accept their own work. Reviewers (Auditors 1, 2, and 3) do not edit the artifacts they judge. Unexecuted checks remain explicitly marked `NOT RUN`.

## Layers

**Publication Layer (Static Digital Book Surface):**
- Purpose: Delivers the canonical, readable, and printable textbook modules to MPPSC/UPSC students.
- Location: `polity/book/src/`, `polity/book/`, `history/book/src/`, `history/book/`, `economy/book/src/`, `language/english/book/src/`
- Contains: Semantic HTML5 articles (`<article class="topic-page">`), inline SVGs with accessible `<div class="sr-only visual-twin">` twins, print-optimized CSS (`@media print`), exam trap tables, and Mains model answers.
- Depends on: Output of production build scripts (`tools/build_book.py`).
- Used by: Learners, examiners, PDF rendering engines (Puppeteer/wkhtmltopdf), and Review Studio.

**Evidence & Knowledge Layer:**
- Purpose: Maintains immutable source PDF repositories, extracts textual corpora, indexes candidates, and tracks verified atomic claims with physical PDF page locators.
- Location: `polity/resource/`, `history/resource/`, `polity/corpus/`, `work/topics/<topic_id>/evidence/`, `work/researcher-2/knowledge-base/`
- Contains: Reference PDFs (Constituent Assembly Debates, official Constitution, Laxmikanth, NCERT, Bipan Chandra, Spectrum, Ramesh Singh), raw extracted text, SQLite FTS5 databases, YAML claim records, source registers, and gap registers.
- Depends on: Local file storage and Python extraction utilities (`tools/corpus.py`, `tools/extract_chapter.py`).
- Used by: Researcher agents, Auditor 1 (Source Fidelity), and blueprint planners.

**Production & Verification Tooling Layer:**
- Purpose: Provides CLI automation for the StudyForge S0-S8 pipeline, automated audits, Zero-Dash scans, SVG figure generation, and multi-volume compilation.
- Location: `tools/`, `work/`
- Contains: Python scripts (`tools/pipeline.py`, `tools/build_book.py`, `tools/nodash.py`, `tools/figkit.py`, `tools/audit_books.py`), phase protocols (`work/MASTER-UNIFIED-PHASE-PROTOCOL.md`), and repair routines.
- Depends on: Python 3 standard library, `re`, `hashlib`, `argparse`.
- Used by: Antigravity orchestrator, autonomous agents, and CI build scripts.

**Control & Review Layer (WebApp & Dashboard):**
- Purpose: Provides visualization of curriculum progress, topic blueprint rendering, Review Studio inspection, and routing orchestration across curriculum subjects.
- Location: `webapp/`
- Contains: Next.js 14 App Router application (`src/app/`), UI components (`src/components/`), TypeScript data models (`src/lib/`), Tailwind CSS styling, and proxy configurations.
- Depends on: Node.js, Next.js, React, Tailwind CSS, Monaco Editor, ReactFlow, and optional FastAPI server (`127.0.0.1:8095`).
- Used by: System operators, curriculum reviewers, and editorial leads.

## Data Flow

### Primary Content Production Path (From Reference PDF to Released Chapter)

1. **Source Registration & Intake (S0/P1):** Reference PDF is placed in `[subject]/resource/`, hashed (SHA-256), and registered with physical PDF page count in `source-register.yaml` (`tools/pipeline.py:44`).
2. **Corpus Extraction & Ledger (S1/P1.5):** Text is extracted into atomic page chunks with physical PDF page and printed page numbers (`tools/corpus.py:20`).
3. **Source Analysis (S2/P3):** Source corpus is analyzed for word count, Articles, cases, dates, and cognitive gaps, generating `01-analysis.md` (`tools/pipeline.py:58`).
4. **Part Splitting (S3/P4):** Topic is split into modular stations/parts of target ~550 words, generating `02-parts.md` (`tools/pipeline.py:120`).
5. **Blueprint Creation (S4/P5):** Each part is assigned source pages to read first, block structures (Trigger, Mechanism, Outcome, Exam Trap), and SVG diagram archetype from `tools/figkit.py`, generating `03-blueprint.md` (`tools/pipeline.py:180`).
6. **Approval Gate (S5):** Human lead or Auditor signs off on the blueprint in `approvals.json`. `tools/pipeline.py gate <key>` enforces that no prose generation can begin without this gate passing (`tools/pipeline.py:240`).
7. **Prose Drafting & Visual Generation (S6/P6/P7):** Implementor authors static HTML following the "Smart Friend" pedagogical tone, inserting inline SVGs with adjacent visual twins (`<div class="sr-only visual-twin">`) (`tools/figkit.py:10`).
8. **Forensic Multi-Lane Verification (S7/P10):**
   - Auditor 1 verifies claim locators against physical PDF pages (`work/researcher-2/WAVE-01-AUDITORS-VERIFICATION-PROTOCOL.md`).
   - Auditor 2 executes cognitive transfer probes (TX1-TX8) (`architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md:1159`).
   - Auditor 3 scans for zero em/en-dashes, HTML well-formedness, and print CSS compliance (`tools/nodash.py`).
9. **Compilation & Multi-Volume Release (S8/P13):** `tools/build_book.py --volume all` scans all files, verifies Zero-Dash compliance, compiles `[subject]/book/src/*.html` into distribution files `[subject]/book/*.html`, and refreshes table of contents navigation.

### Secondary Flow: WebApp Control & Review Inspection

1. **Client Request:** Browser requests `/subject/history/poc/1858-proclamation-impact` or `/subject/polity/blueprints` (`webapp/src/app/subject/[subject]/poc/[topicId]/page.tsx:1`).
2. **Topic & Alias Resolution:** `resolveAlias()` maps route alias to canonical `topic_id` (`history-1858`) via `webapp/src/lib/subjectPocData.ts`.
3. **Backend Status Proxying:** Webapp client fetches operational metrics from FastAPI on port 8095 through Next.js rewrites in `webapp/next.config.js:8` via `webapp/src/lib/polityApi.ts:50`.
4. **Review Studio Rendering:** Page displays topic metadata, visual plans, claims ledger, and offline static preview.

**State Management:**
- Static, append-only file ledgers: `book/CHAPTER-INVENTORY-01.tsv`, `work/topics/<topic_id>/checkpoint.json`, `work/topics/<topic_id>/events.jsonl`.
- No mutable centralized database server is required to read or publish the books.
- Webapp client state is managed via React hooks (`useState`, `useEffect`) and pure props; build-time data is loaded via static TypeScript registries (`webapp/src/lib/subjectPocData.ts`).

## Key Abstractions

**Sovereign Topic Pack:**
- Purpose: Autonomous, self-contained unit of curriculum knowledge containing charter, evidence, blueprint, content revisions, visual records, and review verdicts.
- Examples: `work/topics/history-1858/`, `work/topics/polity-art136/`, `work/researcher-2/knowledge-base/topics/history-1858/`
- Pattern: Modular File-Based Component / Sovereign Package.

**Visual-Twin Pattern:**
- Purpose: Guarantees 100% accessibility and print fidelity by pairing every visual diagram with a direct semantic text equivalent.
- Examples: `work/topics/polity-art136/visuals/slp-decision-tree.twin.html`, `work/topics/history-modern/h16/visuals/H16-S2-VISUAL-TWIN.md`
- Pattern: Twin Object / Accessible Mirror. `<figure class="visual"><svg ...></svg><div class="sr-only visual-twin">...</div></figure>`.

**Five Question Flows (Flows G, S, C, T, B):**
- Purpose: Governs every production phase with cognitive inquiry, preventing passive text generation.
- Examples: `work/MASTER-UNIFIED-PHASE-PROTOCOL.md:42`, `speckit/history/module-17b-crown-rule/01-SPECIFICATION.md`
- Pattern: State Machine / Invariant Hook (Goal, Self-Inquiry, Confusion, Tests, Betterment).

**Review Lane Verdict:**
- Purpose: Structured result of an independent pod evaluation without score averaging.
- Examples: `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md:207`
- Pattern: Value Object: `type Verdict = "PASS" | "FAIL" | "BLOCKED" | "NOT_RUN" | "NOT_APPLICABLE"`, accompanied by `limits: string[]`.

## Entry Points

**Multi-Volume Book Compiler:**
- Location: `tools/build_book.py`
- Triggers: Invoked via CLI (`python tools/build_book.py --volume all` or `--volume polity`) during release cycles.
- Responsibilities: Validates Zero-Dash rule, copies HTML from `src/` to distribution root, ensures print CSS rules, and reports status.

**StudyForge Pipeline CLI:**
- Location: `tools/pipeline.py`
- Triggers: Invoked via CLI (`python tools/pipeline.py <analyze|split|blueprint|approve|validate> <chapter_key>`).
- Responsibilities: Manages stage transitions S2 through S7; acts as the hard mechanical gate between planning and writing.

**Next.js WebApp Server:**
- Location: `webapp/src/app/page.tsx` & `webapp/src/app/layout.tsx`
- Triggers: Started via `npm run dev` or `npm run build && npm run start`.
- Responsibilities: Serves dashboard UI, proxies backend API requests, and provides interactive inspection of blueprints and POCs.

**Static Book Distribution Index:**
- Location: `polity/book/index.html` & `polity/book/read.html`
- Triggers: Opened directly in any web browser or served via static HTTP server (`python -m http.server`).
- Responsibilities: Provides zero-dependency offline textbook navigation across all chapters.

## Architectural Constraints

- **Book-Only Static Scope Invariant:** Under `book/BOOK-ONLY-REALIGNMENT-01.md`, Three.js, WebGL, 3D meshes (GLTF/GLB/OBJ), skeletal character rigs, animation engines, and dynamic DOM teaching scripts are strictly forbidden. All teaching content must be delivered via static HTML, SVG, and CSS.
- **Zero-Dash Rule:** Under `AGENTS.md` and repository-wide constraints, em-dashes (`\u2014`) and en-dashes (`\u2013`) are strictly prohibited in prose, code, SVGs, and markdown. Only standard ASCII hyphens (`-`), colons, or parentheses are permitted.
- **Opened-Source & Real Locator Rule:** A claim cannot be marked `SOURCE_VERIFIED` based on model consensus or external summaries. It must be verified against an opened physical PDF page and observed printed page label. Inferred page math (`15 + ch * 15`) is strictly prohibited.
- **Independent Acceptance Rule:** Authors never accept their own work. Implementor 1 cannot act as Auditor 1; Reviewers do not edit the artifacts they judge. Unexecuted checks must be recorded as `NOT RUN`.
- **Offline & Print Completeness:** Every teaching page must remain 100% complete with JavaScript disabled and must carry all text, figures, and model answers cleanly into standard A4 print/PDF proof.

## Anti-Patterns

### Whole-Library Indexing Loop ("Boiling the Ocean")

**What happens:** Attempting to hash, index, and build search vectors across all 200+ library PDFs at once before delivering a single verified topic chapter.
**Why it's wrong:** Exhausts context, creates endless status CSV files, causes agent stalls, and delays publication.
**Do this instead:** Work strictly in topic-bounded slices (10 to 20 pages per turn) as demonstrated in `work/topics/history-1858/` and documented in `work/FACTORY-LANDSCAPE-AND-LESSONS-LEARNED.md:34`.

### Hallucinated Fallback Page Math

**What happens:** Generating calculated locator values when a physical PDF page was not opened (e.g. `pdf_page = 15 + chapter_num * 15`).
**Why it's wrong:** Produces fraudulent citations that fail audit and corrupt the credibility of official examination materials.
**Do this instead:** Visually open the PDF, confirm the physical page number and the printed page label, or mark the claim `UNVERIFIED` as mandated in `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md:54`.

### Interactive Teaching Widgets Carrying Primary Content

**What happens:** Hiding answers, mechanisms, or explanations behind JavaScript click handlers, accordion toggles, or dynamic Canvas/WebGL visualizers.
**Why it's wrong:** Fails the static publication invariant, breaks `@media print` PDF generation, and leaves offline or print readers with missing curriculum.
**Do this instead:** Present mechanisms using semantic HTML steppers, tables, or static inline SVGs with adjacent visual twins (`architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md:51`).

### Self-Acceptance and Averaged Verdicts

**What happens:** An authoring agent scoring its own chapter 100/100 or combining a failed source audit with high visual marks to report an overall "85% PASS".
**Why it's wrong:** Masks consequential factual errors and breaks the chain of forensic verification.
**Do this instead:** Route artifacts to independent Auditor pods; record discrete, non-averaged lane verdicts (`SOURCE`, `TEACHING`, `LEARNER`, `TECHNICAL`, `RELEASE`) where any open consequential failure results in `BLOCKED` (`architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md:1121`).

## Error Handling

**Strategy:** Fail-closed gate validation and revision-bound defect routing.

**Patterns:**
- **Mechanical Pipeline Gates:** `tools/pipeline.py gate <key>` returns exit code 1 if `approvals.json` lacks approval for any part, immediately stopping downstream prose generation.
- **Zero-Dash Pre-Distribution Gate:** `tools/build_book.py` scans all HTML files for Unicode `\u2014` and `\u2013`; if detected, distribution copy stops and lists line numbers.
- **Dependency Isolation:** A blocked claim blocks only its direct dependent passages or visuals; independent stations and topics continue safe progression (`architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md:46`).
- **Graceful Control Plane Degradation:** If the FastAPI backend (port 8095) is offline, `webapp/src/lib/polityApi.ts` catches the network error, returns `null`, and the webapp falls back to static client-side registries without crashing.

## Cross-Cutting Concerns

**Logging:** File-based, append-only event streams (`events.jsonl`, `checkpoint.json`) and structured markdown audit logs (`14-book-audit.md`, `RETURN.json`).
**Validation:** Regex-based AST and character scans (`tools/nodash.py`), XML well-formedness checks for SVGs, and cross-source locator verification against physical PDF page limits.
**Authentication:** Zero remote provider credentials or external authentication required for core static book publishing; all tools execute locally in-workspace.

---

*Architecture analysis: 2026-11-18*

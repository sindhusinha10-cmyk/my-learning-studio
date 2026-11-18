<Codebase Structure>
**Analysis Date:** 2026-11-18

## Directory Layout

```
mppsc-avd/
├── .planning/                              # GSD planning directory and codebase maps
│   └── codebase/                           # Codebase mapping artifacts (ARCHITECTURE, STRUCTURE, etc.)
├── architecture/                           # Authoritative system architectures and synthesis specs
│   ├── MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md  # 1,411-line master architectural contract
│   ├── kimi for webapp.md                  # Kimi core architecture reference input
│   └── rag claude for webapp.md            # Claude RAG architecture reference input
├── book/                                   # Repository-level governance, inventories, and realignment
│   ├── BOOK-ONLY-REALIGNMENT-01.md         # Mandatory directive: static HTML only, no 3D/JS engines
│   ├── CHAPTER-INVENTORY-01.tsv            # Master 66-row chapter inventory across all 4 volumes
│   ├── MASTER-ALL-VOLUMES-SYNCHRONIZED-EXECUTION-PLAN-02.md # Multi-volume sync plan
│   └── MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md   # Multi-agent role specification
├── decisions/                              # Architectural Decision Records (ADRs)
│   ├── DR-1858-001-AUTHORITY-AND-DEVIATIONS.md # Precedence of sources and ledgers
│   └── DR-1858-002-PROGRESSION-R4.md       # Revision 4 review and progression gates
├── history/                                # Volume 2: History of India & Madhya Pradesh
│   ├── book/                               # Distribution compiled HTML pages (01 to 28)
│   │   └── src/                            # Canonical authoring HTML manuscripts (H01 to H28)
│   ├── prompts/                            # Agent execution directives and SVG specifications
│   ├── resource/                           # Reference textbook PDFs (Spectrum, NCERT, Bipan Chandra)
│   ├── speckit/                            # Chapter-level inquiry specifications and task lists
│   └── work/                               # Raw extracted sources, module blueprints, and test suites
├── polity/                                 # Volume 1: Indian Polity and Governance
│   ├── book/                               # Distribution compiled HTML pages (01a to 29e)
│   │   ├── src/                            # Canonical authoring HTML manuscripts
│   │   ├── index.html                      # Offline reading portal and course index
│   │   └── read.html                       # Split-view reader interface
│   ├── corpus/                             # Extracted plain-text sources per chapter (e.g. 08-laxmikanth.txt)
│   ├── resource/                           # Authoritative PDFs (CAD reports, Constitution, Laxmikanth)
│   ├── work/                               # Stage work folders (NN/01-analysis, 02-parts, 03-blueprint, etc.)
│   ├── COVERAGE.md                         # Syllabus coverage matrix
│   ├── PIPELINE.md                         # StudyForge S0-S8 operational guide
│   └── TEACHING-SYSTEM.md                  # Pedagogical guide (Trigger, Mechanism, Outcome, Trap)
├── economy/                                # Volume 4: Indian Economy and Madhya Pradesh
│   ├── book/                               # Distribution compiled displays
│   │   └── src/                            # Canonical authoring HTML displays (01, 02, etc.)
│   ├── reference/                          # Official economic datasets and survey deposits
│   └── speckit/                            # Display crosswalks and unit checks
├── language/                               # Volume 3: General English and Composition
│   └── english/                            # English grammar, composition, and translation modules
│       ├── book/                           # Distribution and source HTML chapters
│       └── CONSOLIDATION-01.md             # Consolidation dossier and reference tracking
├── tools/                                  # Central CLI automation toolchain (Python 3)
│   ├── build_book.py                       # Multi-volume compiler and Zero-Dash auditor
│   ├── pipeline.py                         # StudyForge stage engine (S2 analyze, S3 split, S4 blueprint, S5 gate)
│   ├── nodash.py                           # Zero-Dash scanner (enforces 0 em/en-dashes)
│   ├── figkit.py                           # 9-archetype SVG diagram generator with accessibility metadata
│   ├── corpus.py                           # Reference PDF text extractor
│   ├── audit_books.py                      # Shelf auditor checking statutory coverage
│   └── studyforge.html                     # StudyForge interactive pipeline interface
├── webapp/                                 # Next.js 14 Control Plane & Review Studio
│   ├── src/
│   │   ├── app/                            # App Router routes (dashboards, subjects, POCs, blueprints)
│   │   ├── components/                     # Shared React UI components (UnifiedNavbar, SubjectDetail)
│   │   └── lib/                            # Data clients, TypeScript schemas, and POC catalogs
│   ├── next.config.js                      # Standalone build config and FastAPI proxy rewrites
│   ├── package.json                        # Node dependencies (Next 14.2, React 18.3, Monaco, ReactFlow)
│   └── tailwind.config.ts                  # Tailwind design system configuration
├── work/                                   # Sovereign topic workspaces, research packs, and logs
│   ├── topics/                             # Subject-neutral sovereign topic packages
│   │   ├── history-1858/                   # Canonical Topic 1 pack (charter, evidence, content, reviews)
│   │   ├── history-modern/                 # Modern history working stations (H16)
│   │   └── polity-art136/                  # Canonical Topic 2 pack (SLP decision trees, claims)
│   ├── researcher-2/                       # Grounded evidence repository and Topic 1 proof pack
│   ├── MASTER-UNIFIED-PHASE-PROTOCOL.md    # 21-phase protocol and stage-wise question framework
│   └── FACTORY-LANDSCAPE-AND-LESSONS-LEARNED.md # Forensic analysis of pipeline failure modes
├── image repo/                             # Historical scene plates and visual illustration repository
└── AGENTS.md                               # Canonical agent operating rules and repository invariants
```

## Directory Purposes

**`book/`:**
- Purpose: Acts as the central administrative and governance authority for the entire multi-volume publication line.
- Contains: Binding realignment directives, the master 66-row chapter inventory TSV, and multi-agent completion roadmaps.
- Key files:
  - `book/BOOK-ONLY-REALIGNMENT-01.md`: Mandatory directive defining the static HTML/print scope and eliminating 3D/JS visualizers.
  - `book/CHAPTER-INVENTORY-01.tsv`: Canonical inventory of all chapters across all four volumes with commit tracking and audit statuses.

**`polity/`:**
- Purpose: Hosts Volume 1 (Indian Polity and Governance), including source PDFs, text corpora, chapter authoring manuscripts, and pipeline artifacts.
- Contains: Canonical manuscripts in `polity/book/src/`, distribution files in `polity/book/`, extracted text in `polity/corpus/`, reference PDFs in `polity/resource/`, and intermediate stage files in `polity/work/`.
- Key files:
  - `polity/PIPELINE.md`: Step-by-step description of the S0 to S8 StudyForge production line.
  - `polity/TEACHING-SYSTEM.md`: Pedagogical framework for Trigger, Mechanism, Outcome, and Exam Trap structures.
  - `polity/book/index.html`: Offline master index for all Polity chapters.

**`history/`:**
- Purpose: Hosts Volume 2 (History of India and Madhya Pradesh), comprising ancient, medieval, modern, and MP regional history (28 modules).
- Contains: Canonical manuscripts in `history/book/src/`, chapter specifications in `history/speckit/`, extracted research in `history/work/`, and reference PDFs in `history/resource/`.
- Key files:
  - `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md`: Definitive 28-module inventory (H01 to H28) and acceptance criteria.
  - `history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md`: SVG diagram specifications for historical dynasties.

**`economy/`:**
- Purpose: Hosts Volume 4 (Indian Economy and Madhya Pradesh), structured into 26 numbered displays and foundational primers.
- Contains: Source manuscripts in `economy/book/src/`, official data deposits in `economy/reference/official/`, and mapping crosswalks in `economy/speckit/`.
- Key files:
  - `economy/book/src/01-national-income-aggregates.html`: Display 01 manuscript.
  - `economy/book/src/02-price-indices-and-macro-stability.html`: Display 02 manuscript.

**`language/english/`:**
- Purpose: Hosts Volume 3 (General English and Composition), covering grammar rules, vocabulary, translation, and official drafting for MPPSC Paper 5/6.
- Contains: Source manuscripts in `language/english/book/src/` and consolidation logs.
- Key files:
  - `language/english/CONSOLIDATION-01.md`: Consolidation tracking document for the English volume.

**`tools/`:**
- Purpose: Central automation toolchain providing command-line tools for corpus extraction, pipeline stage management, SVG figure generation, Zero-Dash scanning, and book distribution compilation.
- Contains: Standalone Python 3 scripts with zero heavy dependencies.
- Key files:
  - `tools/build_book.py`: Automated multi-volume book builder and distribution compiler.
  - `tools/pipeline.py`: StudyForge stage pipeline runner (S2 to S7).
  - `tools/nodash.py`: Repository-wide scanner enforcing the Zero-Dash rule.
  - `tools/figkit.py`: Standard 9-archetype SVG diagram generator.
  - `tools/audit_books.py`: Automated statutory and citation coverage auditor.

**`work/`:**
- Purpose: Active working area for research pods, sovereign topic packages, raw extractions, and multi-agent coordination.
- Contains: Sovereign topic packages (`work/topics/`), grounded evidence packets (`work/researcher-2/knowledge-base/`), and unified phase protocols.
- Key files:
  - `work/MASTER-UNIFIED-PHASE-PROTOCOL.md`: Master 21-phase protocol and stage-wise question framework.
  - `work/FACTORY-LANDSCAPE-AND-LESSONS-LEARNED.md`: Comprehensive retrospective on branch landscape, agent failure modes, and operating lessons.

**`webapp/`:**
- Purpose: Next.js 14 control plane and Review Studio providing interactive curriculum dashboards, blueprint visualizations, and API proxies.
- Contains: React components, Next.js App Router pages, Tailwind styles, and data adapters.
- Key files:
  - `webapp/src/app/page.tsx`: Main dashboard monitoring volumes and AI routers.
  - `webapp/src/app/subject/[subject]/poc/[topicId]/page.tsx`: Dynamic POC reader page.
  - `webapp/src/lib/polityApi.ts`: HTTP bridge to FastAPI backend on port 8095.
  - `webapp/src/lib/subjectPocData.ts`: Catalog of POC topics across curriculum subjects.
  - `webapp/next.config.js`: Next.js rewrites and standalone configuration.

## Key File Locations

**Entry Points:**
- `tools/build_book.py`: Multi-volume book distribution compiler.
- `tools/pipeline.py`: Stage-gated StudyForge pipeline manager.
- `webapp/src/app/page.tsx`: Webapp dashboard entry point.
- `polity/book/index.html`: Static offline textbook reading portal.
- `history/book/01-ancient-sources-stone-age.html`: Volume 2 starting chapter.

**Configuration:**
- `webapp/next.config.js`: WebApp rewrite proxy and build settings.
- `webapp/tailwind.config.ts`: Styling configuration.
- `webapp/tsconfig.json`: TypeScript configuration with `@/*` path alias to `./src/*`.
- `AGENTS.md`: Mandatory repository operating rules and multi-agent roles.

**Core Logic:**
- `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md`: Definitive architectural standard.
- `tools/figkit.py`: Standardized SVG diagram generator.
- `tools/nodash.py`: Zero-Dash compliance scanner.
- `webapp/src/lib/polityApi.ts`: Client/Server integration client.
- `webapp/src/lib/subjectPocData.ts`: Multi-subject curriculum catalog.

**Testing & Auditing:**
- `tools/audit_books.py`: Statutory instrument and citation coverage audit.
- `tools/coverage_audit.py`: Whole-volume syllabus coverage checker.
- `tools/nodash.py`: Character encoding and punctuation audit.
- `work/topics/history-1858/test_pack.py`: Verification test suite for Topic 1 pack.

## Naming Conventions

**Files:**
- Canonical chapter manuscripts: `[NN]-[slug].html` (e.g. `02-making-of-constitution.html`, `16-advent-europeans-expansion.html`) or sub-chapters `[NN][a-z]-[slug].html` (e.g. `01a-trading-company.html`, `08b-equality-and-freedom.html`).
- Automated pipeline tools: `snake_case.py` (e.g. `build_book.py`, `audit_books.py`, `nodash.py`).
- Next.js pages: `page.tsx`, layouts: `layout.tsx`.
- React components: `PascalCase.tsx` (e.g. `UnifiedNavbar.tsx`, `SubjectDetail.tsx`).
- Specifications, ADRs, and protocols: `UPPERCASE-WITH-HYPHENS.md` (e.g. `BOOK-ONLY-REALIGNMENT-01.md`, `DR-1858-001-AUTHORITY-AND-DEVIATIONS.md`).
- Topic workspaces: `[subject]-[identifier]` (e.g. `history-1858`, `polity-art136`).

**Directories:**
- Top-level domain folders: lowercase single words (`book`, `history`, `polity`, `economy`, `tools`, `webapp`, `work`).
- Sovereign topic folders: `work/topics/[topic_id]/` with standardized subdirectories: `evidence/`, `content/`, `visuals/`, `reviews/`, `assessments/`.
- Subject book structure: `[subject]/book/src/` for editable sources, `[subject]/book/` for distribution output.

## Where to Add New Code

**New Chapter / Manuscript:**
- Primary code: Author the source HTML file in `[subject]/book/src/[NN]-[slug].html`.
- Visual twins: Include inline SVGs paired immediately with `<div class="sr-only visual-twin">...</div>`.
- Distribution build: Run `python tools/build_book.py --volume [subject]` to compile into `[subject]/book/[NN]-[slug].html`.
- Verification: Run `python tools/nodash.py [subject]/book/src/[NN]-[slug].html`.

**New Sovereign Topic Pack:**
- Implementation: Create directory `work/topics/<topic_id>/` following the canonical package structure:
  - `charter.yaml`: Topic outcomes and scope boundaries.
  - `evidence/source-register.yaml`: Hashed source PDFs and physical page locators.
  - `evidence/evidence-packet.yaml`: Atomic claim records.
  - `content/draft-r1.html`: Manuscript draft.
  - `visuals/`: SVGs and visual twins.
  - `reviews/`: Independent auditor findings (`auditor-1-source-review.md`, etc.).

**New Pipeline Automation Script:**
- Implementation: Place Python script in `tools/[script_name].py`.
- Conventions: Use standard library only (no required pip installs), enforce UTF-8 file reading, and respect the Zero-Dash rule.

**New WebApp Feature / Route:**
- App Router Page: Add route under `webapp/src/app/[route-name]/page.tsx`.
- Shared Component: Place component in `webapp/src/components/[ComponentName].tsx`.
- State / Data Bridge: Add API functions or schemas to `webapp/src/lib/`.

## Special Directories

**`.planning/`:**
- Purpose: Stores GSD workflow states, phase roadmaps, and codebase mapping documents.
- Generated: Semi-automated by GSD workflows.
- Committed: Yes.

**`webapp/.next/`:**
- Purpose: Next.js build cache and compiled server/client bundles.
- Generated: Yes (generated by `npm run build` or `npm run dev`).
- Committed: No (ignored via `.gitignore`).

**`webapp/node_modules/`:**
- Purpose: Node.js external dependencies.
- Generated: Yes (`npm install`).
- Committed: No.

**`[subject]/resource/` (`polity/resource/`, `history/resource/`):**
- Purpose: Local immutable reference PDFs (Laxmikanth, Constitution, CAD, NCERT, Spectrum).
- Generated: No (placed manually).
- Committed: Subject to git LFS / repository storage decisions.

**`polity/corpus/`:**
- Purpose: Extracted raw text dumps from reference PDFs for fast lexical analysis.
- Generated: Yes (via `tools/corpus.py`).
- Committed: Yes.

---

*Structure analysis: 2026-11-18*

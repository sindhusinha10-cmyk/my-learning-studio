# Multi-Book State PSC Publishing Factory: Master Architecture Blueprint

**Document Version**: 1.0.0  
**Author**: Chief Project Architect on behalf of Project CEO  
**Scope**: Scalable Multi-Book Architecture for MPPSC and State Civil Services  
**Invariant Standard**: Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters; pure civil service treatise register; standardized modular toolchains.

---

## 1. Executive Vision: The 6-Volume State PSC Library

The production pipeline established for **Indian Polity** represents a verified, gate-enforced publishing factory. We can scale this exact architectural model to produce the entire multi-volume State PSC curriculum.

The complete State PSC (MPPSC) curriculum is structured into **six core volumes**:

| Volume ID | Volume Title | Scope & Syllabus Alignment | Flagship Capstone Module |
| :--- | :--- | :--- | :--- |
| **`polity`** | **Indian & State Polity & Governance** | Constitutional law, institutions, administration, public policy | Viceroys ledger, 503-entry Concordance, Amendments 1-106 |
| **`history`** | **History, Culture & Heritage of MP & India** | Ancient to Modern, MP Dynasties (Gond, Bundela, Holkar, Scindia), Freedom Struggle & Tribal Heroes | Dynastic timelines, Tribal Revolts ledger, Freedom Sites map |
| **`geography`** | **Geography & Natural Resources of MP & India** | Physical geomorphology, drainage (Narmada, Chambal), climate, soils, minerals, protected areas | River basin matrix, Forest & Sanctuary ledger, Mineral atlas |
| **`economy`** | **Economy of India & Madhya Pradesh** | Macroeconomics, agriculture, industrial policy, state budget, economic survey, welfare schemes | Budget & Survey data matrix, 100 Landmark Schemes ledger |
| **`science`** | **Science, Technology, Environment & Health** | Applied sciences, biotechnology, space, remote sensing, ecology, disaster management | Space missions matrix, Environmental Acts ledger, Diseases & Health |
| **`ethics`** | **Ethics, Integrity, Aptitude & Case Studies** | Moral thinkers, emotional intelligence, civil service values, administrative case studies | Thinkers comparative matrix, 50 Standard Case Study Frameworks |

---

## 2. Shared Core Architecture & Repository Layout

To support multiple books without code duplication or branch collisions, the repository layout transitions to a modular, multi-book monorepo:

```
mppsc/
├── tools/                         # Unified, shared toolchain across ALL books
│   ├── build_book.py              # Parameterised build engine (--book <volume_id>)
│   ├── nodash.py                  # Universal punctuation guard (0 em/en dashes)
│   ├── figcheck.py                # Universal SVG geometry and inline contract auditor
│   ├── register_check.py          # Universal civil service prose register checker
│   ├── check_chapter.py           # Universal pedagogical structure validator
│   └── check_all.py               # Master orchestration gate
│
├── common/                        # Shared visual styles, typography, and base CSS
│   ├── css/book-base.css          # Standardized print & web typography
│   └── components/                # Universal card components (Trigger, Mechanism, Exam Trap)
│
├── polity/                        # Volume 1: Indian Polity (Current active book)
│   ├── book/src/                  # Authored source HTML
│   ├── book/dist/                 # Generated publication
│   ├── blueprints/                # Architecture map, work units, and article ledgers
│   └── prompts/                   # Multi-agent prompts and auditor dossiers
│
├── history/                       # Volume 2: History & MP Heritage
│   ├── book/src/
│   ├── book/dist/
│   ├── blueprints/                # Dynastic tables and tribal revolt registers
│   └── prompts/
│
├── geography/                     # Volume 3: Geography of India & MP
│   └── ...
│
├── economy/                       # Volume 4: Indian & MP Economy
│   └── ...
│
├── science/                       # Volume 5: Science, Technology & Environment
│   └── ...
│
└── ethics/                        # Volume 6: Ethics & Case Studies
    └── ...
```

---

## 3. The 5-Stage Multi-Agent Publishing Factory (Per Book)

Every book proceeds through the identical 5-stage automated factory that has been battle-tested on Polity:

```
[Stage 1: Primary Extraction] ──> [Stage 2: State Research Engine] ──> [Stage 3: Blueprint & Ledgers] ──> [Stage 4: Implementation] ──> [Stage 5: Forensic Audit Gate]
    (Canonical Treatises)             (Subaltern / MP Nuances)             (Station Maps & Option B)            (Clean Authoring)            (Exit 0 Verification)
```

### Stage 1: Primary Source Ingestion
* Ingest standard canonical authorities only:
  - **Polity**: CAD, Constitution of India, Laxmikanth, D.D. Basu.
  - **History**: RC Majumdar, Bipan Chandra, MP Hindi Granth Academy, State Gazetteers.
  - **Geography**: Majid Husain, Savindra Singh, MP Economic Survey, Forest Survey Reports.
  - **Economy**: Ramesh Singh, Central Budget, MP State Budget, NITI Aayog Reports.
  - **Science**: Spectrum Science & Tech, ISRO/DRDO annual reports, NDMA manuals.
  - **Ethics**: Subba Rao & PN Roy Chowdhury, Lexicon, 2nd ARC 4th Report.

### Stage 2: State Nuance & Subaltern Gap Analysis
* Extract all State PSC past 15-year questions (Prelims 2-markers, Mains 5-markers, 11-markers).
* Target state-specific elements often neglected in national textbooks:
  - MP Tribal revolutionaries: Tantya Bhil, Bhima Nayak, Khajya Nayak, Shankar Shah, Raghunath Shah, Rani Durgavati.
  - Local statutory acts: MP Land Revenue Code 1959, MP Panchayati Raj Avam Gram Swaraj Adhiniyam 1993, MP Public Services Guarantee Act 2010.

### Stage 3: Master Blueprinting & Ledger Authoring
* Every book produces three core planning artifacts before writing a single line of text:
  1. `ARCHITECTURE-MAP-01.html`: 28 core display chapters + Prelims Bank + Mains Lab.
  2. `WORK-UNITS-01.tsv`: Granular station-level packet breakdown (~550 words per station).
  3. `MASTER-LEDGER-01.tsv`: Canonical entity ledger (e.g., Article Ledger for Polity, Dynastic Matrix for History, River Basin Ledger for Geography).
* **Option B Standard Built-in**: Every book features a dedicated **Capstone Revision Module at the end of the volume**, consisting strictly of generated views derived from canonical chapter rows.

### Stage 4: Implementation Protocols
* **Four-Tier Pedagogical Scaffolding**:
  - **Trigger**: The historical catalyst or crisis.
  - **Mechanism**: The legal, institutional, or scientific rule.
  - **Outcome**: The constitutional, socio-economic, or ecological result.
  - **Exam Trap**: Nuances and pitfalls tested in State PSC answer writing.
* **Portable Inline SVG Standard**: Zero `<style>` blocks, zero `var()` tokens, font size >= 11.00 px at 739.0 px and 697.2 px.
* **Zero-Dash Invariant**: Zero em-dashes and zero en-dashes across all markdown and HTML copy.
* **Prose Register Guard**: Strict limit below 3.0 / 1000 words for informal coaching jargon.

### Stage 5: Multi-Gate Verification
Every book must achieve clean exit code 0 across the shared test suite:
1. `python3 tools/build_book.py --book <volume_id>`
2. `python3 tools/nodash.py --book <volume_id>`
3. `python3 tools/figcheck.py --strict --book <volume_id>`
4. `python3 tools/register_check.py --strict --book <volume_id>`
5. `python3 tools/check_chapter.py --strict --book <volume_id>`

---

## 4. Multi-Agent Team Specialization Across Books

We maintain our established multi-agent division of labor:

1. **Project CEO / Leadership**: Sets high-level syllabus vision, product positioning, and non-negotiable architectural mandates (such as the back-of-book Capstone Revision Suite).
2. **Antigravity (Chief Architect & Toolchain Orchestrator)**: Builds and maintains the universal build scripts, SVG geometry engines, git synchronization pipelines, and runs pre-flight doubt resolution.
3. **Planner Agent (Auditor 1)**: Defines chapter boundaries, packet word counts, station IDs, and generates the master prompt for the Implementor.
4. **Implementor Agent**: Dedicated to code, HTML, and SVG generation without deviation from the blueprint.
5. **Chief Forensic Auditor (Auditor 2)**: Enforces parity gates, checks line-by-line attribution against primary sources, and issues 100/100 scorecards.

---

## 5. Rollout Strategy & Parallel Execution

To avoid cognitive overload and repository bottlenecks:

1. **Sprint 1 (Now)**: Complete and lock **Volume 1 (Indian Polity)** to 100/100 audit certification.
2. **Sprint 2 (Parameterisation)**: Parameterise `tools/build_book.py` and `tools/figcheck.py` to accept `--book <id>`, creating the template directory for Volume 2.
3. **Sprint 3 (Volume 2 Launch)**: Kick off **Volume 2 (History & MP Heritage)** using the exact same prompt pack, blueprints, and gate infrastructure.
4. **Sprint 4 (Parallel Pipelines)**: Once the template is verified on Volume 2, Volumes 3 through 6 can run concurrently across dedicated feature branches.

# Feature Specification: Step 0 Material Linking, Step 1 TOC Validation Repair & Stage Agent Skills

**Feature ID:** `002-step0-linking-step1-toc-fixes`
**Branch:** `arena/deepai-master-factory`
**Status:** Ready for Local Verification & Release Audit
**Created:** `2026-12-11`
**Constitutional Alignment:** `.specify/memory/constitution.md` (Laws 1-7)
**Bug Traceability:** `B-014`, `B-015`, `B-016`, `B-017`, `B-018`, `B-019`, `B-020` (tracked in `paper new nov/testing/reports/BUGS-AND-FIXES.md`)

## Overview

Building on `001-webapp-scaling-and-quality`, this specification defines the functional, non-functional, and operational skill requirements that close bugs `B-014` through `B-020` across Step 0 intake, Step 1 TOC validation/acceptance handoff, Step 2 subject awareness, `Step1View.jsx` UI safety, and reusable stage-specific AI agent skills:

1. **Step 0 Material Linking (`B-014`):** Deterministic `link_existing` vs. `new_book` routing via `paper new nov/step0/material_linker.py` and `POST /api/step0/link-material`, enforcing canonical subject folder layout and `current_index.json` rebuilds without disturbing locked/frozen TOCs.
2. **Step 1 Accept Monotonic Lock Handoff (`B-015`):** Unified monotonic lock persistence when the Owner explicitly accepts a Step 1 TOC, cleanly unlocking Step 2 while keeping `Step 1 accept_toc` strictly manual (`PENDING`) in all automated flows.
3. **Step 2 Subject Awareness (`B-016`):** Strict per-subject resolution of `paper new nov/runtime/step2/<subject>/our_data.json` and Step 2 API routes so multi-subject builds never cross-contaminate or default to an unscoped global register.
4. **Step 1 `C1-06` Topic `kind` Repair (`B-017`):** Explicit `kind` classification (`source_derived` vs. `gap_candidate`) on every TOC/skeleton topic node via `paper new nov/step1/fix_toc_validation.py`.
5. **Step 1 `promoted_body_headings` Repair (`B-018`):** Deterministic filtering/demotion of body-text lines mistakenly promoted as TOC headings via `paper new nov/step1/fix_toc_validation.py`, achieving `0` `promoted_body_headings`, `0` unreadable headings, and `0` forbidden dashes.
6. **Step 1 UI Guard (`B-019`):** Subject-scoped validation and freeze/accept safety guards in `paper new nov/frontend/src/views/Step1View.jsx` so failing validation or missing subject context cannot trigger unsafe freeze actions while keeping Owner Freeze TOC manual.
7. **Reusable Stage-Specific Agent Skills (`B-020`):** Three canonical local skills under `.agent/skills/` (`step0-intake-and-book-linking`, `step1-toc-coverage-and-validation`, `step2-to-step5-quality-and-storytelling`) codifying exact file paths, Port `8089` endpoints, and failure/escalation rules.

All requirements strictly preserve Port `8089`, `POST /api/step1/independent-research`, Mak Neon's Step 4 visual curation parameters (`approve_ai_proposal`, `edit_spec`, `reideate`, `proposal_id`, `edited_spec`, `reideate_prompt`, `tier` on `POST /api/step4/select-visuals`), zero `U+2013`/`U+2014` characters, and strictly manual Owner gates (`Step 1 accept_toc: PENDING`, `Step 5 sign-off: PENDING`, `auto_signed: False`).

## User Stories & Acceptance Scenarios

### US1: Deterministic Step 0 Material Linking (`B-014`, Priority: P1)

As an operator or AI agent onboarding books and Current Affairs into a subject, I want `POST /api/step0/link-material` (`step0/material_linker.py`) to cleanly distinguish `link_existing` from `new_book` so pre-converted books attach without duplicating slugs, Current Affairs trigger `current_index.json` rebuilds, and frozen Step 1 TOCs stay untouched.

**Acceptance Scenarios:**
1. **Given** an existing book `<book_slug>` in `work/subjects/<subject>/books/<book_slug>/` with matching title/edition or `source_sha256`, **When** `POST /api/step0/link-material` is called with `mode: "link_existing"`, **Then** `material_linker.py` updates/links the canonical `{book.md, pages.json, step0_meta.json}` triad in place without creating a duplicate book slug or `(1)`-suffixed file.
2. **Given** a genuinely new book or independent-research volume for `<subject>`, **When** `POST /api/step0/link-material` is called with `mode: "new_book"`, **Then** it writes canonical `work/subjects/<subject>/books/<book_slug>/{book.md, pages.json, step0_meta.json}`, rejects empty `pages.json` (`[]`) or pointer stubs, and computes exact `source_sha256`.
3. **Given** a Current Affairs file is linked under `work/subjects/<subject>/current/<slug>.md`, **When** `POST /api/step0/current-index/rebuild` runs, **Then** `work/subjects/<subject>/current_index.json` updates deterministically with `source_origin` (`subject_local` vs. `global_ca_bridge`) and refreshed `current_sha256`.
4. **Given** `<subject>` already has an accepted/frozen Step 1 TOC, **When** Step 0 links or updates a book, **Then** locked/frozen TOC items remain unmodified and downstream matching executes in `mode="delta"` via `dirty_units.json`.

### US2: Step 1 Monotonic Accept Lock Handoff (`B-015`, Priority: P1)

As the Project Owner approving a subject's validated TOC, I want the Step 1 acceptance state to persist monotonically across `pipeline-state.json` and the Step 1 acceptance ledger so Step 2 unlocks reliably for that subject without ever allowing automated scripts to auto-accept the gate.

**Acceptance Scenarios:**
1. **Given** a subject whose Step 1 TOC has not been accepted by the Owner, **When** automated Step 0 or Step 1 build/validate/research pipelines run, **Then** `Step 1 accept_toc` remains `PENDING` (`is_accepted: false`) and no automated path flips it to accepted.
2. **Given** the Owner manually triggers Step 1 TOC acceptance for `<subject>`, **When** the acceptance handler writes state, **Then** `pipeline-state.json` and the Step 1 acceptance ledger record a unified monotonic lock for `<subject>`, unlocking Step 2 for `<subject>` only.
3. **Given** `<subject>` has a frozen TOC and a new source arrives later, **When** Step 1 runs in `mode="delta"`, **Then** previously locked TOC nodes remain frozen and only hash-changed units appear in `dirty_units.json`.

### US3: Subject-Aware Step 2 Evidence Registers (`B-016`, Priority: P1)

As a curriculum engineer building Step 2 registers for multiple subjects (`economy`, `polity`, `modern-history`, `geography`, `science`), I want Step 2 endpoints and services to read and write `paper new nov/runtime/step2/<subject>/our_data.json` strictly scoped by `subject` so no subject ever reads or overwrites another subject's evidence register.

**Acceptance Scenarios:**
1. **Given** `POST /api/step2/build` or `POST /api/step2/merge-subject` is called with `{ "subject": "economy" }`, **When** Step 2 writes evidence outputs, **Then** it persists exclusively to `paper new nov/runtime/step2/economy/our_data.json` and leaves `runtime/step2/polity/` untouched.
2. **Given** `GET /api/step2/proposals?subject=polity` or `GET /api/step2/conflicts?subject=polity` is requested, **When** `server.py` resolves the register path, **Then** it reads `runtime/step2/polity/our_data.json` (falling back to a legacy unscoped file only when the subject directory does not yet exist).
3. **Given** an invalid `subject` slug (e.g., `../economy` or uppercase characters), **When** passed to any Step 2 endpoint, **Then** the server rejects the request with HTTP `400`.

### US4: Step 1 `C1-06` & `promoted_body_headings` Validation Repair (`B-017`, `B-018`, Priority: P1)

As a QA engineer preparing a subject TOC for Owner review, I want `paper new nov/step1/fix_toc_validation.py` to repair missing `C1-06` topic `kind` fields and demote `promoted_body_headings` so `POST /api/step1/validate?subject=<subject>` passes with `0` unreadable headings, `0` bad dashes, and `0` unaddressed gaps.

**Acceptance Scenarios:**
1. **Given** a subject's `toc.json` or `skeleton.json` contains topic nodes missing `kind` (`C1-06` failure), **When** `step1/fix_toc_validation.py` runs for `<subject>`, **Then** every source-backed topic receives `kind: "source_derived"` and every uncovered syllabus gap receives `kind: "gap_candidate"`, bringing `C1-06` to `PASS`.
2. **Given** a subject's `toc.json` contains body prose lines mistakenly promoted as headings (`promoted_body_headings > 0`), **When** `step1/fix_toc_validation.py` runs, **Then** non-heading body lines are filtered/demoted so `promoted_body_headings` drops to `0` while genuine structural headings and locators remain intact.
3. **Given** repaired Step 1 artifacts for `<subject>`, **When** `POST /api/step1/validate?subject=<subject>` runs, **Then** validation reports `0` unreadable headings, `0` `promoted_body_headings`, `0` `C1-06` failures, and `0` `U+2013`/`U+2014` dashes, while keeping `Step 1 accept_toc: PENDING`.

### US5: Step 1 Frontend Validation & Freeze UI Guard (`B-019`, Priority: P1)

As an Owner reviewing Step 1 in the Port `8089` Studio UI (`Step1View.jsx`), I want subject-scoped validation state and explicit UI guards around TOC freeze/accept actions so I cannot accidentally freeze an unvalidated or cross-subject TOC.

**Acceptance Scenarios:**
1. **Given** a subject is selected in `Step1View.jsx`, **When** the user clicks **Validate and Test**, **Then** the UI calls `POST /api/step1/validate?subject=<subject>` and `POST /api/step1/test?subject=<subject>` scoped strictly to the active subject.
2. **Given** validation has not passed or has `C1-06` / `promoted_body_headings` defects, **When** viewing the Owner Freeze TOC controls in `Step1View.jsx`, **Then** the UI clearly surfaces the blocking validation state and guards against accidental freeze while keeping the Owner gate strictly manual.
3. **Given** `frontend/src/views/Step1View.jsx` is updated, **When** `GET /api/system/frontend-freshness` is checked after rebuilding `frontend/dist/`, **Then** it reports `status: "fresh"`, `is_stale: false`.

### US6: Reusable Stage-Specific AI Agent Skills Suite (`B-020`, Priority: P1)

As an AI agent or external webapp orchestrator executing Steps 0 through 5, I want three canonical local skills under `.agent/skills/` with valid YAML frontmatter, exact file paths, Port `8089` endpoints, checklists, and escalation rules so every stage runs deterministically without violating project invariants.

**Acceptance Scenarios:**
1. **Given** a new agent session starts on Step 0, Step 1, or Steps 2-5, **When** it reads `.agent/skills/step0-intake-and-book-linking/SKILL.md`, `.agent/skills/step1-toc-coverage-and-validation/SKILL.md`, or `.agent/skills/step2-to-step5-quality-and-storytelling/SKILL.md`, **Then** each file contains valid YAML frontmatter (`name`, `description`), canonical paths, Port `8089` API endpoints, operational checklists, and failure/escalation rules.
2. **Given** any automated verification script scans all three skills and Spec-Kit `002` artifacts, **When** checking typography and gate invariants, **Then** it finds `0` `U+2013` / `U+2014` dashes and confirms explicit enforcement of manual Owner gates (`PENDING`, `auto_signed: False`), Port `8089`, and Mak Neon's Step 4 visual curation params.

## Functional Requirements

- **FR-201 (`B-014` - Material Linker Modes):** `paper new nov/step0/material_linker.py` and `POST /api/step0/link-material` must support explicit `mode` routing (`"link_existing"` vs. `"new_book"`), validate `subject` against `^[a-z0-9_-]+$`, and enforce canonical `work/subjects/<subject>/books/<book_slug>/{book.md, pages.json, step0_meta.json}` and `work/subjects/<subject>/current/<slug>.md` paths.
- **FR-202 (`B-014` - Current Index & Duplicate Hygiene):** Linking Current Affairs must pair with `POST /api/step0/current-index/rebuild` to refresh `current_index.json` (`source_origin`, `current_sha256`), and pre-sync checks must block duplicate or `(1)`-suffixed filenames.
- **FR-203 (`B-014` - Frozen TOC Protection):** Step 0 intake and linking must never overwrite or unlock frozen Step 1 TOC items.
- **FR-204 (`B-015` - Monotonic Step 1 Accept Handoff):** Manual Owner acceptance of Step 1 TOC must write a consistent monotonic lock to both `pipeline-state.json` and the Step 1 acceptance ledger, unlocking Step 2 for that subject while remaining strictly `PENDING` in all automated runs.
- **FR-205 (`B-015` - Delta Mode on Frozen TOC):** When a subject TOC is already accepted/frozen, Step 1 rebuilds must execute in `mode="delta"`, populating `dirty_units.json` without mutating locked nodes.
- **FR-206 (`B-016` - Step 2 Subject Register Isolation):** Step 2 services and routes in `server.py` must read and write `paper new nov/runtime/step2/<subject>/our_data.json`, preserving legacy unscoped read fallback only when the subject directory does not exist.
- **FR-207 (`B-017` - `C1-06` Topic `kind` Repair):** `paper new nov/step1/fix_toc_validation.py` must classify every topic node in `toc.json` and `skeleton.json` with explicit `kind: "source_derived"` or `kind: "gap_candidate"` so `C1-06` passes deterministically.
- **FR-208 (`B-018` - `promoted_body_headings` Repair):** `paper new nov/step1/fix_toc_validation.py` must detect and remove/demote body-text lines promoted as headings, achieving `0` `promoted_body_headings`, `0` unreadable headings, and `0` forbidden dashes.
- **FR-209 (`B-019` - Step 1 UI Validation & Freeze Guard):** `paper new nov/frontend/src/views/Step1View.jsx` must pass explicit subject scoping to `POST /api/step1/validate` and guard Owner Freeze TOC actions against unvalidated or defective TOC states while keeping acceptance strictly manual.
- **FR-210 (`B-020` - Stage-Specific Agent Skills):** `.agent/skills/` must provide three valid SKILL.md files (`step0-intake-and-book-linking`, `step1-toc-coverage-and-validation`, `step2-to-step5-quality-and-storytelling`) with YAML frontmatter, operational checklists, exact paths, endpoints, and escalation rules.
- **FR-211 (Protected Contracts):** All fixes must preserve Port `8089`, `POST /api/step1/independent-research`, Mak Neon's Step 4 visual curation contract (`approve_ai_proposal`, `edit_spec`, `reideate`, `proposal_id`, `edited_spec`, `reideate_prompt`, `tier`), and `POST /api/step4/quality-evaluate` (5-layer evaluator + 1-page Step 5 Owner Scorecard with `auto_signed: False`).

## Non-Functional Requirements

- **NFR-201 (Zero Bad Dashes):** 100% of skills, specs, tasks, bug reports, and code changes must contain `0` `U+2013` and `0` `U+2014` characters.
- **NFR-202 (Strict Manual Owner Gates):** Zero automated code paths or skills may auto-accept `Step 1 accept_toc` or `Step 5 sign-off` (`auto_signed: False`, `PENDING`).
- **NFR-203 (Zero Cross-Lane Collisions):** Governance, skills, and bug-ledger updates must not modify protected code files (`step0/server.py`, `step0/material_linker.py`, `step1/fix_toc_validation.py`, `Step1View.jsx`, or test `.py` files) owned by sibling implementation lanes.
- **NFR-204 (Local Staging Discipline):** All artifacts remain strictly local inside `/working_dir/c_bbb1836a05935674/release_bundle/` with zero unauthorized Google Drive uploads.
- **NFR-205 (Deterministic Verification):** A single Python verification script must confirm existence, valid YAML frontmatter/Markdown structure, and zero forbidden dashes across all 6 Spec-Kit 002 / Skills / Bug Ledger files.

## Bug-to-Requirement Traceability Matrix

| Bug ID | Summary | Primary Target File(s) | Requirements |
| :--- | :--- | :--- | :--- |
| `B-014` | Step 0 `link_existing` vs. `new_book` material linking & `current_index.json` hygiene | `step0/material_linker.py`, `step0/server.py` | `FR-201`, `FR-202`, `FR-203` |
| `B-015` | Step 1 `accept_toc` monotonic lock handoff & `mode="delta"` frozen protection | `step0/server.py`, `step0/pipeline_state.py` | `FR-204`, `FR-205` |
| `B-016` | Step 2 subject awareness (`runtime/step2/<subject>/our_data.json`) | `step0/server.py`, `step0/pipeline_state.py` | `FR-206` |
| `B-017` | Step 1 `C1-06` missing topic `kind` (`source_derived` vs. `gap_candidate`) | `step1/fix_toc_validation.py` | `FR-207` |
| `B-018` | Step 1 `promoted_body_headings` false-positive heading promotion | `step1/fix_toc_validation.py` | `FR-208` |
| `B-019` | Step 1 UI validation scoping & Owner freeze safety guard | `frontend/src/views/Step1View.jsx` | `FR-209` |
| `B-020` | Reusable stage-specific AI agent skills suite & Spec-Kit 002 governance | `.agent/skills/*/SKILL.md`, `.specify/specs/002-*/` | `FR-210`, `FR-211` |

## Key Entities & Data Contracts

- **MaterialLinkRequest:** `{subject: string, mode: "link_existing" | "new_book", material_type: "book" | "current", book_slug: string, source_path: string, book_id?: string}`.
- **TocNodeKind:** `"source_derived" | "gap_candidate"` (mandatory `C1-06` field on every Step 1 topic node).
- **Step1AcceptanceHandoff:** `{subject: string, is_accepted: boolean, acceptance_status: "PENDING" | "PENDING_M4_REVIEW" | "ACCEPTED_M4", frozen_toc_sha256: string | null, auto_accepted: false}`.
- **Step2SubjectRegister:** `paper new nov/runtime/step2/<subject>/our_data.json` containing subject-scoped claims, citations, proposals, and conflicts.
- **AgentSkillManifest:** YAML frontmatter `{name: string, description: string}` followed by invariants, canonical paths, Port `8089` endpoints, operational checklist, and failure/escalation rules.

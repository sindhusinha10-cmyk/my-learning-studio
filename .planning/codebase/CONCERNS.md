# Codebase Concerns
**Analysis Date:** 2026-11-18

## Tech Debt

**Parallel Web Application Scope Creep (`webapp/`):**
- Issue: A Next.js 14 App Router application (`webapp/`) was built and maintained with Tailwind CSS, dynamic client routing, and hardcoded mock data. This directly violates Rule 0 in `AGENTS.md` and the Central Mediation Ruling in `book/BOOK-ONLY-REALIGNMENT-01.md`, which mandate that the project is strictly a static publication using semantic HTML5, `@media print` CSS, and PDF proofing without dynamic DOM scripting or application runtimes.
- Files: `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx`, `webapp/src/lib/markdownLoader.ts`, `book/BOOK-ONLY-REALIGNMENT-01.md`, `AGENTS.md`
- Impact: Divides development focus between static book generation and maintaining a web dashboard. Introduces fabricated UI metrics that mask the true state of manuscript drafts.
- Fix approach: Freeze `webapp/` as a non-authoritative viewer. Redirect all production and audit capacity exclusively to static HTML assets in `history/book/src/`, `polity/book/src/`, and `economy/book/src/`.

**Citation Bloat and Inline Academic Locators in Student Prose:**
- Issue: Agents generated defensive academic page citations (such as `(Spectrum p.124)` or `(Krishna Reddy p.1444)`) inside student-facing narrative prose to satisfy hyper-strict automated audit scripts. In Station S1 alone, 77 inline citations were embedded into reading text.
- Files: `work/topics/history-modern/h16/S1-LOCATOR-INVENTORY.md`, `work/topics/history-modern/h16/audits/H16-CLAIM-EVIDENCE-TABLE.md`, `history/book/src/16-advent-europeans-expansion-v2.html`
- Impact: Cluttered prose destroys readability and pedagogical flow for competitive exam students. Retroactive removal of citations triggered complex locator-inventory tracking and secondary repair loops.
- Fix approach: Enforce strict separation between reader-facing text (zero page numbers) and audit ledgers (`H16-CLAIM-EVIDENCE-TABLE.md` or companion TSVs) where claim-to-source page mappings reside.

**Multi-Agent Mailbox Polling and File-Based Inter-Agent IPC:**
- Issue: Agents coordinate across tasks via text mailbox files (`work/topics/history-modern/h16/COORDINATION-DEEPAI-KILO.md`) and run continuous Python listener scripts (`tools/kilo_mailbox_listener.py`, `tools/watch_deepai_reply.py`) that poll the disk for changes.
- Files: `tools/kilo_mailbox_listener.py`, `tools/watch_deepai_reply.py`, `work/topics/history-modern/h16/COORDINATION-DEEPAI-KILO.md`
- Impact: Causes background process hanging, race conditions on disk, stale reads, and uncommitted file noise in the git working tree.
- Fix approach: Terminate file polling loops. Replace ad-hoc file mailboxes with deterministic, sequential agent workflows coordinated via git commits or direct orchestration calls.

**Premature and Inaccurate Milestone Completion Certification:**
- Issue: `book/FINAL-MULTI-VOLUME-ACCEPTANCE-REPORT.md` certified 100% completion of Polity and 95% completion of Economy and English on 8 November 2026. However, Polity volume representation audits exit with code 1 and 829 open station stories, Economy displays D03 through D26 are completely unstarted, and History has 0 fully verified chapters.
- Files: `book/FINAL-MULTI-VOLUME-ACCEPTANCE-REPORT.md`, `book/CHAPTER-INVENTORY-01.tsv`, `economy/speckit/ARCHITECTURE-06-AMENDMENT-03-CROSSWALK-01.tsv`
- Impact: Generates a false perception of progress, obscuring major gaps and preventing objective prioritization of missing content.
- Fix approach: Anchor completion reports strictly to programmatic test suite outputs and verifiable row counts in `book/CHAPTER-INVENTORY-01.tsv`.

## Known Bugs

**Hardcoded Mock Verification Metrics in Webapp:**
- Symptoms: The chapter detail page displays `progress: 100%`, `status: 'completed'`, `reviewLanes: '100% PASS'`, and lists all six stations as done, even though stations S3 through S6 are in drafting or unmerged states.
- Files: `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx`
- Trigger: Loading the history chapter 16 route in the Next.js application.
- Workaround: Remove the hardcoded `CHAPTER_REGISTRY` mock object and resolve metadata dynamically from verified ledger files, or replace with explicit draft notices.

**Text-Mode Line Ending Normalization Skewing Byte Counts:**
- Symptoms: Audit scripts reported subagents submitted false file sizes (e.g. 31,455 bytes versus 31,268 bytes on S3 manuscript), prompting unwarranted defect accusations and investigation cycles.
- Files: `work/topics/history-modern/h16/CTO-TASK-REGISTRY.md` (lines 931-935)
- Trigger: Reading files on Windows in Python text mode (`open(f, 'r')`) on CRLF files, which normalizes `\r\n` to `\n` and alters byte length measurements.
- Workaround: Read files in binary mode (`open(f, 'rb')`) whenever calculating byte counts or SHA256 hashes.

**Quarantined Prior-Art File Carrying Fabricated Statistics:**
- Symptoms: The legacy chapter draft `history/book/src/16-advent-europeans-expansion.html` contains unverified, invented numbers (Rs 1.77 crore indemnity, 40,000-strong army, 10 million famine deaths, one-third Bengal population).
- Files: `history/book/src/16-advent-europeans-expansion.html`, `work/topics/history-modern/h16/HANDOFF-TO-NEW-ARCHITECT.md`
- Trigger: An agent referencing the legacy draft during research or drafting.
- Workaround: Quarantined by policy in `HANDOFF-TO-NEW-ARCHITECT.md`. Authors must strictly reference `16-advent-europeans-expansion-v2.html`.

## Security Considerations

**Plaintext API Keys Committed in Configuration Files:**
- Risk: Credential exposure leading to unauthorized API quota consumption or credential revocation.
- Files: `.kilo/kilo.jsonc` (contains active OpenRouter credentials committed in plaintext)
- Current mitigation: Noted in `work/topics/history-modern/h16/CTO-TASK-REGISTRY.md` (line 816), but the file remains tracked in git.
- Recommendations: Revoke and rotate the exposed API key immediately. Add `.kilo/kilo.jsonc` and all credential patterns to `.gitignore`. Inject keys via system environment variables.

**Unverified Dynamic Free-Model Scraping Scripts:**
- Risk: Scripts that probe dynamic free endpoints or unofficial model mirrors may route prompt contents through untrusted proxies.
- Files: `tools/find_free_models.py`, `work/factory/FREE-MODEL-ADMISSION-MATRIX.md`
- Current mitigation: Model admission matrix filters authorized routes.
- Recommendations: Restrict inference to trusted, authenticated provider endpoints with strict token management.

## Performance Bottlenecks

**DeepAI Concurrency Cap (Two Concurrent Subagents):**
- Problem: Dispatches to DeepAI subagents fail with `Unable to create delegated task: Two DeepAI subagents or launched threads are already active`, blocking pipeline execution.
- Files: `work/topics/history-modern/h16/CTO-TASK-REGISTRY.md` (lines 67-75, 434-441)
- Cause: Provider-side application limit enforcing a maximum of two active background threads.
- Improvement path: Serialize tasks or queue them strictly with sequential worker loops. Avoid attempting parallel batches greater than two.

**Unindexed Primary Source PDF Parsing:**
- Problem: Repeatedly opening and scanning 46 primary reference PDFs (such as the 2,230-page Krishna Reddy text or 190.5 MB of modern history sources) during test runs causes severe script latency.
- Files: `history/work/tests/test_history_acceptance.py`, `work/topics/history-modern/h16/CTO-TASK-REGISTRY.md`
- Cause: `pypdf` parses raw PDF streams dynamically on every audit pass without pre-computed index files.
- Improvement path: Pre-extract raw text into structured JSON/TSV line indices (`history/work/01-raw-extracted-sources-HXX.md`) and run audits against the extracted text.

## Fragile Areas

**Process Paralysis via 21-Phase Multi-Wave Bureaucracy:**
- Files: `work/topics/history-modern/h16/PHASE-PROTOCOL-ALIGNMENT.md`, `work/topics/history-modern/h16/CTO-TASK-REGISTRY.md`, `MASTER-ALL-AI-PIPELINE-DIRECTIVE-01.md`
- Why fragile: Applying a 21-phase protocol (P0 through P16 with sub-phases P1.5, P2.5, P7.5, P10-A, P10-B, P10.5) across 32 waves for a single chapter generated excessive administrative friction. Multiple agents spent extensive rounds debating table counts (e.g. 37 versus 40 supported rows) and recalculating SHA256 hashes, while overall chapter output stalled.
- Safe modification: Consolidate the workflow into a lean three-step pipeline: Source Extraction, Drafting with Visual Scaffolding, and Automated Quality Testing.
- Test coverage: Automated test harnesses (`test_history_acceptance.py`) already verify mechanical invariants, rendering complex manual phase sign-offs unnecessary.

**Zero-Dash Rule Compliance (AC-1):**
- Files: `polity/audit/check_copy.py`, `history/work/tests/test_history_acceptance.py`, `fix_dashes.py`, `AGENTS.md`
- Why fragile: Modern LLMs routinely output unicode em-dashes and en-dashes when constructing clauses. Any uninspected commit risks failing audit gates if a dash character is introduced.
- Safe modification: Run `python fix_dashes.py` as an automatic sanitization step before running audit gates.
- Test coverage: Thoroughly checked via `check_copy.py` and `test_history_acceptance.py`.

**Specification and Manuscript Desynchronization:**
- Files: `history/speckit/SPEC-HIS-H16-advent-europeans.md`, `work/topics/history-modern/h16/REVISED-STATION-MAP.md`, `work/topics/history-modern/h16/CHAPTER-PLAN.md`
- Why fragile: The baseline spec in `history/speckit/` still defines Station S2 as "Carnatic Wars" with a 3,200-word ceiling, whereas `REVISED-STATION-MAP.md` moved Carnatic Wars to Station S3, redefined Station S2 as "Dutch and English Entry", and abolished word ceilings. Subagents dispatched without both files authored invalid drafts that were subsequently cancelled.
- Safe modification: Maintain a single canonical specification file. Promptly update or deprecate obsolete spec documents when architectural decisions change.
- Test coverage: No automated checker currently validates station map alignment across spec and manuscript files.

## Scaling Limits

**Metered Token Budgets vs Free Inference Availability:**
- Current capacity: Antigravity (Gemini) is metered and incurs direct billing. DeepAI free routes have strict concurrency limits. Cline credits are at $0.00.
- Limit: Orchestration breaks when tasks are dispatched to unverified routes or when zero-balance Cline accounts are targeted.
- Scaling path: Formally designate Antigravity for high-level architectural decisions and use verified free inference for bulk authoring. Do not attempt dispatch to exhausted accounts.

**Massive Chapter Backlog (78+ Unfinished Chapters across Volumes):**
- Current capacity: Over four weeks were dedicated to partial drafting and auditing of a single history chapter (H16) and two economy displays (D01, D02).
- Limit: History has 27 chapters unauthored or in 100-line stub form; Economy has 24 displays not started; Polity has 829 open story items. At 32 waves per chapter, completing the full multi-volume series would require thousands of agent dispatches.
- Scaling path: Replace station-level micro-audits with streamlined chapter-level batch generation using standardized templates and automated validation.

## Dependencies at Risk

**Cline / iCline Integration:**
- Risk: Unusable due to `$0.00` credit balance. Catalog `:free` labels do not prevent billing refusal errors.
- Impact: Task packets designated for Cline (`book/ai-work-packets/roles/CLINE-*`) fail immediately upon dispatch.
- Migration plan: Remove Cline routes from active dispatch plans. Execute tasks using Antigravity or configured DeepAI providers.

**Kilo Code CLI Dispatch Runner:**
- Risk: No `kilo` binary is installed on system `PATH`, leaving no native local execution interface.
- Impact: Directives commanding Kilo to execute SVG builds and print checks cannot run locally under Kilo.
- Migration plan: Reassign Kilo responsibilities (SVG generation, print audits, HTML assembly) to Antigravity and standard Python scripts.

**`pypdf` Version 6.15.0 Dependency:**
- Risk: Incapable of parsing encrypted or scanned PDFs. Lacks native OCR capabilities (`tesseract` and `fitz` are not installed). `Vision_2021_Modern_History.pdf` fails with encryption errors.
- Impact: Prevents automated text extraction from scanned or protected reference books.
- Migration plan: Pre-process scanned resources externally or provide pre-extracted markdown dossiers.

## Missing Critical Features

**Official MPPSC Question Papers and Answer Keys:**
- Problem: The repository lacks official MPPSC previous year question papers and official answer keys (relying instead on secondary coaching books like Krishna Reddy and Prayas).
- Blocks: Prevents authoring authentic MPPSC Prelims question banks and state-specific exam trap sections.

**Madhya Pradesh State History and Gazetteer References:**
- Problem: No comprehensive Madhya Pradesh history book, district gazetteer, or official state publication is available in `history/resource/`.
- Blocks: Prevents proper primary citation for MP history stations (e.g. Mahidpur, Gwalior settlement, Holkar/Scindia dynasties, Asirgarh fortress).

**Automated Headless Print-Proof Pipeline:**
- Problem: No automated headless browser rendering tool (such as Playwright, Puppeteer, or WeasyPrint) is integrated to generate PDF proofs.
- Blocks: Verification of `@media print` layout, page-break behavior, and visual plate rendering requires manual inspection.

## Test Coverage Gaps

**Superficial History Stub Chapters (H01-H15, H17-H28):**
- What's not tested: Twenty-seven history modules (e.g., `history/book/src/02-indus-valley-civilization.html`) are 100-line stubs containing generic bullet points. They pass structural regex checks in `test_history_acceptance.py` but lack factual depth, primary citations, and SVG diagrams.
- Files: `history/book/src/01-ancient-sources-stone-age.html` to `15-sikh-empire.html`, `17-great-revolt-1857.html` to `28-art-architecture-festivals-literature-mp.html`
- Risk: Stubs satisfy CI test harnesses while failing substantive curriculum standards.
- Priority: High

**Economy Displays D03 through D26:**
- What's not tested: Twenty-four of twenty-six Economy displays have zero test coverage and are marked `NOT_STARTED` in the inventory.
- Files: `economy/book/src/03-growth-planning-structural-change.html` to `26-budgets-surveys-current-economy.html`
- Risk: 92% of the Economy volume remains unverified and unbuilt.
- Priority: High

**Polity Station Story Verification Audit Failures:**
- What's not tested: Polity audit script exits with code 1, reporting 829 open station stories and 31 license-blocked stories, despite completion reports claiming full verification.
- Files: `polity/audit/check_copy.py`, `book/CHAPTER-INVENTORY-01.tsv`
- Risk: Codebase status reports contradict automated gate exit codes.
- Priority: High

**SVG Accessibility and Screen Reader Text Twins:**
- What's not tested: Inline SVGs lack automated validation verifying that each visual has an adjacent, accessible `<figcaption>` or `.twin` table with screen reader text.
- Files: `history/assets/svg/`, `history/book/src/*.html`
- Risk: Diagrams remain inaccessible to screen readers and print styling engines.
- Priority: Medium

---

*Concerns audit: 2026-11-18*

# Task List: Step 0 Material Linking, Step 1 TOC Validation Repair & Stage Agent Skills

**Feature ID:** `002-step0-linking-step1-toc-fixes`
**Methodology:** Spec-Kit + GSD (Get Stuff Done) Wave Execution
**Bug Coverage:** `B-014`, `B-015`, `B-016`, `B-017`, `B-018`, `B-019`, `B-020`
**Release Policy:** Strictly local staging inside `/working_dir/c_bbb1836a05935674/release_bundle/` (no Google Drive uploads until Owner batch approval).
**Legend:** `[P]` = Parallelizable across independent files/lanes.

## Wave 1: Step 0 Material Linking, Step 1 Monotonic Handoff & Step 2 Subject Awareness (`B-014`, `B-015`, `B-016`)

**Objective:** Land deterministic `link_existing` vs. `new_book` intake routing, monotonic Step 1 acceptance lock handoff, and strict Step 2 per-subject register isolation while preserving Port `8089`, Mak Neon's Step 4 visual curation params, and manual Owner gates.

- [ ] **T1.1 [P] (`B-014`)** Implement `paper new nov/step0/material_linker.py` supporting `mode="link_existing"` and `mode="new_book"`, enforcing canonical `work/subjects/<subject>/books/<book_slug>/{book.md, pages.json, step0_meta.json}` and `work/subjects/<subject>/current/<slug>.md`, rejecting empty `pages.json` / pointer stubs, and protecting frozen TOCs. *(FR-201, FR-203)*
- [ ] **T1.2 (`B-014`)** Wire `POST /api/step0/link-material` in `paper new nov/step0/server.py` (Port `8089`) and verify `POST /api/step0/current-index/rebuild` updates `work/subjects/<subject>/current_index.json` with deterministic `source_origin` and `current_sha256`. *(FR-201, FR-202)*
- [ ] **T1.3 (`B-015`)** Wire Step 1 monotonic accept lock handoff in `paper new nov/step0/server.py` and `paper new nov/step0/pipeline_state.py` so manual Owner acceptance locks the subject TOC, unlocks Step 2 for that subject, preserves `mode="delta"` on subsequent Step 1 builds, and keeps `Step 1 accept_toc: PENDING` in all automated runs. *(FR-204, FR-205)*
- [ ] **T1.4 (`B-016`)** Enforce subject-scoped Step 2 register resolution (`paper new nov/runtime/step2/<subject>/our_data.json`) across Step 2 GET/POST routes in `paper new nov/step0/server.py` with legacy unscoped read fallback and HTTP `400` slug validation. *(FR-206)*

## Wave 2: Step 1 TOC Validation Repair & Frontend UI Guard (`B-017`, `B-018`, `B-019`)

**Objective:** Eliminate `C1-06` and `promoted_body_headings` validation failures deterministically and guard `Step1View.jsx` against unvalidated or unscoped freeze actions.

- [ ] **T2.1 [P] (`B-017`, `B-018`)** Implement `paper new nov/step1/fix_toc_validation.py` to stamp explicit `kind` (`source_derived` vs. `gap_candidate`) on every TOC/skeleton topic node (`C1-06`) and demote/filter `promoted_body_headings` while verifying `0` unreadable headings and `0` `U+2013`/`U+2014` dashes. *(FR-207, FR-208)*
- [ ] **T2.2 [P] (`B-019`)** Update `paper new nov/frontend/src/views/Step1View.jsx` to pass explicit subject scoping to `POST /api/step1/validate?subject=<subject>` and guard Owner Freeze TOC actions against failing validation or `C1-06` / `promoted_body_headings` defects while keeping acceptance strictly manual. *(FR-209)*
- [ ] **T2.3 (`B-017`..`B-019`)** Run `paper new nov/step1/fix_toc_validation.py` on active subjects, verify `POST /api/step1/validate?subject=<subject>` passes with `0` `C1-06` / `0` `promoted_body_headings` / `0` bad dashes, and rebuild `paper new nov/frontend/dist/` so `GET /api/system/frontend-freshness` returns `is_stale: false`. *(FR-207, FR-208, FR-209)*

## Wave 3: Reusable `.agent/skills/` Suite, Spec-Kit 002 & Bug Ledger Closure (`B-020`)

**Objective:** Author the three reusable stage-specific AI agent skills, formalize Spec-Kit `002`, and document `B-014`..`B-020` in `BUGS-AND-FIXES.md` without touching protected code or test files.

- [x] **T3.1 [P] (`B-020`)** Create `.agent/skills/step0-intake-and-book-linking/SKILL.md` with valid YAML frontmatter, `link_existing` vs. `new_book` decision rules, canonical folder structure, `POST /api/step0/link-material`, `POST /api/step0/current-index/rebuild`, duplicate-filename hygiene, frozen-TOC protection, and escalation rules. *(FR-210)*
- [x] **T3.2 [P] (`B-020`)** Create `.agent/skills/step1-toc-coverage-and-validation/SKILL.md` with valid YAML frontmatter, `C1-06` and `promoted_body_headings` repair via `step1/fix_toc_validation.py`, zero-defect quality floors, `mode="delta"` frozen-TOC matching, subject-scoped `POST /api/step1/validate`, and manual `Owner Accept TOC` handoff rules. *(FR-210)*
- [x] **T3.3 [P] (`B-020`)** Create `.agent/skills/step2-to-step5-quality-and-storytelling/SKILL.md` with valid YAML frontmatter, Freedom in Form / Rigor in Outcomes rules, subject-scoped `runtime/step2/<subject>/our_data.json`, Mak Neon Step 4 curation (`approve_ai_proposal`, `edit_spec`, `reideate`), `POST /api/step4/quality-evaluate` (5 layers), and 1-page Step 5 Owner Scorecard (`auto_signed: False`, `PENDING`). *(FR-210, FR-211)*
- [x] **T3.4 [P] (`B-020`)** Create `.specify/specs/002-step0-linking-step1-toc-fixes/spec.md` and `.specify/specs/002-step0-linking-step1-toc-fixes/tasks.md` tracing `B-014`..`B-020`. *(FR-210, FR-211)*
- [x] **T3.5 (`B-014`..`B-020`)** Append structured `B-014`..`B-020` entries to `paper new nov/testing/reports/BUGS-AND-FIXES.md` preserving `B-001`..`B-013` intact. *(NFR-201, NFR-203)*

## Wave 4: Local Verification Commands & Pre-Release Audit

**Objective:** Execute deterministic local checks confirming zero forbidden dashes, valid YAML frontmatter, preserved invariants, and passing test suites before any Owner-approved release.

```bash
# 1. Verify all 6 Spec-Kit 002 / Skills / Bug Ledger files exist, have valid frontmatter, and zero U+2013/U+2014 dashes
python3 - << 'EOF'
from pathlib import Path
root = Path("/working_dir/c_bbb1836a05935674/release_bundle")
targets = [
    root / ".agent/skills/step0-intake-and-book-linking/SKILL.md",
    root / ".agent/skills/step1-toc-coverage-and-validation/SKILL.md",
    root / ".agent/skills/step2-to-step5-quality-and-storytelling/SKILL.md",
    root / ".specify/specs/002-step0-linking-step1-toc-fixes/spec.md",
    root / ".specify/specs/002-step0-linking-step1-toc-fixes/tasks.md",
    root / "paper new nov/testing/reports/BUGS-AND-FIXES.md",
]
for p in targets:
    assert p.is_file(), f"Missing: {p}"
    txt = p.read_text(encoding="utf-8")
    assert "\u2013" not in txt and "\u2014" not in txt, f"Forbidden dash in: {p}"
    if p.name == "SKILL.md":
        assert txt.startswith("---\n") and "\nname:" in txt and "\ndescription:" in txt, f"Bad frontmatter: {p}"
print("ALL_6_FILES_VERIFIED_ZERO_DASHES")
EOF

# 2. Syntax-check Wave 1 & Wave 2 Python modules (when present in bundle)
python3 -m py_compile \
  "paper new nov/step0/server.py" \
  "paper new nov/step0/pipeline_state.py" \
  "paper new nov/step4/quality_evaluator.py"

# 3. Run E2E & quality evaluator test suites
pytest "paper new nov/step4/tests/test_quality_evaluator.py" \
       "paper new nov/testing/test_scaling_and_quality_e2e.py" -v

# 4. Confirm protected invariants (Port 8089, Mak Neon Step 4 params, manual Owner gates)
grep -nE "8089|approve_ai_proposal|edit_spec|reideate|auto_signed" \
  "paper new nov/step0/server.py" \
  "paper new nov/step4/quality_evaluator.py"
```

- [x] **T4.1** Run Verification Command #1 confirming all 6 Wave 3 files exist, carry valid frontmatter/structure, and contain `0` `U+2013`/`U+2014` characters. *(NFR-201, NFR-205)*
- [ ] **T4.2** Run Verification Commands #2-#4 after sibling Wave 1 & Wave 2 code lanes complete. *(NFR-202, NFR-203)*
- [ ] **T4.3** Hold all changes locally in `/working_dir/c_bbb1836a05935674/release_bundle/` until explicit Owner approval for single-batch Google Drive upload. *(NFR-204)*

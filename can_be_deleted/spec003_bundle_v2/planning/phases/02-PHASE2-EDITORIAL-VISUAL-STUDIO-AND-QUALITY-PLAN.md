# GSD Phase 02 Plan: Editorial & Visual Studio, Active Quality Gates, SVG Maps & Infographics

**Goal:** Deliver the signature Documentary Story + Relational SVG Exam Companion experience, wire all active quality/storytelling/transfer checks, and prove publication-grade chapter quality on `1` Golden Subject before bulk scaling.
**Estimated Scope:** Tasks `T2.10..T2.13`, `T3.3..T3.16`, `T3.17`

---

## Step-by-Step Build Sequence

### Step 2.1 - Step 2.5 Pilot Calibration Lab & Step 3 Hardening (`Aniket` + `Kilo`)
1. **Step 2.5 Pilot Gate (`Aniket`):** Generate `2` pilot chapters (1 narrative, 1 conceptual), score with `ai_judge.py` + Researcher 2's Pilot Calibration Card, expose Split-Screen Pilot Lab in Workspace 4 (`Kilo`), and lock immutable `style_fingerprint.json` in `db_store`.
2. **Per-`<slug>` Isolation & Checkpoints (`Aniket`):** Eliminate all legacy global paths (`runtime/step2/subject/our_data.json`, `runtime/step3/chapters/`, `runtime/step4/book.html`), remove hardcoded `include_ai=False`, wire `chapter_checkpoints` (resume at Ch 48 after Ch 47 rate limit), `continuity_ledger` (glossary, cross-references, chapter-length balancer), and `human_locked: true` Owner-edit protection.
3. **Pluggable Style Pack Loader (`Kilo`):** Load `.studio/pedagogy/styles/*.yaml` dynamically in Step 3B + Step 4C (including `comic_storyboard.yaml` with Researcher 2's 5 truth guardrails and `book_profile.yaml` sandboxed Code-Snippet Execution Runner for `technical` books).

### Step 2.2 - Active Quality Gates, `TEST_PENDING` Closure & `P11` (`Kilo` + `Aniket`)
1. Replace the 5 static `"ADVISORY"` stubs in `step_critic.py` (`CRIT-STAKES`, `CRIT-FLOW`, `CRIT-FRAME`, `CRIT-DATE`, `CRIT-MP`) with real evaluated checks.
2. Expand `ai_question_registry.py` and `story_readiness.py` across all subjects and all 4 `domain_profile`s (`exam_psc`, `technical`, `general`, `current_affairs`).
3. Close high-risk `TEST_PENDING` checks inside `quality_gate.py` / `run_all.py`:
   - `AC-STORY-06` + `3C` **Claim-Lineage Grounding & N-gram Verbatim-Copy Copyright Guard** (yellow ungrounded highlights + hover-to-source `claim_id`s).
   - `AC-STORY-12` (`>= 12px` documentary / `>= 9pt` dense exam SVG floor + headless Chromium bounding-box overlap check).
   - `AC-STORY-14` (4-part aggregate gate) + `AC-STORY-01` concrete-anchor check.
   - **Hard Legacy Contamination Quarantine Gate (`NEEDS_CLEAN_REGEN`)** blocking old `phase-*` chapters (`27/28` legacy History chapters).
4. Wire **Tier 2 Independent Non-Author Critic** (`ai_judge.py` + `quality_evaluator.run_blind_transfer_test()` using Researcher 2's 6 blind `S-Transfer` questions) + **Max-2-Retry `4D` Repair Circuit Breaker** (storing Attempt 1 -> Attempt 2 diffs and escalating stubborn chapters to Owner Triage).
5. Wire **`P11` Cross-Chapter & Cross-Subject Consistency Gate** (verifying dates, Acts, and policies across History, Polity, Economy, and `linked_subjects`).

### Step 2.3 - Two-Lane Visual Renderer, 2-Layer SVG Maps & Real-First Media (`Aniket` + `Kilo`)
1. **Lane 1 - Deterministic SVG Compiler (`Aniket`):** Compile typed Visual Spec JSON into `#FAF8F5`/`#1E293B` vector SVGs with semantic `data-step="1,2,3..."` `<g>` layers:
   - Documentary formats: Timelines, Primary-Source Dossier, Power-Web, Domino Chain, Decision-Tree, Split-Screen Contrast Card, Annotated Math/Code Trace.
   - Exam Companion (`.exam_companion.html`): Master Fact-Relation Web, Multi-Track Timeline, `Before -> Change -> After` Diff, Memory Anchor & PYQ Strip, with **Auto-Split Mega-Infographics (`Part 1 / Part 2`)** preventing sub-`9pt` text.
2. **2-Layer SVG Map Engine (`Aniket`):** Bundle open-data TopoJSON/GeoJSON base maps (`World`, `India States`, `MP Districts`, `Rivers/Terrain`, `Historical Eras`) using D3-geo + editable AI overlay JSON `<g>` layers.
3. **Lane 2 - Hybrid Comic / Art Overlay & Real-First `3D-Media` Waterfall (`Aniket`):**
   - `media_assets` table enforcing `REAL_ARCHIVAL` -> `DATA_SVG` -> `AI_GENERATED_IMAGINATION` (mandatory non-removable `<figure>` disclosure badge).
   - Text-free comic art panels + vector SVG/HTML speech-bubble & caption overlays (`break-inside: avoid`).
   - Enforce `CRIT-MEDIA-DISC`, `CRIT-IMG-QUAL` (`>= 800px`, no watermarks, no era mismatch), `CRIT-REV-SVG` (`100%` high-priority Step 2 exam claims), `CRIT-DOC-PACE` (diagnostic), and Visual Fallback & Broken-Asset Scanner.

### Step 2.4 - Workspace 4 (Claims/Pilot) & Workspace 5 (Editorial & Visual Studio) (`Kilo`)
1. Build Workspace 4 (Orphan Cluster Triage + `ca_01..06` bindings + 2-Chapter Split-Screen Pilot Lab).
2. Build Workspace 5 with the **Editorial Desk Paper-First Theme** (`#FAF8F5` / `#1E293B`):
   - Left filterable chapter rail (`Flagged`, `Stale`, `In Progress`, `Approved`) + keyboard triage (`J/K/A/E/R`).
   - Center **Tiptap** canvas toggling `.twin.html` <-> `.exam_companion.html`, **Documentary Storyboard Filmstrip View**, **X-Ray Grounding Lens** (verified click-to-source, yellow ungrounded flags, `human_locked` lock icons), and inline 4-action approval (`Approve` + `approved_text_sha256`, `Inline Edit + Lock`, `Switch Style / Regenerate Block`, `Return to 4D`).
   - Right Inspector: provenance pills (`REAL ARCHIVAL` / `DATA SVG` / `AI IMAGINATION - DISCLOSED`), **React Flow** node/arrow tweaker, 2-Layer SVG Map Label Editor, Attempt Diff Viewer, and `ai_judge` + `P11` flags.

---

## Phase 2 Exit Gate (Must All PASS Before Phase 3)
- **Judge Calibration Suite** against Researcher 2's `JUDGE-CALIBRATION-BENCHMARK-01.md` (`5 PASS / 5 FAIL`) passes smoke calibration; **3-Chapter Golden Canary** + `TC-CQ-01..06` fixtures + **Chaos & Determinism (`< 2%` drift)** suites all PASS.
- `1` Golden Subject (`economy`) passes Step `2.5` Pilot Lock, Step `3A..3G`, Step `4A..4F`, `CRIT-MEDIA-DISC`, `CRIT-REV-SVG`, and blind `S-Transfer` verification cleanly in Workspace 5.

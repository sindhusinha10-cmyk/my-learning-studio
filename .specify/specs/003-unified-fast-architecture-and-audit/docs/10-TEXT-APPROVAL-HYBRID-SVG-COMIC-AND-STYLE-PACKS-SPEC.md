# Spec-Kit 003 - Doc 10: Final Text Approval Flow, Two-Lane Hybrid SVG/Comic Renderer & Pluggable Style Packs

**Spec ID:** `003-unified-fast-architecture-and-audit`
**Status:** LOCAL SPECIFICATION (Zero Drive Writes Until Owner Approval)
**Zero-Dash Rule:** 0 `U+2013` (en-dash), 0 `U+2014` (em-dash). Plain ASCII `-` only.

---

## 1. Three-Checkpoint Final Text Approval Flow (Fast, Granular, Zero-Overwrite)

Manual Owner approval never requires reading 400 pages blindly at the end. Approval runs across three connected, tamper-evident checkpoints:

1. **Checkpoint 1 - Pilot Calibration Approval (Step `2.5`):**
   - Owner reviews `2` sample chapters (1 narrative, 1 conceptual), tunes voice/style/visual density, and locks `style_fingerprint.json` before bulk Step 3 generation starts.
2. **Checkpoint 2 - Chapter Triage & Inline Approval (Step `3E` / Step `4B`):**
   - The Review UI surfaces flagged chapters first (`ai_judge` warnings, yellow ungrounded-claim highlights, and Attempt 1 -> Attempt 2 repair diffs).
   - For any chapter or paragraph block, the Owner has **4 inline actions**:
     - **`Approve`:** Locks `approval_state = APPROVED` and stamps `approved_text_sha256`.
     - **`Inline Edit + Lock`:** Direct inline edit setting `human_locked: true` so no future AI repair (`4D`) or coding agent can overwrite Owner wording.
     - **`Switch Style / Regenerate Block`:** Targeted block conversion (e.g., *"convert this section into a 4-panel comic strip"* or *"use a Bookstawa 1-1-1 micro-frame"*) without touching the rest of the chapter.
     - **`Return to Repair (4D)`:** Sends the block back with the Owner's exact revision note.
3. **Checkpoint 3 - Final Release Sign-Off (Step `5C`):**
   - Displays one pre-release checklist beside `book_proof.pdf` and the SHA-256 manifest: `0` unapproved chapters, `0` `STALE` chapters, `0` ungrounded claims, `0` banned `phase-*` tokens, `0` visual/PDF overflows.
   - Manual Owner click writes an immutable `owner_signed = true` release record (`v1.0`).

---

## 2. Two-Lane Visual Architecture (`3D` Planner + `4A` Renderer)

Never ask an LLM to freehand raw `<svg>` coordinates (the primary cause of overlapping text and crooked arrows). Split all visuals into two deterministic lanes:

### Lane 1: Deterministic SVG Diagrams (Visual Spec JSON -> Compiled SVG)
- **Use for:** Flowcharts, timelines, Bookstawa 10-dot electorate grids, Constitutional `Before -> Change -> After` diffs, economic feedback loops, and technical architecture diagrams.
- **Pipeline:**
  1. LLM outputs a structured **Visual Spec JSON** (`layout_type`, `nodes`, `edges`, `labels`, `callout_numbers`).
  2. Deterministic Python/JS SVG compiler renders the diagram with locked `#FAF8F5` / `#1E293B` palette tokens, `>= 12px` typography, and strict bounding-box padding.
  3. Step `4A` runs SVG XSS sanitization + headless Chromium bounding-box verification guaranteeing `0` overlapping `<text>` elements and `0` viewBox clipping.

### Lane 2: Illustrated Art & Comic Panels (Text-Free Art + Crisp SVG/HTML Text Overlay)
- **Use for:** Comic-style storytelling, historical scenes, or character metaphors where pure vector geometry feels stiff.
- **Pipeline:**
  1. Generate **text-free artwork panels only** (zero baked-in AI text) matching the subject's locked visual style guide (e.g., clean editorial ink-line art tuned to `#FAF8F5` / `#1E293B`).
  2. Render speech bubbles, narration caption boxes, and callout arrows as **crisp vector SVG/HTML overlays** on top of a CSS/SVG panel grid.
  3. **Benefits:** Zero AI gibberish spelling inside comics, vector-sharp print PDF text, searchable text in `.twin.html`, and 2-second speech-bubble edits without regenerating artwork.

---

## 3. Pluggable Storytelling Style Packs (`.studio/pedagogy/styles/<style_id>.yaml`)

All storytelling styles live as modular YAML Style Packs under `.studio/pedagogy/styles/` (never hardcoded in Python, never forced as rigid templates). Adding any future style requires dropping one new YAML file.

### 3.1 Standard Style Pack Schema
Each `<style_id>.yaml` defines:
- **`goal_fit`:** When the Topic Goal Charter should select it (chapter-wide or for a single concept beat).
- **`structure_and_pacing`:** Optional beat guidance (e.g., `comic_storyboard.yaml` sets `4-6` sequential panels per beat, `12-15` word cap per speech bubble, dedicated narration caption box for verified facts, and a recurring visual-consistency sheet for characters/objects).
- **`factual_and_truth_guardrails`:**
  - Modern History (`>= 99%` real): zero invented historical dialogue; narration boxes carry documented events only.
  - Labelled Teaching Frames (e.g., Economy Gullak/Banking scenario or Civics citizen dilemma): explicitly tagged as a teaching frame with `0` unverified factual claims inside dialogue.
- **`critic_and_print_rules`:** Auto-loaded by `step_critic.py` and `ai_judge.py` (for `comic_storyboard.yaml`: panel-to-panel causal flow, bubble readability, non-redundant visual vs. text, and `break-inside: avoid` print pagination so a 4-panel strip never splits across two PDF pages).

### 3.2 Built-In Style Pack Registry (Out of the Box)
1. `comic_storyboard.yaml` - Comic / Graphic-Novel Strips (4-6 panels, vector speech overlays, print-safe grid)
2. `history_connect_alif_laila.yaml` - Analytical Documentary Thriller + Cinematic Pacing
3. `bookstawa_micro_frame.yaml` - 1-1-1 Sequential Micro-Frame + Inline SVG Micro-Story
4. `veritasium_misconception_first.yaml` - Intuitive Belief -> Concrete Contradiction -> Mechanism Derivation
5. `vox_spatial_map.yaml` - Macro-to-Local Terrain/Map Narrative
6. `courtroom_socratic_dialogue.yaml` - Constitutional Petitioner Tension & Razor-Edge Verdict Logic
7. `technical_postmortem.yaml` - Problem -> Naive Fix -> Failure Mode -> Real Architecture + Runnable Code

---

## 4. Dual-Artifact Split: Documentary Storyboard vs. Relational SVG Exam Companion

### 4.1 Main Chapter (`.twin.html`) vs. Exam Revision Companion (`.exam_companion.html`)
- **Main Chapter (`.twin.html`) - Documentary Storyboard:** Driven by `scene_manifest.json` pairing each narrative beat (opening hook, timeline ribbon, courtroom clash, spatial map zoom, micro-history lens) with a purposeful visual anchor (~250-400 words diagnostic cadence; never forced as a rigid quota, honoring `TEACHING-STANDARD-02.md`). Zero exam-cramming clutter inside narrative flow.
- **Exam Revision Companion (`.exam_companion.html`) - 100% Relational SVG Infographics:** Auto-compiles every high-priority verified Step 2 claim into interconnected deterministic SVG infographics:
  1. **Master Fact-Relation Web SVG:** Links people, dates, articles, policies, causes, and outcomes visually.
  2. **Multi-Track Timeline SVG:** Parallel lanes (e.g., Political Event vs. Economic Impact vs. Constitutional Act) placing chronology and causality side by side.
  3. **`Before -> Change -> After` Diff SVG:** Bookstawa-style act/policy comparisons.
  4. **Memory Anchor & PYQ Strip:** Links each fact cluster directly back to the documentary scene where the student first understood it.

### 4.2 Real-First Visual Sourcing Waterfall (`3D-Media` + `media_assets` DB Table)
| Priority Tier | `source_type` | Sourcing Mechanism | Required Metadata & Caption Rule |
| --- | --- | --- | --- |
| **Tier 1: Real Images First** | `REAL_ARCHIVAL` | Queries open-licensed archives (Wikimedia Commons, museum archives, official govt/ISRO/NASA maps) using Step 2 entities & exact eras. | Must store `source_url`, `creator`, `license` (`Public Domain` / `CC-BY-SA`), and `era_year`. Displays archival attribution caption. |
| **Tier 2: Structured Vector Diagrams** | `DATA_SVG` | Compiles Visual Spec JSON into deterministic SVGs (timelines, courtroom diagrams, maps, all Exam Revision infographics). | 100% vector-sharp, searchable text, locked palette, zero LLM freehand coordinate drift. |
| **Tier 3: AI Imagination Fallback** | `AI_GENERATED_IMAGINATION` | Triggered ONLY when no usable real archival image exists (or for conceptual/comic scenes). | Mandatory non-removable `<figure>` disclosure badge: `"AI-Generated Illustration (Fictional visual reconstruction; not a real photograph)."` |

### 4.3 Auto-Split Mega-Infographics & Dual-Theme Rendering (`4A` / `4E`)
- **Auto-Split Mega-Infographics:** If a dense exam-revision SVG would drop below the `>= 12px (9pt at 96 DPI)` print font floor, the layout compiler automatically splits it into linked `Part 1 / Part 2` panels across clean page breaks instead of shrinking text into micro-print.
- **Dual Visual Profile:** Subtle accent colors in interactive digital `.twin.html`, auto-mapped to crisp high-contrast print styling (`#FAF8F5` / `#1E293B` monochrome or print-safe palette) in `book_proof.pdf`.

### 4.4 Five Visual & Media Validation Gates (`4A`, `4C`, `4E`)
1. **`CRIT-MEDIA-DISC` (Hard FAIL):** Fails if any `AI_GENERATED_IMAGINATION` image lacks its mandatory fictional/AI disclosure badge, or if any `REAL_ARCHIVAL` image lacks a verified open license or attribution.
2. **`CRIT-IMG-QUAL` (Hard FAIL):** Rejects low-resolution thumbnails (`< 800px` wide for print), watermarked stock photos, or era-mismatched images (e.g., 1930 photo attached to an 1857 scene).
3. **`CRIT-REV-SVG` (Hard FAIL for `exam_psc`):** Verifies 100% of high-priority Step 2 claims for the chapter appear inside `.exam_companion.html` relational SVG infographics.
4. **Headless Chromium SVG Legibility Gate (`4E`):** Verifies zero overlapping `<text>` bounding boxes, zero clipped edges, and minimum readable font floor (`>= 12px (9pt at 96 DPI)`).
5. **`CRIT-DOC-PACE` (Diagnostic Signal):** Flags stretches `> 500` words without a visual anchor or overcrowded visual stacks lacking narrative bridges (advisory diagnostic, never a rigid visual quota).

### 4.5 Step `4B` Owner Visual Curation UI
Every visual slot in Step `4B` displays a clear provenance pill (`REAL ARCHIVAL` / `DATA SVG` / `AI IMAGINATION - DISCLOSED`) with 1-click actions: **`Approve`**, **`Swap Real Photo`**, **`Edit SVG Facts/Labels`**, **`Switch Style`** (Timeline / Courtroom / Comic), or **`Regenerate`**.

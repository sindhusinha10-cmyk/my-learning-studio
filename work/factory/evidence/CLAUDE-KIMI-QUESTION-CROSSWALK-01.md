# Original Claude / Kimi 21-Phase Question Crosswalk (`079` / `077` Reconciliation)

Date: 2026-11-28 (IST)
Author: Chief1 (`chief`)
Status: `PROPOSED_CROSSWALK_RESULT_READY` (`independent_acceptance: PENDING` for `researcher2`)
Sources Inspected:
- `architecture/rag claude for webapp.md` (6760 lines: Part 1 L1-L389, Part 2 L390-L856, Part 3 L857-L1217+)
- `architecture/kimi for webapp.md` (3308 lines: 21-stop table L3-L31, Part 1 L63-L191, Part 2 L192-L583, Part 3 L584-L928, Part 4 L929-L1125+)
- `work/design/book-pipeline-077/00-INDEX.md` (stages `01`..`06`, supporting `07`..`09`)
- `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` (`C1-01..C1-12`, `C2-01..C2-12`, `C3-01..C3-12`, `X-01..X-06`)

---

## 1. Track A / K-Track & Question-Engine Crosswalk

| Original Source & Locator | Original Requirement / Question | Current `077` / `07` Target | Disposition |
|---|---|---|---|
| Claude Part 1 Sec 3.1-3.4 (`L79-L130`), Kimi Sec 1.3-1.5 (`L90-L142`) | Three-layer question engine (L1 production inquiry, L2 independent falsification, L3 systemic/Owner betterment) + Question record schema | `077/07-VALIDATION-AND-IMPROVEMENT.md` + `07-STAGE-CRITERIA-REGISTER.md` (`C1..C3`, `X-04`) | `RETAINED` |
| Claude Part 1 Sec 4 (`L131-L153`) | Confusion protocol: options, recommendation, consultation (do not guess consequential scope/facts) | `077/09-CONTINUITY-AND-PARALLEL-PROTOCOL.md` + `AGENTS.md` | `RETAINED` |
| Claude Part 1 Sec 5 (`K0..K3`, `L154-L278`), Kimi Part 2 Track A (`A1..A3`, `L206-L253`) | Source inventory & integrity (`K0`), per-book claim extraction (`K1/A1`), independent extraction validation (`K2`), topic consolidation (`K3/A2`), gap list (`A3`) | `077/01-SOURCES-AND-SKELETON.md` + `02-EXTRACTION-AND-OUR-DATA.md` (`C1-01..12`, `C2-01..12`) | `RETAINED` |
| Claude Part 1 Sec 6 (`L279-L369`), Kimi Part 4 (`L929-L1125`) | Question-chooses-form visual selection, visual honesty grammar, 120-form menu, image-under-SVG scene panel | `077/08-VISUAL-MENU-AND-SAFETY.md` + `10-VISUAL-TEACHING-QUALITY-AMENDMENT.md` (correcting blanket 1931 flag / 1792x1024 defaults) | `ADAPTED` |

---

## 2. Complete 21-Stop Phase Crosswalk (`P0` to `P16`)

| Stop | Claude Locator | Kimi Locator | `077` Stage File | Stage Criteria (`07`) | Disposition & Current State |
|---|---|---|---|---|---|
| `P0` Setup & Identity | Part 2 `L437` | `L10`, `L254` | `01-SOURCES-AND-SKELETON.md` | `C1-01`, `C1-09`, `X-01` | `RETAINED` (`CANDIDATE-MH-TOC-SKELETON-01.json` proposed, `is_accepted_toc: false`) |
| `P1` Source Ingestion | Part 2 `L468` | `L286` | `01-SOURCES-AND-SKELETON.md` | `C1-01..C1-08` | `RETAINED` (`20/20` text-layer maps pushed; Grover `33bcfcdd`; NCERT/11 slides `OCR_PENDING`) |
| `P1.5` Source Validation Gate | Part 2 `L498` | `L316` | `01-SOURCES-AND-SKELETON.md` + `07` | `C1-03..C1-12` | `RETAINED` (`STEP_1_OPEN`, `0/20` independently accepted) |
| `P2` Syllabus & Topic Construction | Part 2 `L529` | `L344` | `01-SOURCES-AND-SKELETON.md` | `C1-06`, `C1-09`, `C1-10` | `RETAINED` (legacy crosswalk + skeleton topics; awaiting Owner TOC sign-off) |
| `P2.5` Identity & Syllabus Gate | Part 2 `L559` | `L372` | `01-SOURCES-AND-SKELETON.md` | `C1-09`, `C1-11` | `RETAINED` (blocks Step 2 promotion until Step 1 closes) |
| `P3` Coverage & Cognitive Gap Analysis | Part 2 `L589` | `L399` | `02-EXTRACTION-AND-OUR-DATA.md` + `03A` | `C2-08`, `C1-07` | `RETAINED` (`12/20` Step 2 held drafts; `mp_gk` flagged `BLOCKED_MISSING_CORPUS`) |
| `P4` Representation & Modality Planning | Part 2 `L621` | `L427` | `04-BLUEPRINT-AND-VISUAL-DESIGN.md` + `08` | `C3-07` | `ADAPTED` (`077/08` 120-form menu; `078` 1858 sample is demo-only, not chapter standard) |
| `P5` Teaching Blueprint Creation | Part 2 `L654` | `L461` | `04-BLUEPRINT-AND-VISUAL-DESIGN.md` | `C3-01` | `RETAINED` (`HELD` until Step 2 closes) |
| `P6` Content Authoring | Part 2 `L685` | `L490` | `03B-TEACHING-TEXT.md` | `C3-02`, `C3-03`, `C3-06` | `RETAINED` (`4/20` Squad 1 Step 3 producer drafts only; `HELD`) |
| `P7` Visual Production | Part 2 `L717` | `L521` | `05-ASSETS-AND-PILOT.md` + `08` | `C3-07` | `ADAPTED` (13 SVG drafts on `arena/f3417d95-mp`; no raster scale-out before pilot) |
| `P7.5` Consolidation Gate | Part 2 `L747` | `L552` | `05-ASSETS-AND-PILOT.md` | `C3-01..C3-07` | `RETAINED` (`HELD`) |
| `P8` Depth Enhancement | Part 2 `L775` | `L590` | `03A-RESEARCH-AND-COMPLETE-DATA.md` + `03B` | `C3-02..C3-05` | `ADAPTED` (includes Owner decision: `GPT-6 Luna` + `Claude Haiku 5.5` + Strategic-Psychology POV) |
| `P9` Artistic & Editorial Refinement | Part 2 `L803` | `L624` | `03B-TEACHING-TEXT.md` + `05` | `C3-02`, `C3-10` | `RETAINED` (`HELD`) |
| `P10` Validation (4 Independent Audits) | Part 3 `L927` (`P10-A/B`) | `L658` | `07-VALIDATION-AND-IMPROVEMENT.md` | `C3-11`, `C3-12` | `RETAINED` (factual, teaching/transfer, visual/a11y, improvement critique kept separate) |
| `P10.5` Regression Testing | Part 3 `L973` | `L24`, `L707` | `07-VALIDATION-AND-IMPROVEMENT.md` | `X-01`, `X-02`, `X-06` | `RETAINED` (JSON + zero-dash + SHA-256 restore checks) |
| `P11` Cross-Chapter / Subject Consistency | Part 3 `L1017` | `L734` | `06-ASSEMBLY-RELEASE-AND-LEARNING.md` | `C3-01..C3-12` | `RETAINED` (`HELD`) |
| `P12` Accessibility & Print | Part 3 `L1055` | `L762` | `06-ASSEMBLY-RELEASE-AND-LEARNING.md` | `C3-08`, `C3-09` | `RETAINED` (`NOT_RUN` until pilot render) |
| `P13` Final Assembly | Part 3 `L1094` | `L793` | `06-ASSEMBLY-RELEASE-AND-LEARNING.md` | `C3-08`, `C3-12` | `RETAINED` (static HTML + print-safe CSS; JS-disabled complete) |
| `P14` Preview & Release | Part 3 `L1129` | `L821` | `06-ASSEMBLY-RELEASE-AND-LEARNING.md` | `X-03`, `C3-12` | `RETAINED` (no public exposure of internal artifact viewer without access-control + rights review) |
| `P15` User & Learner Feedback | Part 3 `L1162` | `L850` | `06-ASSEMBLY-RELEASE-AND-LEARNING.md` | `X-06` | `DEFERRED` (post-pilot real learner feedback only; no AI simulation) |
| `P16` Quality Benchmarking & System Learning | Part 3 `L1190` | `L877` | `07-VALIDATION-AND-IMPROVEMENT.md` | `X-04`, `X-05` | `DEFERRED` (post-pilot benchmarking) |

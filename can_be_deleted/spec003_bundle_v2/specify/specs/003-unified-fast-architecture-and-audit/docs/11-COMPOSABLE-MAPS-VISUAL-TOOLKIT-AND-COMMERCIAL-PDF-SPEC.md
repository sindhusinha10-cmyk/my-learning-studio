# Spec-Kit 003 - Doc 11: Composable Visual Toolkit, 2-Layer SVG Maps & Commercial PDF Publishing Pipeline

**Spec ID:** `003-unified-fast-architecture-and-audit`
**Status:** LOCAL SPECIFICATION (Zero Drive Writes Until Owner Approval)
**Zero-Dash Rule:** 0 `U+2013` (en-dash), 0 `U+2014` (em-dash). Plain ASCII `-` only.

---

## 1. Researcher 2 Deliverables Logged (`work/researcher-2/`)

All three independent verification files are recorded locally (read-only, `0` bad dashes):
1. `JUDGE-CALIBRATION-BENCHMARK-01.md` - 5 gold PASS and 5 gold FAIL micro-excerpts with rationales (explicitly treated as a smoke test, not whole-book proof).
2. `COMIC-STORYBOARD-TRUTH-GUARDRAILS-01.yaml` - 5 truth & visual-verbal rules to merge into `.studio/pedagogy/styles/comic_storyboard.yaml`.
3. `MODERN-HISTORY-DRIVE-COPY-DISAMBIGUATION-01.md` - File IDs, parent paths, sizes, and timestamps for the 3 same-named Modern History Drive copies (Candidate A provisional pending SHA-256 content diff in `migrate_legacy_to_db.py`).

---

## 2. Two-Layer SVG Map Engine (Zero Crooked Coastlines)

Never ask an LLM to draw borders or coastlines freehand:
- **Layer 1 (Verified Open Base-Map SVGs):** Local library of open-data TopoJSON/GeoJSON-to-SVG base maps (`World`, `India States`, `Madhya Pradesh Districts`, `Major Rivers & Terrain`, `Historical Era Borders`).
- **Layer 2 (AI-Generated Editable Overlay JSON):** AI outputs structured JSON (`region_focus`, `shaded_states`, `route_arrows`, `dated_pins`, `callout_labels`, `legend`) rendered as editable SVG `<g>` layers over the base map.
- **Outcome:** 100% accurate borders, 2-second label/arrow edits in Step `4B`, print-sharp vectors, and optional step-through territorial/route animation in digital `.twin.html`.

---

## 3. Composable Visual & Output Toolkit (Semantic JSON Block Schema)

Freedom in form, rigor in safety: AI freely mixes and matches whichever formats best teach the topic (all compiled deterministically in `4A`/`4E`):
1. **Annotated Primary-Source Dossier:** Short verbatim treaty/article/verdict excerpt on the left + SVG callout arrows decoding archaic/legal terms into plain language on the right.
2. **Power-Web & Alliance Graph SVG:** Actors as nodes + labelled arrows for alliances, rivalries, funding, and authority flows.
3. **Cause-Effect Domino Chain SVG:** Root triggers -> intermediate shocks -> immediate outcomes -> long-term structural change.
4. **Decision-Tree & Process Flowchart SVG:** Clean Yes/No branching (e.g., How a Bill Becomes Law, RBI transmission, technical debugging).
5. **Split-Screen Contrast Card:** `Myth vs. Reality`, `Then vs. Now`, `IPC vs. BNS` delta highlights.
6. **Annotated Math, Formula & Code Trace:** Line-by-line worked trace with margin callouts (+ sandbox code execution check for `technical` books).
7. **Printable Revision Wall-Charts (`.exam_companion.pdf`):** Standalone A4/A3 cheat-sheet posters compiled from chapter relational SVG infographics.
8. **Optional Audio Documentary Script Export (Phase 4):** Exports documentary `.twin.html` JSON into a narrated or two-host audio script.

---

## 4. Commercial PDF Publishing Pipeline (Step `4E` + Step `5D`)

### 4.1 True Book Pagination (CSS Paged Media)
Render `.twin.html` + SVGs through **Paged.js (headless Chromium)** or **WeasyPrint** using CSS Paged Media (`@page :left`, `@page :right`, `target-counter()`):
- Alternating verso/recto running chapter headers and page numbers.
- Mirror binding gutter margins + strict widow/orphan control (`break-after: avoid` on headings, `break-inside: avoid` on tables, SVG blocks, and comic strips).
- Auto-settled live TOC page numbers and clickable PDF sidebar bookmarks.

### 4.2 Commercial Dual-Edition Export (Step `5D`)
| Edition | Target Distribution | Technical Specs |
| --- | --- | --- |
| **Digital Sale Edition (`book_digital.pdf`)** | Gumroad, Razorpay, website, tablet/phone buyers | RGB documentary accent palette, clickable TOC & internal jump links (story <-> SVG revision companion), vector SVGs, target `< 15-25 MB`, optional Buyer Watermark Hook (`"Licensed copy for ..."` in footer/metadata at download). |
| **Print-Ready Edition (`book_print.pdf`)** | Pothi, Amazon KDP, Notion Press, offset press | `100%` embedded fonts, `>= 300 DPI` for all rasters, mirror binding gutters, `3mm` bleed/trim boxes where needed, high-contrast print-safe / CMYK-safe palette, flattened transparencies. |

### 4.3 Auto-Assembled Commercial Book Anatomy
Generated automatically from `book_profile.yaml` and `db_store`:
- **Front Matter:** Cover (+ physical spine-width calculator), Half-Title, Full Title Page, Copyright & Imprint Page (`v1.0`, ISBN slot, explicit AI-Generated Illustration Disclosure, Open-Archive Image Credits), "How to Use This Book", auto-paginated TOC + List of Maps & Infographics.
- **Back Matter:** Master Glossary (from `continuity_ledger`), Verified Source Bibliography, Exam Revision SVG Infographic Appendix (or companion printable poster PDF).

### 4.4 Commercial Rights, Logo/Watermark Hygiene & PDF Preflight (`CRIT-COMM-LIC` + `5B-Preflight`)
1. **Commercial-Safe Media License Gate (`CRIT-COMM-LIC`):** Hard-rejects `CC-BY-NC` (Non-Commercial) and unknown-license images. Allows ONLY `Public Domain`, `CC0`, `CC-BY`, compliant `CC-BY-SA`, original `DATA_SVG` diagrams/maps, and disclosed `AI_GENERATED_IMAGINATION` illustrations.
2. **Logo & Watermark Handling Policy (`4A-Image-Clean` - Commercial Safety First):**
   - **Third-Party Copyrighted Watermarks / Stock / Publisher Logos (Shutterstock, Getty, news agencies, etc.):** **NEVER crop or mask to hide** - cropping does NOT grant commercial rights. `CRIT-IMG-QUAL` + `CRIT-COMM-LIC` MUST hard-reject and replace with a clean open-licensed archival image, `DATA_SVG`, or disclosed AI illustration.
   - **Benign Margin Artifacts / Permitted Tool Corner Marks on Owned or Open-Licensed Assets:** Where cropping is legally permitted by the asset's license (e.g., own generated artwork or public-domain scan border), `4A-Image-Clean` performs clean aspect-ratio framing/margin trim and re-verifies post-crop resolution (`>= 800px` digital / `>= 300 DPI` print).
3. **Strict Verbatim-Overlap Gate:** Flags long verbatim N-gram matches against copyrighted textbooks (exempting constitutional/statutory text and brief attributed quotes).
4. **Automated Commercial PDF Preflight (`5B-Preflight` via PyMuPDF / `pdffonts`):** Verifies `100%` embedded fonts, `0` print rasters `< 300 DPI`, `0` blank/overflowed pages, `100%` clickable TOC/outline parity, `0` missing AI disclosure badges, and target file size before unlocking Step `5C` Owner Sign-Off.

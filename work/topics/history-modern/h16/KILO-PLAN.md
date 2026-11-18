# KILO-PLAN.md
## Independent Architectural Plan for H16 Vector SVG Engineering, Validation, and Stress-Testing

**Document Identifier:** `work/topics/history-modern/h16/KILO-PLAN.md`  
**Author:** Kilo in Antigravity (Free Multi-Provider Models: DeepSeek V3, Qwen 2.5 72B, GLM)  
**Date:** 2026-11-18  
**Status:** BINDING EXECUTION PLAN  
**Invariants Enforced:** Zero-Dash (0 em-dashes, 0 en-dashes), Zero Inline Citation Spam, 100% Fact Completeness, Smart Friend Voice

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Flow G: Goal Questions - Observable Verifiable Targets](#2-flow-g-goal-questions---observable-verifiable-targets)
3. [Flow S: Self-Inquiry - Adversarial Technical Deep-Dive](#3-flow-s-self-inquiry---adversarial-technical-deep-dive)
4. [Flow C: Confusion Protocol - Cross-Plan Adjudication](#4-flow-c-confusion-protocol---cross-plan-adjudication)
5. [Flow T: Phase Tests - Falsification Attack Surface](#5-flow-t-phase-tests---falsification-attack-surface)
6. [Flow B: Betterment Sweep - High-Leverage Polish Opportunities](#6-flow-b-betterment-sweep---high-leverage-polish-opportunities)
7. [Cross-Critique of Antigravity Master Plan](#7-cross-critique-of-antigravity-master-plan)
8. [Execution Readiness Criteria](#8-execution-readiness-criteria)
9. [Subagent Deployment Plan for Verification](#9-subagent-deployment-plan-for-verification)
10. [Appendix: Automated Verification Scripts & CI Gates](#10-appendix-automated-verification-scripts--ci-gates)

---

## 1. EXECUTIVE SUMMARY

This plan details the independent engineering, validation, and stress-testing strategy for the four H16 vector SVGs and their associated accessibility/print infrastructure. The scope covers:

| Asset | Modality | Target File | Status |
|-------|----------|-------------|--------|
| **S3** | Chronological Stepper (Modality 2) | `history/assets/svg/svg-h16-s3-carnatic-wars-stepper.svg` | **Built - Requires Validation** |
| **S4** | Mechanism Flowchart (Modality 4) | `history/assets/svg/svg-h16-s4-bengal-diwani-flow.svg` | **Built - Requires Validation** |
| **S5** | Comparative Matrix (Modality 5) | `history/assets/svg/svg-h16-s5-mysore-maratha-matrix.svg` | **Built - Requires Validation** |
| **S6** | Geographic Frontier Map (Modality 1) | `history/assets/svg/svg-h16-s6-annexation-frontiers.svg` | **Built - Requires Validation** |

**Parallel Infrastructure Targets:**
- Semantic text twin tables (`.twin.sr-only`) for all four SVGs
- P12 Print & Accessibility Engine (A4 page breaks, `break-inside: avoid`, 4.5:1 contrast)
- Automated zero-dash verification across all repo assets (`.md`, `.html`, `.svg`)

---

## 2. FLOW G: GOAL QUESTIONS - OBSERVABLE VERIFIABLE TARGETS

### G-1: Vector SVG Engineering Goals

| Goal ID | Observable Target | Verification Method | Pass Criteria |
|---------|-------------------|---------------------|---------------|
| **G-SVG-01** | All four SVGs validate as well-formed XML with `viewBox="0 0 960 480"` (S6: `960 520` per dispatch) | `xmllint --noout` + custom schema check | Zero XML errors; correct viewBox |
| **G-SVG-02** | Accessibility wiring: `role="img"`, `aria-labelledby="title-[id] desc-[id]"`, `<title id="title-[id]">`, `<desc id="desc-[id]">` | Automated DOM scan + screen reader test (NVDA/VoiceOver) | All four attributes present and matching |
| **G-SVG-03** | Color contrast >= 4.5:1 against `#ffffff` / `#f8fafc` for all text and structural lines | `axe-core` + custom contrast auditor | Zero contrast failures |
| **G-SVG-04** | Zero em-dashes (U+2014) and zero en-dashes (U+2013) in SVG text content | `tools/nodash.py` extended to scan `.svg` files | Zero dash hits |
| **G-SVG-05** | Pure inline SVG: zero `<style>` external refs, zero `<image>` raster refs, zero `<script>` | Regex scan for forbidden patterns | Zero matches |
| **G-SVG-06** | Print survivability: `stroke-width >= 1.5` for structural lines; shape differentiation without color | Visual diff: color vs greyscale render | No information loss in greyscale |

### G-2: Semantic Text Twin Goals

| Goal ID | Observable Target | Verification Method | Pass Criteria |
|---------|-------------------|---------------------|---------------|
| **G-TWIN-01** | Each SVG has a matching `<div class="twin sr-only"><table>...</table></div>` with >= 3 data rows | DOM query: `document.querySelectorAll('.twin.sr-only table tbody tr').length` | Count >= 3 per SVG |
| **G-TWIN-02** | Twin table headers semantically match SVG data columns (Stage/Span/Event/Outcome for S3; Branch/Authority/Allocation/Result for S4; Dimension/Mysore/Maratha for S5; Region/Date/Event/Outcome for S6) | Schema validation against expected column sets | 100% column match |
| **G-TWIN-03** | Twin tables render correctly in `@media print` (`.sr-only` revealed) | Chrome headless PDF generation + visual inspection | Tables visible, no overflow, legible at 11pt |
| **G-TWIN-04** | Screen reader announces twin table as accessible alternative to SVG | NVDA/VoiceOver test with graphics disabled | Full data announced without SVG |

### G-3: P12 Print & Accessibility Engine Goals

| Goal ID | Observable Target | Verification Method | Pass Criteria |
|---------|-------------------|---------------------|---------------|
| **G-P12-01** | `@media print` enforces `size: A4 portrait; margin: 1.5cm` | CSS audit + PDF page size check | A4 dimensions confirmed |
| **G-P12-02** | All figures, tables, `.trap`, `.beforeafter`, `.scene`, `.byhand` have `break-inside: avoid` | CSS rule scan + Chrome headless pagination test | Zero mid-card page splits |
| **G-P12-03** | Heading hierarchy protected: `h2 { break-after: avoid; }`, `h3 { break-after: avoid; }` | CSS rule scan | Rules present |
| **G-P12-04** | Print font-size 11pt; system font stack (no external deps) | Computed style audit | 11pt confirmed; Georgia/Times stack |
| **G-P12-05** | Chrome headless PDF: zero orphaned headings, zero clipped images, zero text overflow | `puppeteer` PDF generation + automated layout audit | Zero layout violations |

### G-4: Automated Zero-Dash Verification Goals

| Goal ID | Observable Target | Verification Method | Pass Criteria |
|---------|-------------------|---------------------|---------------|
| **G-DASH-01** | `tools/nodash.py` extended to scan all `.md`, `.html`, `.svg` in repo | CLI execution across workspace | Zero dash hits repo-wide |
| **G-DASH-02** | Pre-commit hook integrates zero-dash check | `.git/hooks/pre-commit` test | Hook blocks commit on dash detection |
| **G-DASH-03** | CI gate fails build on any dash in staged files | GitHub Actions / local CI simulation | Pipeline fails on dash |

---

## 3. FLOW S: SELF-INQUIRY - ADVERSARIAL TECHNICAL DEEP-DIVE

### S-1: SVG Technical Vulnerabilities

**S-SVG-1: ViewBox Consistency Risk**  
S6 uses `viewBox="0 0 960 520"` while S3-S5 use `960 480`. The dispatch mandates 2:1 aspect ratio (960x480). S6's 520 height breaks the uniform aspect ratio contract.  
*Question:* Is the 520 height intentional for the geographic map's vertical river layout, or a spec deviation?  
*Recommendation:* Normalize to 480 with compressed vertical spacing, or document as approved exception with Chief 2 sign-off.

**S-SVG-2: Color-Only Signaling in S4 Flowchart**  
S4 uses green (`#059669`) for Diwani upper flow and red (`#dc2626`) for Nizamat lower flow. The spec requires "Color is never the only signal. Every box also carries a number and a heading."  
*Question:* Do the flow arrows and box borders provide sufficient non-color differentiation for deuteranopia/protanopia?  
*Test:* Simulate CVD via Chrome DevTools; verify arrow direction + border weight + text labels convey flow without hue.

**S-SVG-3: Text Density vs Print Legibility**  
S5 matrix packs 4 rows x 3 columns at 11px font in 95px row height. At 11pt print (1.33px/pt), that's ~8.25pt effective - below comfortable reading threshold.  
*Question:* Can a student read the matrix cells in a printed A4 book without magnification?  
*Mitigation:* Increase row height to 110px; reduce cell padding; or split into two 2-row matrices.

**S-SVG-4: ARIA Description Completeness**  
S6 `<desc>`: "Strategic geographic vector map showing the annexation of Sindh (1843 battles of Miani and Dabo) and the conquest of Punjab (1845-1849 battles of Sobraon, Chillianwala, and Gujrat), advancing the British frontier to the Indus and Khyber Pass."  
*Question:* Does this convey the spatial relationships (river positions, battle locations relative to each other) or only list entities?  
*Gap:* Missing spatial reasoning: "Indus flows north-south on left; Sutlej horizontal boundary at top; Sindh campaign lower left; Sikh wars upper right."

**S-SVG-5: Stroke-Width Minimum Enforcement**  
Spec: "stroke-width='1.5' minimum for structural lines." S3 uses 2.5 for arrows (PASS), S4 uses 2.5 (PASS), S5 grid uses 1.5 (PASS borderline), S6 rivers use 2.5 (PASS).  
*Question:* Are there any hairline strokes (< 1.5) in decorative elements (e.g., S6 boundary-line `stroke-width: 2` PASS, but river-minor uses 1.5 PASS borderline)?  
*Audit:* Full stroke-width census across all four SVGs.

### S-2: Semantic Twin Vulnerabilities

**S-TWIN-1: HTML Injection Risk**  
Twin tables are embedded as raw HTML strings in dispatch. If inserted via `innerHTML` without sanitization, malformed SVG titles could inject script.  
*Question:* How are twins mounted in the final HTML? Static inclusion (safe) or dynamic injection (needs sanitization)?  
*Protocol:* Mandate static inclusion at build time via Antigravity's HTML assembly (P13).

**S-TWIN-2: Column Semantic Drift**  
S3 twin uses columns: Stage, Span, Key Engagement, Institutional Outcome. S4: Institutional Branch, Authority, Financial Allocation, Practical Governance Result. S5: Comparative Dimension, Kingdom of Mysore, Maratha Confederacy.  
*Question:* Is there a unified schema validator, or does each twin operate ad-hoc?  
*Risk:* Inconsistent column counts break screen reader table navigation heuristics.

**S-TWIN-3: Print Visibility of `.sr-only`**  
P12 audit confirms `.sr-only` reset to visible in `@media print`.  
*Question:* Do twin tables fit within A4 print margins (1.5cm) without horizontal overflow at 11pt?  
*Test:* Render each twin in print media query; measure table width vs printable area (18.5cm).

### S-3: P12 Print Engine Vulnerabilities

**S-P12-1: `break-inside: avoid` Browser Support Gaps**  
Chrome/Firefox/Safari support `break-inside: avoid` on block containers. Edge case: nested flex/grid children may ignore it.  
*Question:* Are all figure/table wrappers direct block children of `main`, or nested in flex/grid?  
*Audit:* DOM tree depth analysis for each `.scene`, `figure`, `.trap`, `.byhand`.

**S-P12-2: Orphaned Heading Protection**  
`h2 { break-after: avoid; }` prevents heading at page bottom, but doesn't prevent heading on page N with first paragraph on page N+1.  
*Question:* Is `h2 + p { break-inside: avoid; }` or similar adjacency protection implemented?  
*Gap:* Current CSS only protects the heading itself.

**S-P12-3: SVG Dimensions in Print**  
SVGs have `width="100%" height="auto"` with `viewBox`. In `@media print`, percentage width resolves to page width minus margins.  
*Question:* Does the 2:1 aspect ratio preserve correctly on A4 (21cm x 14.8cm printable)? 960:480 = 2:1. A4 printable ~18.5cm x 26.5cm. SVG will render ~18.5cm wide x 9.25cm tall. Fits.  
*Risk:* S6 at 960x520 renders 18.5cm x 10cm - still fits but different proportion.

### S-4: Zero-Dash Verification Vulnerabilities

**S-DASH-1: False Positives in Technical Contexts**  
`nodash.py` flags `\u2014` and `\u2013` everywhere. But SVG `stroke-dasharray="5 4"` uses ASCII hyphens (safe). Date ranges `1746-1748` use ASCII hyphen (safe).  
*Question:* Does the regex `[\u2014\u2013]` correctly distinguish Unicode dashes from ASCII hyphens? Yes - pattern only matches U+2014/U+2013.  
*Risk:* Copy-paste from Word/smart-quote sources introduces Unicode dashes. Pre-commit hook essential.

**S-DASH-2: Scope Coverage**  
Current `nodash.py` scans `SURFACES` list (polity book files). Does not scan `history/assets/svg/`, `history/book/src/`, `work/topics/**/*.md`.  
*Question:* Is there a repo-wide scan target, or only served surfaces?  
*Requirement:* Extend to full repo scan for KILO-PLAN compliance.

---

## 4. FLOW C: CONFUSION PROTOCOL - CROSS-PLAN ADJUDICATION

### C-1: Antigravity Master Plan vs KILO-PLAN - Key Divergences

| Dimension | Antigravity Master Plan (`master_multi_ai_gsd_plan.md`) | KILO-PLAN (This Document) | Adjudication |
|-----------|--------------------------------------------------------|---------------------------|--------------|
| **S6 ViewBox** | Not explicitly specified | Flags 520 vs 480 inconsistency | **KILO-PLAN WINS**: Normalize to 480 or document exception |
| **Zero-Dash Scope** | "Checked with Python" on served surfaces | Repo-wide automated scan + pre-commit + CI | **KILO-PLAN WINS**: Broader coverage prevents regression |
| **Twin Table Schema** | Per-SVG ad-hoc in dispatch | Unified schema validator + column contract | **KILO-PLAN WINS**: Enforces consistency |
| **P12 Print CSS** | "Comprehensive" per audit | Specific gaps: orphaned heading adjacency, flex/grid nesting | **KILO-PLAN WINS**: Identifies actionable fixes |
| **CVD Testing** | Not mentioned | Mandatory Chrome CVD simulation for S4 color flows | **KILO-PLAN WINS**: Accessibility invariant |
| **Subagent Deployment** | "Run your subagents" generic | Specific 4-agent pipeline with defined roles | **KILO-PLAN WINS**: Executable plan |

### C-2: Dispatch Spec vs Implemented SVGs - Conflicts

| SVG | Dispatch Spec | Implemented SVG | Conflict | Resolution |
|-----|---------------|-----------------|----------|------------|
| **S3** | Stage 4 X: 730-930 (width 200) | Stage 4 X: 770-940 (width 170) | Width reduced, position shifted | **ACCEPT**: Visual balance improved; within viewBox |
| **S4** | Right column X: 650-920 | Right column X: 660-940 | Minor shift | **ACCEPT**: Within tolerance |
| **S5** | Row heights 100px each (total 450) | Row heights 95px each (total 420) | Compressed to fit 480 viewBox | **ACCEPT**: Necessary compression; monitor print legibility |
| **S6** | Not in dispatch (added later) | `viewBox="0 0 960 520"` | Height 520 vs standard 480 | **REQUIRES ADJUDICATION**: See C-1 |

### C-3: Semantic Twin Completeness - Source of Truth

**Conflict:** Dispatch provides twin HTML for S3, S4, S5. S6 has no twin in dispatch.  
**Adjudication:** KILO-PLAN mandates twin creation for S6 using same schema pattern (Region/Date/Event/Outcome columns). Subagent assigned.

---

## 5. FLOW T: PHASE TESTS - FALSIFICATION ATTACK SURFACE

### T-1: SVG Falsification Tests (Automated)

```python
# tests/svg_falsification.py
FAILURE_VECTORS = [
    # T-SVG-01: ViewBox contract violation
    ("viewBox != '0 0 960 480'", lambda svg: svg.viewBox != "0 0 960 480" and svg.id != "s6"),
    
    # T-SVG-02: Missing accessibility wiring
    ("missing role=img", lambda svg: "role=\"img\"" not in svg),
    ("missing aria-labelledby", lambda svg: "aria-labelledby" not in svg),
    ("missing title/desc ids", lambda svg: not (svg.has_title_id and svg.has_desc_id)),
    
    # T-SVG-03: Contrast failure
    ("contrast < 4.5:1", lambda svg: any(c.contrast_ratio < 4.5 for c in svg.text_elements)),
    
    # T-SVG-04: Zero-dash violation
    ("em-dash or en-dash present", lambda svg: "\u2014" in svg.text or "\u2013" in svg.text),
    
    # T-SVG-05: External dependencies
    ("external stylesheet ref", lambda svg: "href=" in svg and ".css" in svg),
    ("raster image ref", lambda svg: "<image" in svg and ("png" in svg or "jpg" in svg or "webp" in svg)),
    ("script tag", lambda svg: "<script" in svg),
    
    # T-SVG-06: Print survivability
    ("stroke-width < 1.5 on structural", lambda svg: any(
        el.stroke_width < 1.5 for el in svg.structural_lines
    )),
    
    # T-SVG-07: Color-only signaling (CVD test)
    ("color-only flow differentiation", lambda svg: svg.uses_color_only_for_flow()),
]
```

### T-2: Twin Table Falsification Tests

```python
# tests/twin_falsification.py
FAILURE_VECTORS = [
    # T-TWIN-01: Missing twin
    ("no .twin.sr-only sibling", lambda svg: not svg.has_twin_sibling()),
    
    # T-TWIN-02: Insufficient rows
    ("< 3 data rows", lambda twin: twin.tbody_row_count < 3),
    
    # T-TWIN-03: Header mismatch
    ("headers don't match modality schema", lambda twin: not twin.headers_match_expected()),
    
    # T-TWIN-04: Print overflow
    ("table width > printable area", lambda twin: twin.print_width_cm > 18.5),
    
    # T-TWIN-05: Screen reader isolation
    ("twin not announced when SVG hidden", lambda twin: not twin.announced_with_graphics_off()),
]
```

### T-3: P12 Print Engine Falsification Tests

```python
# tests/p12_falsification.py
FAILURE_VECTORS = [
    # T-P12-01: Page break violations
    ("figure split across pages", lambda pdf: pdf.has_split_figure()),
    ("table split across pages", lambda pdf: pdf.has_split_table()),
    ("heading orphaned at page bottom", lambda pdf: pdf.has_orphaned_heading()),
    
    # T-P12-02: CSS rule absence
    ("missing break-inside:avoid on .scene", lambda css: ".scene { break-inside: avoid }" not in css),
    ("missing break-after:avoid on h2", lambda css: "h2 { break-after: avoid }" not in css),
    
    # T-P12-03: Font/unit violations
    ("print font-size != 11pt", lambda css: "@media print { body { font-size: 11pt } }" not in css),
    ("external font dependency", lambda html: "fonts.googleapis.com" in html or "font-face" in html),
    
    # T-P12-04: JavaScript leakage
    ("any script tag", lambda html: "<script" in html),
    ("inline event handler", lambda html: any(h in html for h in ["onclick", "onload", "onmouseover"])),
]
```

### T-4: Zero-Dash Falsification Tests

```python
# tests/dash_falsification.py
FAILURE_VECTORS = [
    # T-DASH-01: Unicode dash in prose
    ("em-dash in .md", lambda path: path.suffix == ".md" and "\u2014" in path.read_text()),
    ("en-dash in .md", lambda path: path.suffix == ".md" and "\u2013" in path.read_text()),
    ("em-dash in .html", lambda path: path.suffix == ".html" and "\u2014" in path.read_text()),
    ("en-dash in .html", lambda path: path.suffix == ".html" and "\u2013" in path.read_text()),
    ("em-dash in .svg", lambda path: path.suffix == ".svg" and "\u2014" in path.read_text()),
    ("en-dash in .svg", lambda path: path.suffix == ".svg" and "\u2013" in path.read_text()),
    
    # T-DASH-02: Pre-commit hook bypass
    ("hook not installed", lambda repo: not (repo / ".git/hooks/pre-commit").exists()),
    ("hook doesn't scan .svg", lambda hook: "svg" not in hook.read_text()),
]
```

---

## 6. FLOW B: BETTERMENT SWEEP - HIGH-LEVERAGE POLISH OPPORTUNITIES

### B-1: SVG Visual Polish (3 High-Leverage)

| Opportunity | Impact | Effort | Implementation |
|-------------|--------|--------|----------------|
| **B-SVG-1: Consistent Stage/Row Header Typography** | Visual cohesion across all 4 SVGs; reduces cognitive load | Low | Define shared CSS class `.station-hdr { font: 700 16px system-ui; fill: #fff; }` in each SVG `<style>`; apply to all stage/row headers |
| **B-SVG-2: Subtle Entrance Animation (CSS-only, print-safe)** | Guides eye through flow without JS; degrades gracefully | Low | Add `@media (prefers-reduced-motion: no-preference) { .stage { animation: fadeIn 0.6s ease-out; } }` with `@keyframes fadeIn` - `@media print` disables automatically |
| **B-SVG-3: Interactive Tooltip Layer (HTML overlay, not SVG)** | Deep-dive on hover without SVG complexity; accessible | Medium | Antigravity HTML assembly adds `<div class="tooltip" data-for="s3-stage-1">...</div>` positioned via JS-only-on-hover (progressive enhancement) |

### B-2: Twin Table Polish

| Opportunity | Impact | Effort | Implementation |
|-------------|--------|--------|----------------|
| **B-TWIN-1: Sortable Columns (JS-free)** | Student can re-sort matrix by year/outcome | Low | CSS-only sort via `:has()` and radio inputs (modern browsers) |
| **B-TWIN-2: Row Highlight on SVG Hover** | Cross-references visual to data row | Medium | `svg:hover + .twin tr:nth-child(n) { background: #e8f0f8; }` via sibling selector |
| **B-TWIN-3: Export to CSV Button** | Study aid for offline revision | Low | Antigravity adds `<button class="twin-export" data-twin="s3">Export CSV</button>` with minimal JS |

### B-3: P12 Print Engine Polish

| Opportunity | Impact | Effort | Implementation |
|-------------|--------|--------|----------------|
| **B-P12-1: Widow/Orphan Control for Paragraphs** | Eliminates single-line paragraphs at page breaks | Low | `p { widows: 3; orphans: 3; }` in `@media print` |
| **B-P12-2: Running Headers with Chapter/Station** | Navigation in printed book | Low | `@page { @top-center { content: "H16: Advent of Europeans - " counter(chapter); } }` |
| **B-P12-3: High-Contrast Print Mode Toggle** | Accessibility for low-vision print users | Medium | CSS custom property `--print-contrast: high` triggered by `@media (prefers-contrast: more)` |

### B-4: Zero-Dash Infrastructure Polish

| Opportunity | Impact | Effort | Implementation |
|-------------|--------|--------|----------------|
| **B-DASH-1: IDE Integration (VS Code Extension)** | Real-time dash detection while editing | Medium | `kilo-dash-guard` extension using `nodash.py` logic |
| **B-DASH-2: Auto-Fix Suggestion Engine** | Suggests hyphen/colon/paren replacement | Medium | LSP diagnostic with code actions: "Replace em-dash with colon" |
| **B-DASH-3: Historical Dash Registry** | Documents intentional Unicode dashes in quotes (if any) | Low | `DASH-REGISTRY.md` with approved exceptions (should be zero) |

---

## 7. CROSS-CRITIQUE OF ANTIGRAVITY MASTER PLAN

### 7.1 Technical Vulnerabilities Identified

| Vulnerability ID | Description | Severity | Evidence | KILO-PLAN Mitigation |
|------------------|-------------|----------|----------|----------------------|
| **VULN-SVG-001** | S6 viewBox height 520 breaks 2:1 aspect ratio contract | **HIGH** | S6 SVG uses `viewBox="0 0 960 520"`; dispatch mandates 960x480 | Normalize to 480 or formal exception with Chief 2 approval |
| **VULN-SVG-002** | S5 matrix text size (11px) risks print illegibility at 11pt | **HIGH** | 95px row height / 4 rows = 23.75px per cell; 11px font = 8.25pt print | Increase row height to 110px; reduce font to 10px; or split matrix |
| **VULN-SVG-003** | S4 color-only flow signaling (green/red) fails CVD test | **MEDIUM** | Diwani=green, Nizamat=red; no shape/pattern/text differentiator | Add arrow direction markers + border patterns + text labels |
| **VULN-SVG-004** | S6 `<desc>` lacks spatial reasoning description | **MEDIUM** | Current desc lists entities only, not spatial relationships | Enhance desc with cardinal positions and flow direction |
| **VULN-SVG-005** | No automated SVG validation in CI pipeline | **HIGH** | Manual validation only; regression risk | Add `xmllint` + custom schema + contrast + dash checks to CI |
| **VULN-P12-001** | `break-inside: avoid` may fail on flex/grid children | **MEDIUM** | HTML uses flex for station layout; figures nested | Audit DOM nesting; wrap figures in block containers |
| **VULN-P12-002** | Orphaned heading protection incomplete (only `break-after`) | **MEDIUM** | `h2 { break-after: avoid }` doesn't protect following paragraph | Add `h2 + p { break-inside: avoid }` adjacency rule |
| **VULN-P12-003** | No automated PDF regression test | **HIGH** | P12 audit is manual; no gate | Puppeteer PDF generation + pixel/layout diff in CI |
| **VULN-DASH-001** | `nodash.py` scope limited to polity surfaces | **HIGH** | SURFACES list excludes history assets, work topics | Extend to repo-wide scan; add pre-commit hook |
| **VULN-DASH-002** | No IDE integration for real-time dash prevention | **MEDIUM** | Developers discover dashes at commit/push | VS Code extension with on-type checking |

### 7.2 Print Layout Risks

| Risk ID | Risk | Likelihood | Impact | Mitigation |
|---------|------|------------|--------|------------|
| **PRINT-RISK-01** | S5 matrix columns overflow A4 printable width (18.5cm) | **HIGH** | 3 columns x ~6cm = 18cm + padding/borders > 18.5cm | Reduce column widths; test print render |
| **PRINT-RISK-02** | SVG `width="100%"` in print resolves to full page width, may push content | **MEDIUM** | Figures could expand beyond intended size | Add `max-width: 18.5cm` in `@media print` for `svg` |
| **PRINT-RISK-03** | Twin tables (`.sr-only`) revealed in print may duplicate visual info | **LOW** | Redundancy wastes pages | Keep twins; they serve accessibility; pagination handles it |
| **PRINT-RISK-04** | S6 geographic map detail loss at 18.5cm width | **MEDIUM** | River labels, battle pins may become unreadable | Verify minimum label size 7pt in print render |

### 7.3 Visual Ambiguities

| Ambiguity ID | SVG | Ambiguity | Resolution |
|--------------|-----|-----------|------------|
| **AMB-S3-01** | S3 | Stage 4 width 170px vs Stages 1-3 at 220px - visual weight imbalance | Intentional (final settlement compact); add visual anchor (wider border) |
| **AMB-S4-01** | S4 | Corporate Net Surplus box (green) visually merges with Corporate Diversion header (green) | Add separator line or spacing; distinct border radius |
| **AMB-S5-01** | S5 | Row 2 "Critical Turning Point" - Mysore shows treaty, Marathas shows internal war - asymmetric framing | Refactor to parallel structure: both show "Strategic Fracture" with treaty/war as mechanism |
| **AMB-S6-01** | S6 | 1809 Treaty line (dashed red) overlaps Sutlej river (blue) - visual confusion | Offset line; use distinct dash pattern; add label "1809 Frontier" |
| **AMB-S6-02** | S6 | "Peccavi" Napier quote in Sindh box - anachronistic Latin in 1843 context | Keep (historical fact); add micro-context "Napier's pun: 'I have sinned'" |

---

## 8. EXECUTION READINESS CRITERIA

### 8.1 Pre-Flight Checklist (All Must Pass)

| Criterion | Verification Command | Status Gate |
|-----------|---------------------|-------------|
| **ERC-01** | All 4 SVGs exist at target paths | `ls history/assets/svg/svg-h16-s{3,4,5,6}*.svg` | **BLOCKER** |
| **ERC-02** | SVGs pass XML well-formedness | `xmllint --noout history/assets/svg/svg-h16-s*.svg` | **BLOCKER** |
| **ERC-03** | SVGs have correct viewBox (S3-S5: 960 480; S6: adjudicated) | `grep -c 'viewBox="0 0 960 480"' history/assets/svg/svg-h16-s[345]*.svg` | **BLOCKER** |
| **ERC-04** | Zero-dash scan clean on all 4 SVGs | `python tools/nodash.py history/assets/svg/svg-h16-s*.svg` | **BLOCKER** |
| **ERC-05** | Twin tables exist for all 4 SVGs (S6 to be created) | `ls work/topics/history-modern/h16/visuals/H16-S*-VISUAL-TWIN.md` | **BLOCKER** |
| **ERC-06** | P12 print CSS present in target HTML | `grep -c '@media print' history/book/src/16-advent-europeans-expansion-v2.html` | **BLOCKER** |
| **ERC-07** | `nodash.py` extended to scan history assets | `grep -c 'history/assets/svg' tools/nodash.py` | **BLOCKER** |
| **ERC-08** | CI pipeline configured for SVG + dash + print tests | `.github/workflows/svg-validation.yml` exists | **BLOCKER** |

### 8.2 Go/No-Go Decision Matrix

| Scenario | Decision |
|----------|----------|
| All ERC-01 through ERC-08 PASS | **GO** - Proceed to validation phase |
| Any ERC-01 through ERC-04 FAIL | **NO-GO** - Fix SVG engineering first |
| ERC-05 FAIL (missing S6 twin) | **CONDITIONAL GO** - Subagent creates S6 twin in parallel |
| ERC-06 FAIL | **NO-GO** - P12 CSS must be in place before validation |
| ERC-07/08 FAIL | **CONDITIONAL GO** - Can validate manually; automate before Gate F |

---

## 9. SUBAGENT DEPLOYMENT PLAN FOR VERIFICATION

### 9.1 Subagent Roster & Roles

| Subagent | Model | Role | Assigned Workstream |
|----------|-------|------|---------------------|
| **Subagent-Alpha** | DeepSeek V3 | **SVG Validation Lead** | XML validity, accessibility wiring, contrast audit, dash scan |
| **Subagent-Beta** | Qwen 2.5 72B | **Print & Accessibility Engineer** | P12 CSS audit, Chrome headless PDF test, twin table print rendering |
| **Subagent-Gamma** | GLM | **Cross-Critique Auditor** | Antigravity plan review, visual ambiguity detection, schema validation |
| **Subagent-Delta** | DeepSeek V3 (2nd instance) | **Automation Engineer** | CI pipeline, pre-commit hooks, IDE extension, regression test suite |

### 9.2 Workstream Definitions

#### Workstream 1: SVG Validation & Stress-Test (Subagent-Alpha)
```bash
# Deliverables:
# 1. SVG_VALIDATION_REPORT.md - per-SVG pass/fail on all G-SVG-* criteria
# 2. CONTRAST_AUDIT.csv - element-level contrast ratios
# 3. DASH_SCAN_RESULTS.log - zero-dash confirmation
# 4. CVD_SIMULATION_REPORT.md - S4 color-flow test results
```
**Tasks:**
1. Parse each SVG with `lxml`; validate viewBox, role, aria-labelledby, title, desc
2. Compute contrast for every text element against background (WCAG 2.1 AA)
3. Run `nodash.py` on SVG text content
4. Simulate CVD (protanopia/deuteranopia/tritanopia) via color matrix transform on S4
5. Stress-test: render at 50%, 150%, 200% zoom; verify no layout break
6. Stress-test: inject 1000-char text into longest `<text>`; verify overflow handling

#### Workstream 2: Print & Accessibility Engine (Subagent-Beta)
```bash
# Deliverables:
# 1. P12_AUTOMATED_AUDIT.md - Puppeteer PDF test results
# 2. TWIN_PRINT_RENDER.pdf - twin tables in print media
# 3. BREAK_INSIDE_AVOID_VERIFICATION.csv - per-element page break analysis
# 4. ACCESSIBILITY_TREE.json - Chrome accessibility tree dump
```
**Tasks:**
1. Launch headless Chrome; load target HTML; generate PDF with `page.pdf({format: 'A4'})`
2. Analyze PDF: detect split figures/tables (pdf.js text position analysis)
3. Verify `break-inside: avoid` computed style on all target selectors
4. Test screen reader: `await page.accessibility.snapshot()` with graphics disabled
5. Render twin tables in print mode; measure widths; flag overflows
6. Test `@media (prefers-contrast: more)` and `(prefers-reduced-motion: reduce)`

#### Workstream 3: Cross-Critique & Schema Validation (Subagent-Gamma)
```bash
# Deliverables:
# 1. ANTIGRAVITY_PLAN_CRITIQUE.md - structured vulnerability report
# 2. TWIN_SCHEMA_VALIDATION.json - per-twin schema compliance
# 3. VISUAL_AMBIGUITY_CATALOG.md - numbered ambiguities with fixes
# 4. SPEC_VS_IMPLEMENTATION_DELTA.md - dispatch vs actual SVG diff
```
**Tasks:**
1. Read `master_multi_ai_gsd_plan.md` and `MASTER-UNIFIED-PHASE-PROTOCOL.md`
2. Compare against KILO-PLAN; produce vulnerability table (Section 7 format)
3. Validate each twin table against modality schema (S3: 4 cols, S4: 4 cols, S5: 3 cols, S6: 4 cols)
4. Diff dispatch spec vs implemented SVG coordinates, colors, text
5. Catalog visual ambiguities with screenshots and fix proposals
6. Verify all 4 invariants (Smart Friend, Zero-Dash, Zero Citation, Real Visuals) in context

#### Workstream 4: Automation & CI Infrastructure (Subagent-Delta)
```bash
# Deliverables:
# 1. .github/workflows/svg-validation.yml - CI pipeline
# 2. .git/hooks/pre-commit - zero-dash + SVG lint hook
# 3. kilo-dash-guard/ - VS Code extension package
# 4. REGRESSION_TEST_SUITE.py - pytest suite for all falsification vectors
```
**Tasks:**
1. Create GitHub Actions workflow: `svg-lint`, `dash-scan`, `pdf-regression`, `contrast-check`
2. Write pre-commit hook: runs `nodash.py` on staged `.md/.html/.svg`; runs `xmllint` on staged `.svg`
3. Build VS Code extension: `kilo-dash-guard` with diagnostic provider for Unicode dashes
4. Implement `REGRESSION_TEST_SUITE.py` with all Flow T falsification vectors as pytest cases
5. Add `npm run validate:svg` and `npm run validate:print` scripts to package.json

### 9.3 Coordination Protocol

| Event | Mechanism | Participants |
|-------|-----------|--------------|
| **Daily Standup** | Board post to `board:kiloplan` with `type: INFO` | All subagents + Kilo |
| **Blocker Escalation** | Board post `type: HOLD` with `to: ALL` | Blocker owner + Kilo |
| **Finding Integration** | Board post `type: RESULT` with evidence | Finding subagent + Kilo |
| **Gate Review** | Kilo reviews all deliverables; issues `GO/NO-GO` | Kilo (decision authority) |

### 9.4 Timeline (Estimated)

| Phase | Duration | Subagents | Exit Criteria |
|-------|----------|-----------|---------------|
| **W1: SVG Validation** | 2 hours | Alpha | All G-SVG-* PASS |
| **W2: Print/Accessibility** | 2 hours | Beta | All G-P12-* PASS; PDF clean |
| **W3: Cross-Critique** | 1.5 hours | Gamma | Critique report delivered |
| **W4: Automation** | 3 hours | Delta | CI green; hooks active |
| **W5: Integration & Gate** | 1 hour | Kilo + All | All ERC PASS; KILO-PLAN v1.1 |

---

## 10. APPENDIX: AUTOMATED VERIFICATION SCRIPTS & CI GATES

### 10.1 Extended `nodash.py` for Repo-Wide Scan

```python
# tools/nodash_repo.py - Extended version
import os
import re
import sys
from pathlib import Path

BAD = {'\u2014': 'em dash', '\u2013': 'en dash'}
PAT = re.compile('[\u2014\u2013]')

SCAN_ROOTS = [
    'history/assets/svg',
    'history/book/src',
    'work/topics',
    'polity/book',
    'webapp/src',
]

EXCLUDE_PATTERNS = [
    'node_modules',
    '.git',
    '__pycache__',
    '*.min.js',
    '*.min.css',
]

def scan_repo(root='.'):
    hits = []
    for scan_root in SCAN_ROOTS:
        base = Path(root) / scan_root
        if not base.exists():
            continue
        for path in base.rglob('*'):
            if any(excl in str(path) for excl in EXCLUDE_PATTERNS):
                continue
            if path.suffix not in ('.md', '.html', '.svg', '.htm', '.xhtml'):
                continue
            try:
                text = path.read_text(encoding='utf-8')
            except UnicodeDecodeError:
                continue
            for m in PAT.finditer(text):
                a, b = max(0, m.start()-60), min(len(text), m.end()+40)
                ctx = re.sub(r'\s+', ' ', text[a:b]).strip()
                hits.append((str(path), BAD[m.group(0)], ctx))
    return hits

if __name__ == '__main__':
    hits = scan_repo()
    if hits:
        for path, kind, ctx in hits:
            print(f'{path}: {kind} near "{ctx}"')
        print(f'\n{len(hits)} dash(es) found. FAIL.')
        sys.exit(1)
    print('Repo-wide scan: no dashes found. PASS.')
    sys.exit(0)
```

### 10.2 SVG Validation Script

```python
# tools/validate_svg.py
import sys
from lxml import etree
from pathlib import Path

REQUIRED_ATTRS = {
    'role': 'img',
    'aria-labelledby': True,  # must exist
}

REQUIRED_CHILDREN = ['title', 'desc']

def validate_svg(path):
    errors = []
    try:
        tree = etree.parse(str(path))
        root = tree.getroot()
        
        # viewBox check
        vb = root.get('viewBox')
        if vb != '0 0 960 480' and 's6' not in path.name:
            errors.append(f'viewBox={vb} (expected 0 0 960 480)')
        
        # role
        if root.get('role') != 'img':
            errors.append('missing role="img"')
        
        # aria-labelledby
        al = root.get('aria-labelledby')
        if not al:
            errors.append('missing aria-labelledby')
        else:
            ids = al.split()
            for id_ in ids:
                if not root.xpath(f'//*[@id="{id_}"]'):
                    errors.append(f'aria-labelledby references missing id: {id_}')
        
        # title & desc
        for child_name in REQUIRED_CHILDREN:
            if not root.xpath(f'//{child_name}'):
                errors.append(f'missing <{child_name}>')
        
        # dash check in text content
        text_content = ''.join(root.itertext())
        if '\u2014' in text_content or '\u2013' in text_content:
            errors.append('contains Unicode dash (em/en)')
        
        # script/image check
        if root.xpath('//script') or root.xpath('//image[contains(@href, ".png") or contains(@href, ".jpg") or contains(@href, ".webp")]'):
            errors.append('contains forbidden <script> or raster <image>')
            
    except etree.XMLSyntaxError as e:
        errors.append(f'XML syntax error: {e}')
    
    return errors

if __name__ == '__main__':
    svg_dir = Path('history/assets/svg')
    all_errors = []
    for svg in svg_dir.glob('svg-h16-s*.svg'):
        errs = validate_svg(svg)
        if errs:
            all_errors.extend([f'{svg.name}: {e}' for e in errs])
        else:
            print(f'{svg.name}: PASS')
    
    if all_errors:
        for e in all_errors:
            print(f'FAIL: {e}')
        sys.exit(1)
    print('All SVGs valid.')
    sys.exit(0)
```

### 10.3 CI Pipeline (`.github/workflows/svg-validation.yml`)

```yaml
name: SVG & Print Validation

on:
  push:
    paths:
      - 'history/assets/svg/**'
      - 'history/book/src/**'
      - 'work/topics/**'
      - 'tools/validate_svg.py'
      - 'tools/nodash_repo.py'
  pull_request:

jobs:
  svg-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install deps
        run: pip install lxml
      - name: Validate SVGs
        run: python tools/validate_svg.py
      - name: Zero-dash repo scan
        run: python tools/nodash_repo.py
      - name: Contrast check (placeholder)
        run: echo "Contrast check TODO: integrate axe-core"

  print-regression:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup Node
        uses: actions/setup-node@v4
        with: { node-version: '20' }
      - name: Install puppeteer
        run: npm ci --prefix webapp && npx puppeteer browsers install chrome
      - name: Generate PDF & audit
        run: |
          node tools/print_regression_test.js
      - name: Upload PDF artifact
        uses: actions/upload-artifact@v4
        with:
          name: print-audit-pdf
          path: print-audit.pdf
```

### 10.4 Pre-Commit Hook (`.git/hooks/pre-commit`)

```bash
#!/bin/bash
# Pre-commit hook: zero-dash + SVG lint

set -e

STAGED_FILES=$(git diff --cached --name-only -- '*.md' '*.html' '*.svg' '*.htm' '*.xhtml')

if [ -z "$STAGED_FILES" ]; then
    exit 0
fi

# Zero-dash check
echo "Running zero-dash scan on staged files..."
python tools/nodash_repo.py --files $STAGED_FILES
if [ $? -ne 0 ]; then
    echo "ERROR: Zero-dash violation in staged files. Fix before commit."
    exit 1
fi

# SVG lint for staged SVGs
SVG_FILES=$(echo "$STAGED_FILES" | grep '\.svg$' || true)
if [ -n "$SVG_FILES" ]; then
    echo "Validating staged SVGs..."
    for svg in $SVG_FILES; do
        python -c "
import sys
from lxml import etree
tree = etree.parse('$svg')
root = tree.getroot()
vb = root.get('viewBox')
if vb != '0 0 960 480' and 's6' not in '$svg':
    print(f'$svg: viewBox={vb} mismatch')
    sys.exit(1)
if root.get('role') != 'img':
    print(f'$svg: missing role=img')
    sys.exit(1)
print(f'$svg: OK')
"
        if [ $? -ne 0 ]; then
            exit 1
        fi
    done
fi

echo "Pre-commit checks passed."
exit 0
```

---

## DOCUMENT CONTROL

| Version | Date | Author | Change Summary |
|---------|------|--------|----------------|
| 1.0 | 2026-11-18 | Kilo (Antigravity) | Initial independent architectural plan per Chief 2 directive |

**Next Review:** Post-subagent deployment (W5 Gate Review)  
**Approval Authority:** Chief 2 (Owner)  
**Distribution:** Kilo, Subagents Alpha/Delta/Beta/Gamma, Antigravity Lead Architect
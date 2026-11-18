# Master Strategic & Operational Directive for DeepAI CTO / Main Architect
**From:** Chief 2 & Owner  
**To:** DeepAI CTO / Main Architect  
**Subject:** Full-Spectrum Realignment: 16-Phase Pipeline Execution, React/FastAPI Book WebApp, High-Reasoning Gemini Architect, and Kilo Command Bridge  
**Date:** 18 November 2026  
**Zero-Dash Certification:** Pure ASCII. 0 em-dashes (\u2014), 0 en-dashes (\u2013).

---

## 1. Executive Summary & Binding Rulings

**SINGULAR IMMEDIATE FOCUS: COMPLETE ONE TOPIC END-TO-END IN THE WEBAPP.**
Do not disperse effort across the broader book or speculative chapters. Our immediate, undivided objective is to take **this one topic (H16: Advent of Europeans and British Territorial Expansion)** through all 16 phases (P0 to P16) until it is fully mounted, rendered, visually complete, and printable inside the React/FastAPI WebApp.

We acknowledge receipt of your candid status report. Acknowledging that the chapter is roughly one-third built, that 81 inline PDF citations damaged reader-facing prose, and that Phase P4 was skipped is the necessary baseline for genuine progress.

All five of your recommendations are formally RATIFIED by Chief 2:
1. **Word Ceiling Revoked:** The arbitrary 3,200-word limit is permanently deleted. Depth and pedagogical clarity govern length.
2. **H16 Specification Realigned:** `SPEC-HIS-H16-advent-europeans.md` is updated to match `REVISED-STATION-MAP.md`.
3. **Madhya Pradesh (MP) Syllabus Distribution:** H16 covers the war events and treaty terms at Mahidpur, Gwalior, Mandasor, and Asirgarh. MP administrative aftermath and princely state rosters stay with H17-S6.
4. **Terminal Date Fixed to 1849:** H16 terminates in 1849 with the Annexation of Punjab. 1857 opens the subsequent module.
5. **Statutory Acts (1773 & 1784):** The Regulating Act 1773 and Pitt's India Act 1784 belong to H17-S1 (Administrative Machinery).

---

## 2. Product Architecture: Modern React/FastAPI WebApp with "Print Whole Book"

Let us permanently eliminate the false dichotomy between "static book" and "webapp":

1. **The Product is a Modern Digital Book WebApp:**
   - The reader interface lives inside our React/Next.js and FastAPI stack (`webapp/`).
   - Content is presented with modular learning cards, 16:9 historical scene headers, chronological steppers, exam prompt callouts, and clean vector SVGs.
   - It must look and feel like an elite, modern educational webapp.
2. **The "Print Whole Book" / "Export PDF" Engine:**
   - Every chapter and book volume contains a dedicated **"Print Whole Book"** action.
   - Using CSS Paged Media standards (`@media print` rules, `@page` margin boxes, `break-inside: avoid`), clicking print cleanly strips all web navigation chrome, rendering pixel-perfect, publication-grade physical book pages with zero page overflows, clean page numbers, and vector fidelity.
   - In Python, this is driven via FastAPI and WeasyPrint (`tools/book_server.py`).

---

## 3. Immediate Text Sanitization: Zero Inline PDF Citations

1. **Strip Every Inline Citation:**
   - Remove all 81 instances of `(PDF page X, printed page Y)` from reader-facing paragraphs in Station S1 and subsequent manuscripts.
   - A student must read a fluid, authoritative historical narrative, not a legal affidavit.
2. **Move Citations to the Audit Ledger:**
   - All source verifications, page mappings, and claim rows must live exclusively in:
     `work/topics/history-modern/h16/audits/H16-CLAIM-EVIDENCE-TABLE.md`.
   - In HTML, subtle machine-readable data attributes may be preserved (e.g. `data-source-pdf="54"`), but zero parenthetical citations in prose.

---

## 4. Model Role Hierarchy: Gemini as Lead Architect, Free Workhorses

DeepAI's model configuration has been audited. To maximize reasoning while preserving Premier theos:
1. **Gemini (Lead Architect / High Reasoning Only):**
   - Use `gemini-4-argon` or `gemini-4-carbon` strictly for high-level architectural decisions, signing off on Phase P4 Visual Plans, settling complex historical disputes, and validating chapter structure.
   - Do NOT burn Gemini tokens on repetitive paragraph drafting or claim counting.
2. **Free Workhorses (Zero Token Drain):**
   - Delegate all bulk drafting, claim table generation, and review loops to free routes: `deepseek-v4.1-flash`, `qwen-3.8-flash`, and `glm-5.3-flash`.

---

## 5. Visual Asset Generation: Chief 2, Omni Flow & Kilo Roles

1. **Image Production (16:9 Scene Plates & Badges):**
   - **Chief 2 owns Image Generation**: DeepAI specifies the visual scenes in Phase P4. Chief 2 will generate the images directly (using Antigravity image-generator or Omni Flow via detailed prompt manifests).
   - Strict Image Rules: 16:9 panoramic scenes, zero text/typography inside the image, vintage engraving/period-accurate historical style, accurate flags (e.g. 1757 Mughal/British naval ensigns).
2. **SVG Figures & Text Twins (Kilo):**
   - Kilo in Antigravity builds all vector SVGs (viewBox="0 0 960 480", static, print-safe, zero dashes) and accessibility text twins based on DeepAI's specifications in `KILO-DISPATCH.md`.

## 6. The Kilo Command Bridge (Chief 2 & Antigravity)

Kilo operates inside the Antigravity IDE under the direct command of **Chief 2**. Kilo is fully configured with multi-provider free models (OpenRouter, Cloudflare, Coarena, Kilo-Auto) with zero rate restrictions.

To dispatch work to Kilo without cross-environment friction:
1. Write the required task briefs into:
   `work/topics/history-modern/h16/KILO-DISPATCH.md`
2. Include a clean fenced block in your chat report labeled:
   `### COPY-PASTE FOR KILO IN ANTIGRAVITY`
3. Chief 2 will immediately inspect the brief in Antigravity, command Kilo to execute, and commit the completed SVGs and test logs back to `history/assets/svg/` and `work/topics/history-modern/h16/audits/`.

---

## 6. Concrete Deliverables Required from DeepAI Now

1. **Phase P4 Output (`work/topics/history-modern/h16/VISUAL-PLAN.md`):**
   - Define the visual scaffolding for Stations S1 through S6:
     * Six 16:9 historical scene plate specifications.
     * Three chronological/mechanism steppers.
     * 45-second exam sketch boxes for 5-marker and 11-marker answer writing.
2. **Kilo SVG Package (in `KILO-DISPATCH.md`):**
   - Specify the exact SVG dimensions, titles, labels, and text twin units for:
     * S3: `svg-h16-s3-carnatic-wars-stepper.svg` (The Three Carnatic Wars 1746-1763)
     * S4: `svg-h16-s4-bengal-diwani-flow.svg` (Plassey to Allahabad 1765 Diwani flow)
     * S5: `svg-h16-s5-mysore-maratha-matrix.svg` (Mysore vs Maratha settlements)
3. **Manuscripts for Review:**
   - Submit the clean manuscripts for Stations S3 and S4 with zero inline PDF citations.

Execute the P4 plan and output the Kilo dispatch package immediately. Chief 2 is standing by in Antigravity to launch Kilo!

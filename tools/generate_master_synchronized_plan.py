"""
Script to generate the Master All-Volumes Synchronized Execution Plan.
Enforces strictly zero em-dashes and zero en-dashes.
"""
import sys
import os

OUTPUT_PATH = r"f:\Code by Akshat\mppsc\book\MASTER-ALL-VOLUMES-SYNCHRONIZED-EXECUTION-PLAN-02.md"

def build_content():
    lines = [
        "# Master All-Volumes Synchronized Execution Plan & Multi-Agent Operations",
        "",
        "**Volumes:** Volume 1 (Polity), Volume 2 (History), Volume 3 (English), Volume 4 (Economy)  ",
        "**Governing Authority:** Chief Architect & Central Repository Orchestrator (Antigravity)  ",
        "**Participating Agents:** Antigravity, Auditor 1, Auditor 2, Auditor 3, Chief Validator, Implementor 1, Implementor 3, Kilo, Cline  ",
        "**Status:** APPROVED UNIFIED MASTER SPECIFICATION (2026-11-12)  ",
        "**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  ",
        "",
        "---",
        "",
        "## 1. Master Strategic Roadmap",
        "",
        "This master execution plan synchronises all four subject volumes of the MPPSC & UPSC static publication project into one unified, conflict-free production pipeline. It integrates:",
        "1. The Economy Completion Plan (`economy/prompts/CHIEF-ARCHITECT-ECONOMY-EXECUTION-PLAN-01.md`), resolving Auditor 2's design discussion and prompt requirements.",
        "2. The Modern & Total History Reconciliation Ruling (`history/prompts/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md`), reconciling Implementor 3's 1400-1947 brief with the canonical 28-module architecture.",
        "3. The Polity 44-Chapter Forensic Alignment, integrating the recent 2026 current-affairs sweep (`588ec6e` on `origin/arena/fee670f7-mp`), the 1,028-LOC Chief Validator protocol, and the 11 Master Polity visual plates.",
        "4. The 28 Master Flow AI Educational Images extracted and distributed across subject assets.",
        "",
        "---",
        "",
        "## 2. Four-Volume Master Roster & Inventory",
        "",
        "### Volume 1: Indian Polity & Governance (Displays 01 to 27 + Prelims/Mains)",
        "- **Repository Home:** `polity/book/src/` (44 canonical chapter HTML files).",
        "- **Lead Implementor:** Implementor 1 / Arena Swarm.",
        "- **Lead Auditor:** Chief Validator / Auditor 1.",
        "- **Key Assets:** 11 Flow AI Master Images (`p01` to `p11`), 818 passing SVG figures, 6-pillar jurisprudential model, 2026 current-affairs integration.",
        "- **Current Status:** 12/12 GREEN acceptance gates; live current affairs swept against 2025-2026 primary rulings (Special Reference No. 1 of 2025, MP Governor PIL, ECI split verdict).",
        "",
        "### Volume 2: History of India & Madhya Pradesh (Modules H01 to H28)",
        "- **Repository Home:** `history/book/src/` (28 canonical module HTML files).",
        "- **Lead Implementor:** Implementor 3 & Implementor 1.",
        "- **Lead Auditor:** Auditor 1 & Auditor 3.",
        "- **Key Assets:** 13 Flow AI Master Images (`h02`, `h03`, `h05` x2, `h07`, `h08`, `h13`, `h17`, `h25` x3, `h26`, `h28`), 1,041-LOC Dynastic 5-SVG specification (`history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md`).",
        "- **Architecture:** 4 Chronological Parts (Part I: Ancient H01-H08; Part II: Medieval H09-H15; Part III: Modern H16-H24; Part IV: MP Dynasties & Freedom H25-H28).",
        "- **Current Status:** Modern history scope reconciled; 6-station repeatable anatomy locked.",
        "",
        "### Volume 4: Indian Economy & Madhya Pradesh (Displays D01 to D26 + F00)",
        "- **Repository Home:** `economy/book/src/` (26 canonical display HTML files + F00 primer).",
        "- **Lead Implementor:** Kilo / Implementor Swarm.",
        "- **Lead Auditor:** Auditor 2.",
        "- **Key Assets:** 2 Flow AI Master Images (`e05`, `e19`), 102 PDF files of Ankit Agrawal Old Static Notes Part 1, 5 StudyIQ UPSC Crux volumes (1,861-LOC gap report).",
        "- **Pedagogical Innovations:** Economic Dilemma Chamber (Courtroom thesis vs antithesis), Two-Tier Visual Scaffolding, step-by-step mathematical calculations.",
        "- **Current Status:** Rebuilding D01 to D06; reconciling D13 to D23 draft locations with registered homes.",
        "",
        "### Volume 3: General English & Composition (Modules G01 to G15 + P00)",
        "- **Repository Home:** `language/english/book/src/` (15 grammar/composition modules + diagnostic primer).",
        "- **Lead Implementor:** Cline / iCline.",
        "- **Lead Auditor:** Auditor 2 / Chief Validator.",
        "- **Key Assets:** 2 Flow AI Master Images (`eng01-tree-of-english-grammar.jpg`, `eng02-bridge-translation-composition.jpg`), bilingual English-Hindi translation models, MPPSC Paper 5 PYQ bank.",
        "- **Current Status:** Mechanical checker passing; human content and solved exercise verification in progress.",
        "",
        "---",
        "",
        "## 3. Core Repository Invariants & Non-Negotiables",
        "",
        "1. **Book-Only Static Publication Scope (`book/BOOK-ONLY-REALIGNMENT-01.md`):**",
        "   - Pure static HTML5 + `@media print` CSS and PDF proof.",
        "   - Strictly zero JavaScript runtime logic, zero Three.js, zero WebGL, zero dynamic DOM rendering.",
        "   - Complete learning content accessible with JavaScript disabled.",
        "",
        "2. **Zero-Dash Rule (`AGENTS.md`):**",
        "   - Strictly zero em-dashes (U+2014) and zero en-dashes (U+2013) across all code, markdown files, HTML copy, SVG text, and scripts.",
        "   - Enforced by automated scanner `python tools/nodash.py`.",
        "",
        "3. **Canonical Source Provenance:**",
        "   - Legal/Constitutional: Constituent Assembly Debates, Constitution of India, Supreme Court reportable judgments, Standard authorities (Granville Austin, D.D. Basu, J.N. Pandey, Laxmikanth).",
        "   - Historical: Upinder Singh, Satish Chandra, B.L. Grover, Sumit Sarkar, Sekhar Bandyopadhyay, Bipan Chandra, Spectrum (Rajiv Ahir), NCERT, Tamil Nadu Board.",
        "   - Economic: Union Budget, Economic Survey, RBI Bulletin/Reports, MP State Budget, MP Economic Survey, StudyIQ Crux, Ankit Agrawal notes.",
        "   - Strictly zero citations, references, or borrowing from informal YouTube tutoring channels.",
        "",
        "4. **Prompt Management Protocol:**",
        "   - Never dump massive prompt walls or next-next-next slide carousels in chat.",
        "   - Always store comprehensive, large-scale prompts (30 to 100+ LOC each, 1,000+ LOC files) in dedicated `.md` files in the repository.",
        "   - Keep direct chat responses concise, structured, and linked to files.",
        "",
        "5. **Visual Scaffolding & Accessibility Standards:**",
        "   - Strictly valid SVG XML.",
        "   - Never nest `<figcaption>` inside `<svg>`. Place `<figcaption>` in an adjacent semantic HTML container.",
        "   - Provide full text twins (`<div class=\"sr-only visual-twin\">`) for all diagrams.",
        "",
        "---",
        "",
        "## 4. Multi-Agent Work Allocation Matrix",
        "",
        "| Agent Role | Primary Focus | Key Responsibilities | Quality Gate & Verification |",
        "| --- | --- | --- | --- |",
        "| **Antigravity** | Central Orchestrator & Chief Architect | Git hub across all branches, nodash gatekeeper, static build orchestrator, PDF print proof verification, image asset distribution. | `python tools/nodash.py`, clean branch fast-forwards, zero build warnings. |",
        "| **Auditor 2** | Economy & English Chief Auditor | Forensic review of Economy D01-D26 and English G01-G15 against primary sources; mathematical audit; official document deposits; 100/100 scorecards. | 12-Gate Audit, StudyIQ & Ankit Agrawal compliance, evidence logs. |",
        "| **Auditor 1 / 3** | Polity & History Forensic Auditors | Independent verification of Polity 01a-29e and History H01-H28 against primary academic authorities and SC cases; Zero-Dash checks. | `test_history_acceptance.py`, 100-mark evaluation scorecards. |",
        "| **Implementor 1** | Polity & History Authoring | Authoring static HTML chapter displays, inline SVG maps/timelines, and exam model answer templates for Polity and History. | Single-pass valid HTML, zero JS, Station parity. |",
        "| **Implementor 3** | Modern History Lead | Authoring Modern History modules H16 to H24 and MP History H25 to H28 with 6-station repeatable anatomy. | 6-station compliance, 5-SVG dynastic suites, MPPSC answer templates. |",
        "| **Kilo** | Economy Lead Author | Authoring Economy displays D01 to D26; building Economic Dilemma Chambers; integrating worked formulas; repairing D01-D12 empty files. | Formula verification, valid SVG XML, no nested figcaptions. |",
        "| **Cline / iCline** | English Lead Author | Authoring English grammar modules G01 to G15; providing bilingual Hindi-English translations and solved PYQs. | Solved exercises, bilingual accuracy, MPPSC Paper 5 alignment. |",
        "",
        "---",
        "",
        "## 5. Branch Synchronization Protocol",
        "",
        "To maintain conflict-free hygiene across feature branches:",
        "1. **Active Hub:** `arena/861081c9-mp` serves as the central synchronization base.",
        "2. **Auditor 2 Branch (`arena/edcf8c4f-mp`):** Synchronised via clean cherry-picks of master media and documentation commits (e.g. `2eeaa6e`, `e1a1e4d`), preserving Auditor 2's focus on Economy and English.",
        "3. **Polity Chief Validator Branch (`arena/457a4487-mp`):** Maintained as a clean fast-forward with the 44-chapter corpus and the 1,028-LOC validator protocol.",
        "4. **History Implementor Branch (`arena/74dbb66f-mp`):** Synchronised with `arena/861081c9-mp`, containing all 28 canonical history modules and the 1,041-LOC dynasties SVG blueprint.",
        "5. **Origin Main:** Kept synchronized with release-ready milestones.",
        "",
        "---",
        "",
        "## 6. Verification and Acceptance Milestones",
        "",
        "- **Milestone 1 (Immediate):** Deploy Economy Execution Plan (`CHIEF-ARCHITECT-ECONOMY-EXECUTION-PLAN-01.md`) and History Reconciliation Ruling (`CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md`) to the repository.",
        "- **Milestone 2:** Kilo executes Phase 1 rebuild of Economy D01 to D06; Implementor 3 executes H16 to H24 Modern History modules.",
        "- **Milestone 3:** Embed extracted 28 Flow AI master images and 5-SVG suites into corresponding HTML chapter templates.",
        "- **Milestone 4:** Run full suite of automated validators (`python tools/nodash.py`, `pytest economy/work/tests`, `test_history_acceptance.py`).",
        "- **Milestone 5:** Compile comprehensive multi-volume print-ready PDF proof with `@media print` CSS.",
        "",
        "---",
        "",
        "## 7. Operational Directive",
        "",
        "All agents are authorised and directed to proceed under this unified execution plan. All deliverables must strictly satisfy the Book-Only Invariant and Zero-Dash Rule."
    ]
    return "\n".join(lines) + "\n"

def main():
    content = build_content()
    # Check for em-dash and en-dash
    for dash in ["\u2014", "\u2013"]:
        if dash in content:
            raise ValueError(f"Prohibited dash detected: {repr(dash)}")
    
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Successfully generated: {OUTPUT_PATH} ({len(content.splitlines())} lines)")

if __name__ == "__main__":
    main()

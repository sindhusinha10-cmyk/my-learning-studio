# IMPLEMENTOR 1 MASTER DIRECTIVE: POLITY FINALIZATION & CONSTITUTIONAL AUTHOR

**Assigned AI:** Implementor 1  
**Working Branch:** `arena/fee670f7-mp` (or `main`)  
**Mission:** Complete the final factual and statutory polish of Volume 1 (Indian Polity & Constitution), integrate researcher forensic findings, and support History Volume authoring.

---

## 1. Core Operating Invariants (Must Follow Without Exception)

1. **Book-Only Static Scope:**
   - Pure semantic HTML5 with `@media print` CSS.
   - Absolutely ZERO JavaScript runtime logic, zero WebGL/Canvas, zero dynamic DOM.
   - Every table, flowchart, and visual must be static inline SVG or HTML table.
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`-`, U+2014) and ZERO en-dashes (`-`, U+2013).
   - Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **Canonical Legal & Constitutional Attribution:**
   - Derive all legal rules from primary sources:
     - The Constitution of India (Ministry of Law and Justice, official text).
     - Constituent Assembly Debates (CAD official reports).
     - Landmark Supreme Court cases and authoritative constitutional scholars (Granville Austin, D.D. Basu, Dr. J.N. Pandey, M. Laxmikanth).
   - Strictly sanitize and scrub any third-party coaching platform names, YouTube references, or informal coaching jargon.
4. **PowerShell Environment Safe Rule:**
   - Target files are located in `polity/book/` and `polity/src/` (DO NOT look in `book/polity/` - that path does not exist).
   - NEVER run inline Python one-liners with brackets `[]` in PowerShell. Run scripts directly.

---

## 2. Immediate Workflow: 2-Phase Execution

### Phase 1: Planning & Gap Reconciliation
1. Review `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`.
2. Inspect the 4 target areas requiring constitutional precision:
   - **Point A (Article 370 & State-to-UT Conversion):** In `polity/book/07-union-and-territories.html`, clarify the Supreme Court's ruling in *In Re: Article 370* (2023). Note that the Court did not determine whether Parliament can downgrade a State into a Union Territory under Article 3 because the Solicitor General formally gave an undertaking that Statehood will be restored to Jammu & Kashmir (with Ladakh remaining a separate UT).
   - **Point B (Crown Rule Legislation & PESA):** In `polity/book/01b-crown-rule.html`, re-classify the 1885 Indian Telegraph Act under Crown Rule statutory instruments. Clarify Article 243M(1) (non-applicability of Part IX to Fifth Schedule Areas) vs Article 243M(4)(b) (Parliament's enabling power to extend Part IX via PESA 1996). Cite Section 3 of PESA (State legislation must conform with customary law and community dispute resolution).
   - **Point C (Madhya Pradesh Constitutional Machinery):** In `polity/book/` local government and constitutional bodies chapters, embed:
     * MP State Election Commission: Notified 1 Feb 1994 under Art 243K & 243ZA. First Commissioner: N.B. Lohani.
     * MP State Finance Commission: Constituted under Art 243I & 243Y.
     * MP Lokayukta Act 1981: Statutory anti-corruption ombudsman with mandatory CJ consultation.
     * MP PESA Rules 2022: Notified on 15 Nov 2022 across 89 Scheduled development blocks in 20 districts.
   - **Point D (Attribution Sanitization):** Scrub any remaining informal coaching handles or colloquialisms.

### Phase 2: Implementation & Audit Gate
1. Apply targeted patches cleanly to the HTML files in `polity/book/`.
2. Run the automated audit suite:
   ```powershell
   python polity/audit/check_copy.py
   ```
   *(Must exit 0 with all 12 quality gates GREEN).*
3. Coordinate with Auditor 1 to review and sign off the final volume.

---

## 3. Reference Files & Artifacts
- Forensic Report: `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`
- Master Polity Blueprint: `polity/prompts/MASTER-ALL-AI-POLITY-FACT-AUDIT-PROMPT-01.md`
- Acceptance Test Suite: `polity/audit/check_copy.py`

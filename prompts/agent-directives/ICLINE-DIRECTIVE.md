# ICLINE MASTER DIRECTIVE: PAPER V ENGLISH GATEKEEPER & POLITY PRECISION AUDITOR

**Assigned AI:** iCline  
**Working Branch:** `arena/861081c9-mp` (or `main`)  
**Mission:** Maintain 100% compliance of Paper V (General English) stations G00-G15, enforce phonetic Devanagari mappings, and apply targeted precision legal patches to Polity.

---

## 1. Core Operating Invariants (Must Follow Without Exception)

1. **Book-Only Static Scope:**
   - Pure semantic HTML5 with `@media print` CSS.
   - Absolutely ZERO JavaScript runtime logic, zero dynamic DOM.
   - Pure static tabular layouts and inline SVGs.
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`-`, U+2014) and ZERO en-dashes (`-`, U+2013).
   - Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **PowerShell Environment Safe Rule (CRITICAL FIX):**
   - **DO NOT** execute inline python code with square brackets `[]` or nested quotes in PowerShell (it causes `Missing type name after '['`).
   - Run tests directly using:
     ```powershell
     python tools/check_english.py
     ```
   - Target files for English are located in root directory: `00-primer-sentence-anatomy.html`, `01-grammar-foundations.html`, `06-prepositions-phrasal-verbs.html`, `07-articles-determiners-modifiers.html`, `08-sentence-correction.html`, `09-vocabulary-comprehension.html`, `10-composition-translation.html`.

---

## 2. Immediate Workflow: 2-Phase Execution

### Phase 1: Planning & English Budget Audit
1. Run the English test suite to check baseline:
   ```powershell
   python tools/check_english.py
   ```
2. Verify the 4 mandatory criteria across all 16 stations (G00 to G15):
   - **Word Budget:** Station word count strictly within maximum budget (no station exceeds 650 words).
   - **Sentence Ceiling:** Longest sentence strictly $\le 30$ words.
   - **Structural Completeness:** Every station carries its three parts (Rule, Exam Trap, Contrast Table).
   - **Phonetics & Hindi Twin:** Acoustic Devanagari pronunciation guide intact (e.g. `/əˈkjuːz/` with Hindi phoneme mappings).
   - **Coaching Sanitization:** Zero mentions of third-party coaching brand handles.

### Phase 2: Implementation & Polity Cross-Verification
1. Audit and polish any pending stations in Paper V.
2. Cross-verify the researcher's legal patches for Polity:
   - Ensure the Article 370 distinction in `polity/book/07-union-and-territories.html` is legally watertight without informal coaching bias.
   - Confirm Article 243M and PESA Section 3 distinctions in `polity/book/01b-crown-rule.html`.
3. Re-run verification suite:
   ```powershell
   python tools/check_english.py
   ```
   *(Must exit 0 with 0 findings across all 16 stations).*
4. Git commit and push to `arena/861081c9-mp`.

---

## 3. Reference Files & Artifacts
- English Acceptance Harness: `tools/check_english.py`
- English Root Source Pages: `00-primer-sentence-anatomy.html` to `10-composition-translation.html`
- Polity Forensic Gap Report: `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`

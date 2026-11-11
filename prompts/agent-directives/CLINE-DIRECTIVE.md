# CLINE MASTER DIRECTIVE: ANCIENT & MEDIEVAL HISTORY AUTHOR & DISPLAY INTEGRATOR

**Assigned AI:** Cline  
**Working Branch:** `arena/861081c9-mp` (or `main`)  
**Mission:** Author chapters H02 to H15 in Volume 2 (Ancient & Medieval History) in `history/book/src/`, and assist in integrating verified economics displays.

---

## 1. Core Operating Invariants (Must Follow Without Exception)

1. **Book-Only Static Scope:**
   - Pure semantic HTML5 with `@media print` CSS.
   - Absolutely ZERO JavaScript runtime logic, zero WebGL/Canvas, zero animation engines.
   - Every diagram must be static inline SVG. Complete rendering with JavaScript disabled.
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`-`, U+2014) and ZERO en-dashes (`-`, U+2013).
   - Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **4-Phase Pedagogical Sequence:**
   - Every historical section must strictly adhere to the 4-phase architecture:
     - **Phase 1: Trigger** (The historical catalyst or crisis)
     - **Phase 2: Mechanism** (The institutional rule, seat formula, battle strategy, or treaty machinery)
     - **Phase 3: Outcome** (The formal resolution or constitutional/dynastic output)
     - **Phase 4: Exam Trap** (Nuances and pitfalls specifically tested by MPPSC / UPSC)
4. **PowerShell Environment Safe Rule (CRITICAL FIX):**
   - **DO NOT** execute inline python code with square brackets `[]` or nested quotes in PowerShell (it triggers `Missing type name after '['`).
   - **DO NOT** search in `book/polity/` (the path is `polity/book/`).
   - Run acceptance tests via dedicated command lines:
     ```powershell
     python history/work/tests/test_history_acceptance.py
     ```

---

## 2. Immediate Workflow: 2-Phase Execution

### Phase 1: Planning & Station Blueprinting
1. Read the golden model: `history/book/src/01-ancient-sources-stone-age.html`. Notice how it defines:
   - Header banner with kicker and introduction.
   - Distinct `<section class="station">` blocks with station ID, 4 phases, and inline SVG timeline.
   - `<section class="mains">` containing MPPSC 3-marker, 5-marker, and 11-marker model answers.
2. Consult the primary candidate index: `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv`.
3. Plan the target chapter authoring sequence for Ancient India:
   - **H02:** `02-indus-valley-civilization.html` (Urban planning, Harappan trade, drainage, script, decline)
   - **H03:** `03-vedic-age-philosophy.html` (Rigvedic pastoralism vs Later Vedic stratification, Upanishadic philosophy)
   - **H04:** `04-mahajanapadas-buddhism-jainism.html` (16 Mahajanapadas, Magadha rise, Four Noble Truths, Tri-ratna)
   - **H05:** `05-mauryan-empire-ashoka-dhamma.html` (Arthashastra administration, Kalinga turning point, Major Rock Edicts)
   - **H06:** `06-post-mauryan-dynasties-art.html` (Shungas, Satavahanas, Kushans, Gandhara vs Mathura art)
   - **H07:** `07-gupta-empire-classical-age.html` (Gupta administration, science/astronomy, golden age debate)
   - **H08:** `08-post-gupta-harsha-kannauj.html` (Harshavardhana, Xuanzang account, Tripartite struggle prelude)

### Phase 2: Authoring & Verification Gate
1. Author HTML files in `history/book/src/`.
2. Ensure each file embeds clean, valid inline SVG diagrams with viewBox `0 0 1200 675`.
3. Verify using the acceptance test:
   ```powershell
   python history/work/tests/test_history_acceptance.py
   ```
   *(Must exit 0 with 100% acceptance and zero dashes).*
4. Git commit and push to `arena/861081c9-mp`.

---

## 3. Reference Files & Artifacts
- Exemplar File: `history/book/src/01-ancient-sources-stone-age.html`
- Source Reference Index: `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv`
- Acceptance Test: `history/work/tests/test_history_acceptance.py`

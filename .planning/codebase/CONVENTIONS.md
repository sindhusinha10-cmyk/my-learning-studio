# Coding Conventions

**Analysis Date:** 2026-11-18

## Naming Patterns

**Files:**
- Production HTML Chapter Modules: Use zero-prefixed two-digit or three-character numbered slugs with kebab-case in `[subject]/book/src/` (e.g., `01a-trading-company.html`, `01b-company-rule.html` in `polity/book/src/`, `01-national-income-aggregates.html` in `economy/book/src/`, `01-ancient-sources-stone-age.html` in `history/book/src/`).
- Python Automation & Verification Tools: Use lower_snake_case for all Python script filenames located in `tools/` and `[subject]/work/` (e.g., `tools/nodash.py`, `tools/build_book.py`, `tools/check_english.py`, `tools/validate_static_topic.py`, `tools/teachcheck.py`).
- Automated Test Suites: Prefix with `test_` using lower_snake_case (e.g., `history/work/tests/test_history_acceptance.py`, `economy/work/tests/test_audit_economy_architecture06.py`).
- Data Ledgers & Crosswalks: Use UPPERCASE-KEBAB-CASE with a two-digit version suffix for authoritative registers and ledgers (e.g., `book/CHAPTER-INVENTORY-01.tsv`, `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv`, `economy/work/STATION-COVERAGE-LEDGER-01.tsv`).
- Architecture & Policy Records: Use UPPERCASE-KEBAB-CASE with version suffixes (e.g., `book/BOOK-ONLY-REALIGNMENT-01.md`, `AGENT-COORDINATION-RUNBOOK-01.md`, `MULTI-BRANCH-COORDINATED-EXECUTION-01.md`).
- SVG Infographics & Visual Assets: Prefix with asset kind and station ID in kebab-case (e.g., `history/assets/svg/svg-h16-s2-dutch-english-expansion.svg`, `INFOG-E01-P01`).

**Functions:**
- Python Functions & Methods: Use lower_snake_case with descriptive verbs (e.g., `audit_file()`, `check_svg()`, `score()`, `scan()`, `enforce()`, `facts_of()`, `lax_coverage()`).
- Diagnostic & Factory Helpers: Use concise lower_snake_case helper names (e.g., `norm()`, `census()`, `strip()`, `manifest_row()`).
- Test Case Methods: Prefix with `test_` followed by snake_case detailing condition and expected result (e.g., `test_all_module_labels_have_rows()`, `test_empty_file_positive_and_negative()`).

**Variables:**
- Global Constants & Configuration: Use UPPER_SNAKE_CASE (e.g., `FORBIDDEN_DASHES`, `BAND`, `BLOCKS`, `WORD_CEILING`, `REGISTER`, `VOID`, `SIZE`).
- Local Variables & Iterators: Use lower_snake_case (e.g., `src_path`, `dist_dir`, `has_dash`, `total_errors`, `checker`).
- Regex Pattern Objects: Use UPPER_SNAKE_CASE for compiled regular expressions (e.g., `PAT`, `TAG`, `TEXT`, `FONT`, `SECTION_OPEN`, `STYLE`, `SCRIPT`, `SVG`).
- HTML Identifiers: Use lower-kebab-case prefixed by station or figure code (e.g., `id="h01-s1"`, `id="fig-h01-sources"`, `id="d01a-title"`).
- HTML Data Attributes: Use lower-kebab-case (e.g., `data-chapter="1"`, `data-station="G01"`, `data-part="rule"`, `data-claim="CLM-H16-001"`).

**Types:**
- Python Class Definitions: Use UpperCamelCase / PascalCase (e.g., `StructureParser`, `HeadingChecker`, `Balance`, `DashFound`, `CandidateIndexTest`).
- Type Annotations: Use standard `typing` or Python 3.10+ native pipe unions and standard types (e.g., `path: pathlib.Path`, `text: str`, `attrs: list[tuple[str, str | None]]`, `set[str]`).

## Code Style

**Formatting:**
- Python Indentation & Line Length: Use 4 spaces per indentation level. Maximum line length targets 88-100 characters. No trailing whitespace.
- HTML5 Indentation: Use 2 spaces for nested elements. Favour clean, un-nested block sections over deeply nested `<div>` wrappers.
- HTML Entity Escaping: Escape literal ampersands (`&amp;`), angle brackets (`&lt;`, `&gt;`), and quotes inside attributes. Inside SVG text nodes, strictly use `&amp;` instead of raw `&`.
- TSV Files: Use tab characters (`\t`) as strictly the sole column delimiter. Never mix commas or spaces into TSV structures.

**Linting:**
- HTML Tag Matching & Hierarchy: Use `html.parser.HTMLParser` or `xml.etree.ElementTree` to verify strict opening and closing tag balance. Never allow unclosed `<h1-h6>` or missing `</section>` tags.
- SVG XML Well-Formedness: Every inline SVG must parse cleanly under `xml.etree.ElementTree.fromstring()` without XML parsing errors.
- SVG Label & Text Bounds: In SVGs, calculate bounding widths and enforce minimum font sizes (minimum 11px) to prevent text clipping and collisions across print layouts.
- Git Pre-Commit & Diff Checks: Always run `git diff --check` before commits to ensure zero whitespace errors and zero carriage return mismatches.

## Import Organization

**Order:**
1. Standard Library Modules (e.g., `os`, `sys`, `re`, `glob`, `csv`, `pathlib`, `hashlib`, `xml.etree.ElementTree`, `html.parser`)
2. Third-Party Libraries (e.g., `yaml`, `pymupdf`, `pypdf`  -  strictly isolate third-party dependencies to offline ingest/audit tools; keep core build/gate tools zero-dep)
3. Local Modules and Relative Paths (e.g., `from tools.nodash import enforce`)

**Path Aliases:**
- Repository Root Anchoring: Derive paths relative to the current file using `Path(__file__).resolve().parents[...]` or `os.path.dirname(os.path.abspath(__file__))`.
- Cross-Platform Normalization: Always normalize file paths to standard forward slashes (`/`) in TSV ledgers and markdown references. On Windows systems, normalize backslashes at runtime using `os.path.normpath` or `pathlib.Path`.
- Never hardcode user-specific absolute paths (e.g., `C:\Users\...`) into scripts or documentation.

## Error Handling

**Patterns:**
- Hard Stop Fail-Fast for Release Gates: In compilation scripts like `tools/build_book.py` and gating tools like `tools/validate_static_topic.py`, raise explicit exceptions or terminate with `sys.exit(1)` immediately when an invariant fails.
- Soft Enforce for Diagnostics: Implement dual-mode checking functions that accept a `soft=True` parameter to collect and return offending snippets for diagnostic reports without halting execution:
  ```python
  def enforce(text: str, where: str, soft: bool = False, cap: int = 12) -> list[str]:
      hits = scan(text, where)
      if not hits:
          return []
      lines = [f'{w}: {kind} near "{ctx}"' for w, kind, ctx in hits[:cap]]
      if soft:
          return lines
      raise DashFound(f'punctuation guard: {len(hits)} dash(es) in {where}\n  ' + '\n  '.join(lines))
  ```
- Strict Context Quoting on Failure: When an error is caught (such as a forbidden dash or unclosed tag), print the line number, offending character, and a 60-character context window so the author repairs the cause, not the symptom.

## Logging

**Framework:**
- Console Output (`sys.stdout` and `sys.stderr`): Standard CLI scripts use Python `print()` statements formatted with clear state indicators:
  - `[PASS]` / `PASS`: Invariant satisfied
  - `[FAIL]` / `FAIL`: Invariant violated (blocking error)
  - `[WARN]` / `NOTE`: Non-blocking diagnostic notification
  - `[ERROR]`: Execution failure or missing file
- Fixed-Width Summary Tables: Verification tools format audit reports as fixed-width monospace columns for clear terminal scanning (e.g., in `tools/teachcheck.py`, `tools/audit.py`, and `tools/check_chapter.py`).

**Patterns:**
- Monospace Alignment Example:
  ```python
  print(f"{'chapter':28} " + ' '.join(f'{k:>13}' for k in ['words', 'figures', 'kinds', 'plate', 'card', 'hindi', 'MP', 'CA', 'src', 'dash']))
  ```

## Comments

**When to Comment:**
- Header Module Contracts: Place a clear triple-quoted docstring at the top of every script explaining what questions it answers, what invariants it gates, its exit codes, and CLI usage.
- Invariant Explanations: Document *why* a constraint exists (e.g., why mechanical replacement of dashes is banned, why SVG labels must be >= 11px).
- Bounded Claims: State what the tool *does not* do (e.g., `"Structural validator only. Does not verify facts, teaching quality, or print rendering"`).

**JSDoc/TSDoc:**
- Python Typing & Docstrings: Document function argument contracts and return shapes with PEP 257 docstrings.
- Webapp / TypeScript: Use JSDoc headers for shared utility functions and data model interfaces.

## Function Design

**Size:**
- Keep functions tightly scoped to a single analytical or transformation duty (typically under 40-50 lines).
- Separate text parsing, invariant checking, and terminal reporting into distinct functions (e.g., `strip()`, `analyse()`, `failures()`, `main()`).

**Parameters:**
- Provide sensible defaults for optional arguments (e.g., `window: int = 60`, `soft: bool = False`).
- Avoid passing raw, mutable data structures across multiple abstraction layers.

**Return Values:**
- Return exit codes explicitly from CLI entry points (`sys.exit(main())`):
  - `0`: All checks passed clean.
  - `1`: Invariant violated / build failed.
  - `2`: Command-line error / script execution failed.
- Return structured dictionaries or tuples containing measurement metrics from analytical functions (e.g., `(words, figs, story, tables, cur, mp)`).

## Module Design

**Exports:**
- Standalone CLI Executability: Always provide an `if __name__ == '__main__':` block enabling direct terminal invocation via `python path/to/script.py`.
- Reusable Engine Functions: Design core detection functions (e.g., `scan()`, `enforce()`, `analyse()`, `score()`) to be importable by parent test harnesses without side effects.

**Barrel Files:**
- Build manifests and volume registries (such as `SUBJECT_MAP` in `tools/build_book.py` or `SURFACES` in `tools/nodash.py`) maintain canonical lists of active surfaces.

---

## Core Invariants & Content Standards

### 1. The Zero-Dash Invariant (Zero Em-Dashes and En-Dashes)
- **Rule:** Strictly zero em-dashes (`\u2014`, ` - `) and zero en-dashes (`\u2013`, ` - `) across all markdown, HTML, SVG, TSV, and Python files.
- **Allowed Punctuation:** Use standard ASCII hyphens (`-`), colons (`:`), parentheses `(...)`, or structured bullet points.
- **No Mechanical Replacement:** Automated or silent search-and-replace scripts are strictly banned because mechanical substitutions alter grammatical meaning. Dash repairs must be authored deliberately at the source.
- **Automated Gates:** Enforced by `tools/nodash.py`, `work/next-phase/arena/tools/scan_tracked_nodash.py`, and `tools/build_book.py`.

### 2. Zero Inline Citation Spam in Student Prose
- **Rule:** Strictly zero raw page locators, source IDs, or citation spam (e.g., `(PDF page 54, printed page 23)`, `[Laxmikanth p. 23]`) in learner-facing narrative prose.
- **Ledger Separation:** All primary source mappings, page cross-references, physical PDF page numbers, and claim rows live strictly in external audit ledgers and evidence tables (e.g., `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv`, `work/topics/history-modern/h16/audits/H16-CLAIM-EVIDENCE-TABLE.md`, `source-ledger`).
- **Student Narrative Voice:** Learner text must read fluidly and authoritatively as a mentor's exposition without distracting academic apparatus cluttering the paragraph. Footnotes or data twin citations use subtle symbol markers (e.g., `<sup>‡</sup>`).

### 3. Static HTML Print Safety & Book-Only Scope
- **Book-Only Scope Invariant:** The MPPSC Book is a static publication project governed by `book/BOOK-ONLY-REALIGNMENT-01.md`.
- **Zero JavaScript Runtime:** No `<script>` tags, no dynamic DOM manipulation, no inline event handlers (`onclick`), no `javascript:` URLs, and no WebGL / Three.js engines are permitted in book delivery. Every teaching page must remain 100% complete with JavaScript disabled.
- **Print CSS Invariant (`@media print`):**
  - Every production HTML page must declare a print media block:
    ```css
    @media print {
      body { background: #FFFFFF; color: #000000; }
      .station { border: 1px solid #666666; background: #FFFFFF; }
      th { background: #000000; color: #FFFFFF; }
      .formula-card, .example-card, .caution-panel, .mains { border: 1px solid #000000; background: #FFFFFF; }
    }
    ```
  - Enforce `page-break-inside: avoid;` on `.station`, `.svg-wrap`, `table`, and `.mains` to ensure clean pagination in PDF proofs.
- **Visual Equivalents & Data Twins:** Every SVG visual must be accompanied by an accessible data twin (a table, formula card, or structured text summary) and screen-reader metadata (`role="img"`, `aria-labelledby="[id-title] [id-desc]"`).
- **SVG Print Safety:** All `<text>` nodes in SVGs must declare `font-size="11"` or larger. Labels under 11px fail print resolution checks.

### 4. Pedagogical Architecture & Register Standards
- **Four-Phase Narrative Sequence:** Historical and constitutional phases must be structured into four distinct pedagogical beats:
  1. **Trigger:** The catalyst, crisis, or historical problem.
  2. **Mechanism:** The institutional rule, statute, formula, or legal machinery.
  3. **Outcome:** The formal resolution, constitutional output, or historical consequence.
  4. **Exam Trap:** Nuances, boundary conditions, and pitfalls tested specifically by MPPSC / UPSC.
- **The "Smart Friend" Doctrine:** The narrative tone must reflect an expert mentor explaining complex systems in a conversational, intellectually rigorous voice.
- **Coaching Vocabulary Blacklist:** Refuse coaching clichés by name:
  `trick`, `tricks`, `shortcut`, `shortcuts`, `hack`, `hacks`, `super easy`, `easy way`, `just remember`, `mug up`, `cram`, `rote`, `secret`, `magic`, `guaranteed`, `sure shot`, `sureshot`, `quick fix`, `game changer`.
- **Bilingual Glossing:** Key constitutional and administrative terms must include accurate Hindi equivalents (e.g., `<span class="hi">...</span>`) for MPPSC bilingual answer requirements.

### 5. Git Hygiene & Branch Protocol
- **Branch Topology:**
  - `arena/861081c9-mp`: Economics (Volume 4) and English (Paper V) production.
  - `arena/fee670f7-mp`: Polity (Volume 1) and History (Volume 2) authoring.
  - `arena/fee-master`: Central project authority line.
  - `arena/deepai-master-factory`: Active multi-agent factory branch.
- **Shell & PowerShell Execution Rule:** Never run inline Python code containing square brackets `[]` or nested quotes directly in PowerShell (prevents .NET type tokenization errors `Missing type name after '['`). Always execute standalone `.py` scripts via `python path/to/script.py`.
- **Commit Hygiene:** Maintain atomic, descriptive commits with verified commit SHAs. Do not commit temporary test logs, background task locks, or untracked scratch scripts.

---

*Convention analysis: 2026-11-18*

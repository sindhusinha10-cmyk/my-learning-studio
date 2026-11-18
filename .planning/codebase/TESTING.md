# Testing Patterns

**Analysis Date:** 2026-11-18

## Test Framework

**Runner:**
- Python standard library `unittest` (Python 3.14.7)
- Custom standalone verification runners and structural gates in `tools/` and `[subject]/work/`
- Config: No external pytest or jest config files required; test execution relies on standard Python zero-dependency discovery (`python -m unittest discover -s ...`) and custom CLI flags (`--strict`, `--selftest`, `--page`, `--volume`, `--build`).

**Assertion Library:**
- Python standard `unittest.TestCase` assertions (`assertEqual`, `assertIn`, `assertTrue`, `assertFalse`, `assertRegex`, `assertIsNone`, `assertIsNotNone`)
- Custom invariant assertion functions raising domain-specific exceptions (e.g., `DashFound` in `tools/nodash.py`)

**Run Commands:**
```bash
# Run Economics unit and architecture test suite (37 tests)
python -m unittest discover -s economy/work/tests

# Run History volume acceptance suite (validates H01-H28 chapters)
python history/work/tests/test_history_acceptance.py

# Run History source candidate index integrity tests
python history/work/tests/test_source_candidate_index.py

# Punctuation guard: scan served surfaces for forbidden em/en dashes
python tools/nodash.py

# Inventory literal dash codepoints in git-tracked UTF-8 files
python work/next-phase/arena/tools/scan_tracked_nodash.py

# General English gate (7 mechanical rules + selftest)
python tools/check_english.py
python tools/check_english.py --selftest

# Polity tag balance, SVG XML validation, and label collision check
python tools/check_polity.py

# Polity 10-point chapter scorecard (strict exit code mode)
python tools/check_chapter.py --strict

# Structural static topic page validator (DOM, print CSS, twins, claims)
python tools/validate_static_topic.py history/book/src/01-ancient-sources-stone-age.html

# Readability diagnostic (sentence length, paragraph words, SVG per station)
python tools/teachcheck.py history/book/src/

# Compile and gate all book distribution volumes (Polity, History, Economy, English)
python tools/build_book.py --volume all

# Auditor 2 narrow regression check
python book/auditor2-regression/scan_retest_399a52a.py
```

## Test File Organization

**Location:**
- Dedicated subsystem unit suites:
  - `economy/work/tests/` (Architecture 06, number census, research results, resource intake, SpecKit)
  - `history/work/tests/` (Volume 2 chapter acceptance and candidate index tests)
  - `book/auditor2-regression/` (Chief Auditor regression scanner and fixture tests)
- Central verification and audit tools:
  - `tools/` (Nodash, English checker, Polity checker, Chapter scorecard, Static validator, Teachcheck, Fact verification, Book builder)

**Naming:**
- Unit test files: `test_<subsystem>.py` (e.g., `test_history_acceptance.py`, `test_audit_economy_architecture06.py`, `test_resource_intake.py`)
- Standalone verification gates: `<action>_<target>.py` or `<tool>.py` (e.g., `nodash.py`, `check_english.py`, `check_polity.py`, `validate_static_topic.py`, `teachcheck.py`)
- Regression test scanners: `scan_<target>.py` (e.g., `scan_retest_399a52a.py`, `scan_tracked_nodash.py`)

**Structure:**
```
[project-root]/
├── tools/                                # Production gating and validation CLI scripts
│   ├── nodash.py                         # Punctuation guard scanning served surfaces
│   ├── check_english.py                  # English module gate (7 rules + selftest)
│   ├── check_polity.py                   # Tag balance, SVG validity, and text collision
│   ├── check_chapter.py                  # 10-dimension scorecard for book chapters
│   ├── validate_static_topic.py          # Structural validator for static HTML pages
│   ├── teachcheck.py                     # Readability diagnostic across chapters
│   ├── verifyfacts.py                    # PDF indexer and claim locator
│   ├── audit.py                          # Polity block coverage and Laxmikanth index audit
│   ├── audit_books.py                    # Fact comparison against shelf PDFs
│   └── build_book.py                     # Multi-volume compiler with hard gates
├── economy/work/tests/                   # Volume 4 Economics unit tests
│   ├── test_audit_economy_architecture06.py
│   ├── test_number_census.py
│   ├── test_research_result_check.py
│   ├── test_resource_intake.py
│   └── test_speckit_unit_check.py
├── history/work/tests/                   # Volume 2 History acceptance tests
│   ├── test_history_acceptance.py
│   └── test_source_candidate_index.py
└── book/auditor2-regression/             # Auditor 2 regression test suites
    └── scan_retest_399a52a.py
```

## Test Structure

**Suite Organization:**
```python
import os
import re
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]

class HeadingChecker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if re.fullmatch(r"h[1-6]", tag):
            if self.current:
                self.errors.append(f"unclosed {self.current[0]} at line {self.current[1]}")
            self.current = (tag, self.getpos()[0])

    def handle_endtag(self, tag):
        if re.fullmatch(r"h[1-6]", tag):
            if not self.current or self.current[0] != tag:
                self.errors.append(f"unmatched {tag} at line {self.getpos()[0]}")
            else:
                self.current = None

    def finish(self):
        if self.current:
            self.errors.append(f"unclosed {self.current[0]} at line {self.current[1]}")
        return self.errors

class HistoryAcceptanceTest(unittest.TestCase):
    def test_chapter_structural_invariants(self):
        src_dir = ROOT_DIR / "history" / "book" / "src"
        for html_file in src_dir.glob("*.html"):
            content = html_file.read_text(encoding="utf-8")
            
            # 1. Zero-dash check
            self.assertEqual(content.count('\u2014'), 0, f"Em-dash found in {html_file.name}")
            self.assertEqual(content.count('\u2013'), 0, f"En-dash found in {html_file.name}")
            
            # 2. Book-only static invariant (no script tags)
            self.assertNotIn("<script", content.lower(), f"Script tag in {html_file.name}")
            
            # 3. Heading hierarchy balance
            checker = HeadingChecker()
            checker.feed(content)
            self.assertEqual(checker.finish(), [], f"Heading errors in {html_file.name}")
            
            # 4. Inline SVG XML validation
            for match in re.finditer(r"<svg[\s\S]*?</svg>", content, re.I):
                try:
                    ET.fromstring(match.group())
                except ET.ParseError as e:
                    self.fail(f"Malformed SVG XML in {html_file.name}: {e}")
```

**Patterns:**
- HTML Tree Parsing: Feed text chunks through `HTMLParser` to check tag matching and stack balance without external DOM dependencies.
- ElementTree XML Validation: Extract `<svg>` tags via regex and parse with `ET.fromstring()` to ensure strict XML compliance and namespace sanity.
- Regex Boundary Matching: Match forbidden punctuation with explicit unicode escapes `[\u2014\u2013]`.

## Mocking

**Framework:**
- The repository relies primarily on pure Python test doubles, synthetic dict factories, and temporary filesystem directories rather than complex dynamic mock libraries.

**Patterns:**
```python
# Synthetic manifest row factory (from economy/work/tests/test_resource_intake.py)
def manifest_row(**changes):
    row = {header: "" for header in resource_intake.EXPECTED_MANIFEST_HEADERS}
    row.update({
        "resource_id": "ER-01",
        "deposit_status": "NOT_DEPOSITED",
        "ocr_status": "NOT_ASSESSED",
        "chapter_map_status": "NOT_STARTED",
        "source_class": "UNASSIGNED",
        "notes": "Test row",
    })
    row.update(changes)
    return row

# Fake PDF extractor closure double (from economy/work/tests/test_resource_intake.py)
def fake_extractor(samples, page_count=20, engine="TEST"):
    def extract(path, max_samples):
        return resource_intake.PdfAnalysis(
            engine=engine,
            page_count=page_count,
            metadata_title="Synthetic Economics",
            metadata_author="Test Author",
            samples=samples,
        )
    return extract
```

**What to Mock:**
- Heavy PDF parsing engines (`pypdf`, `pymupdf`) when testing high-level intake classification heuristics.
- Filesystem directories during test execution via `tempfile.TemporaryDirectory()`.

**What NOT to Mock:**
- Production HTML manuscripts when running volume acceptance suites.
- Punctuation scanning and zero-dash checks across git-tracked files.
- Real PDF locators when verifying candidate index hashes against the actual bookshelf.

## Fixtures and Factories

**Test Data:**
```python
# Self-test seeds pattern (from tools/check_english.py --selftest)
CONTROL = """
<section class="station" id="g01-s1" data-station="G01" data-num="1.1">
  <div class="part" data-part="rule"><p>Rule text under word ceiling.</p></div>
  <div class="part" data-part="trap"><p>Trap text explanation.</p></div>
  <div class="part" data-part="application">
    <table><tr><th>Concept</th><th>Example</th></tr><tr><td>Subject</td><td>Verb</td></tr></table>
  </div>
</section>
"""

SEEDS = (
    ('dash em', CONTROL.replace('under word ceiling', 'under \u2014 ceiling'), 'dash'),
    ('dash en', CONTROL.replace('under word ceiling', 'under \u2013 ceiling'), 'dash'),
    ('coaching word', CONTROL.replace('Rule text', 'A shortcut rule'), 'register'),
    ('missing table', CONTROL.replace('<table>', '<div_no_table>').replace('</table>', '</div_no_table>'), 'table'),
)
```

**Location:**
- Synthetic fixtures co-located in test modules (`economy/work/tests/test_audit_economy_architecture06.py`).
- Parity fixtures and registers in `polity/audit/prototypes/parity-fixtures-01/`.

## Coverage

**Requirements:**
- Source PDF Coverage: 100% of claimed syllabus page ranges verified against canonical reference shelves (1,186 pages in Laxmikanth, 28 modules in Spectrum / NCERT).
- Station Block Completeness: 12 of 12 required pedagogical blocks (`hook`, `verbatim`, `decode`, `mechanism`, `ladder`, `argument`, `exam`, `lexicon`, `recall`, `current`, `mp`, `sources`) tracked in `tools/audit.py`.
- Zero-Dash Coverage: 100% of git-tracked regular UTF-8 files verified clean of `\u2014` and `\u2013`.
- Script Elimination: 100% of production HTML files free of `<script>` tags.

**View Coverage:**
```bash
# Run Laxmikanth page coverage and block gap census
python tools/audit.py

# View constitutional coverage (articles, amendments, schedules)
python tools/coverage_audit.py --articles
python tools/coverage_audit.py --books

# Run Economy display and station coverage audit
python economy/work/audit_economy.py
```

## Test Types

**Unit Tests:**
- Validate data schemas, TSV row headers, numeric census calculations, and PDF metadata extractors.
- Example: `economy/work/tests/test_number_census.py` verifies indicator value formatting and geographic scope tags.

**Integration Tests:**
- Validate cross-module dependencies, source indexes against PDF file hashes, and multi-volume build compiler output.
- Example: `history/work/tests/test_source_candidate_index.py` opens reference PDFs using PyMuPDF and confirms SHA-256 hashes and page text regex matches.

**E2E / Static Gating Tests:**
- Gate end-to-end publication readiness by inspecting full HTML documents against structural, pedagogical, and accessibility contracts.
- Example: `tools/validate_static_topic.py` performs comprehensive DOM tree validation, checking HTML5 doctypes, character sets, `@media print` CSS, data twin adjacency, SVG `aria-labelledby` IDs, and packet claim references.

## Common Patterns

**Diagnostic vs Gate Separation:**
- Diagnostic tools (e.g., `tools/teachcheck.py`, `tools/audit.py`) calculate metrics without failing the build, providing visibility into prose complexity.
- Hard gates (e.g., `tools/nodash.py`, `tools/check_english.py`, `tools/check_chapter.py --strict`, `tools/build_book.py`) terminate with exit code 1 to halt the release pipeline upon any violation.

**Readability Measurement Diagnostic Pattern:**
```python
LIMITS = {
    "sentence_mean": 18.0,
    "sentence_max": 32,
    "over40_pct": 0.0,
    "para_mean": 45.0,
    "para_max": 70,
    "svg_per_station": 1.0,
}

def failures(metrics: dict) -> list[str]:
    f = []
    if metrics["sentence_mean"] > LIMITS["sentence_mean"]:
        f.append(f"mean sentence {metrics['sentence_mean']} > {LIMITS['sentence_mean']}")
    if metrics["sentence_max"] > LIMITS["sentence_max"]:
        f.append(f"longest sentence {metrics['sentence_max']} > {LIMITS['sentence_max']}")
    if metrics["over40_pct"] > LIMITS["over40_pct"]:
        f.append(f"{metrics['over40_pct']}% of sentences over 40 words")
    if metrics["para_mean"] > LIMITS["para_mean"]:
        f.append(f"mean paragraph {metrics['para_mean']:.0f} > {LIMITS['para_mean']:.0f}")
    if metrics["para_max"] > LIMITS["para_max"]:
        f.append(f"longest paragraph {metrics['para_max']} > {LIMITS['para_max']}")
    if metrics["svg_per_station"] < LIMITS["svg_per_station"]:
        f.append(f"svg per station {metrics['svg_per_station']} < {LIMITS['svg_per_station']}")
    return f
```

**Error Testing:**
- Use negative test fixtures to verify that broken or non-compliant files fail for the right reasons.
- Example from `book/auditor2-regression/scan_retest_399a52a.py`:
  ```python
  class FixtureTests(unittest.TestCase):
      def test_headings_positive_and_negative(self):
          self.assertFalse(heading_errors("<h2>Title</h2><p>Text</p>"))
          self.assertTrue(heading_errors("<h2>Title</p><h3>Next</h3>"))
          self.assertTrue(heading_errors("<div>Question</h3>"))

      def test_svg_positive_and_negative(self):
          self.assertFalse(svg_errors('<svg xmlns="http://www.w3.org/2000/svg"><text>A &amp; B</text></svg>'))
          self.assertTrue(svg_errors('<svg xmlns="http://www.w3.org/2000/svg"><text>A & B</text></svg>'))
  ```

---

*Testing analysis: 2026-11-18*

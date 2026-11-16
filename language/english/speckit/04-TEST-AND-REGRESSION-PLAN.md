# English Test and Regression Plan

## 1. Principle

Mechanical checks are necessary but never sufficient. The English book passes only when source evidence, language reasoning, question keys, visual meaning, print behaviour and repository state all survive independent checks.

## 2. Baseline at programme issue

Recorded on 4 November 2026 from `e3ecaedf04db3bf936c05791836fae0837fb2155`:

| Check | Result |
|---|---|
| `python3 tools/check_english.py` | Exit 0; 1 page, 4 stations, 0 findings |
| `python3 tools/check_english.py --selftest` | Exit 0; every seeded defect caught |
| English source register | 4 deposited rows, candidate bibliographic state |
| Station source map | 15 candidate rows, none opened, G15 named gap |
| English prototypes | 16 SVG files, design proof only |
| English stations accepted | 0 |

Cline must rerun the baseline at its actual starting commit. A clean baseline for four drafted stations does not imply source verification or acceptance.

## 3. Test layers

### 3.1 Specification unit tests

Run:

```bash
python3 language/english/work/speckit_ledger_check.py
python3 language/english/work/speckit_ledger_check.py --selftest
```

Required assertions:

- 29 story rows unless an approved specification change alters the count;
- unique story, board and crosswalk identifiers;
- every story has an owner and at least three criteria;
- every story has a negative test and executable command;
- every dependency resolves;
- no dependency cycle exists;
- no forbidden dash appears in machine readable control text.

### 3.2 English book unit tests

Run:

```bash
python3 tools/check_english.py
python3 tools/check_english.py --selftest
```

Required assertions:

- every station is at most 650 words;
- every sentence is at most 45 words;
- `rule`, `trap` and `application` are present;
- a mechanism table is present;
- an exact source note is present;
- forbidden coaching wording is absent;
- malformed or unclosed sections fail;
- seeded defects are caught one rule at a time.

### 3.3 Source acceptance tests

For every story in EUS-002 to EUS-007:

1. Recalculate SHA-256 and byte count.
2. Open the PDF at the claimed locator.
3. Confirm printed page and PDF page relation.
4. Confirm that the claimed rule family is present.
5. Confirm the second source or named absence.
6. Confirm that no copied passage or commercial question entered reader text.
7. Record a source log sufficiently exact for Auditor reopening.

Negative tests:

- Blank one locator in a disposable copy and require rejection.
- Change one page number to a plausible wrong page and require reopening to expose it.
- Label a coaching compilation as official and require the official inventory rule to reject it.

### 3.4 Station acceptance tests

Repeat these criteria from the first item for every station:

1. The station outcome is visible in the first teaching move.
2. The short sentence example is original and grammatically sound.
3. The recognition or discrimination test is bounded.
4. The rule is the smallest reliable statement, not an unsafe trick.
5. One change contrast proves the mechanism.
6. The table can be used without reading surrounding prose.
7. Exceptions have boundaries and counterexamples where needed.
8. The trap names the predictable wrong route.
9. Administrative transfer uses the same mechanism.
10. The application tests the station outcome and no untaught rule.
11. The key explains the correct route and nearest wrong answer.
12. The source note supports the served substance.
13. The visual and text twin agree.
14. The station is within word and sentence budgets.
15. The register is formal and jargon is glossed.

### 3.5 Visual tests

For every production visual:

- parse SVG as XML;
- confirm no script, raster image or external reference;
- confirm labels are at least 11 px at served width;
- render desktop width;
- render 390 px phone width;
- render grayscale;
- inspect A4 placement;
- compare visual labels with the text twin;
- confirm that meaning does not depend on colour alone.

P00 has an additional requirement: the desktop composition is not shrunk for phone. Production phone output uses sentence strip, recognition tests and distinctions as three stacked panels.

### 3.6 Assessment tests

For EUS-026 and EUS-027:

- compare every stem for duplicate or copied wording;
- confirm each question has one defensible answer;
- confirm each distractor tests a named misconception;
- independently solve every question without reading the key;
- compare the independent answer with the key;
- confirm station blueprint totals thirty diagnostic questions;
- confirm the register covers applications and diagnostics;
- confirm official classification only where official files are deposited.

### 3.7 Integration and print tests

For EUS-028:

- open every index and chapter fragment link;
- disable JavaScript and confirm all teaching content remains visible;
- remove shared CSS in a disposable proof and confirm semantic reading order remains intelligible;
- inspect 390 px phone layout for overflow;
- export A4 PDF and inspect every chapter opening, visual and table break;
- confirm grayscale legibility;
- record HTML and asset byte counts;
- confirm no remote asset is needed for teaching content.

## 4. Regression suite

Run before every `DEV_DONE` claim:

```bash
python3 tools/check_english.py
python3 tools/check_english.py --selftest
python3 language/english/work/speckit_ledger_check.py
python3 language/english/work/speckit_ledger_check.py --selftest
python3 tools/nodash.py
git diff --check
git status --short
```

If `tools/nodash.py` has repository wide findings unrelated to the return, report them separately and run a scoped byte search on changed files. Do not hide a failure by omitting the command.

## 5. Human proof record

Each production report records:

- exact files read in full;
- source pages reopened;
- SVG renders inspected;
- phone and grayscale result;
- A4 or PDF result;
- questions independently solved;
- defects found and repaired;
- remaining risks.

Screenshots or render files may remain outside Git if they are ephemeral, but the report must name the viewport, tool and result. A claim without an inspectable method is not proof.

## 6. Failure handling

On any failure:

1. record the first failed criterion;
2. repair only the responsible layer;
3. rerun the failed test;
4. rerun the full regression suite;
5. record the rework cycle;
6. do not advance the story status until the rerun is clean or the blocker is explicit.

## 7. Auditor rerun

Auditor 2 repeats the suite at the exact pushed commit. The Auditor also reopens sources, reads the chapter line by line, independently solves applications and inspects production renders. Acceptance is issued station by station. A checker pass without this rerun remains `DEV_DONE`, not `ACCEPTED`.

**Validation verdict:** **TEST SYSTEM READY. CURRENT MECHANICAL BASELINE IS CLEAN FOR FOUR DRAFTED STATIONS. NO ENGLISH STATION IS ACCEPTED.**

# Whole-Book Test Plan

Date: 2026-11-18 (IST)
Task: `factory-subarch-coverage-20261118-d1`
Includes deliverable D. Checker: `tests/coverage_check.py`. Fixtures:
`fixtures/` (this folder only). First run: `qa-runs/2026-11-18-fixture-run.log`.

## 1. Principles

1. Every test names its bytes target. A result on other bytes is void.
2. Unadministered is `NOT_RUN`. Failed is `FAIL`. Never interchange them.
3. The runner is never the producer of the artifact tested.
4. Test corpus for tool validation lives only under
   `work/factory/subarchitect-coverage/fixtures/`. No fixture may enter any
   book, build, or serving path.
5. Production runs of `tests/coverage_check.py` point the same detectors at
   real chapter layers, read-only, with output written to `qa-runs/` under
   a stated layer choice (`book/src`, `book/`, `polity/` root, or `polity/src/`).

## 2. Deliverable D: the six required defect classes

The checker detects exactly the six dispatch-mandated classes. Fixture run
2026-11-18 (this thread, `DESIGNER_RUN`), exit 1, 7 findings:

| Class | Fixture trigger | Observed result |
|---|---|---|
| `UNSUPPORTED_CLAIM` | `04-preamble.html`: `C-9` absent from ledger; `C-2` status `PENDING_SOURCE` | 2 findings |
| `MISSING_CHAPTER` | manifest row `03` has no file | 1 finding |
| `DUPLICATE_CHAPTER` | two `01a`-prefixed files, one unapproved | 1 finding |
| `BROKEN_LINK` | `href="nonexistent-appendix.html"` | 1 finding |
| `VISUAL_WITHOUT_TWIN` | `05-citizenship.html`: svg in figure, sibling lacks `visual-twin` class | 1 finding |
| `NO_REVIEW` | `06-union.html`: no review record names it | 1 finding |
| Control | `02-making-of-constitution.html` (clean) | 0 findings |

Exit contract: 0 = clean, 1 = findings, 2 = usage error. Output is TSV with
columns `file`, `defect`, `detail`.

## 3. Contracts the tests enforce

1. Claim contract: learner copy carries `data-claim="CLAIM_ID"`; a claims
   ledger TSV maps every ID to a status; verified allowlist is
   `SOURCE_VERIFIED`, `PRIMARY_VERIFIED`, `TEXTBOOK_VERIFIED`.
2. Twin contract (canonical form after lead decision 2026-11-18):
   every `svg` must have a twin element whose class list includes both
   `sr-only` and `visual-twin`, ADJACENT to the visual: either inside
   the same `figure` that contains the `svg`, or the immediately
   following sibling after the closing `</figure>` or `</svg>`. A twin
   elsewhere in the file does not count. The twin carries question,
   before, after, changed or carried over, source IDs, and qualifier
   (six columns, pilot charter pattern).
3. Review contract: a review record carries a `Target:` line naming the
   exact chapter filename (or stem); prose mentions elsewhere do not
   count. For frozen artifacts the full SHA-256 is also required.
4. Manifest contract: one approved filename per chapter duty; any same
   numeric prefix file outside the approved set is `DUPLICATE_CHAPTER`.

## 4. Whole-book test families (beyond the six detectors)

| Family | Test | Status this cycle |
|---|---|---|
| Omission | Every authorised inventory row resolves to present files | First pass in ledger: `INV-POL-APP` 4 files absent; Economy F00, 27, 28, BACK absent; English 02 to 05 absent |
| Contradiction | Same duty asserted with different bytes or counts | 29/39/42 Polity conflict open; History numbering conflict open; see deliverable B |
| Navigation | Internal links resolve within the chosen layer | `NOT_RUN` on production layers; detector proven on fixtures |
| Source | Claim pages match opened-page evidence | Pilot `PARTIAL` with stale Auditor 1 binding; others `ABSENT` |
| Rights | Every learner-visible quotation maps to a rights decision | `NOT_RUN`, numerators empty: 0 of 97 rows resolved |
| Print | `@media print` completeness, twin print policy, page-break hygiene | Pilot A4 structural evidence exists at frozen bytes; rest `NOT_RUN`; screen-reader run still `NOT_RUN` everywhere |
| Accessibility | Landmarks, heading order, alt semantics, AT run | `NOT_RUN` book-wide; pilot has known structural notes (no `main`, footer inside `article`, possible twin double announcement) |
| Regression | Re-run all prior findings against new bytes; a fixed item needs its own review | Harness defined; first regression cycle `NOT_RUN` until a lead re-runs fixtures and the ledger (the `INDEPENDENT_RUN`) |
| Dash | Zero U+2014 and U+2013 in generated files | My folder scans clean (Python, 2026-11-18); production layers carry known legacy breaches per blueprint conflict 8; lane scans each run |
| Feature | No `script` carrying content; static completeness with JS off; svg `viewBox`, unique `title` and `desc` | `NOT_RUN` on production layers; ledger recorded 0 `script` tags in the 117 chapter files at scan time, which is a structure count, not a feature pass |

## 5. Regression discipline

1. Findings are registered as `CF-xx` or `K-xx` rows with the bytes state
   that produced them.
2. A defect closes only on a re-run at named bytes by a runner that is not
   the fixer.
3. Tool changes (this checker included) require the fixture suite to be
   re-run before the tool result is citable. The suite is the tool's own
   test; a checker edit with a stale suite is `NOT_RUN`.

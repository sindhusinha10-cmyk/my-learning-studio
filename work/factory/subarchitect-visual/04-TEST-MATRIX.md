# Test Matrix: Visual, Accessibility, Print, Learner Probe, Coverage

Status: every row is `NOT_RUN` unless a completed result names a hash. This matrix records the design of tests, not their results.
Lane: Sub-Architect for Visual and Teaching.
Rule: a test only counts when executed by a non-author against a named artifact hash, with the tool and version recorded.
Executable helper already in repo: `tools/validate_static_topic.py`, `tools/nodash.py`.
Human protocol for T-AC and T-PR rows: `deliverables/C-HUMAN-TEST-PROTOCOL.md`.

Legend: `AUTO` = scriptable on the bytes; `HUMAN` = needs a person; `LEARNER` = needs a real learner plus a non-author administrator; `OWNER` = needs a decision before execution is meaningful.

## 1. Visual contract tests (T-VS)

| ID | Test | Method | Target artifact | Current status | Result owner |
|---|---|---|---|---|---|
| T-VS1 | Every figure has an approved plan before build, with plan hash and `PLAN_APPROVED` status | AUTO + record check | any proposed figure | `BLOCKED_OWNER` (no approved plan exists; r5 proposal is `PROPOSED`) | SVG lead |
| T-VS2 | SVG declares the charter-required row count and order | AUTO (count row bands) | r4: 5 bands against charter 7 | `FAIL_AT_R4`, recorded in `deliverables/A-coverage-matrix.yaml` as deviation, not retested until r5 | Coverage checker |
| T-VS3 | Valid `viewBox`, `role="img"`, unique `title` and `desc` IDs named by `aria-labelledby` | AUTO | r4 (frozen hash above) | `NOT_RUN` at r5; r4 executed result binds only to r4 bytes | Accessibility and print auditor |
| T-VS4 | Every `data-claim` value is a committed claim ID at the named evidence revision, no widening | AUTO + packet diff | r4 SVG and twin | `NOT_RUN` at r5 | Coverage checker |
| T-VS5 | Every drawn string appears in the twin; no twin fact cell absent from the SVG except explicit boundary statements | AUTO + human parity read | r5 twin | `NOT_RUN` | SVG reviewer |
| T-VS6 | No Section 41 rule, edge, arrow, or implication anywhere in figure or twin | AUTO string plus human implication read | any topic with the prohibition | `NOT_RUN` at r5 | SVG reviewer |
| T-VS7 | London and Indian councils never merged; place words present | AUTO string check + human read | r5 R3 and R6 | `NOT_RUN` | SVG reviewer |
| T-VS8 | Qualifier travel: single-secondary, textbook-described, not-dated, customary-versus-statutory each appear where the fact appears | HUMAN | r5 | `NOT_RUN` | SVG reviewer |
| T-VS9 | Unsupported rows visibly bounded by a distinct border grammar, never blank, never verified-looking | HUMAN | r5 R1, R5, R6 sub-panel | `NOT_RUN` | SVG reviewer |
| T-VS10 | Marker grammar correct (triangle once and only with asserted before-state; two bars for continuity; hatch for created or replaced body; plain box for a non-body fact) | AUTO shape count + HUMAN | r5 | `NOT_RUN` | SVG reviewer |
| T-VS11 | `desc` states verified-row count and bounded-row count separately | HUMAN | r5 | `NOT_RUN` | SVG reviewer |
| T-VS12 | No duplicate figure answers the same reader question | HUMAN, whole chapter | every chapter | `NOT_RUN` | Coverage checker |
| T-VS13 | Frozen by hash, and every review names that hash | AUTO | r4 pair: hashes observed and matched, see `deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md` section 2 | r4 hashes verified by this lane; r5 `NOT_RUN` | Sub-architect |

## 2. Accessibility tests (T-AC). All are human; all are `NOT_RUN` in this lane.

| ID | Test | Method | Status | Note |
|---|---|---|---|---|
| T-AC1 | Screen-reader reading order across the page, with NVDA and with VoiceOver | HUMAN, two engines | `NOT_RUN` | A4 has never been run. A DOM inspection is not a substitute. |
| T-AC2 | Figure announced as one image with a name that states the relationship | HUMAN | `NOT_RUN` | |
| T-AC3 | Twin versus description duplication measured in actual speech | HUMAN | `NOT_RUN` | Known risk on r4: both may be spoken. |
| T-AC4 | Landmark structure: `main`, `contentinfo`, region naming | HUMAN + AUTO | `NOT_RUN` for the speech result | r4 structural findings exist: no `main`; footer inside `article`; ten named regions. |
| T-AC5 | Keyboard-only reachability and visible focus; confirm zero interactive controls | HUMAN, mouse closed | `NOT_RUN` | Never call this "not applicable" without running it. |
| T-AC6 | Zoom to 200 percent and 400 percent reflow; no lost content | HUMAN | `NOT_RUN` | |
| T-AC7 | Table semantics: `caption`, `scope`, headers repeated | AUTO + HUMAN | `NOT_RUN` | |
| T-AC8 | Colour independence: all distinctions survive greyscale | HUMAN, greyscale read | `NOT_RUN` | Measured risk: light panel versus white contrast 1.14. |
| T-AC9 | Text alternative completeness for every marker meaning | HUMAN | `NOT_RUN` | |
| T-AC10 | Reading order matches the visual order for a screen-reader user | HUMAN | `NOT_RUN` | |

## 3. Print tests (T-PR)

| ID | Test | Method | Status | Note |
|---|---|---|---|---|
| T-PR1 | A4 print proof at 100 percent, no clipping | HUMAN + PDF | `NOT_RUN` at r5 | r4's 8-page proof binds only to r4 bytes and does not transfer. |
| T-PR2 | Greyscale proof, all marker separations confirmed | HUMAN | `NOT_RUN` at r5 | |
| T-PR3 | Microtext floor at print size (11 px rule) | HUMAN | `NOT_RUN` | r4 contains 9.5 and 10.5 px strings; measured. |
| T-PR4 | Figure and legend stay on the same page; table headers repeat after a break | HUMAN | `NOT_RUN` | |
| T-PR5 | Orphan and widow check around headings and captions | HUMAN | `NOT_RUN` | |
| T-PR6 | Twin behaviour in print: absent by default, present with `body.print-text-twin` | AUTO CSS read + HUMAN print | `NOT_RUN` | Decision 1 in master section 16. |
| T-PR7 | Offline load, zero external requests | AUTO with network isolation | `NOT_RUN` at r5 | r4 result binds to r4 only. |
| T-PR8 | Zero client JavaScript carrying teaching content; full content with scripting disabled | AUTO string check + HUMAN reload | `NOT_RUN` at r5 | r4 measured: zero `script` tags, zero external URLs. |
| T-PR9 | Print photograph check: does the figure survive being photographed on a phone | HUMAN | `NOT_RUN` | Real learner behaviour. |

## 4. Learner-probe tests (T-LP). All `NOT_RUN`; none can be executed by this lane.

| ID | Test | Method | Status | Blocker |
|---|---|---|---|---|
| T-LP1 | Instrument re-keyed so no item demands a fact outside the page and evidence boundary | HUMAN design review | `PROPOSED`, result `NOT_RUN` | PILOT-GATE found T2, T3, T4, T5, T6 demands beyond boundary; re-key needed and frozen |
| T-LP2 | Each item maps to at least one outcome O1 to O5, and to any misconception target it claims from M1 to M5 | AUTO map check | `NOT_RUN` | Reworded per owner ruling OD-V7 in `00-CHARTER.md` section 10. The earlier wording demanded exactly one target per item, which would have forced pruning that strips O2 coverage and removes the only item testing M1 and M2. Charter is untouched. |
| T-LP3 | Falsification dispositions approved (F1 to F8) | OWNER | `BLOCKED_OWNER` | Only F2, F3, F6 administrable at r4 |
| T-LP4 | Non-author administers to real learners with recorded raw responses | LEARNER + non-author | `NOT_RUN` | Gate A2 blocker |
| T-LP5 | No answer key reused as learner evidence | HUMAN audit of records | `NOT_RUN` | |
| T-LP6 | 60-second retelling test with a transcribed response | LEARNER | `NOT_RUN` | |
| T-LP7 | Transfer item answered | LEARNER | `NOT_RUN` | |
| T-LP8 | Misconception correction demonstrated | LEARNER | `NOT_RUN` | |
| T-LP9 | Inter-rater check: two scorers, same responses, disagreement recorded | HUMAN | `NOT_RUN` | |
| T-LP10 | Probe wording carries no coaching handle and no uncanonical reference | AUTO + HUMAN | `NOT_RUN` | |

## 5. Coverage tests (T-CV)

| ID | Test | Method | Status |
|---|---|---|---|
| T-CV1 | Every charter visual obligation has a plan record | AUTO index | `NOT_RUN` at r5; r4 measured `PARTIAL` |
| T-CV2 | Claim ID to visual ID map, no orphan claim, no orphan visual | AUTO | r4 claim coverage recorded in `A-coverage-matrix.yaml`; r5 `NOT_RUN` |
| T-CV3 | Learner question to visual ID map, each with a deliberate `TEXT_ONLY` decision where none | HUMAN | `NOT_RUN` |
| T-CV4 | Visual ID to twin and to acceptance test, all present | AUTO | `NOT_RUN` |
| T-CV5 | Missing, duplicate, or misleading coverage listed | HUMAN | r4: two absent charter rows, one split row, recorded |
| T-CV6 | No quota check used as a coverage proxy | Governance | `ACTIVE_POLICY` |
| T-CV7 | Coverage verdict names the artifact hash it was run on | AUTO | r4 hash named in `A-SEVEN-ROW-COVERAGE-VERDICT.md`; that is the only coverage fact this lane established with evidence |
| T-CV8 | Every unsupported item uses packet-scoped wording | AUTO string | `NOT_RUN` |

## 6. Teaching-contract tests (T-TC)

| ID | Test | Method | Status |
|---|---|---|---|
| T-TC1 | Story spine complete: eight beats present | HUMAN | `NOT_RUN` (the worked example in `deliverables/B-WORKED-EXAMPLE-1858.md` self-reports as authored, unreviewed) |
| T-TC2 | Every factual sentence carries a committed claim ID | AUTO + HUMAN | `NOT_RUN` |
| T-TC3 | Zero invented detail (dialogue, scene, weather, uniform, motive, unsourced date) | HUMAN | `NOT_RUN` |
| T-TC4 | Reported practice separated from statutory rule | HUMAN | `NOT_RUN` |
| T-TC5 | Uncertainty stated where it lives | HUMAN | `NOT_RUN` |
| T-TC6 | Recap adds no fact and keeps qualifiers | AUTO diff to claims | `NOT_RUN` |
| T-TC7 | Zero em and en dashes in copy and captions | AUTO (`tools/nodash.py`) | `NOT_RUN` as a recorded run at r5; this lane's own files are scanned before save |
| T-TC8 | Visual placed at the confusion point | HUMAN | `NOT_RUN` |
| T-TC9 | Chapter admits one unresolved question | HUMAN | `NOT_RUN` |
| T-TC10 | Producer did not accept its own work | Record check | `ACTIVE_POLICY` |

## 7. Image-policy tests (T-IMG). See `deliverables/D-IMAGE-PROMPT-POLICY.md`.

| ID | Test | Method | Status |
|---|---|---|---|
| T-IMG1 | A generated raster satisfies gate A3 | Structural analysis | `FAIL_BY_TYPE`, policy finding, not a run |
| T-IMG2 | Any free image model entitlement above zero | Live quota check | `NOT_RUN`, with Gemini observed at `0/0` and not retried |
| T-IMG3 | Omni used as an image generator | Capability check | `NOT_APPLICABLE_BY_CAPABILITY`; Omni is multimodal input only |
| T-IMG4 | Recraft free candidate admitted | Admission check | `NOT_ADMITTED`: unapproved, expiring 2026-11-28, exact ID unconfirmed, untested |
| T-IMG5 | Generated raster present in a topic page | AUTO scan for raster elements | `NOT_RUN` at r5 |

## 8. How a result is recorded

One block per run, appended to the topic's `visuals/` or `reviews/` folder by the lane that ran it:

```yaml
test_id:
artifact_path:
artifact_bytes:
artifact_sha256:
plan_sha256:
executed_by:            # human name or model route plus task ID
executor_is_non_author:
tool_and_version:
date_ist:
steps:
observed:
result:                 # PASS_EXECUTED, FAIL, PARTIAL, NOT_RUN, BLOCKED
notes:
```

`NOT_RUN` is the default for every row above. `PASS_EXECUTED` describes one test on one hash and grants nothing else. A visual review is not a release approval.

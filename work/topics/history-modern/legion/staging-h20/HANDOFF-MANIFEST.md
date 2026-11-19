# H20 integrator handoff manifest

Chapter: H20 The Gandhian Era and Mass Movements, 1915-1942.
Lane: Stream B (Legion). Staging root: work/topics/history-modern/legion/staging-h20/.
Canonical target (NOT written by this lane): history/book/src/20-gandhian-era-mass-movements.html.
Author: Stream B Chapter Architect with free-route specialist subagents. Zero Chief1 spend.

## 1. The deliverable

| Artifact | Path | Size | State |
|---|---|---|---|
| Staging chapter | staging-h20/h20-staging.html | 169,282 chars / 170,160 bytes | BUILT, frozen |
| Chapter sha256 | a5845432fb7a5e088fd7bbb734528e7400141394fc6c907360d14a0fc1374de4 | | reproducible from the builder |
| Builder | staging-h20/build/build_staging.py | deterministic | re-running reproduces the same sha |
| Build notes | staging-h20/BUILD-NOTES.md | 4,651 words | claim footers and gap registers, deliberately outside reader copy |
| Test log | staging-h20/TEST-LOG.json | | T1 to T6 all PASS against the frozen sha |
| Claim audit | staging-h20/BUILD-CLAIM-AUDIT.json | | 166 claims resolved, 0 unknown |

Build contents: 12 sections, 10 tables, 3 figures with prose twins, 25,000 words of reader copy.
No scripts, no interaction, print rules active, zero em-dashes and zero en-dashes.

## 2. Test results, honestly stated

| Test | Result | Basis |
|---|---|---|
| T1 zero em and en dash | PASS | 0 and 0 in the built file, scanned by code |
| T2 no-JS completeness | PASS | 0 script tags, 12 h2 sections, document closes |
| T3 print rules | PASS | page-break-inside avoid, viewport present, print block active |
| T4 claim coverage | PASS | 190 ledger rows, MP section present and allow-listed |
| T5 figure twins | PASS | 3 svg, 3 twins or captions, XML parses, title and desc present |
| T6 sibling boundary | PASS | 1907 bridge present, 13 cross-references to H21, H23, H24 |

NOT_RUN and not claimed: real learner testing, WCAG conformance, actual PDF pagination proof,
human historical review beyond the model reviewer, and any Kilo worker acknowledgement.

## 3. Source base

166 claims resolved from a 190-row ledger. Editions verified by hash:
Spectrum 2017 23rd edition and a separate 2019 print that is mislabelled 2020 by filename.
Per-edition locators are recorded and never transferred between the two.
Image-only sources (Grover, Basu, the SupM slide sets, the tribal handout, the MP tribal unit)
are cited at chapter level only, with OCR named as the gate for page-level use.

## 4. Open gates the integrator must not close by assumption

1. div-07: one fraction denominator needs a page re-read; the number does not print.
2. div-08: the Award seat figure has two readings; only the disclosure form prints.
3. NR-06: the December 1919 passage has no locator row, so the Act prints by commencement only.
4. Delhi Proposals: date and Madras acceptance are out of reader copy pending a row.
5. N-099: the Assam item and sub-regional strength phrases are absent pending a locator check.
6. Chief1 reserved gate: no Chief1 session exists on this host, so no gate decision was issued.
7. Kilo handoff: LEGION-H20-KILO-001 is PREPARED_NOT_SENT. No worker was contacted and no
   receipt exists.

## 5. What the integrator has to do

1. Read staging-h20/CONTROLLER-DECISIONS.md before copying anything. It records the one
   deliberate blueprint deviation (chronological print order with legacy anchors h20-s1 to
   h20-s6 preserved instead of reordering sections).
2. Re-run build/build_staging.py and confirm the sha matches, or produce a new sha and record it.
3. Re-run tests/t_harness.py against the copy being promoted and paste the log.
4. Decide on the seven gates above. Do not silently promote a chapter whose gates are open and
   do not relabel a gate as passed because the underlying fact is probably true.
5. Only then write the canonical file, and record the approval that authorised it.

## 6. Provenance of work

Research, blueprint, challenge, repair and authoring each ran on separate free subagents:
DeepSeek Flash for the dense national research, the MP research, the blueprint, its repair, two
authoring lanes, one more lane and the review repair; Qwen Flash for source intake, the
independent blueprint challenge, the 1930 to 1942 authoring lane and the independent chapter
review; MiniMax for the technical audit and the three figures; GLM for the runtime audit.
No metered route was called, no key was rotated, and no paid fallback was permitted.

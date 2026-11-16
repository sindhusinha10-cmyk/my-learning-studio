# Arena AI App Review Report 01 (TR-06)

**Reviewer:** Arena AI (independent; author of none of the reviewed paths)
**Reviewed revision:** `e99031ddcf6a12c0992a5053f70c2e1a50512b2f` on `arena/f3417d95-mp`
**Date:** 2026-11-16 UTC
**Reviewed paths (Kilo-owned):** `webapp/**`, `subjects/polity/app.py`, `webapp/next.config.js`
**Supporting role files:** `work/next-phase/arena/review-spec.md` (frozen criteria ARS-01 to ARS-14), `work/next-phase/arena/test-design.md` (cases TD-01 to TD-14, fixtures AF-01 to AF-05), `work/next-phase/arena/findings.md` (F-00 to F-09), `work/next-phase/arena/execution-log.md` (raw evidence), `work/next-phase/arena/evidence/*` (saved outputs).
**Method honesty:** L0 static analysis and L4 book gates executed; L1 backend contract cases BLOCKED by F-09 (backend cannot import on Python 3.11.2); L2 frontend build deferred to next packet; L3 browser cases NOT RUN (no browser in sandbox). No result in this report is a browser verification, and no structural pass is presented as factual validation.

## Criterion results at e99031d

| Criterion | Result | Evidence |
| --- | --- | --- |
| ARS-01 browser-relative fetch base | PASS | polityApi.ts:49-51; evidence/TD-01.log |
| ARS-02 no rendered loopback hrefs | FAIL (P1) | 7 hrefs; evidence/TD-02.log; findings F-01 |
| ARS-03 scoped CORS | FAIL (P1) | app.py:26-33; evidence/TD-03.log; findings F-02 |
| ARS-04 payload claims computed in-request | FAIL (P1) by code read; live re-verify pending | app.py:3875-3915; findings F-03 |
| ARS-05 zero provider calls or disclosed fallback | FAIL (P1) by code read; live re-verify pending | app.py:3276-3352 (urlopen 3319); findings F-04 |
| ARS-06 honest offline states | FAIL (P2) | page.tsx:329; findings F-05 |
| ARS-07 displayed source revision | FAIL (P2) | polityData.ts fixture; findings F-06 |
| ARS-08 book static isolation | PASS | gates green; evidence/TD-08.log |
| ARS-09 print completeness | NOT RUN | no browser; repro in test-design TD-09 |
| ARS-10 keyboard and mobile | NOT RUN | no browser; repro in test-design TD-10 |
| ARS-11 stale review guard | BLOCKED | persistence absent |
| ARS-12 offline task packet | BLOCKED | endpoint absent |
| ARS-13 graceful degradation and backoff | FAIL (P2, design) | page.tsx:223-226; findings F-07 |
| ARS-14 honesty of not-run items | PASS | this report and test-design layer notes |
| Bootability (added as ARS-15 proposal) | FAIL (P0) | app.py:3641, 3643 on Python 3.11.2; evidence/TD-04-BLOCKED.log; findings F-09 |

## Summary for Kilo (action list, no Arena edits to these paths)

1. F-09 P0 first: portable f-string syntax or declared Python 3.12 runtime plus dependency manifest; until then no L1 or L2 evidence can exist.
2. F-01 P1: replace seven rendered loopback hrefs with the same-origin rewrite paths already configured in next.config.js.
3. F-02 P1: scope CORS origins or drop credentials.
4. F-03 P1 and F-04 P1: make every payload status string correspond to an executed check; disclose live versus fallback source with timestamps.
5. F-05, F-06, F-07 P2: honest offline labels with last-known timestamps, visible provenance revisions, polling backoff.
6. Keep book directories static; any future persistence must add conflict detection and append-only history before the UI drops its read-only labeling.

## Retest protocol

Kilo pushes a fix SHA with changed paths and criterion IDs; Arena re-runs TD-01 to TD-08 plus previously blocked TD-04, TD-05, TD-13, TD-14 at that SHA, updates findings dispositions (FIXED at sha), and mirrors results into register Section 5.4. Browser cases remain NOT RUN until executed in a real browser and their outputs saved.


## Cycle 5 addendum: live retest under TR-08 (owner authorization OD-03)

The retest protocol above anticipated a Kilo fix SHA. None was pushed: `git fetch` at the start of
cycle 5 showed zero commits after `a21c19e`. The owner instead released the TR-08 write lock to Arena,
so the previously blocked cases were run against Arena's own authorized fixes, and this addendum
supersedes the BLOCKED statuses recorded in section 4 of this report.

| Case | Status at `e99031d` | Status at TR-08 | Basis |
| --- | --- | --- | --- |
| TD-02 browser loopback refs | FAIL (F-01) | **PASS** | Zero `127.0.0.1` literals in built `.next/static` bundles; 7 hrefs now same-origin |
| TD-03 CORS posture | FAIL (F-02) | **FAIL, unchanged** | Outside the released scope; deliberately untouched, guarded by harness V7b |
| TD-04 stage1 audit honesty | BLOCKED (F-09) | **FAIL** | Adversarial station proves the case can fail, yet `app.py:3913` reports `PASSED (0 facts)` and `app.py:3917` hardcodes the zero-dash claim without scanning |
| TD-05 free-models disclosure | BLOCKED (F-09) | **FAIL** | 200 in 0.043s claiming real-time discovery while the server log records the fetch failing; no fallback disclosure or timestamp |
| TD-13 blueprint boundaries | BLOCKED (F-09) | **PASS** | 404 with actionable detail; controls return authored content |
| TD-17 / L2 offline build | FAIL (F-14) | **PASS** | `npm ci` and `npm run build` exit 0 with restricted egress; 4 static pages, 7 routes |
| TD-09, TD-10 browser cases | NOT RUN | **NOT RUN** | Real browser required; delegated per OD-02 |

New cases were added to the frozen design rather than weakening existing ones: TD-18 (boot smoke),
TD-19 (catalog integrity plus adversarial station), TD-20 (UI to API identifier contract). TD-18 and
TD-19 pass in part; TD-20 FAILS and is logged as F-21, awaiting the QA-10 ruling.

Two review conclusions from cycle 1 are corrected by live evidence, in the direction of greater
precision rather than leniency:

1. **F-03 was overstated.** The stage1 handler computes most breakdown items conditionally. Exactly
   two claims are canned, and they are now named by line.
2. **F-13 is resolved.** `output: 'standalone'` with 4 static pages and 7 routes: both disputed counts
   were accurate measurements of different things.

One conclusion is materially worse than reported: the backend had never been importable in any commit,
because `hierarchical_catalog.py` does not compile at its only commit `cec381b`, and behind that an
alias block silently emptied the authored chapter 01A. Details, measurements and the peer review are in
register Section 5.8, `work/next-phase/arena/findings.md` (F-17 to F-21) and
`work/next-phase/arena/peer-review-kilo.md`.

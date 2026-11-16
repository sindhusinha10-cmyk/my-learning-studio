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

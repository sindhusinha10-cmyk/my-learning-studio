# Cross-feature independent verification matrix
All outcomes initially NOT_RUN. Implement test IDs as actual tests, record tool/OS/dependencies/command/exit/log and code+manifest hashes. No unconditional PASS marker file. Suggested namespaces backend/tests/option_b and frontend/tests/option_b; Chief chooses existing conventions before adding dependencies.

| Test | Story | Setup / action | Required assertion |
| --- | --- | --- | --- |
| V01 | US01 | Read gate through each entrypoint | Same normalized fields/reasons; status display cannot unlock backend |
| V02 | US01, US04 | Missing, empty, malformed report | NOT_RUN/FAIL and blocked, no fallback PASS |
| V03 | US02 | Mutate MD/TOC byte; preserve mtime | Dependent approval/review stale |
| V04 | US02 | Touch queue/log only | Unchanged manifest stays eligible |
| V05 | US02, US14 | Owner accepts old displayed manifest after update | 409, no valid new approval |
| V06 | US03 | Missing BookState file; direct Step2 CLI/API | No disabling path/bypass; same blocker |
| V07 | US04 | ok=true, 1/100, coverage words | Typed check fails, no manufactured score |
| V08 | US04 | Zero denominator, id alias, duplicate IDs | Validated/normalized or explicit NOT_RUN, never hidden |
| V09 | US05, US10 | Double click + concurrent request | Same idempotent job; different payload same key rejected |
| V10 | US05 | Same title/different source bytes | No accidental reuse |
| V11 | US06 | Crash before/after rename and DB commit | No success with missing bytes; reconciled attempt/orphan |
| V12 | US06 | Two workers race; one lease expires | Only one owner commits current attempt; fenced stale worker rejected |
| V13 | US07, US20 | ../, encoded traversal, symlink escape | Auth/containment deny; no path leak |
| V14 | US07 | Same size but different MD; arbitrary cwd helper | New immutable version/conflict; correct roots |
| V15 | US08, US09 | Offline storage then reconnect | UNKNOWN/OFFLINE not confirmed absent; reconcile identities |
| V16 | US08 | Unsupported encrypted/OCR missing | Actionable blocked, no paid fallback/fake success |
| V17 | US08, US11 | Hindi Unicode across preview/chunks/download | Exact bytes/hash; no replacement/lost multibyte glyphs |
| V18 | US10 | Slow poll, navigation, lost connection | Abort/cleanup; truthful disconnected state, no duplicate jobs |
| V19 | US11 | Large generated MD preview | Bounded response/DOM; stable paging and correct download hash |
| V20 | US12 | Keyboard, focus, errors, 403/409 approval | Operable/reason explained, no visual-only status |
| V21 | US13 | Required 36, available 26, unknown run IDs | Separate metrics; missing books remain visible; no guessed identity |
| V22 | US14 | Missing date/evidence/current affairs or candidate title link | Draft gap/candidate status, not verified coverage |
| V23 | US15, US18 | Author submits own review/unregistered actor | Rejected or pending actual verification, no self-acceptance |
| V24 | US15 | Same-input deterministic failure/retry cap | Repair task/blocker, no no-op 'fixed' claim |
| V25 | US16 | Upstream revision, unrelated subject | Dependent stale; prior artifact preserved; unrelated unchanged |
| V26 | US16 | Final reviewer class only, no actual final return | Release blocked |
| V27 | US17 | Migration duplicate/unmapped/conflicting approvals | Quarantine/discrepancy; no silent promotion |
| V28 | US17 | Backup/restore after new writes | Reconcile post-checkpoint events; no silent loss |
| V29 | US05, US06, US11, US19 | Real authorized native book E2E + restart | Actual MD/ledger/hash, preview/download, reuse and persisted progress |
| V30 | US20 | Anonymous network/preview and source endpoint | Deployment-policy auth enforced; no corpus exposure |
| V31 | US20 | Cross-origin state command with cookie auth | CSRF/origin policy rejects where applicable |
| V32 | all | Regression suites and production UI build | Exact results, investigate failures rather than delete assertions |
| V33 | US21 | Place synthetic source blocks under exact approved headings; introduce omitted, duplicate, reordered, wrong-edition and false-page-offset cases | C2-01..C2-12 findings visible; every source block has immutable locator; utilization differs from extraction/fidelity; stale TOC blocks promotion |
| V34 | US22 | Build evidence packet with missing locator/date, stale current-affairs source, disputed fact and unsupported cause; compare reader-facing prose against accepted goals | Each issue is explicit; inference/source/uncertainty separated; no forced formula/box/score substituted for human C3 review |
| V35 | US23 | Render synthetic accessible SVG and static book with JavaScript disabled; test monochrome/print and an incomplete pilot | Invalid/misleading visual or inaccessible equivalent blocks; complete pilot must match Owner-frozen scope; a tiny demo cannot unlock scale |
| V36 | US24 | Attempt author-self-review, missing/changed manifest, unresolved essential finding and unsigned final decision | Final F1..F7/R/A/C/X checks remain pending or blocked; only actual qualified non-author retest and exact Owner action can advance |
| V37 | all | Cold-start fresh AI with pack plus original saved criteria references; compare 21 stops, K0-K3, question examples and Owner correction against pack summary | Any dropped/renamed criterion, forced historical template or unsourced promotion is a contract defect; report missing refs rather than recreate them |

Baseline test history is NOT acceptance: old audit 121 Step1 PASS/1 SKIPPED; targeted pipeline set 24 PASS/2 FAIL. Reproduce at new baseline and classify stale test vs product regression explicitly. Do not carry old counts forward as current results.

Performance: before freeze, Chief records representative book sizes, supported target machine and measurable preview/job responsiveness budgets. Until measured, no invented performance SLA; enforce bounded page/response/queue limits and report observations. Accessibility target: WCAG AA relevant UI controls, actual keyboard/screen-reader/contrast/print checks separately recorded; automated checks alone insufficient.

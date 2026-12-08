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

| V38 | US25 | Create a rights-cleared fixture with one curriculum topic, two books with different actual TOCs, and multiple evidence units/claims | Exact revision-bound many-to-many placements; no title/similarity merge; gaps/conflicts/rejected/deferred targets are distinct; unknown IDs fail closed |
| V39 | US26 | Ingest a short unsourced lead and a long multi-claim Markdown file with missing citations and differing sections | Lead remains UNVERIFIED_LEAD; source bytes/hash remain immutable; stable section/line evidence locators are returned; missing sources/rights remain visible; no accepted prose is written |
| V40 | US27 | Invoke one shared EvidenceAssist action with a valid manifest, then malformed output, invented/stale IDs, forbidden context and absent adapter | Exact action/schema/prompt/code/input versions are bound; invalid proposals are rejected; idempotency works; no provider call is fabricated; absent adapter is NOT_CONFIGURED/WAITING_FOR_AGENT |
| V41 | US25-US27 | Submit selected mapping decisions across two book targets; repeat against stale/mixed TOC revision and attempt downstream promotion | One explicit decision row per selected target; batch is atomic; stale/mixed manifest returns 409 with no partial write; current exact Step1 Owner gate is rechecked server-side |
| V42 | US28 | Create/read a BookWorkPacket for an existing pool TaskID and compare pool state, packet state and a nonexistent task ID | Packet links the existing authority; it cannot claim/assign a task or form a second queue; execution, review and Owner state remain distinct; unknown/missing authority stays blocked |
| V43 | US28 | Checkpoint a completed idempotent subtask, stop/restart service, resume unchanged then resume after input hash changes | Checkpoint/artifact refs persist; unchanged work is not duplicated; changed dependencies become STALE/new attempt; old artifacts and decisions remain inspectable |
| V44 | US28-US29 | Race two workers, expire one lease and submit stale fencing token/checkpoint sequence | Only current authority lease/fencing token may commit; expired/stale owner is rejected; transfer uses pool command; no saved RUNNING value or stale heartbeat claims activity |
| V45 | US29 | Render pool/job/packet events with current lease, missing adapter, unknown total, out-of-order event, pending review and pending Owner decision | UI reports only real observed state and timestamp, indeterminate progress where total is unknown, clear blocker/next action, and separate execution/review/Owner states; no fake agent event or gate unlock |
| V46 | US30 | Change one source block, one claim, one topic/TOC revision, one final output and one unrelated book artifact | Exact dependency traversal marks affected placements/outputs/reviews stale; unaffected accepted work remains unchanged; old revisions preserved; exact final-output approval becomes stale when its hash changes |
| V47 | US25-US30 | Exercise every write/read command with unauthorized actor, restricted source, wrong actor ID, duplicate key/different payload, stale manifest and traversal-style artifact reference | Shared auth/rights policy denies invalid operations; body cannot self-grant authority; replay is idempotent or conflicts; response/path is safely redacted; no client/provider/localhost call |
| V48 | US25-US29 | Load owner-facing Step0-5, 077 01-06 and separate factory/API Step0-5 references; test unmapped stage context | Exact source labels and crosswalk revision are retained; current Owner Step3 research-plus-connected teaching is not silently split into 3A/3B; 077/API numbers are not remapped or claimed deployed; unresolved promotion is blocked while safe intake remains possible |
| V49 | US25-US29 | Mount the shared panel in the confirmed app call sites; keyboard/screen-reader test trees, mapping rows, batch preview, stale/blocker and resume states | Same typed component/action client is reused without copied prompt workflow; correct book-specific TOC is selected; focus/labels/errors work; existing app route remains compatible; target browser/host evidence is separately recorded or NOT_RUN |

Feature 006 V38-V49 outcomes start NOT_RUN. Synthetic fixture success does not prove active app identity, source truth/rights, a live provider/agent, a real pool lease, Owner acceptance or book release.

Baseline test history is NOT acceptance: old audit 121 Step1 PASS/1 SKIPPED; targeted pipeline set 24 PASS/2 FAIL. Reproduce at new baseline and classify stale test vs product regression explicitly. Do not carry old counts forward as current results.

Performance: before freeze, Chief records representative book sizes, supported target machine and measurable preview/job responsiveness budgets. Until measured, no invented performance SLA; enforce bounded page/response/queue limits and report observations. Accessibility target: WCAG AA relevant UI controls, actual keyboard/screen-reader/contrast/print checks separately recorded; automated checks alone insufficient.

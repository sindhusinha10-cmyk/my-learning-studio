# Task Packets: Coverage Workstream

Date: 2026-11-18 (IST)
Task: `factory-subarch-coverage-20261118-d1`
All packets are bounded, free-model only, and carry the factory hard rules:
read-only outside their declared output path, no edits to chapters, the
frozen r4 pair, or the knowledge base, no git operations, zero em and en
dashes verified with Python, `NOT_RUN` for anything unadministered, and
coverage is not approval.

## Dispatch register (truthful, this cycle)

| Slot | Packet | Client request ID | Real task ID | State |
|---|---|---|---|---|
| 1 | Coverage Lead, ledger verification R1 | `factory-coverage-lead-r1-20261118` | none returned | `UNSENT_PROVIDER_LIMIT` |
| 2 | QA and Regression Lead, fixture rerun R1 | `factory-qa-lead-r1-20261118` | none returned | `UNSENT_PROVIDER_LIMIT` |
| 3 | Critic and Beta Lead, instruments plus model critic R1 | `factory-critic-beta-lead-r1-20261118` | none returned | `UNSENT_PROVIDER_LIMIT` |

Recorded limitation, verbatim provider error from the delegate tool on
2026-11-18 (all three attempts): `Two DeepAI subagents or launched threads
are already active. Wait for one to finish before starting another.` This
matches the documented account-level cap (`KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md`
section 16 item 22). Two slots were held by other arena threads, including
the Visual and Teaching sub-architect thread observed active at
20:43 UTC. No nested delegation was available to this thread this cycle;
the three full prompts below are the UNSENT dispatch payloads, ready to
send when a slot frees. Nothing in the register is a fabricated ID.

### External free-model execution (owner instruction 2026-11-18: use the
free routes in `F:\Code by Akshat\pat`)

The three blocked packets were instead executed as `EXTERNAL_MODEL_RUN`
calls: locally computed evidence digests, one HTTP call per deliverable,
free tiers only, credentials read at runtime and never written to any
output. Route verification first: `inclusionai/ling-3.2-flash:free` 200,
`@cf/zai-org/glm-4.7-flash` 200, NVIDIA endpoint 200, Numes base URL 404
(unverified, excluded this cycle). Final generation lane:
`@cf/meta/llama-3.3-70b-instruct-fp8-fast` after two reasoning-model
attempts returned chain-of-thought instead of reports (recorded honestly,
overwritten). All numeric inputs were computed by this thread before the
calls; the models only interpreted them.

| Deliverable | Provider | Model | HTTP | Response id (real) | Output |
|---|---|---|---|---|---|
| Packet 1 ledger verification | Cloudflare Workers AI | `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | 200 | see file header | `qa-runs/2026-11-18-MODELRUN-LEDGER-VERIFICATION-R1.md` (9 of 9 AGREE after designer annotation) |
| Packet 2 and 3 fixture rerun plus adversarial cases | Cloudflare Workers AI | same | 200 | see file header | `qa-runs/2026-11-18-MODELRUN-FIXTURE-RERUN-R1.md` plus raw logs in `qa-runs/rerun-workdir-r1/` |
| Packet 5 structural critic on frozen r4 | Cloudflare Workers AI | same | 200 | see file header | `qa-runs/2026-11-18-MODELRUN-CRITIC-1858-R4-R1.md`, verdict token `EVIDENCED_PARTIAL`, observation only |

Honest status limits: model runs are `MODEL_ASSISTED_VERIFIED` or
`MODEL_CRITIC`, never `INDEPENDENT_RUN` (that name is reserved for a human
lead runner), and never approval. The runs produced one real checker
defect, `QA-D1 WEAK REVIEW MATCHING`, filed in
`qa-runs/DEFECT-REGISTER-01.md`; the checker is not citable for
production layers until that fix and a fixture re-run land. DeepAI child
packets 1, 2, and 5 remain `UNSENT_PROVIDER_LIMIT` and reusable.

## Packet 1: Coverage Checker (Coverage Lead)

Objective: independent ledger verification. Deliverable:
`qa-runs/INDEPENDENT-LEDGER-VERIFICATION-R1.md` plus the child's own
read-only re-derivation script in `qa-runs/`.
May touch: `work/factory/subarchitect-coverage/qa-runs/` only.
Inputs: `ledger/READINESS-LEDGER-DATA.tsv`, `deliverables/B-...md`,
`book/CHAPTER-INVENTORY-01.tsv`, chapter directories, read-only.
Re-derive: file counts per volume layer, byte-identical mirror count in
`polity/book`, Display 01 family hashes, Economy duplicate prefix families,
English numbering gaps, back matter absence, `INV-GEO-VOL`, `INV-SCI-VOL`,
`INV-ETH-VOL` directory absence.
Acceptance: every item is AGREE or DISAGREE with raw command output; zero
dash violations; no status upgraded by the verifier.
Model: DeepAI free route only (`deepai/qwen-3.8-flash`).

## Packet 2: QA (QA and Regression Lead)

Objective: independent re-run of `tests/coverage_check.py` against
`fixtures/`; expected exit 1 with 7 findings across 6 classes.
Deliverable: `qa-runs/INDEPENDENT-FIXTURE-RERUN-R1.md`.
Acceptance: recorded stdout and exit code; disagreement with the designer
run is itself a critical finding.

## Packet 3: Regression (QA and Regression Lead)

Objective: adversarial extension in the lead's own copy at
`qa-runs/rerun-workdir-r1/fixtures-copy` (never the original fixtures):
svg outside any figure; reversed twin class order; empty claims ledger;
manifest file in wrong directory; review naming a wrong chapter.
Deliverable: defect list to the designer; no checker edits by the tester.
Acceptance: each case reports fired or not fired with output.

## Packet 4: Feature Checker (QA and Regression Lead)

Objective: structural feature pass over the four serving layers of Polity
plus `history/book/src`, `economy/book/src`, `language/english/book/src`,
read-only: no `script` carrying content; svg `viewBox` presence and unique
`title` and `desc`; `sr-only visual-twin` adjacency census; heading-order
sample; internal-link resolution within each stated layer; dash scan.
Deliverable: `qa-runs/FEATURE-<layer>-<date>.tsv` plus summary md.
Acceptance: results named per layer; twin and AT semantic checks remain
`NOT_RUN` (structure only); no claims about teaching quality.

## Packet 5: Critic (Critic and Beta Lead)

Objective: critic rubric `qa-runs/CRITIC-RUBRIC-01.md` and one
`MODEL_CRITIC` pass on the frozen pilot r4, target locked by the two
frozen SHA-256 values.
Deliverable: `qa-runs/CRITIC-history-1858-r4-<date>-r1.md` with lanes
L1 to L6, K1 to K13 exposures, verdict from `HOLD`, `REVISE`,
`EVIDENCED_PARTIAL` only.
Acceptance: observed hashes reported; explicit statement that this is
observation, not approval, not learner evidence, not AT evidence.

## Packet 6: Beta Tester protocol holder (Critic and Beta Lead)

Objective: `qa-runs/BETA-PROBE-TEMPLATE-01.md` implementing
`06-CRITIC-AND-BETA.md` section 3, including the F2, F3, F6
learner-administrable constraint and the n less than 3 rule.
Acceptance: instruments only this cycle; all beta lanes stay `NOT_RUN`;
no model output recorded as a learner result.

## Packet 7: Release Gate Auditor (reports to this sub-architect, binds to gates)

Objective: one checklist pass per frozen hash pair named by the owner's
chosen r4 line. Checks: reviews name current bytes; Auditor 1 revision
defect disposition recorded; A1 to A5 states copied from the pilot gate
review with no upgrades; rights rows; register presence; canonical line
decision record cited.
Deliverable: `qa-runs/GATE-AUDIT-<sha-prefix>-<date>.md`.
Acceptance: verdict vocabulary limited to `HOLD`, `REVISE`,
`EVIDENCED_PARTIAL`; release authority is owner-only; the auditor records
divergence, never resolves it. Blocked today: owner decision on the
canonical r4 line (master transfer section 17 item 1). Status: `NOT_RUN`.

## Redeployment rule

When a DeepAI child slot frees, dispatch packets 1 and 2 first (they unblock
`INDEPENDENT_RUN` statuses), then packet 5. Record each real returned task
ID in this register on the same line as its slot; do not overwrite the
`UNSENT_PROVIDER_LIMIT` history.

## Coordination observations (peer threads, 2026-11-18)

1. A BETA CRITIC task in the Visual and Teaching lane is writing
   `work/factory/subarchitect-visual/records/P-06-CRITIC-1858-WORKED-EXAMPLE.md`
   on the teacher-story worked example. That is a lane critic record, not a
   release gate, and not a beta learner result under `06-CRITIC-AND-BETA.md`.
2. An SVG COVERAGE LEAD task in the same lane is performing an independent
   re-measurement of the frozen r4 visual against the seven-row charter.
   That overlaps my `data-claim` and twin work in intent only. I own
   whole-book structural coverage; the visual lane owns semantic visual
   coverage of the pilot. No collision on file paths.
3. These two children are likely the active DeepAI child slots that caused
   my three dispatch refusals. When they finish, apply the redeployment
   rule above.

### Cycle 3 update (2026-11-18, coordinator guidance received as observation,
verified locally before adoption; live keys pasted into chat were NOT copied
into any file)

1. QA-D1 and QA-D2 fixed by the designer; suites re-run: original 7
   findings (unchanged), adversarial 13 findings (the missing NO_REVIEW
   now fires). Log: `qa-runs/2026-11-18-checker-postfix-rerun.log`.
2. Packet 4 executed locally with `tests/feature_check.py` over four
   Polity layers; raw output `qa-runs/2026-11-18-PACKET4-FEATURE-RUN.tsv`;
   transcription report `qa-runs/2026-11-18-MODELRUN-PACKET4-FEATURE-R1.md`
   (Cloudflare `@cf/meta/llama-3.3-70b-instruct-fp8-fast`, HTTP 200; the
   directed `@cf/qwen/qwen2.5-coder-32b-instruct` route returned no
   content on this account and fell back honestly).
3. Route facts verified this cycle: Cloudflare run endpoint 200 (known
   good), ChinaAPI `agnes-3.0-flash` ping 200 (recorded as an available
   lane, not used for generation beyond that ping), Numes domain still
   unverified, NVIDIA left out this cycle per quota guidance.
4. New critical production findings from Packet 4 (first measured, not
   model invented): 42 script tags and 40 dash-bearing files at the
   broad `polity/` layer, 73 broken internal links there including links
   to nonexistent `28-elite-document.html` and `29-mains-answer.html`,
   and zero twinned figures on every layer scanned.

### Report to main architect (2026-11-18, real delivery)

- Target thread: `8751e198-48b3-4c68-abd2-e9365dfdf798` (Lead System
  Architect, my parent).
- Delivered message id: `message:mcp:1c29db84-31fc-4aa1-b025-8b6bd3564702:thread-send:subarch-coverage-report-to-lead-architect-1`
- Recipient run started: `run:thread:8751e198-48b3-4c68-abd2-e9365dfdf798:ordinal:24`
- Content: cycle history, measured critical findings, planned steps A, B,
  C, and five guidance questions (priority order, child-slot versus free
  lanes, human INDEPENDENT_RUN runner, cross-lane defect register, Packet 4
  extension to Economy and English).
- Guidance replies will be recorded in this register when they arrive.

### Lead guidance cycle (2026-11-18, receipt and actions)

1. Guidance received in thread. Priority A then B then C; C blocked until
   A and B are reported and decisions D1, D2, D5, D6, D7, D12 land.
2. Packets 1, 2, 5: retokenized status `WAITING_SLOT` per guidance; free
   lanes used for deterministic verification instead. No DeepAI slot spent
   on transcription.
3. Packet 8, human runner, PREPARED_NOT_ASSIGNED (no runner is designated;
   A2 and A4 stay `NOT_RUN` for independent status until the owner names
   one):
   - Role: non-author human runner.
   - Inputs: `05-BOOK-TEST-PLAN.md`, `06-CRITIC-AND-BETA.md`, the re-keyed
     probe instrument owned by the visual lane, frozen r4 pair at their
     recorded hashes.
   - Tasks: administer T probes to at least 3 consenting learners per the
     beta protocol; run the named screen reader plus keyboard pass at the
     frozen bytes; record raw answers and AT transcripts under
     `qa-runs/BETA-*` and `qa-runs/AT-*`.
   - Acceptance: transcripts bound to bytes; administrator named; no model
     substitution; result labels remain gate inputs only.
4. A executed this cycle: see `deliverables/E-CROSS-SUBJECT-CENSUS.md`,
   `ledger/CROSS-SUBJECT-MANIFEST.tsv`, `ledger/DEFECTS-PROPOSED.tsv`,
   raw logs in `qa-runs/`. Shared register not edited, as instructed.

### Final cycle: assigned work closed (2026-11-18)

| Packet | Final status | Evidence |
|---|---|---|
| 1 Coverage Lead ledger verification | `WAITING_SLOT` per lead; executed as `MODEL_ASSISTED_VERIFIED` on Cloudflare | `qa-runs/2026-11-18-MODELRUN-LEDGER-VERIFICATION-R1.md`, 9 of 9 AGREE |
| 2 QA fixture rerun | `WAITING_SLOT`; executed on Cloudflare, then superseded by designer fix and rerun | `qa-runs/2026-11-18-checker-postfix-rerun.log` |
| 3 Regression adversarial | `DONE` designer run | `qa-runs/rerun-workdir-r1/adversarial-output.txt`, 13 findings |
| 4 Feature checker | `DONE` for Polity plus Economy, History, Language | `qa-runs/2026-11-18-PACKET4-FEATURE-RUN.tsv`, `qa-runs/2026-11-18-PACKET4-EXTENSION-RUN.tsv` |
| 5 Critic | `WAITING_SLOT`; model critic pass recorded as observation only | `qa-runs/2026-11-18-MODELRUN-CRITIC-1858-R4-R1.md` |
| 6 Beta template | `DONE` as protocol; no administration | `06-CRITIC-AND-BETA.md` |
| 7 Release gate auditor | `TEMPLATE_READY`, `NOT_RUN` | `deliverables/C-RELEASE-GATE-CHECKLIST-TEMPLATE.md` |
| 8 Human runner | `PREPARED_NOT_ASSIGNED`, no runner exists | `deliverables/G-HUMAN-RUNNER-PACKET.md` |

Deliverable C completed as a one page template only, unapplied, per
guidance; it waits on D1, D2, D5, D6, D7, D12. No child dispatch consumed.
Nothing in this packet file is an approval.

### Reports to lead: real delivery record

| Report | Message id | Delivery | Recipient run |
|---|---|---|---|
| Status and guidance request (cycle 1) | `message:mcp:1c29db84-31fc-4aa1-b025-8b6bd3564702:thread-send:subarch-coverage-report-to-lead-architect-1` | started | `ordinal:24` |
| A and B report | `message:mcp:ad02f274-7028-4e47-8333-71f7c85d7da9:thread-send:subarch-coverage-AB-report-20261118` | steered | `ordinal:27` |
| Final closure report | same message id as the A and B report, `delivery: steered`, client request id `subarch-coverage-final-closure-20261118` | steered into the in-flight turn `ordinal:27` | `ordinal:27` |

Note the third send returned the same message id as the second: the
platform steered the closure text into the active turn instead of creating
a separate message. Recorded as observed, not as two distinct deliveries.

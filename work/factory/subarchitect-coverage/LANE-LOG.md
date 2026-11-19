# Lane Log: Sub-Architect for Whole-Book Coverage and Quality

Chronological log. Purpose: survive context loss. Entries are in work
order, not invented clock times. Where a timestamp is real it is marked
as observed. Coverage is not approval. Zero dash invariant applies to this
file too.

Lane: `work/factory/subarchitect-coverage/`
Task: `factory-subarch-coverage-20261118-d1`
Model: `deepai/qwen-3.8-flash` (free route, inherited)
Workspace: `F:\Code by Akshat\mppsc deepai`

Observed real timestamps from the platform thread list for this thread:
created `2026-11-18T09:04:10Z`, last updated `2026-11-18T09:59:19Z`.

---

## 2026-11-18, Cycle 1: read, design, build

### Read first (fully)
`work/factory/KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md`, `AGENTS.md`,
`work/factory/BLUEPRINT-RECONCILED-FIRST-THREE-2026-11-18.md`,
`work/factory/PILOT-GATE-REVIEW-2026-11-18.md`,
`work/factory/KNOWLEDGE-BASE-AUDIT-2026-11-18.md`,
`book/CHAPTER-INVENTORY-01.tsv`,
`history/work/HISTORY-VOLUME-ARCHITECTURE-01.md`, plus
`work/factory/WAVE3-COVERAGE-AUDITOR-BRIEF.md` and the pre-existing
`DISPATCH-PENDING.md`.

### Commands run (reconnaissance)
1. `python` CSV dump of `book/CHAPTER-INVENTORY-01.tsv`: 11 columns,
   65 data rows, Polity rows 01 to 28 plus APP, Economy 00 to 28 plus
   BACK, ENG-01 and ENG-REST, HIS-VOL, GEO-VOL, SCI-VOL, ETH-VOL.
2. Directory listing of `polity/book/src` (44 html), `polity/book` (mirror
   plus index.html and read.html), `history/book/src` (28),
   `economy/book/src` (38), `language/english/book/src` (7).
3. Byte and SHA-256 comparison of the five Display 01 family files.
4. Pairwise mirror comparison: 44 of 44 `polity/book/src` files are
   byte-identical copies in `polity/book`, 0 different, 0 missing.
5. Per-volume svg and twin class census with Python.

### Files created
Governance: `00-CHARTER.md`, `01-TEAM.md`, `02-COVERAGE-MODEL.md`,
`03-READINESS-LEDGER.md`, `04-QUALITY-SCORECARD.md`,
`05-BOOK-TEST-PLAN.md`, `06-CRITIC-AND-BETA.md`, `07-TASK-PACKETS.md`.
Tooling: `tests/coverage_check.py`, `scripts/build_readiness_ledger.py`.
Fixtures: `fixtures/manifest.tsv`, `fixtures/claims/claims.tsv`,
`fixtures/pages/` (6 pages), `fixtures/reviews/` (4 records).
Data: `ledger/READINESS-LEDGER-DATA.tsv` (97 rows).
Deliverable B: `deliverables/B-POLITY-DUPLICATE-AND-COUNT-AUDIT.md`.

### Verification results
1. Fixture run: exit 1, 7 findings across the 6 required defect classes,
   clean control page fired nothing. Log `qa-runs/2026-11-18-fixture-run.log`.
2. Ledger build: 97 rows (Polity 31, History 29, Economy 30, English 2,
   pilot 1, parked 1, Geography 1, Science 1, Ethics 1). History 28 files
   all `PROPOSED`. Rights `UNRESOLVED` 97 of 97. Bytes-bound reviews exist
   for 1 surface only.
3. Dash scan: zero U+2014 and U+2013 across the lane, Python verified.

### Decisions
1. Three denominators only: `INV`, `PROPOSED`, `OBS`. Never blended, so no
   catalog is invented.
2. Counts 29, 39, 42 documented with evidence and left owner-owned.
3. `PROPOSED` for all History titles; nothing ratified.
4. Model runs can never be `INDEPENDENT_RUN`; that label is reserved for a
   human runner.

### Open items at end of cycle 1
Child leads not dispatched; owner decisions unmade; no human runner.

---

## 2026-11-18, Cycle 2: child dispatch refused, pivot to free lanes

### Commands run
Three `delegate_task` calls (Coverage Lead, QA Lead, Critic Lead). All
three returned: `Two DeepAI subagents or launched threads are already
active. Wait for one to finish before starting another.` No task ID was
returned for any of them. Recorded as `UNSENT_PROVIDER_LIMIT` in
`07-TASK-PACKETS.md`. Full prompts preserved there as reusable payloads.

### Pivot (owner instruction to use `F:\Code by Akshat\pat`)
Live route probes before any generation:
1. OpenRouter `inclusionai/ling-3.2-flash:free`: HTTP 200.
2. Cloudflare `@cf/zai-org/glm-4.7-flash`: HTTP 200.
3. NVIDIA `integrate.api.nvidia.com`: HTTP 200 (thinking model).
4. Numes guessed base URL: 404, excluded this cycle.
Credentials were read from the pat files at runtime and never written to
any output; a temporary JSON credential file created during probing was
deleted in the same cycle.

### Method adopted
Compute every number locally first; the model only transcribes and
interprets the given digest. No model-generated numbers, no invented IDs.

### Files created
`qa-runs/2026-11-18-local-evidence.json`,
`scripts/free_model_runs.py`,
`qa-runs/2026-11-18-MODELRUN-LEDGER-VERIFICATION-R1.md`,
`qa-runs/2026-11-18-MODELRUN-FIXTURE-RERUN-R1.md`,
`qa-runs/2026-11-18-MODELRUN-CRITIC-1858-R4-R1.md`.

### Verification results
1. Frozen r4 pair recomputed: 53,257 bytes and SHA-256
   `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`;
   25,399 bytes and SHA-256
   `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`.
   Both match the frozen register exactly.
2. Ledger verification: 9 of 9 AGREE after I appended a designer
   annotation correcting one model misread (item 7: absence claimed equals
   absence observed).
3. Critic pass: verdict token `EVIDENCED_PARTIAL`, labeled `MODEL_CRITIC`,
   observation only. `TEACHING_AND_TECHNICAL_CLOSED` unchanged.
4. Two reasoning-model attempts returned chain of thought instead of
   reports; recorded honestly and overwritten by the final lane.

---

## 2026-11-18, Cycle 3: defect found, defect fixed, Packet 4

### QA-D1 and QA-D2
1. Found by adversarial fixtures, filed in `qa-runs/DEFECT-REGISTER-01.md`:
   QA-D1 weak review matching (a wrong-target review containing the prose
   word "union" silenced a NO_REVIEW finding); QA-D2 misleading detail
   text on svg outside figures.
2. Designer fixed both: review detection now requires a `Target:` line
   naming the exact filename or stem.
3. Re-run `qa-runs/2026-11-18-checker-postfix-rerun.log`: original suite
   7 findings exit 1 (unchanged), adversarial suite 12 to 13 findings with
   the decoy-silenced NO_REVIEW now firing.

### Packet 4
`tests/feature_check.py` written and run over four Polity layers. Raw
output `qa-runs/2026-11-18-PACKET4-FEATURE-RUN.tsv`. Transcription report
`qa-runs/2026-11-18-MODELRUN-PACKET4-FEATURE-R1.md` (Cloudflare
`@cf/meta/llama-3.3-70b-instruct-fp8-fast`, HTTP 200; the directed
`@cf/qwen/qwen2.5-coder-32b-instruct` returned 200 with empty content and
fell back honestly).

Measured at that point: canonical `polity/book/src` 44 files, 0 scripts,
0 dash files, 0 broken links, 43 svg, 37 of 43 missing title and desc, 0
twins, 44 files without `main`. Broad `polity/` recursive: 42 scripts, 40
dash files, 73 broken links.

---

## 2026-11-18, Cycle 4: lead guidance, A addendum, A, B report

### Guidance received (recorded, then verified locally)
Priority A then B then C. Free lanes for deterministic work. No DeepAI
slot spent on transcription. Human runner not designated. Shared register
at `F:\Code by Akshat\mppsc\work\factory\DEFECT-REGISTER.md` must not be
edited; propose rows only. Live API keys pasted into chat were NOT copied
into any file.

### Report to lead (real delivery)
Thread `8751e198-48b3-4c68-abd2-e9365dfdf798`. First send message id
`message:mcp:1c29db84-31fc-4aa1-b025-8b6bd3564702:thread-send:subarch-coverage-report-to-lead-architect-1`,
recipient run `ordinal:24`.

### A, P0: cross-subject census
Files: `ledger/CROSS-SUBJECT-MANIFEST.tsv` (73 rows: Economy 38, History
28, Language 7; title status AUTHORISED_INVENTORY 27,
UNAPPROVED_LEGACY_VARIANT 12, PROPOSED 28, OBSERVED_OUTSIDE_INVENTORY 6),
`tests/census_run.py`, `qa-runs/2026-11-18-CROSS-SUBJECT-CENSUS-RAW.tsv`,
`qa-runs/2026-11-18-PACKET4-EXTENSION-RUN.tsv`,
`deliverables/E-CROSS-SUBJECT-CENSUS.md`,
`ledger/DEFECTS-PROPOSED.tsv`.

Census before the contract fix: Economy 86 findings (12 duplicate, 36
visual, 38 no review), History 48 (20 visual, 28 no review), Language 13
(6 visual, 7 no review). Total 147. Stop cap of 200 per layer not reached.
`UNSUPPORTED_CLAIM` zero because no production file carries `data-claim`
tokens yet (0 counted by direct scan).

### A addendum: twin contract correction (lead decision)
Decision accepted: adjacency is canonical, not containment. A twin is
valid if inside the same figure, or the immediately following sibling
after `</figure>` or `</svg>`. Anywhere else does not count; never a
file-wide search.

Implementation: `tests/coverage_check.py` detector rewritten to test
adjacency and record placement. Regression after the change: fixture suite
7 findings exit 1, adversarial 13 findings exit 1, both unchanged.

Outcome: History 26 of 26 svg paired (all SIBLING_AFTER_FIGURE); the 20
History findings withdrawn. Economy 0 of 121 and Language 0 of 10 and
Polity canonical 0 of 43 remain S1. Census total 147 to 127. `C-PROP-011`
closed as a contract clarification with an S3 placement note; the History
twin defect row downgraded accordingly. Written to
`deliverables/A-ADDENDUM-TWIN-CONTRACT.md` and
`ledger/LEDGER-DELTA-01.md`.

### B, P1: narrowed serving-layer scan and attribution
Files: `tests/serving_scan.py`,
`qa-runs/2026-11-18-POLITY-SERVING-SCAN.txt`,
`deliverables/F-POLITY-SERVING-LAYER-ATTRIBUTION.md`.

Serving set defined from inventory canonical names (44) plus index link
targets (40), union 55, of which 44 exist in the canonical layer. Do not
scan the recursive tree as if serving.

| Layer | Files | Scripts | Dash files | SVG | Twinned | No main | Broken |
|---|---:|---:|---:|---:|---:|---:|---:|
| canonical `polity/book/src` | 44 | 0 | 0 | 43 | 0 | 44 | 0 |
| `polity/book` recursive | 90 | 1 | 0 | 342 | 0 | 90 | 2 |
| older `polity/src` | 33 | 0 | 23 | 80 | 0 | 33 | 2 |
| `polity/` root top level | 35 | 35 | 7 | 572 | 0 | 0 | 68 |
| broad `polity/` recursive | 182 | 42 | 40 | 1026 | 0 | 140 | 73 |

Broken link classification in the broad layer: 68 PHANTOM (34 each to
`28-elite-document.html` and `29-mains-answer.html`, neither exists
anywhere; linked by the 34 root-generation files plus the index), 5
ARCHIVE (missing `notes.css`), 0 canonical-target-missing, 0 legacy-name
linked. Routed to engineering as a root and index generation defect, never
as a canonical defect.

Attribution: engineering for scripts, dashes, links; visual for twins,
landmarks, svg metadata, print CSS; content for claims, counts, inventory
contradictions.

### Report to lead
Second send message id
`message:mcp:ad02f274-7028-4e47-8333-71f7c85d7da9:thread-send:subarch-coverage-AB-report-20261118`,
delivery steered into recipient run `ordinal:27`.

---

## 2026-11-18, Cycle 5: closure of remaining assigned work

### Files created
1. `deliverables/C-RELEASE-GATE-CHECKLIST-TEMPLATE.md`. One page,
   `TEMPLATE_ONLY`, deliberately unapplied. Target lock block; five gate
   rows A1 to A5 each naming its blocking owner decision (D1, D2 History;
   D5 rights and quotation; D6 Display 01 family; D7 Polity count; D12
   canonical r4 line); K1 to K13 critical sweep; verdict vocabulary
   `HOLD`, `REVISE`, `EVIDENCED_PARTIAL`; preconditions before first use.
2. `deliverables/G-HUMAN-RUNNER-PACKET.md`. Packet 8,
   `PREPARED_NOT_ASSIGNED`. States the frozen pair hashes, the F2, F3, F6
   administration limit, the AT and keyboard task, the output contract
   under `qa-runs/BETA-*` and `qa-runs/AT-*`, and four prohibitions
   including no model substitute. A2 and A4 remain `NOT_RUN`.
3. `ledger/LEDGER-DELTA-01.md`. Records the twin contract correction
   against the readiness ledger, History downgraded from apparent defect to
   compliant, no column upgraded to pass.
4. `08-LANE-INDEX.md`. Entry point indexing every file in the lane.
5. `07-TASK-PACKETS.md` extended with the final packet table and the real
   reports-to-lead delivery record.

### Packet final statuses
1 `WAITING_SLOT` (model-assisted evidence exists). 2 `WAITING_SLOT`, then
superseded by the designer fix and rerun. 3 `DONE`. 4 `DONE` for Polity,
Economy, History, Language. 5 `WAITING_SLOT`, observation only. 6 `DONE`
as protocol, nothing administered. 7 `TEMPLATE_READY`, `NOT_RUN`. 8
`PREPARED_NOT_ASSIGNED`.

### Verification results
1. `ledger/DEFECTS-PROPOSED.tsv`: 19 rows (11 C-PROP with C-PROP-011
   closed, 8 P-PROP), each with severity, exact path, observed fact,
   evidence command, proposed owner lane, status `PROPOSED`. Not edited
   after the closure cycle, as instructed.
2. Lane scan at close: zero em dash and zero en dash, zero credential
   strings matching key prefixes, Python verified. 65 files before this log
   was added.
3. Shared register `F:\Code by Akshat\mppsc\work\factory\DEFECT-REGISTER.md`
   never edited.

### Final closure report to lead
Client request id `subarch-coverage-final-closure-20261118`. The platform
returned `delivery: steered` and reused the earlier message id
`message:mcp:ad02f274-7028-4e47-8333-71f7c85d7da9`, steering the text into
in-flight run `ordinal:27` instead of creating a separate message.
Recorded as observed, not as two deliveries.

---

## Handoff state

### Measured facts (do not restate as approval)
1. Rights `UNRESOLVED` on 97 of 97 readiness rows. Administered human
   learner probes 0. Bytes-bound reviews only for the pilot.
2. Twins under the adjacency contract: History 26 of 26 paired; Polity
   canonical 0 of 43; Economy 0 of 121; Language 0 of 10.
3. Broken links: canonical Polity layer 0; root generation 68 phantom; 2
   archive css; 2 mirror index.
4. Counts 29, 39, 42 unresolved and owner-owned under D7. No catalog
   ratified. Display 01 has four byte-different content states under D6.
5. History has 28 `PROPOSED` titles and a slot 17 numbering conflict.

### Standing NOT_RUN
Print CSS conformance; assistive technology runs; human learner probes;
claim extraction in production copy (no `data-claim` tokens exist);
root-generation deprecation plan.

### Open items for the lead
1. Merge or reject the 19 proposed rows and assign shared register IDs.
2. Decide the twin retrofit scope: 43 Polity canonical svg plus 131 Economy
   and Language svg.
3. Supply the D1, D2, D5, D6, D7, D12 decisions, after which the C
   template may be applied.
4. Name a human runner for A2 and A4, or accept that both stay `NOT_RUN`.

### Boundaries honored all cycles
No git operation of any kind. No chapter edits. Frozen r4 pair untouched.
Quarantined knowledge base untouched and never used in a numerator. No
canonical count or catalog chosen. No fabricated dispatch, agent, result,
or approval.

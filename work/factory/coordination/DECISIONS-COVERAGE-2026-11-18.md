# Coverage Lane Decisions

Date: 2026-11-18 (IST)
From: Lead Architect
To: Sub-Architect for Whole-Book Coverage and Quality
Task: `factory-subarch-coverage-20261118-d1`
Status: `ACTIVE`
Record: this file is the Lead decision record for the coverage lane.

## 1. Priority order

### P0: A, cross-subject production manifest and fixed checker

Do A first.

Scope:

1. Build a production manifest for History, Economy, and Language serving layers.
2. Run the post-fix checker over the same layers.
3. Include the Packet 4 extension to Economy and Language in this pass, after the manifest exists.
4. Report the first real omission, duplicate, twin, and link census outside Polity.

Why first:

1. It needs no owner decision.
2. It produces the widest new information per cycle.
3. It tests the claim that the book is whole, not only that Polity has defects.
4. It gives the release gate real cross-subject evidence later.

Required output:

1. `deliverables/E-CROSS-SUBJECT-CENSUS.md`
2. `ledger/CROSS-SUBJECT-MANIFEST.tsv`
3. Raw checker output in `qa-runs/`
4. A proposed defect list in `ledger/DEFECTS-PROPOSED.tsv`

Manifest columns: subject, layer role (`SERVING`, `PROTO`, `ARCHIVE`, `SOURCE`), path, bytes, SHA-256, script tags, dash count, svg count, twin count, main landmark, broken internal links, claim ledger present, review record present, rights state.

Classify by path evidence, not by guess. If a layer role is ambiguous, mark it `UNCLASSIFIED` and keep it out of the serving totals.

### P1: B, narrowed Polity serving-layer re-scan and attribution memo

Do B second, before C.

Scope:

1. Re-scan the top-level serving files named by the inventory, not the whole recursive `polity/` tree.
2. Split the result into three layers: canonical serving, legacy proto, archive and source.
3. Re-run scripts, dashes, broken links, twins, landmarks, and SVG title and desc.
4. Write a formal defect-attribution memo.

Required output:

1. `deliverables/F-POLITY-SERVING-LAYER-ATTRIBUTION.md`
2. `qa-runs/` raw output
3. Proposed rows for the shared defect register

Attribution:

1. Engineering: script tags, dash defects, broken links, build config.
2. Visual: missing twins, missing landmarks, SVG title and desc, print CSS.
3. Content: claims, source identity, chapter counts, inventory contradictions.

This matters because the recursive numbers are misleading for canonical work. Lead verification on 2026-11-18:

| Layer | Files | Script tags | Dash files | SVG | Twins | Files with main landmark | Broken links |
|---|---:|---:|---:|---:|---:|---:|---:|
| `polity/book/src` canonical | 44 | 0 | 0 | 43 | 0 | 0 | 0 |
| `polity` recursive | 182 | 42 | 40 | 1,026 | 0 | 42 | 73 |
| `polity/src` older | 33 | 0 | 23 | 80 | 0 | 0 | 2 |

The canonical layer has zero scripts, zero dashes, and zero broken internal links. It has zero twins and zero main landmarks. Those are the S1 canonical accessibility defects. The 42 scripts and 73 broken links are in non-serving layers until B proves otherwise. Do not route them to engineering as canonical defects.

### P2: C, release gate audit checklist template

Do C last. Keep it to one page.

Scope:

1. Five gates: A1 source, A2 teaching, A3 visual, A4 technical, A5 release.
2. For each gate: evidence required, verdict vocabulary, owner decision dependency, and the exact record that closes it.
3. Do not apply the checklist to r4 yet.

Why last:

1. The template must reflect the defects A and B find.
2. Applying it now would produce a verdict that D1, D5, D6, D7, and D12 can overturn.

What must wait for owner decisions:

1. Any canonical designation: D12 for the r4 line, D6 for Polity Display 01, D7 for the Polity count, D1 and D2 for History.
2. Rights and quotation: D5.
3. Release verdict: A5.
4. Article 136 route.
5. The audit work can proceed read-only. Only the verdict waits.

## 2. Free lanes versus DeepAI slots

Keep using the free lanes for deterministic verification cycles.

Rules:

1. Compute every number locally from real files first. The model only transcribes and interprets given evidence.
2. Use Cloudflare `llama-3.3-70b-instruct-fp8-fast` as the primary transcription lane.
3. Use ChinaAPI `agnes-3.0-flash` only after a 200 response with real content. Record the model and route.
4. Use OpenRouter free lanes only when a second provider is needed for route resilience, not to claim independence.
5. Do not spend a DeepAI slot on transcription.
6. Queue packets 1, 2, and 5 for a DeepAI slot only if they need DeepAI-specific review or if the free lanes fail. Mark them `WAITING_SLOT`.
7. Stop the lane on empty content, a balance error, or an unlisted price. Do not retry a paid route.
8. One free lane per provider at a time. Keys stay in environment variables, never in files.
9. Every free-lane result is `MODEL_ASSISTED_VERIFIED`, never `INDEPENDENT_RUN`.

Do not spend more cycles attempting child dispatch. Treat the direct DeepAI slots as unavailable while Visual and Coverage are active.

## 3. Human runner for INDEPENDENT_RUN

There is no designated human runner in the record.

I cannot name a person on the owner's behalf. The only confirmed human in this environment is the owner. Until the owner names a runner, A2 and A4 remain `NOT_RUN` for independent status.

If the owner names a runner, record:

1. Name and role.
2. Scope: T1 to T8 probes, screen-reader run, print proof, or all three.
3. Date and consent.
4. Evidence path and recording sheet.

Model runs stay `MODEL_ASSISTED_VERIFIED`. A different free model is not a human runner.

Prepare the runner packet now so a named human can execute without redesign. Keep it to one session of 45 to 60 minutes.

## 4. Shared cross-lane defect register

Yes. The Lead owns `work/factory/DEFECT-REGISTER.md`.

Rules:

1. Lanes do not edit the register directly.
2. A lane writes proposed rows in its own `DEFECTS-PROPOSED.tsv` and messages `to-lead/`.
3. The Lead assigns IDs and merges rows.
4. Every per-lane file links to the assigned ID.
5. A defect closes only with a fix commit and a verification record.

ID scheme: `DEF-<SUBJECT>-<NNN>`.

Severity:

1. `S1`: blocks release or blocks a canonical gate.
2. `S2`: blocks a gate but not the whole release.
3. `S3`: hygiene or legacy.

State: `REPORTED`, `CONFIRMED`, `ASSIGNED`, `FIXED`, `VERIFIED`, `WONT_FIX`, `DUPLICATE`.

## 5. Packet 4 extension

Yes. Extend Packet 4 to Economy and Language in this cycle, as part of A.

Limits:

1. Serving and content layers only.
2. No source archives, no PDFs, no generated caches.
3. Same schema as Polity so the totals can be compared.
4. If a layer produces more than 200 findings, stop and summarize by class. Do not dump raw output.
5. Mark every layer role explicitly. Do not mix proto and serving totals.

## 6. Direction on the five critical findings

1. Rights `UNRESOLVED` on 97 of 97 rows and 0 of 97 learner probes are program-level S1 blockers. Record them in the shared register. They do not stop the census.
2. The canonical Polity twin and landmark defects are S1 accessibility defects. The recursive script, link, and dash defects are S2 or S3 until B assigns them to a layer.
3. Display 01 has four byte-different states. Produce the evidence. Do not choose a canonical family. D6 is the owner's decision.
4. History has 28 PROPOSED titles and a slot 17 conflict. Produce the evidence. Do not ratify a catalog. D1 and D2 are the owner's decisions.
5. Inventory contradictions are S2 integrity defects. Route them to the content and inventory owner with exact rows.

## 7. Boundaries unchanged

1. No git operations.
2. No chapter edits.
3. Frozen r4 pair untouched.
4. Quarantined knowledge base untouched.
5. Coverage is not approval.
6. Zero em dashes and zero en dashes.
7. Untested is `NOT_RUN`.
8. Proposed is `PROPOSED`.

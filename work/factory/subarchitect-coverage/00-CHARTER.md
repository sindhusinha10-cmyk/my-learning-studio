# Charter: Whole-Book Coverage and Independent Quality

Date: 2026-11-18 (IST)
Producer: Sub-Architect for Whole-Book Coverage and Quality
Dispatch task: `factory-subarch-coverage-20261118-d1`
Model: `deepai/qwen-3.8-flash` (free route, inherited)
Workspace: `F:\Code by Akshat\mppsc deepai`

## 1. Mission

Design and start the whole-book coverage and independent quality workstream for
the MPPSC book factory. Make omission, duplication, contradiction, and
unverified structure visible across every volume, using only evidence from
actual files and committed records.

## 2. In scope

1. Coverage maps: syllabus to chapter to claim to visual to test to learner
   outcome (`02-COVERAGE-MODEL.md`).
2. The chapter readiness ledger built from actual files
   (`03-READINESS-LEDGER.md`, `ledger/READINESS-LEDGER-DATA.tsv`).
3. Quality scorecards and the critical-failure override rule
   (`04-QUALITY-SCORECARD.md`).
4. Whole-book test plan and the fixture-backed coverage checker
   (`05-BOOK-TEST-PLAN.md`, `tests/coverage_check.py`, `fixtures/`).
5. Critic and beta protocols (`06-CRITIC-AND-BETA.md`).
6. Task packets for coverage, QA, regression, feature, critic, beta, and
   release-gate roles (`07-TASK-PACKETS.md`).
7. The duplicate Polity surface audit and the 29, 39, and 42 count audit
   (`deliverables/B-POLITY-DUPLICATE-AND-COUNT-AUDIT.md`).

## 3. Out of scope (exclusions)

1. Chapter edits. This workstream never writes to `polity/`, `history/`,
   `economy/`, `language/`, `subjects/`, or `book/CHAPTER-INVENTORY-01.tsv`
   chapter content.
2. The frozen r4 pair at `work/topics/history-1858/content/`. Read-only,
   forever, from this lane.
3. The quarantined Polity knowledge base
   (`subjects/polity/00-source-vault/knowledge_vectors.sqlite`). It may be
   counted and cited as a quarantine subject. No row may feed a coverage pass.
4. Git. No commit, push, branch switch, merge, or reset. The Lead
   coordinates all commits.
5. Release approval. This lane produces coverage verdicts and gate inputs.
   Coverage is not approval and never labels a chapter `APPROVED`,
   `RELEASE_CANDIDATE`, or `RELEASED`.
6. Visual and teaching design. Owned by Sub-Architect Visual and Teaching
   (`work/factory/subarchitect-visual/`, peer thread observed active on
   2026-11-18). This lane checks whether visuals and twins exist and are
   counted, not whether they are well designed.
7. Chapter content authoring and source acquisition. Owned by Sub-Architect
   Content and Research (`work/factory/subarchitect-content/`).

## 4. Independence rules

1. A producer cannot accept its own work. This sub-architect designs the
   tests; the fixture runs recorded here are labeled as run by the designer
   and require an independent re-run by a lead before any status upgrade.
2. A tester may not fix the defect it finds. Findings route to the owning
   lane; this lane records them unchanged.
3. A reviewer may not rewrite the artifact reviewed.
4. Critic and beta results are observations, not approvals, and are invalid
   without a recorded protocol (`06-CRITIC-AND-BETA.md`).
5. Reviews bind to bytes. A coverage statement about a file must name the
   path and, where it matters, the observed byte size or hash prefix at the
   time of observation.
6. No invented dispatch, agent, result, or approval. Every task ID in this
   folder is the literal ID returned by the delegate tool, or the packet is
   marked `UNSENT`.

## 5. Status vocabulary (fixed)

| Token | Meaning |
|---|---|
| `NOT_RUN` | Check exists but has not been administered |
| `PROPOSED` | Title or plan exists with no authorised catalog |
| `DISPUTED` | Two or more live records contradict |
| `BLOCKED` | A named external condition must clear first |
| `PARTIAL` | Some required items have evidence |
| `UNRESOLVED` | Rights or owner decision absent |
| `NO_CLAIM` / `UNVERIFIED_PLACEHOLDER` | KB quarantine vocabulary, borrowed unchanged |

Never use `PASS` for an unadministered check. Never convert `PROPOSED` to
`AUTHORISED` in this lane; only an owner decision record does that.

## 6. What counts as coverage

A chapter surface is `COVERED` for a duty only when all of these are true:

1. The surface is named in an authorised inventory row or is explicitly
   marked `PROPOSED`.
2. Every learner-facing claim traces to a claim ledger row whose status is
   in the verified allowlist.
3. Every visual has an adjacent `sr-only visual-twin` and the twin carries
   the same qualifiers and source IDs.
4. Every internal link resolves to a file that exists.
5. A review record exists that names this exact file (and, for frozen
   artifacts, the exact SHA-256).
6. Rights state is recorded, even when `UNRESOLVED`.
7. No duplicate surface teaches the same duty with different bytes unless
   the owner has chosen the canonical family.

Anything less is `PARTIAL`, `DISPUTED`, `BLOCKED`, or `NOT_RUN`, whichever
is honest. Coverage percentages are computed only over rows whose duty set
is defined; undefined denominators are reported as `NOT_RUN`, not as 0 percent.

## 7. Hard rules adopted from factory law

1. Zero em dash (U+2014) and zero en dash (U+2013) in every generated file.
   Verified with Python, not grep (`tools/nodash.py` pattern).
2. No hallucinated page math. A citation needs an opened physical page.
3. Static, print-first, no client JavaScript for teaching content.
4. Canonical sources only; no coaching handles.
5. Free models only; record the model in every task.
6. Preserve gaps. An unsupported row stays visibly unsupported.

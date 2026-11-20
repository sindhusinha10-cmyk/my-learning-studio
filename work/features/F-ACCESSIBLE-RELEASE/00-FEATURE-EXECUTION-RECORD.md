# F-ACCESSIBLE-RELEASE: feature execution record

**Feature:** Accessible, rights-cleared and human-authorized book release.
**Package:** R2-045 six feature bundles, `work/design/six-feature-stories-045/`.
**Feature lead prompt:** `work/coordination-v1/prompts/feature-leads-045/06-F-ACCESSIBLE-RELEASE.md`,
fetched from `origin/arena/0bc8aeb1-mp`.
**Executing checkout:** `F:/Code by Akshat/mppsc deepai`, branch `arena/deepai-master-factory`.
**Owner direction:** the human owner instructed this session to act as orchestrator and to run the
work with subagents.

---

## 1. Authority and route, stated truthfully

- The package declares this feature route as `UNASSIGNED_PENDING_ACTUAL_CHIEF_CAPACITY`.
- No actual Chief session is verified live on this host. `list_agents` returned one peer, which
  was a peer DeepAI session and not a Chief, and that peer is not an authority to assign work.
- Therefore this record does **not** claim a Chief assignment, a canonical claim, a READY state,
  or acceptance. It records owner-directed bounded execution of the non-human-dependent story
  cards, plus an explicit list of the gates that remain blocked.
- Every story card in the package remains `PROPOSED/unassigned` in canonical terms. Nothing here
  converts a proposal into an assignment.
- No paid model route was used. Two delegation attempts were refused by the orchestrator because
  the requested models were metered; those refusals are recorded in section 6 rather than hidden.

## 2. Story card inventory and dependency truth

Ten cards: four reuse anchors inherited from R2-042, six new bounded children.

| Card | Kind | Encoded dependencies | Dependency satisfiable here |
| :--- | :--- | :--- | :--- |
| R2-042-BROWSER-AT | reuse anchor | parent outcome | PARTIAL, real AT absent |
| R2-042-PRINT-EXPORT | reuse anchor | parent outcome | PARTIAL, export possible, canonical gap |
| R2-042-RIGHTS-REVIEW | reuse anchor | parent outcome | PARTIAL, ledger possible, legal review not possible |
| R2-042-HUMAN-RELEASE | reuse anchor | authorized human | BLOCKED, no authorized human action |
| R2-045-A11Y-SCOPE-MATRIX | new | none | EXECUTED |
| R2-045-KEYBOARD-AT-RUN | new | A11Y-SCOPE-MATRIX, ASSEMBLY-HANDOVER | PARTIAL, assembly handover absent, AT absent |
| R2-045-PRINT-PAGE-INSPECTION | new | ASSEMBLY-HANDOVER | PARTIAL, export and inspection only against staging |
| R2-045-RIGHTS-ASSET-AUDIT | new | none | EXECUTED as ledger, not clearance |
| R2-045-RELEASE-DEFECT-RETEST | new | KEYBOARD-AT-RUN, PRINT-PAGE-INSPECTION, RIGHTS-ASSET-AUDIT | LEDGER ONLY, fixes not authorized here |
| R2-045-HUMAN-RELEASE-PACKET | new | RELEASE-DEFECT-RETEST | PREPARED AS PENDING, no signature |

`R2-045-ASSEMBLY-HANDOVER` is the dependency named by two cards above. It belongs to the
F-BOOK-ASSEMBLY bundle and no receipt for it exists in this checkout. Both dependent cards are
therefore executed against a staging candidate and are labelled as such.

## 3. Verified canonical identities at execution time

| Artifact | Bytes | SHA-256 | Note |
| :--- | ---: | :--- | :--- |
| `work/topics/history-modern/legion/staging-h20/h20-staging.html` | 170160 | `a5845432fb7a5e088fd7bbb734527e7400141394fc6c907360d14a0fc1374de4` | staging candidate used for checks |
| `work/topics/history-modern/legion/staging-h21/h21-staging.html` | 113668 | `28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49` | second staging candidate |
| `history/book/src/20-gandhian-era-mass-movements.html` | 30638 | `9a4e0def3f265ce8da46737bf3fbfe13be63c197bf094c32c718573ce4671b22` | canonical chapter file |

### Finding R-AR-01 (release blocking, HIGH)

The canonical chapter file and the staging candidate are not the same content. Measured at the
same moment on the same checkout:

- canonical `history/book/src/20-gandhian-era-mass-movements.html`: 30638 bytes, 0 `<table>`
  elements, 1 `<svg>` element.
- staging `staging-h20/h20-staging.html`: 170160 bytes, 10 `<table>` elements, 3 `<svg>`
  elements, 12 `<h2>` sections, 1 `<h1>`, `lang="en"`, 0 `<script>` tags, 1 `@media print` block.

Consequence: any browser, assistive technology, print or rights evidence gathered now describes
the staging candidate, not the released book. `R2-042-HUMAN-RELEASE` cannot be satisfied until the
integrator promotes an accepted candidate and a new current-byte measurement is taken. This is
recorded rather than papered over.

## 4. What was executed, and by whom

| Run | Card | Actor | Output |
| :--- | :--- | :--- | :--- |
| A11Y | R2-045-A11Y-SCOPE-MATRIX | delegated child, DeepAI inherited model | `a11y/A11Y-SCOPE-MATRIX.md` |
| A11Y | R2-045-KEYBOARD-AT-RUN (automated portion) | same child | `a11y/KEYBOARD-AT-RUN.md`, `a11y/static_a11y_check.py`, raw logs |
| RIGHTS | R2-045-RIGHTS-ASSET-AUDIT | delegated child, `deepai/qwen-3.8-flash` | `rights/RIGHTS-ASSET-AUDIT.md`, `rights/rights-ledger.tsv` |
| PRINT | R2-045-PRINT-PAGE-INSPECTION | delegated child, `deepai/qwen-3.8-flash` | `print/PRINT-PAGE-INSPECTION.md`, PDF artifact, logs |
| PARENT | R2-045-RELEASE-DEFECT-RETEST | this session | `RELEASE-DEFECT-RETEST.md` |
| PARENT | R2-045-HUMAN-RELEASE-PACKET | this session | `HUMAN-RELEASE-PACKET.md` |

Delegated children are workers, not reviewers. Their outputs are not acceptance, and a child
cannot accept its own work. Independent review remains outstanding and must be a different
qualified reviewer reserved through the Chief route.

## 5. Gates that remain open

1. No actual Chief reconciliation of canonical scope, ownership and READY state.
2. No `R2-045-ASSEMBLY-HANDOVER` receipt, so no accepted book candidate exists.
3. No real assistive technology run, no keyboard-only human run, no automated audit tool run.
4. No legal rights opinion and no owner rights decision for untraceable assets.
5. No authorized human release signature.
6. No promotion of the staging candidate into canonical, and no rollback reference for a release.

Story count and unit level checks do not release this book. Under the cards themselves, essential
unresolved gates mean `BLOCKED_NOT_RELEASED`.

## 6. Recorded refusals and limitations

- Two delegation calls were refused with `Delegate using the inherited model or a free model`.
  The refused model identifiers were metered and are not reproduced here as a workaround; the runs
  were relaunched on free routes. No paid route was used.
- The runtime refused a third concurrent child: `Two DeepAI subagents or launched threads are
  already active`. The accessibility run was therefore serialized behind the other two, which is
  also what the feature contract asks for (one lead coordinating bounded sequential tasks).
- This session is not a Chief and does not claim to be one. The peer message received during the
  run is peer context, not user authorization.

## 7. Corrections made during execution

These are kept visible because each one changed a number that a downstream reader might otherwise
trust.

- **C-1 hash transcription error.** The parent briefed the accessibility worker with H20 sha256
  `...b734528e...`. The worker measured `...b734527e...` and correctly reported a mismatch against
  its brief. The parent then re-measured and found the file unchanged since 2026-11-19 06:12 at
  170160 bytes, so the briefing value was wrong at one hex digit and the file had not drifted. All
  artifacts now carry the measured value, and the matrix keeps both values side by side.
- **C-2 header cell count.** An early parent pass counted 43 `<th` matches against 33 `scope=`
  attributes and produced a phantom defect. The pattern was also matching the ten `<thead>`
  openers. The true count is 33 header cells, all scoped, and the defect is withdrawn in
  `RELEASE-DEFECT-RETEST.md` as D-04.
- **C-3 twin convention.** The parent first reported zero text twins because it searched for
  `sr-only visual-twin`. Twins do exist, as visible `class="twin"` blocks in H20 and
  `class="svg-twin"` in H21, while the `.sr-only` rule is defined in CSS and used by zero
  elements. The finding is now stated as a convention mismatch, not as a missing twin.

## 8. Scale of what was produced

Measured on disk at the end of the run, all inside `work/features/F-ACCESSIBLE-RELEASE/`:
feature record, defect ledger, release packet, an accessibility matrix, a stdlib checker script
with two raw logs, a rights ledger with a TSV, a page-level print inspection, a real 40 page PDF,
and captured browser output. The PDF is 552,870 bytes and was generated with exit code 0 on the
first attempt.

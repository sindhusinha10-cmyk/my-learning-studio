# H22 checkpoint

Chapter: H22 Peasant, Tribal and Trade Union Movements.
Lane: DeepAI Legion, Stream B.
Branch: `arena/deepai-master-factory`.
Checkpoint date: 2026-11-20.
Pre-checkpoint HEAD: `41230272861de9dda3acdce0627bded85fef0433`.

## State

- `STAGED` not reached. No H22 chapter artifact exists.
- `IN_PROGRESS`: source intake and ledger.
- Charter committed at `46f36231`.
- E1 research landed and preserved by commit `41230272`.
- E2 in-repo audit landed by the commit that carries this checkpoint.

## Artifacts and hashes

| Artifact | SHA256 |
|---|---|
| `P0-CHARTER.md` | `68c34484a12a27a0a781a7c578c3d9697a84586f1bf81bbb4a32e90082836f06` |
| `H22-CLAIM-COVERAGE.tsv` | `ebc37bc3106020842f6bddfa2892953d868fefa186940362071022a89b83c14e` |
| `dossiers/E1-PEASANT-TRIBAL-LABOUR.md` | `dbf2c2e0bd2a5d96cc6fe94a03fa2395e43eeae653e688c531a6577d0f2c9233` |
| `dossiers/E1-CLAIM-TABLE.tsv` | `f43b8388f1cddb339c4fc38068d731cb60ded75774deb11efc48cc1106b9d57a` |
| `dossiers/E2-MP-AND-SOURCE-CHECK.md` | `835c5e130d18bbaf8bc67907858e88baa7fce98b99ebb233e72e2ef7c43c6cd1` |
| `dossiers/E2-PDF-TERM-AUDIT.json` | `fe3acc61893cd35f92fe1c2041265b75bc9c66afb001d1288fdd1e778a86129b` |

E1 claim table: 159 lines.
Ledger: header row only, no claims yet.

## Actual tests and checks

- PyMuPDF 1.27.2.3 text audit of 12 MP GK PDFs: 1,369 pages, 1,012 with text, 3 image-only PDFs covering 353 pages, 4 single pages without text. Machine record in `E2-PDF-TERM-AUDIT.json`.
- No H22 build harness run because no chapter artifact exists.
- No T1 to T6 run.
- No independent review run.

## Decisions recorded

1. Do not OCR the 353 image-only pages before ledger freeze unless a specific claim depends on them.
2. Treat F12 test-series pages and F05 current affairs pages as nomination evidence, not HIGH confidence history.
3. Do not re-teach the 1930 forest satyagrahas. Canonical H22 heading 5 currently does, and the blueprint must convert it to a cross-reference to H20.
4. Do not overwrite canonical `history/book/src/22-peasant-tribal-trade-union.html` (28,312 bytes). Replacement remains an integrator decision.

## Blockers

- No searchable canonical external history text in this checkout. Page-level locators for Spectrum, Grover, Basu and similar authorities are NOT verified here.
- No different independent reviewer is reserved.
- No live Chief or Researcher2 session is verified.
- App-owned delegation pool remains capped at two active DeepAI subagents; alternate providers are unauthenticated or unfunded.

## Next bounded action

Reconcile the 159 E1 claim rows against the E2 audit. Mark each row `IN_REPO_SUPPORTED`, `EXTERNAL_ONLY` or `LEAD`, then write the H22 claim ledger. Stop before blueprint authoring until the ledger disposition exists and a different reviewer or Chief decision is named.

Resume cursor: `work/topics/history-modern/legion/staging-h22/dossiers/E1-CLAIM-TABLE.tsv` row 2, reconciled against `dossiers/E2-MP-AND-SOURCE-CHECK.md` section 4.

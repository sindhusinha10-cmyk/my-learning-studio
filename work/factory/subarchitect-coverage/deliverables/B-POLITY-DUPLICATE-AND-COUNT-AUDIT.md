# Deliverable B: Duplicate Polity Chapter Surfaces and the 29, 39, 42 Count Audit

Date: 2026-11-18 (IST)
Task: `factory-subarch-coverage-20261118-d1`
Mode: read-only observation of the working tree on 2026-11-18. No canonical
count chosen. No file family declared canonical. That is owner decision 2
and 7 in the master transfer, section 17.

## 1. Duplicate surfaces observed for Display 01 (Historical Background, 1600 to 1947)

Inventory row `INV-POL-01` names three files. The working tree carries more.

### Family A: the inventory-named family

| File (in `polity/book/src/`) | Bytes | SHA-256 first 16 hex |
|---|---:|---|
| `01a-trading-company.html` | 26,036 | `2b1e29c53ed0dda0` |
| `01b-company-rule.html` | 267,533 | `9e0d0c90dd9b9209` |
| `01c-crown-and-transfer.html` | 499,063 | `9ca54a00c63bd5fe` |

### Family B: the second family, same Display 01 duty, different bytes and names

| File (in `polity/book/src/`) | Bytes | SHA-256 first 16 hex |
|---|---:|---|
| `01a-historical-background.html` | 123,607 | `852cfdde2619ea6e` |
| `01b-crown-rule.html` | 273,295 | `f6dda6fe3ffe94b6` |

### Family C: further variants at the outer layers (`polity/` root and `polity/src/`), byte-different from both A and B

| File | Bytes | SHA-256 first 16 hex | Relation |
|---|---:|---|---|
| `polity/01-historical-background.html` (also present at `polity/src/`) | 399,917 | `5c7b5d32d226` | Same title stem as B's `01a-historical-background.html`, different bytes, different name |
| `polity/01b-crown-rule.html` | 855,642 | `cf99c60faed6` | Same filename as B's, 3.1 times the bytes |

### Mirror layer D: whole-directory duplication

All 44 files in `polity/book/src/` have byte-identical copies directly in
`polity/book/` (verified pairwise on 2026-11-18: 44 same, 0 different, 0
missing). That layer also adds `index.html` and `read.html`. Any served
path could resolve to two layers at once.

### Consequences recorded

1. Display 01 has at least four byte-different content states across three
   directory layers and two file families.
2. `01a-trading-company.html` at 26,036 bytes is materially thinner than
   any `01a-historical-background.html` variant; a reader routed to the
   wrong file gets a different lesson.
3. History-Polity boundary overlap: `01c-crown-and-transfer.html` and
   `01b-crown-rule.html` both teach the 1858 settlement that the pilot
   (`history-1858`) owns. Three surfaces teach one duty (blueprint conflict
   4). Boundary is an owner decision, recorded not resolved.
4. Coordination note: Sub-Architect Content has opened a Display 01
   identity memo (`work/factory/subarchitect-content/06-POLITY-DISPLAY-01-IDENTITY-MEMO.md`,
   on disk 2026-11-18). This audit is independent evidence for it, not a
   duplicate of it, and it chooses nothing.

## 2. The count conflict: 29, 39, and 42

All three counts have live documentary support. None is chosen.

### 29 (as "chapters", and a related 29 as inventory rows)

1. `polity/MASTER-PLAN.md`: 29 chapters, roughly 88,000 words, Laxmikanth
   spine.
2. `polity/README.md`: "29 chapters in six modules".
3. `polity/PLAN-v2.md` decision option: split Fundamental Rights into three
   chapters, "making the course 29 chapters".
4. `architecture/rag claude for webapp.md` line 3783: "Polity: 29 chapters".
5. Distinct governance sense: `book/CHAPTER-INVENTORY-01.tsv` carries 28
   Display rows plus 1 appendix row = 29 inventory rows. This is an
   inventory count, not the MASTER-PLAN chapter count. The two 29s must not
   be conflated in any later record.

### 39

1. `subjects/polity/00-source-vault/cross-book-coverage-matrix.md`:
   "coverage depth evaluation across all 39 chapters" (quarantined store
   context; the store itself holds 41 distinct chapter IDs, a fourth number,
   which under the quarantine rule is only a discovery-index artifact).
2. `work/next-phase/arena/peer-review-kilo.md` and `findings.md` (F-18):
   `CHAPTERS_CATALOG` holds 39 chapters, `01A` then `02` to `39`, with
   `01B` and `01C` absent although dossiers exist; before repair, alias
   blocks fabricated empty chapters.
3. `book/audit/SHARED-TASK-REGISTER-F3417D95-01.md` (V10): "39 chapters
   none empty, 42 topics, 178 subtopics". The 42 here is a topic count,
   not a chapter count. This is a live confusion source for the chapter
   number itself.
4. `work/factory/BLUEPRINT-RECONCILED-FIRST-THREE-2026-11-18.md` conflict 5
   records yet another generation: 28 Displays, 34 chapters, and 39
   chapters across different blueprint records.

### 42

1. `polity/prompts/MASTER-ALL-AI-POLITY-FACT-AUDIT-PROMPT-01.md`: "Verify
   all 42 chapters pass with 0 findings (Exit 0)".
2. `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`: a 42-row chapter
   manifest is demanded before any comprehensive audit is claimed; no such
   manifest was provided.
3. `polity/research/02-forensic-audit-scope-mp-nuances-visuals.md`: direct
   observation that repository inventories (24 files in `polity/book/src/`
   at that inspection; 35 at `polity/` root; 34 in `polity/src/`) do not
   establish 42 completed files. The "42 chapters produced by Implementor
   1" claim is unverifiable from the repository. On 2026-11-18 this lane
   observed 44 HTML files in `polity/book/src/`, 33 in `polity/src/`, and
   35 at the `polity/` root including non-chapter pages (index, figures,
   scenes). None of these equals a 42-chapter manifest.

## 3. What this audit does NOT do

1. It does not pick 29, 39, or 42, and it does not treat "the files on
   disk" as the answer; disk states include duplicates, mirrors, redirects,
   and non-chapter pages.
2. It does not repair or delete any surface.
3. It does not re-audit the quarantined KB; its 41 IDs are recorded only as
   evidence that a fourth count is circulating.

## 4. Gate placed on the owner decision

Until the owner chooses a count and family, the coverage model treats every
Polity coverage denominator as `DISPUTED`, reports per-file observations
only, and forbids any record that says "full Polity coverage". The next
gate for this deliverable is: owner decision, then a canonical-family
reconciliation run (packet 1) at named bytes.

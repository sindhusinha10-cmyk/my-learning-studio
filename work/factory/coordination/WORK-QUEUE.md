# Work Queue

Updated: 2026-11-18 15:25 IST
Rule: claim one task in `CLAIMS.log` before starting. Read the task packet named in the row. Do not start a task whose dependency is open.

Slot values:

- `NO_SLOT`: reading, writing, hashing, and analysis in this session.
- `SLOT`: needs a DeepAI child or a launched thread.
- `OWNER`: needs an owner decision before any work.

## P0: unblocks source and release gates

| ID | Task | Output | Slot | Dependency | Claim |
|---|---|---|---|---|---|
| R2-01 | Open provenance-bearing Government of India Act 1858 and Royal Proclamation; record edition, page images, hash, and locator. Resolve Section 41 financial concurrence and Governor-General in Council composition. | `work/factory/researcher-2/R2-01-1858-PRIMARY-SOURCES.md` plus source register patches | `NO_SLOT` | D4 authorisation | `OPEN` |
| R2-02 | Produce rights evidence for Grover 2018, Spectrum/Ahir 2017, Banerjee-Dube 2014, NCERT, and the Polity PDFs. State quote policy and raw export policy. | `R2-02-RIGHTS-MATRIX.md` | `NO_SLOT` | D5 owner decision | `OPEN` |
| R2-03 | Find a provenance-bearing official Constitution page or official law report for Article 136. Assess `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` for promotion or continued hold. | `R2-03-ARTICLE-136-SOURCE.md` | `NO_SLOT` | none | `OPEN` |

## P1: unblocks chapter production

| ID | Task | Output | Slot | Dependency | Claim |
|---|---|---|---|---|---|
| R2-04 | Build the H17 source pack. Open Grover, Spectrum, and NCERT pages. Record claim-level locators with physical page and printed page pairs. No fallback pages. | `R2-04-H17-SOURCE-PACK.md` | `NO_SLOT` | D1 catalog | `OPEN` |
| R2-05 | Verify the H16 page-selection plan against opened pages and hashed sources. | `R2-05-H16-PAGE-VERIFICATION.md` | `NO_SLOT` | D1 catalog | `OPEN` |
| R2-06 | Run the second independent identity measurement on Polity Display 01: five files, hashes, diffs, canonical recommendation. | `R2-06-POLITY-DISPLAY-01-IDENTITY.md` | `NO_SLOT` | D6 | `OPEN` |
| R2-07 | Reconcile the 28-module History architecture with `book/CHAPTER-INVENTORY-01.tsv`. Present evidence and options, not a decision. | `R2-07-HISTORY-CATALOG-EVIDENCE.md` | `NO_SLOT` | none | `OPEN` |
| R2-08 | Collect evidence for the Polity count conflict of 29, 39, and 42. Name each source and what it counts. | `R2-08-POLITY-COUNT-EVIDENCE.md` | `NO_SLOT` | none | `OPEN` |
| R2-09 | Extract every Constituent Assembly Debate quotation used by Polity Displays 02 and 03 into a `PENDING_CAD` register with exact locators. | `R2-09-CAD-QUOTATION-REGISTER.md` | `NO_SLOT` | none | `OPEN` |

## P2: integrity and scale

| ID | Task | Output | Slot | Dependency | Claim |
|---|---|---|---|---|---|
| R2-10 | Confirm the quarantine of the Polity vector store and write the rebuild specification: hashes, editions, PDF and printed page pairs, rights, review state, embedding identity. | `R2-10-KB-REBUILD-SPEC.md` | `NO_SLOT` | none | `OPEN` |
| R2-11 | Catalogue Economy rows E-01 to E-32 with exact citations, or mark each row `NOT_CATALOGUED`. | `R2-11-ECONOMY-ROW-CATALOG.md` | `NO_SLOT` | none | `OPEN` |
| R2-12 | Audit every evidence pack for calculated pages and unresolvable locators. Record each defect and the exact replacement rule. | `R2-12-PAGE-LOCATOR-AUDIT.md` | `NO_SLOT` | none | `OPEN` |

## Free GUI lane tasks

These run in Antigravity and do not consume a DeepAI slot. Prompts are in `prompts/`. See `LANE-REGISTER.md` for the admission and auto-approve rules.

| ID | Task | Output | Slot | Dependency | Claim |
|---|---|---|---|---|---|
| LANE-KILO-01 | Static teaching surface audit: script, print CSS, SVG twin, script tag, alt text, anchor, dash checks | `work/factory/lanes/kilo/LANE-KILO-01.md` | `GUI` | `AGENTS.md` read | `OPEN` |
| LANE-CLINE-01 | Citation and locator audit: calculated pages, out-of-range `[C:]` and `[E:]`, missing source identity | `work/factory/lanes/cline/LANE-CLINE-01.md` | `GUI` | none | `OPEN` |
| LANE-ICLINE-01 | Copy integrity scan: em dash, en dash, smart quotes, mojibake, non-ASCII | `work/factory/lanes/icline/LANE-ICLINE-01.md` | `GUI` | none | `OPEN` |
| LANE-ANTIGRAVITY-01 | D6 decision memo on the five Polity Display 01 files, read-only | `work/factory/lanes/antigravity/LANE-ANTIGRAVITY-01.md` | `GUI` | none | `OPEN` |
| LANE-ARENA-01 | First arena.ai task, to be defined when the link and model are shared | `work/factory/lanes/arena/` | `GUI` | owner link | `PLANNED` |

A GUI lane task is not assigned to Researcher 2. Any participant with an idle Antigravity window may claim it. One lane, one task. Do not run Kilo and Cline on the same task.

## Later, not open for claim yet

| ID | Task | Why parked |
|---|---|---|
| R2-13 | Learner probe administration | Needs a human operator and A2 protocol |
| R2-14 | Screen-reader run | Needs a human operator and A4 protocol |
| R2-15 | Release candidate packaging | Needs D5, A1, A3, and owner approval |

## Claim format

Append one line to `CLAIMS.log`. The first line for a task wins.

```text
2026-11-18T09:45Z | R2-03 | researcher-2 | CLAIMED
2026-11-18T10:30Z | R2-03 | researcher-2 | DONE | work/factory/researcher-2/R2-03-ARTICLE-136-SOURCE.md
```

Do not edit another participant's claim line. Do not claim two tasks at once. If a task is blocked, release it with `BLOCKED` and the exact missing artifact.

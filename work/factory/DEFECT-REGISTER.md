# Shared Defect Register

Owner: Lead Architect
Date: 2026-11-18 (IST)
Status: `ACTIVE`
Source lanes: Coverage, Visual, Content, Engineering, Researcher 2

This is the single cross-lane defect register. Per-lane files link to the IDs here. A row is not an approval and not a fix. A row closes only with a fix commit and a verification record.

## 1. Rules

1. Only the Lead edits this file.
2. A lane writes proposed rows in its own `DEFECTS-PROPOSED.tsv` and messages `to-lead/`.
3. The Lead assigns the ID and merges the row.
4. Do not list a defect without a path and a command or file that shows it.
5. Do not duplicate a row. Mark the new one `DUPLICATE` and point to the original.
6. Do not mark `FIXED` without a commit. Do not mark `VERIFIED` without a rerun.
7. A legacy or archive layer defect stays `S3` even when the same class is `S1` on a canonical page.

## 2. Severity

| Value | Meaning |
|---|---|
| `S1` | Blocks release or blocks a canonical gate |
| `S2` | Blocks a gate but not the whole release |
| `S3` | Hygiene or legacy |

## 3. State

| Value | Meaning |
|---|---|
| `REPORTED` | A lane reported it, Lead has not confirmed it |
| `CONFIRMED` | Lead reproduced it |
| `ASSIGNED` | An owner lane has it |
| `FIXED` | A fix commit exists |
| `VERIFIED` | A rerun shows the fix |
| `WONT_FIX` | Owner decision records why |
| `DUPLICATE` | Same as an earlier ID |

## 4. Register

| ID | Sev | Class | Subject and layer | Observed | Evidence | Owner lane | State |
|---|---|---|---|---|---|---|---|
| `DEF-POL-001` | S1 | `ACCESSIBILITY_TWIN` | Polity canonical `polity/book/src` | 44 files, 43 SVG, 0 `<div class="sr-only visual-twin">` | Lead scan 2026-11-18, `polity/book/src/*.html` | Visual | `CONFIRMED` |
| `DEF-POL-002` | S1 | `LANDMARK` | Polity canonical `polity/book/src` | 0 of 44 files contain `<main>` | Lead scan 2026-11-18 | Visual | `CONFIRMED` |
| `DEF-POL-003` | S2 | `SVG_METADATA` | Polity canonical `polity/book/src` | 37 of 43 SVG lack `title` and `desc` | Packet 4 TSV, `qa-runs/2026-11-18-PACKET4-FEATURE-RUN.tsv` | Visual | `REPORTED` |
| `DEF-POL-004` | S2 | `SCRIPT_TAG` | Polity mixed `polity/` recursive | 42 script tags at the broad layer, 0 in canonical `polity/book/src` | Packet 4 TSV | Engineering after layer attribution | `REPORTED` |
| `DEF-POL-005` | S2 | `BROKEN_LINK` | Polity mixed `polity/` recursive | 73 broken internal links at the broad layer, 0 in canonical `polity/book/src` | Packet 4 TSV | Engineering after layer attribution | `REPORTED` |
| `DEF-POL-006` | S3 | `DASH` | Polity mixed and older layers | 40 dash-bearing files at the broad layer, 23 in `polity/src`, 0 in canonical `polity/book/src` | Packet 4 TSV | Content and Engineering after layer attribution | `REPORTED` |
| `DEF-HIS-001` | S2 | `CATALOG_CONFLICT` | History catalog | 28 titles `PROPOSED`; file slot 17 conflicts with H17 and H20 numbering | Coverage status report and ledger | Content, owner D1 and D2 | `REPORTED` |
| `DEF-PRG-001` | S1 | `RIGHTS` | Program, 97 ledger rows | Rights `UNRESOLVED` on 97 of 97 rows | `subarchitect-coverage/ledger/READINESS-LEDGER-DATA.tsv` | Owner D5 | `REPORTED` |
| `DEF-PRG-002` | S1 | `LEARNER_PROBE` | Program, 97 ledger rows | Administered learner probes 0 of 97 | same ledger | Owner, human runner | `REPORTED` |
| `DEF-INV-001` | S2 | `INVENTORY_CONFLICT` | Inventory and disk | `INV-HIS-VOL`, several `PLANNED` Economy rows, and `INV-ENG-REST` contradict the files on disk | Coverage status report and ledger | Content and inventory owner | `REPORTED` |
| `DEF-ENG-001` | S1 | `VALIDATOR` | Engineering validator | A calculated page is not rejected (`GAP-ENG-01`) | Engineering report, `subarchitect-engineering/` | Engineering | `REPORTED` |
| `DEF-ENG-002` | S2 | `VALIDATOR` | Engineering validator | r1, r2, r3, and r4 pass identically (`GAP-ENG-02`) | Engineering report, `subarchitect-engineering/` | Engineering | `REPORTED` |
| `DEF-ECO-001` | S1 | `ACCESSIBILITY_TWIN` | Economy `economy/book/src` | 38 files, 121 SVG, 0 paired twins under containment and adjacency | `subarchitect-coverage/deliverables/E-CROSS-SUBJECT-CENSUS.md` section 3 | Visual | `REPORTED` |
| `DEF-LAN-001` | S1 | `ACCESSIBILITY_TWIN` | Language `language/english/book/src` | 7 files, 10 SVG, 0 paired twins under containment and adjacency | same, section 3 | Visual | `REPORTED` |
| `DEF-ECO-002` | S2 | `DUPLICATE_CHAPTER` | Economy `economy/book/src` | 12 duplicate numeric prefix families: one inventory-approved file plus one unapproved legacy variant per Display number | same, section 5; raw census TSV | Content | `REPORTED` |
| `DEF-PRG-003` | S2 | `NO_REVIEW` | History, Economy, Language, 73 of 73 files | No bytes-bound review record names any chapter in these layers at current files | same, section 5 | Lead and Content | `REPORTED` |
| `DEF-HIS-002` | S2 | `NUMBERING` | History `history/book/src` | File slot 17 conflicts with proposed H17 expansion versus H20 Revolt | `ledger/READINESS-LEDGER-DATA.tsv` row `OBS-HIS-17` | Content, owner D1 and D2 | `REPORTED` |
| `DEF-ECO-003` | S3 | `SVG_METADATA` | Economy `economy/book/src` | 38 of 121 SVG lack `title`, 39 lack `desc`, viewBox present on all | `qa-runs/2026-11-18-PACKET4-EXTENSION-RUN.tsv` | Visual | `REPORTED` |
| `DEF-LAN-002` | S3 | `SVG_METADATA` | Language `language/english/book/src` | 2 of 10 SVG lack `title` and `desc` | same | Visual | `REPORTED` |
| `DEF-PRG-004` | S3 | `LANDMARK` | Economy, History, Language | 0 of 38 Economy, 0 of 28 History, and 2 of 7 Language files contain `<main>` | same | Visual | `REPORTED` |
| `DEF-LAN-003` | S3 | `INVENTORY_CONFLICT` | Language layer | 6 files observed outside inventory, numbers 02 to 05 absent, `INV-ENG-REST` says `NOT_STARTED` | `ledger/CROSS-SUBJECT-MANIFEST.tsv` rows with `row_source` `OBS` | Content | `REPORTED` |
| `DEF-ECO-004` | S3 | `INVENTORY_GENERATED` | Economy inventory rows F00, 27, 28, BACK | Inventory names generated surfaces with no reader files; manifest omits them so `MISSING_CHAPTER` cannot fire | `book/CHAPTER-INVENTORY-01.tsv` rows `INV-ECO-00`, 27, 28, BACK | Content | `REPORTED` |

## 5. Notes on the canonical Polity numbers

Lead verification on 2026-11-18:

| Layer | Files | Script tags | Dash files | SVG | Twins | Files with main landmark | Broken links |
|---|---:|---:|---:|---:|---:|---:|---:|
| `polity/book/src` canonical | 44 | 0 | 0 | 43 | 0 | 0 | 0 |
| `polity` recursive | 182 | 42 | 40 | 1,026 | 0 | 42 | 73 |
| `polity/src` older | 33 | 0 | 23 | 80 | 0 | 0 | 2 |

The canonical layer is clean on scripts, dashes, and internal links. It is not clean on twins, landmarks, or SVG metadata. The 42 script tags and 73 broken links belong to non-serving layers until `DEF-POL-004` and `DEF-POL-005` are assigned after the narrowed Polity scan.

Do not send engineering to fix the recursive layer before the layer split. It would create churn in legacy files that may not ship.

## 6. Twin contract decision, 2026-11-18

The master document, section 2.8, rule 2, says the twin is "adjacent to every SVG visual". That wording is the canonical contract. A twin is valid when either condition holds:

1. It is inside the same `<figure>` that contains the SVG.
2. It is the immediately following sibling element after the closing `</figure>` or `</svg>` that contains the SVG.

A twin anywhere else in the file does not count.

Effect on the cross-subject census:

1. History passes adjacency at 26 of 26 SVG. The 20 earlier `VISUAL_WITHOUT_TWIN` findings are withdrawn as placement-form deviations, not twin absence.
2. Economy fails both readings at 121 of 121 SVG. `DEF-ECO-001` remains S1.
3. Language fails both readings at 10 of 10 SVG. `DEF-LAN-001` remains S1.
4. Coverage proposal `C-PROP-011` is closed as a contract clarification, not a defect.

The coverage checker must accept both valid placements and record which one was used. It must not weaken to a file-wide string search.

## 7. Proposed row format

```text
ID | Sev | Class | Subject and layer | Observed | Evidence | Owner lane | State
```

Example:

```text
DEF-POL-009 | S2 | MISSING_CHAPTER | Polity canonical | Inventory names 03-preamble.html, file absent | ls polity/book/src, inventory row INV-POL-03 | Content | REPORTED
```

The Lead assigns IDs in order. Lanes may propose an ID with `TBD`.

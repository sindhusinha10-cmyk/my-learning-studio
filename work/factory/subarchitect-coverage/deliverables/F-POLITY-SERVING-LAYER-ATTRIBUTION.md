# Deliverable F: Polity Serving-Layer Split and Defect Attribution (B, P1)

Date: 2026-11-18 (IST)
Task: `factory-subarch-coverage-20261118-d1`
Raw scan: `qa-runs/2026-11-18-POLITY-SERVING-SCAN.txt`. Twin counts use
the canonical ADJACENCY contract (addendum A). Link counts resolve inside
each stated layer; the broad layer additionally lists every broken link
with source file and missing target.

## 1. Serving set definition (no catalog invented)

1. Inventory canonical names (`INV-POL` surfaces): 44 file names.
2. Index-linked targets from `polity/index.html`, `polity/book/index.html`,
   `polity/book/read.html`: 40 names.
3. Union: 55 names. Of these, 44 exist in the canonical layer; the
   remainder are index links to files that exist nowhere (see section 3),
   plus back-matter names that exist only under archive directories.
4. The recursive `polity/` tree is NOT treated as serving. Legacy, proto,
   work, research, speckit, audit, prompts, and archive subdirectories are
   separated by classification, not deleted or judged.

## 2. Layer table (all values measured, per-layer link resolution)

| Layer | Files | Scripts | Dash files | SVG | Twinned (adjacency) | Unpaired | Missing title/desc | Files without main | Broken links |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| canonical `polity/book/src` | 44 | 0 | 0 | 43 | 0 | 43 | 37/37 | 44 | 0 |
| `polity/book` recursive | 90 | 1 | 0 | 342 | 0 | 342 | 330/330 | 90 | 2 |
| older `polity/src` | 33 | 0 | 23 | 80 | 0 | 80 | 80/80 | 33 | 2 |
| `polity/` root, top level only | 35 | 35 | 7 | 572 | 0 | 572 | 572/572 | 0 | 68 |
| broad `polity/` recursive | 182 | 42 | 40 | 1026 | 0 | 1026 | 1014/1014 | 140 | 73 |

Lead verification anchors matched: canonical 44/0/0/0/43/0/0 as stated;
broad 42/40/73 as stated. Two facts refine the picture: the canonical
layer fails twins at 43 of 43 SVG and every canonical file lacks the
main landmark; and the root top-level files (35) all HAVE a main
landmark, which is one signature that the root layer is a different,
older generation, not a mirror.

## 3. Broken link classification (broad layer, 73 rows, full list in the raw scan)

| Class | Count | Detail |
|---|---:|---|
| PHANTOM_INDEX_TARGET | 68 | 34 links to `28-elite-document.html` plus 34 links to `29-mains-answer.html`; neither file exists anywhere on disk; the linkers are the 34 top-level root generation files. These two pages are also referenced by `polity/index.html`, so the phantom targets are part of the advertised book but have no bytes. |
| ARCHIVE_ORIGIN | 5 | archived and superseded chapter files link a missing `notes.css`; archive surface, not serving |
| Canonical missing in this layer | 0 | no serving-layer link points at a canonical name that is absent there |
| Legacy name still linked | 0 | none observed |

Interpretation for attribution: the phantom pair belongs to the older
root generation plus its index. Routing it to engineering is correct
(build and link hygiene), but it must be labeled as the root/index layer
defect, never as a canonical `polity/book/src` defect. The two
`polity/book` breaks (`index.html -> 03-preamble.html`,
`index.html -> 04-mains-answer.html`) are index-generation mismatches in
the mirror layer, also engineering, severity below phantom.

## 4. Attribution (per lead lanes)

1. ENGINEERING: root-generation scripts (35 files, 35 tags) and 7 dash
   files; broad-layer dash total 40 including 23 in `polity/src`; phantom
   index targets 68 with source list; `polity/book` index links 2;
   `polity/src` links 2; archive css links 5 (informational); 1 script
   tag inside `polity/book` recursive. Do NOT route the broad recursive
   totals to engineering as canonical defects; route the per-source rows.
2. VISUAL: twins 0 of 43 canonical SVG and 0 of every other layer under
   the adjacency contract (S1, canonical); svg title/desc gaps 37 of 43
   canonical; main landmark absent in all 44 canonical files (S1 set,
   matching the pilot A4 structural note); print CSS check not yet run
   (NOT_RUN).
3. CONTENT: counts 29/39/42 remain owner-open; Display 01 multi-family
   remains; inventory names 4 back-matter files under `polity/book/back`
   that exist only elsewhere or nowhere; index advertises two pages that
   have no bytes (with engineering as build owner).

## 5. What is NOT_RUN in this deliverable

1. Print CSS and page-break conformance on any layer: NOT_RUN.
2. Screen reader or AT anything: NOT_RUN (no runner designated).
3. Claim extraction on Polity copy: NOT_RUN (no data-claim tokens exist;
   UNSUPPORTED_CLAIM counts are contract-vacuous until tokens are added).
4. Root-generation dating and deprecation plan: not attempted.

Coverage is not approval. Proposed rows: `ledger/DEFECTS-PROPOSED.tsv`
P-PROP-001 to P-PROP-008.

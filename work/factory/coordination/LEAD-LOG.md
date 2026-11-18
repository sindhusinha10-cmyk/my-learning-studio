# Lead Architect Log

Owner: Lead Architect
Started: 2026-11-18 (IST)
Rule: append only. One entry per working block. No em dashes, no en dashes.
Purpose: survive context loss. Every entry must let a new reader reconstruct
what was done, what was verified, what changed, and what is still open.

## 2026-11-18 15:48 IST: Coverage lane closeout received and checked

### Input received

Coverage lane `factory-subarch-coverage-20261118-d1` reported all assigned
work closed:

1. A plus addendum: readiness ledger and twin contract correction.
2. B: Polity serving-layer attribution memo and raw scan.
3. C: one-page release gate checklist, `TEMPLATE_ONLY`, deliberately not
   applied to r4.
4. D: coverage checker and fixtures.
5. E: cross-subject census and manifest.
6. F: Polity serving-layer attribution.
7. G: human runner packet, packet 8, `PREPARED_NOT_ASSIGNED`.
8. `08-LANE-INDEX.md` as the lane entry point.
9. `ledger/DEFECTS-PROPOSED.tsv` with 19 rows: 11 C-PROP and 8 P-PROP.
10. `ledger/LEDGER-DELTA-01.md` records the twin contract correction.
11. 65 files in the lane, zero em or en dashes, zero credential strings.

The lane states: no git, no chapter edits, frozen 1858 pair untouched,
knowledge base untouched, no canonical count chosen, no child dispatch
consumed, shared register never edited.

### Lead verification of the layer facts

The lane measured `polity/book/src` as the canonical layer. The Lead checked
the served layers directly on 2026-11-18:

| Layer | Files | Files with `<main>` | SVG tags | Visual twins |
|---|---:|---:|---:|---:|
| `polity/*.html` top-level notes pages | 35 | 35 | 572 | 0 |
| `polity/book/*.html` built book pages | 46 | 1 | 299 | 0 |
| `polity/book/src/*.html` source fragments | 44 | 0 | 43 | 0 |

Correction: the 44 `polity/book/src` files are source fragments, not served
documents. The top-level notes pages are wrapped by `tools/build_polity.py`
and all 35 carry `<main>`. The built book pages are separate documents and
45 of 46 lacked `<main>` before the fix below. The 572 and 299 SVG counts
include shell icons and repeated figures; they are not teaching-figure
counts. The teaching-figure count remains 43 Polity source SVG.

### Lead fix applied in the working tree

`polity/book/read.html`, the single-file reader, had no main landmark.
Changed one opening tag and its matching close:

- `<div class="rbody">` became `<main class="rbody">`.
- `</div></div><div class="rhint">` became `</main></div><div class="rhint">`.

`tools/reader.py` line 158 was changed in the same way so a regeneration
does not undo the fix. Diff is exactly 2 lines in `read.html`. File remains
2,789,385 bytes with CRLF preserved. Zero em dashes and zero en dashes.
State: `FIXED_PENDING_VERIFICATION`. It is not `VERIFIED`: no browser, print,
or assistive-technology rerun has been done.

### New evidence beyond the lane raw scan

`polity/book/index.html` links to `03-preamble.html` and
`04-mains-answer.html`; neither target exists in `polity/book/`. These two
mirror-index links were not in the raw scan. Broad broken-link count is
therefore at least 75, not 73. The 73 scanned links split as 68 phantom
root-generation links and 5 archive `notes.css` links.

### Merge decision for the 19 proposed rows

No new defect IDs are needed. Every open proposal maps to an existing row.
The mapping is recorded in `DEFECT-REGISTER.md` section 6. `C-PROP-011` is a
contract clarification, not a defect: adjacency is the canonical twin
contract, and History passes 26 of 26 SVG.

`P-PROP-002` is re-scoped. The defect is not in the 44 source fragments,
because the build shell supplies `<main>` on the top-level notes pages. The
defect is real in the built book layer: 45 of 46 `polity/book/*.html` pages
lack `<main>`. `read.html` is now fixed pending verification.

### Decisions made

1. Twin retrofit scope is the source-fragment layer: 43 Polity, 121 Economy,
   10 Language teaching SVG. Not 572 or 299, which include shell icons and
   repeats.
2. The twin retrofit must use each figure's own caption or data. No invented
   description. Adjacency contract applies: containment or immediate
   following sibling.
3. C stays `TEMPLATE_ONLY`. It is not applied to r4 and cannot approve.
4. G stays `PREPARED_NOT_ASSIGNED`. No human runner is named, so A2 and A4
   remain `NOT_RUN`.
5. A post-B Polity canonical fold-in is approved as read-only work. It may
   fold the 44-file results into the shared ledger, but it may not choose a
   canonical count. Counts 29, 39, 42 remain owner-owned under D7.

### Open owner decisions

D1, D2, D5, D6, D7, D12 remain open. A named human runner is still missing.
Rights are `UNRESOLVED` on 97 of 97 rows. Administered learner probes are 0.

### Reproduction commands

```
python - <<'PY'
import glob, re
for label, pattern in (
    ('polity_top', 'polity/*.html'),
    ('polity_book', 'polity/book/*.html'),
    ('polity_src', 'polity/book/src/*.html'),
):
    files = sorted(glob.glob(pattern))
    main = sum(bool(re.search(r'<main[\s>]', open(f, encoding='utf-8').read(), re.I)) for f in files)
    svg = sum(len(re.findall(r'<svg[\s>]', open(f, encoding='utf-8').read(), re.I)) for f in files)
    twin = sum(open(f, encoding='utf-8').read().count('sr-only visual-twin') for f in files)
    print(label, len(files), main, svg, twin)
PY
```

## 2026-11-18 15:52 IST: Lane artifacts preserved in the Lead clone

Copied the full coverage lane tree from `F:\Code by Akshat\mppsc deepai` to
`F:\Code by Akshat\mppsc` with the same relative paths. Excluded only
`__pycache__`. This preserves C, G, the lane index, the task packets, the
readiness ledger, the tests, the fixtures, and every QA run.

Lane file count before copy: 65. Lane size: 257 KB. No file exceeds 5 MB.
Next: merge the proposed rows into `DEFECT-REGISTER.md`, then commit.

## 2026-11-18 15:56 IST: Register merge complete (19 rows mapped, 0 new IDs)

Added section 6 to `work/factory/DEFECT-REGISTER.md` with the full mapping
from the 19 proposed rows to assigned IDs. Updated the affected rows:

1. `DEF-POL-001` now records 43 teaching SVG and warns that 572 top-level
   and 299 book SVG include shell icons and repeats.
2. `DEF-POL-002` re-scoped from source fragments to built book pages: 45 of
   46 lack `<main>`, `read.html` fixed pending verification.
3. `DEF-POL-004` and `DEF-POL-006` now record the root layer split: 35 root
   script tags and 7 root dash files, plus older-layer totals.
4. `DEF-POL-005` now records 68 phantom root links, 5 archive links, and 2
   Lead-found mirror-index links, so at least 75 broad broken links.
5. `DEF-ECO-001`, `DEF-LAN-001`, `DEF-HIS-002`, `DEF-PRG-003`,
   `DEF-ECO-002`, `DEF-ECO-003`, `DEF-ECO-004`, `DEF-LAN-002`,
   `DEF-LAN-003`, and `DEF-PRG-004` cite the lane evidence and keep their
   existing states. No row was upgraded.
6. `C-PROP-011` is recorded as `CONTRACT-CLARIFICATION`, not a defect. The
   History twin findings are withdrawn; History passes 26 of 26 under
   adjacency.

No row moved to `FIXED` or `VERIFIED` except the `read.html` landmark fix,
which is `FIXED_PENDING_VERIFICATION`.

## 2026-11-18 16:00 IST: Subagent logging instruction

The user requires every lane to keep a chronological markdown log so work
survives context loss. The coverage lane was asked to append
`work/factory/subarchitect-coverage/LANE-LOG.md` with its full chronology.
The Lead keeps this file as the authoritative cross-lane chronology.

## 2026-11-18 16:04 IST: Commit boundary

Commit intended: coverage lane preservation, register merge, Lead log, and
the `read.html` plus `tools/reader.py` landmark fix. All content checked for
zero em dashes and zero en dashes before commit. The commit is small and
folder-scoped except for the two landmark files, which are named explicitly.

## 2026-11-18 16:08 IST: Pre-commit verification

1. Preserved 64 files from the coverage lane after excluding one
   `__pycache__` file. C, G, the index, the task packets, the readiness
   ledger, the tests, the fixtures, and the QA runs are now in the Lead
   clone.
2. Scanned 68 changed or copied files for U+2014 and U+2013: zero hits.
3. Credential scan: no token values. The only `sk-` substrings are `disk-`
   in prose and `sk-or` as a provider prefix search, not a secret.
4. `polity/book/read.html` diff is 2 changed lines: one opening tag and one
   closing tag. File size stays 2,789,385 bytes with CRLF preserved.
5. `tools/reader.py` has the same one-line generator change.
6. `DEFECT-REGISTER.md` now has section 8 mapping all 19 proposals. No new
   IDs, no upgraded states.
7. The coverage lane was asked to write its own `LANE-LOG.md`. It is running
   that logging turn now. Its output will be copied in a later commit.

Next: commit this closeout, then copy the lane log when it lands, then run
the read-only Polity canonical fold-in with the corrected adjacency checker.

## 2026-11-18 16:12 IST: Closeout committed and pushed

Commit `f7e4637` on branch `arena/deepai-master-factory`:

1. 63 files changed, 3,153 insertions, 83 deletions.
2. Preserved 64 coverage lane files and the Lead log.
3. Merged all 19 proposed rows into `DEFECT-REGISTER.md` section 8.
4. Added the `read.html` and `tools/reader.py` main landmark fix.
5. Pushed as a fast-forward from `a35467b` to `f7e4637`.
6. No force push. No history rewrite. Remote branch now at `f7e4637`.

Standing security note: the remote URL still embeds a personal access
token. The owner must rotate it. No token value is written in any file.

Next: copy the coverage lane `LANE-LOG.md` when its logging turn finishes,
then run the read-only Polity canonical fold-in with the corrected
adjacency checker. The fold-in may not choose a canonical count.



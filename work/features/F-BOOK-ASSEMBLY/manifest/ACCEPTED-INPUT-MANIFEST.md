# R2-045-ACCEPTED-INPUT-MANIFEST

Feature: F-BOOK-ASSEMBLY (cross-chapter integration and reproducible book assembly).
Repository root: `F:/Code by Akshat/mppsc deepai`
Branch at run time: `arena/deepai-master-factory` (uncommitted working tree, other agents' changes present; nothing was committed, pushed, or modified outside this output directory).
Output directory: `work/features/F-BOOK-ASSEMBLY/manifest/`

## 1. Exact command run, exit code, row count

Command (run from repo root, Git Bash, system Python 3, stdlib only):

```
python work/features/F-BOOK-ASSEMBLY/manifest/build_input_manifest.py
```

Exit code: `0`
stdout of the run:

```
rows=78 tsv=F:\Code by Akshat\mppsc deepai\work\features\F-BOOK-ASSEMBLY\manifest\INPUT-MANIFEST.tsv json=F:\Code by Akshat\mppsc deepai\work\features\F-BOOK-ASSEMBLY\manifest\INPUT-MANIFEST.json
```

Row count: **78 HTML files inventoried** (plus header row in the TSV).

Script artifacts:
- `build_input_manifest.py` (8642 bytes, sha256 `5f288daec27a3ce2b011f07bcf37152f6aec4f969b68e71ae29fc4304ef995f9`)
- `INPUT-MANIFEST.tsv` (17174 bytes, sha256 `f426ca008fe0ea0aca06c0d7bc1d961563b358307ecae4f43b57ff048a37806e`)
- `INPUT-MANIFEST.json` (53932 bytes, sha256 `ad4427371a7ded9b82b78f1ef6134bb54f4d5918a0a777398c89ff6ade2c23df`)

Per-file fields recorded: relative path, surface group, bytes, sha256, title text (43 of 78 rows have no `<title>` element; all 43 are in `polity/book/`), `lang` attribute of the `<html>` element (34 rows `lang="en"`, 44 rows have no lang attribute), counts of h1/h2/h3/table/svg/figure/figcaption/script start tags, external `src` reference count, stylesheet `link rel=stylesheet` count, body text character count after stripping tags and whitespace, and the acceptance column.

Traversal rules actually enforced by the script: symlinks not followed (`find` confirmed zero symlinks under the three surfaces), directories named `.git` and `node_modules` skipped, staging pattern limited to `staging-*/*.html` at the top level of each staging directory (subdirectories such as `build/`, `drafts/`, `figures/`, `kilo/`, `tests/` inside staging dirs were NOT walked; they are candidates, not inventoried inputs).

## 2. Summary table (surface group, file count, total bytes)

| Surface group | Files | Total bytes |
|---|---:|---:|
| history/book/src | 29 | 909,008 |
| polity/book | 46 | 5,944,330 |
| staging-h20 (work/topics/history-modern/legion/staging-h20) | 2 | 235,187 |
| staging-h21 (work/topics/history-modern/legion/staging-h21) | 1 | 113,668 |
| staging-h22 (work/topics/history-modern/legion/staging-h22, exists, zero top-level HTML) | 0 | 0 |
| **Total** | **78** | **7,202,193** |

Notes on membership:
- `staging-h20` contains two top-level HTML files: `h20-staging.html` (170,160 bytes) and `s1-gandhi-foundation.html` (65,027 bytes). The latter carries no history chapter number key and therefore has no duplicate/divergence pairing below; it is inventoried but unpaired.
- `history/book/src` also contains 6 `.py` generator scripts (`assemble_chapter.py`, `generate_manuscript.py`, `parts_end.py`, `parts_s1_s2.py`, `parts_s3_s4.py`, `parts_s5_s6.py`). They are build-source, not HTML inputs, and are excluded from the 78 rows by the `.html` filter.

## 3. Duplicate and divergence section

Chapter-number keys were extracted from filenames (`NN-slug.html` in `history/book/src` vs `hNN-staging.html` in staging). Intersection of chapter keys between `history/book/src` and the staging directories: **{20, 21}**. Both pairs are DIVERGENT. The complete list:

### Chapter 20: DIVERGENT

| Side | Path | Bytes | sha256 |
|---|---|---:|---|
| history/book/src | `history/book/src/20-gandhian-era-mass-movements.html` | 30,638 | `9a4e0def3f265ce8da46737bf3fbfe13be63c197bf094c32c718573ce4671b22` |
| staging | `work/topics/history-modern/legion/staging-h20/h20-staging.html` | 170,160 | `a5845432fb7a5e088fd7bbb734527e7400141394fc6c907360d14a0fc1374de4` |

The known example from the card is **confirmed exactly**: 30,638 bytes vs 170,160 bytes, hashes differ.

### Chapter 21: DIVERGENT

| Side | Path | Bytes | sha256 |
|---|---|---:|---|
| history/book/src | `history/book/src/21-revolutionary-movements.html` | 28,760 | `19b89a85a37c2d27a6a47bfcbca13b3aa924736a55157fc1f3720eb72cb9f558` |
| staging | `work/topics/history-modern/legion/staging-h21/h21-staging.html` | 113,668 | `28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49` |

### Chapter 22: no pair found (correcting a plausible expectation)

`staging-h22` exists but contains **no top-level `.html` file**, so chapter 22 has no staging row. The only chapter-22 input is `history/book/src/22-peasant-tribal-trade-union.html` (in the manifest, unpaired).

### Near-duplicate variants inside one surface (same chapter key, different bytes)

`history/book/src` alone carries two variants of chapter 16 with different hashes:

| Path | Bytes | sha256 |
|---|---:|---|
| `history/book/src/16-advent-europeans-expansion.html` | 56,420 | `0326a32c03c0fde0de902646220e86d33907a9963b789fba90f9bb8c8447c1e0` |
| `history/book/src/16-advent-europeans-expansion-v2.html` | 131,540 | `1b761b4f8c0d34bf29d3332b1cddc02d033a1452aa76bb5d23523b597f3b5c7d` |

### Exact byte-level duplicates across all 78 rows

Hash-collision check over all 78 sha256 values: **0 duplicate sets** (every inventoried file is byte-unique).

## 4. Acceptance column

The `acceptance` column in `INPUT-MANIFEST.tsv` and `INPUT-MANIFEST.json` is set to **PENDING for all 78 rows**.

Explicit statement: **this session has no authority to accept any input.** Nothing in this manifest is accepted, ready, approved, or released. Acceptance decisions belong to the integrator and the Chief. This document records identity (path, bytes, sha256) and structure only, so that a later reader can tell exactly which bytes are in scope and which are only candidates.

## 5. NOT_RUN

- No PDF or EPUB targets inspected or produced.
- No build tool executed (no `assemble_chapter.py`, `generate_manuscript.py`, npm, pandas, or any third-party dependency was run; the manifest script is stdlib-only).
- No rights or provenance decision made on any file.
- No content-quality, correctness, or attribution audit performed on the HTML bodies.
- No duplicate-resolution decision made between chapter 20/21 history-vs-staging pairs or the chapter 16 v1/v2 variants.
- Staging subdirectories (`build/`, `drafts/`, `figures/`, `kilo/`, `tests/`, `dossiers/`) and all non-HTML assets (images, SVG source plates, PDFs in `polity/resource/`) were not inventoried.
- No network access, no installs, no credentials used.
- No git operations: no branch switch, no commit, no push, no stash, no checkout of any file.
- `polity/book/index.html` and `polity/book/read.html` were inventoried as inputs but no decision was made on whether they belong in the assembled book at all.

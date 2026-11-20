# F-BOOK-ASSEMBLY: feature execution record

**Feature:** Cross-chapter integration and reproducible book assembly.
**Package:** `work/design/six-feature-stories-045/` at `origin/arena/0bc8aeb1-mp`.
**Lead prompt:** `work/coordination-v1/prompts/feature-leads-045/05-F-BOOK-ASSEMBLY.md`.
**Why this feature:** F-ACCESSIBLE-RELEASE cannot finish without `R2-045-ASSEMBLY-HANDOVER`, which
this feature owns. Releasing the book requires assembling it first.
**Executing checkout:** `F:/Code by Akshat/mppsc deepai`, branch `arena/deepai-master-factory`.
**Owner direction:** continue the orchestrated subagent run across multiple user stories.

## 1. Route truth

Route is `UNASSIGNED_PENDING_ACTUAL_CHIEF_CAPACITY`. No live Chief session is verified, no pool claim
was taken, and no ownership over any chapter was asserted. This is owner-directed bounded evidence
work on cards that need no human signature, plus an explicit list of what stays blocked.

## 2. The ten cards and their real dependency chain

Two reuse anchors plus eight new children. Reading the card records rather than assuming:

```
R2-042-CROSS-CHAPTER      (reuse, PROPOSED)
R2-042-BOOK-ASSEMBLY      (reuse, PROPOSED)

R2-045-ACCEPTED-INPUT-MANIFEST   deps: none
   -> R2-045-CHRONOLOGY-LINKS     deps: MANIFEST
   -> R2-045-TERMS-PREREQ-INDEX   deps: MANIFEST
   -> R2-045-TOC-SEARCH-LINKS     deps: MANIFEST
        -> R2-045-REPRODUCIBLE-BUILD   deps: TOC-SEARCH-LINKS
             -> R2-045-VERSION-ROLLBACK     deps: REPRODUCIBLE-BUILD
             -> R2-045-BOOK-RENDER-REVIEW   deps: CHRONOLOGY, TERMS, REPRODUCIBLE-BUILD
                  -> R2-045-ASSEMBLY-HANDOVER  deps: BOOK-RENDER-REVIEW, VERSION-ROLLBACK
```

### Finding A-01 (high value for the release lane)

`R2-045-ASSEMBLY-HANDOVER` is not merely missing from this checkout. It sits four dependency levels
deep: handover needs render review plus rollback, render review and rollback need a reproducible
build, the build needs TOC and search links, and that needs the accepted input manifest. So the two
F-ACCESSIBLE-RELEASE cards that name the handover as their dependency were never executable. This
record replaces "receipt missing" with the actual reason.

## 3. Parent-side measurement of the input space

Measured directly on this checkout with `ls`, `wc`, and `git`:

| Surface | Files | Note |
| :--- | ---: | :--- |
| `history/book/src/*.html` | 29 | chapter numbers 01 to 28 |
| `polity/book/*.html` | 46 | separate polity book, numbering 01a to 29e plus index and read |

Distinct chapter numbers in the history book: exactly 28.
Files: 29. The difference is chapter 16, which exists in two versions:

| File | Bytes |
| :--- | ---: |
| `history/book/src/16-advent-europeans-expansion.html` | 56420 |
| `history/book/src/16-advent-europeans-expansion-v2.html` | 131540 |

### Finding A-02

The card's positive acceptance requires "All 28 chapter slots accounted accepted/pending/blocked
honestly" and its negative acceptance forbids "silent H16v2 or old039 hash selection". The 28 slot
count is confirmed, and the H16 legacy versus v2 decision is a real, live fork in the input space:
the two variants differ by 75,120 bytes. Any assembly that picks one silently violates the card.
No selection was made here, because selection is the integrator's and owner's decision.

## 3b. Parent verification of the worker results

Every number below was re measured by this session, not accepted from a worker report.

| Claim | Parent check | Verdict |
| :--- | :--- | :--- |
| Manifest has 78 rows, all PENDING | row count on the TSV | confirmed |
| Ch20 pair diverges | 30638 vs 170160 bytes, different hashes | confirmed |
| Ch21 pair diverges | 28760 vs 113668 bytes | confirmed |
| Two build generations match | `sha256sum` on the run 2 and run 3 manifests returns one hash `ae4f6bea...` for both | confirmed |
| Script copy is unmodified | copy and `tools/build_book.py` share `c5f2d343...163839` | confirmed |
| Distribution drift is real | `history/book/17-great-revolt-1857.html` is 70167 bytes `bfbe9f6f...` while its source is 54211 bytes `8fdbbe04...` | confirmed |
| Build output equals source bytes | built polity chapter and built history chapter 20 hash equal their own sources | confirmed |

## 3c. Findings the parent added on top of the worker reports

### Finding A-03: the existing builder is a synchroniser, not an assembler

`tools/build_book.py` copies each volume's `book/src/*.html` to its `book/` directory with gates for
zero dashes and no scripts. The parent check that settles this: a built polity chapter and a built
history chapter hash equal to their own source files, byte for byte. Repeatability is therefore
trivial, because the operation is a copy. What the card actually asks for, assembling selected
revisions into one navigable book with a provenance manifest, does not exist in this repository.
Reproducible build must not be read as book assembly exists.

### Finding A-04: the builder would ship the thin chapter and silently drop the reviewed candidate

The built `history` chapter 20 is the canonical 30638 byte file, not the 170160 byte staging
candidate that every accessibility and print finding describes. The card forbids silently including
unaccepted staging content. Here the inverse happens: the build silently excludes the reviewed
candidate. Either way the shipped chapter and the reviewed chapter are not the same artifact, which
is D-01 in the release ledger, now confirmed at the build layer.

### Finding A-05: distribution tree is out of sync with source, in a committed state

Three history distribution files differ from source, two of them the H16 variants, and the economy
and english volumes have 38 and 7 source files with zero distribution files. The drift is committed,
not pending, so a reader opening the distribution gets a different book than a reader opening the
sources.

### Finding A-06: rollback references exist for 72 of 75 files

Rollback inventory covers 75 chapter files. Three Madhya Pradesh state chapters (25, 27, 28) have a
single commit each, so there is no previous revision to roll back to. No rollback was executed, and
a recorded commit is not a tested rollback.

## 4. Workers and cards

| Card | Actor | Output | Status |
| :--- | :--- | :--- | :--- |
| R2-045-ACCEPTED-INPUT-MANIFEST | delegated child, `deepai/qwen-3.8-flash` | `manifest/ACCEPTED-INPUT-MANIFEST.md`, `INPUT-MANIFEST.tsv`, `INPUT-MANIFEST.json` | executed, acceptance column left PENDING |
| R2-045-REPRODUCIBLE-BUILD | delegated child, `deepai/qwen-3.8-flash` | `build/REPRODUCIBLE-BUILD.md` | executed as a capability probe, card is dependency blocked |
| R2-045-VERSION-ROLLBACK | same child | `build/VERSION-ROLLBACK.md` | inventory only, no rollback executed |
| R2-045-CHRONOLOGY-LINKS | not started | | blocked behind MANIFEST acceptance |
| R2-045-TERMS-PREREQ-INDEX | not started | | blocked behind MANIFEST acceptance |
| R2-045-TOC-SEARCH-LINKS | not started | | blocked behind MANIFEST acceptance |
| R2-045-BOOK-RENDER-REVIEW | not started | | blocked, needs three upstream cards |
| R2-045-ASSEMBLY-HANDOVER | not started | | blocked, four levels deep |

The build and rollback cards were run as probes knowing their dependency status, because the useful
question now is whether the repository can build or roll back at all. Their output is labelled as a
capability probe, not as card completion.

## 5. What remains blocked, and on whom

1. Accepted input identity, including the H16 decision, belongs to the integrator and owner.
2. Chronology, terms and TOC cards need an accepted manifest first.
3. Reproducible build needs TOC and search links, and needs a real build entrypoint if one exists.
4. Render review and handover need the build to exist and repeat.
5. Independent reviewer for every card is unreserved. Producer output is not acceptance.
6. No Chief reconciliation of scope or ownership has happened.

Completion of this feature means an independently accepted, reproducible, reviewed book candidate.
Nothing here is close to that claim, and the record says so plainly.

## 6. Scope control applied by the parent

The build worker copied four `book/src` trees and four generated trees into its sandbox to run the
builder without touching canonical paths, which grew the output directory to 6.0 MB. The parent
removed those eight copied trees after verification, because they duplicated repository files and
their evidence value lives in the hash manifests and run logs, which are retained. The removal is
recorded inside `build/REPRODUCIBLE-BUILD.md` next to the reproduction instructions, so a reviewer
is not misled about what is still on disk. The output directory now holds 89 KB of reports, logs and
manifests.

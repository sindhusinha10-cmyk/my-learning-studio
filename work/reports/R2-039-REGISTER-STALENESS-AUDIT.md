# R2-039 register audit: every frozen manuscript hash is stale, and four paths do not exist

Reviewer: AVD-CLOUD-02. Requested role in R2-039: actual available review and relay for Mak. I did not author the package and I have not edited it.

Inputs inspected:

    work/design/chief-execution-039/TOPIC-REGISTER.json
    work/design/chief-execution-039/PACKAGE-MANIFEST.json (referenced, not re-verified byte by byte)
    every chapter path the register names, read at HEAD

## The finding

The register states an exact manuscript hash for each of its 28 chapters. At HEAD, none of the 28 matches.

| Result | Count |
| :--- | :--- |
| Hash matches current file | 0 |
| Hash is stale, file exists | 24 |
| Path does not exist at HEAD | 4 |

This is not a small drift on a few chapters. Every entry is off, so a worker dispatched with these hashes cannot verify its own input by comparing them, and any gate that treats the register hash as a tripwire will fail on the first check.

## Where the hashes actually come from

The hashes are correct for the commit at which the package was published, and stale afterwards. Verified instance, H17:

    register value                         3df6de86310cf671...f7812e6f0d
    history/book/src/17-great-revolt-1857.html at c40ae4db  3df6de86310cf671...f7812e6f0d
    the same path at HEAD                  57eb8a6f5cbcab46...5af7812e6f0d is not this value

I checked H01, H02 and H03 the same way: each register value equals the file at c40ae4db and at e9baf452, the package commit, and differs from HEAD.

So the register is internally honest and externally stale. The remedy is a re-freeze against a named commit, not a correction of individual numbers.

## The four paths

The register points at file names that do not exist. The chapters do exist, under longer names:

| Register path | Actual file at HEAD |
| :--- | :--- |
| history/book/src/25-major-dynasties-mp.html | history/book/src/25-major-dynasties-of-madhya-pradesh.html |
| history/book/src/26-tribal-personalities-freedom.html | history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html |
| history/book/src/27-world-heritage-sites-mp.html | history/book/src/27-world-heritage-and-historic-monuments-of-mp.html |
| history/book/src/28-art-culture-tribal-heritage.html | history/book/src/28-art-architecture-festivals-literature-mp.html |

Their stored hashes (0dbf2211, 9ef40efc, 45087b6a, a3ac22d0) match none of the actual files either, so the stale-hash finding holds for them as well, and a dispatch built from those four cards would fail before it started.

## The H17 card is the clearest case, because I can check it against known bytes

The card records focus "current-byte independent critic, 27 source rows, coherent prose/figure/timeline/twins". That description matches the staging revision I hold, so the card was written with awareness of the newer work. Its frozen hash and its headings, however, belong to the old file.

- The register lists 7 heading entries for H17 and its first entry is "1. Multi-Dimensional Causation of 1857". No such heading exists in either current file. It appears in revisions 2eee8637 and c40ae4db and was replaced afterwards.
- Current canonical H17 carries 6 second level headings and 27 third level headings, 33 in total, and the staging revision carries 7 second level headings because it adds the source-status appendix.
- So a worker navigating H17 by this card would be looking for a heading that no longer exists while missing 33 that do.

## What I did not do

- I did not verify the 2925 line instructions document, the application cards, or the package manifest's own hash.
- I did not check whether any downstream dispatch has already been sent using these hashes. If one has, that dispatch needs the re-freeze before work starts, not after.
- NOT_RUN: syllabus completeness, source verification, and any judgement about the package's pedagogy.

## Recommended minimal repair, for the package owner

1. Recompute the manuscript hash for all 28 chapters at a named commit and record the commit id beside the hash, so "stale" becomes detectable by inspection.
2. Correct the four paths to the actual file names at HEAD.
3. Regenerate the heading entries from current bytes, keeping the existing evidence_status label, which honestly says these are mechanically extracted navigation candidates rather than accepted curriculum.
4. Treat the stored hash as a tripwire that a dispatched worker must match before it begins, and state in the card what the worker should do when it does not match: stop and report, rather than proceed on the nearest available file.

That fourth item is the one that matters most. A stale hash that fails closed costs one round trip. A stale hash that a worker silently treats as approximate reproduces exactly the failure this factory keeps paying for: work done against bytes nobody agreed on.

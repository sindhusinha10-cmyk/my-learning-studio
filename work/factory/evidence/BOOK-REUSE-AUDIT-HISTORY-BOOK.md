# BOOK-REUSE-AUDIT: history/book/src, Modern History spine H16 to H28

Date: 2026-11-26 (IST)
Issued by: deepai-legion work subroute W2 (identity pending Chief1 confirmation)
Status: PREPARED_FOR_R1_R2_VALIDATION. Not accepted. Not a claim decision.
Scope: the third item in the `MH-01-02` next eligible actions, `plus reuse audit of history/book/`.

## 1. What was inspected

Every `.html` file in `history/book/src` numbered 16 to 28, read as raw text. For each file the audit counted words in the de-tagged body, the number of `h2` and `h3` elements, and the number of explicit mentions of the five sources that the rebuild expects to cite (Spectrum, Tamil Nadu, NCERT, Bipan Chandra, Grover, Ishita).

The audit read the files. It did not verify any factual claim inside them against a source, and it does not report any chapter as correct or complete.

## 2. Inventory

| File | Words | h2 | h3 | Named source mentions |
|---|---|---|---|---|
| 16-advent-europeans-expansion-v2.html | 13881 | 7 | 8 | none |
| 16-advent-europeans-expansion.html | 5448 | 7 | 4 | Spectrum 1, NCERT 1, Bipan Chandra 1, Grover 1 |
| 17-great-revolt-1857.html | 14911 | 6 | 27 | NCERT 1 |
| 18-socio-religious-reform-movements.html | 2752 | 6 | 1 | Tamil Nadu 1 |
| 19-early-nationalism-inc.html | 2938 | 6 | 1 | Bipan Chandra 1 |
| 20-gandhian-era-mass-movements.html | 3158 | 6 | 1 | Tamil Nadu 2 |
| 21-revolutionary-movements.html | 3066 | 6 | 1 | none |
| 22-peasant-tribal-trade-union.html | 2851 | 6 | 1 | none |
| 23-subhas-bose-ina-final-surge.html | 2932 | 6 | 1 | none |
| 24-partition-independence-integration.html | 3118 | 6 | 1 | none |
| 25-major-dynasties-of-madhya-pradesh.html | 5356 | 7 | 6 | none |
| 26-tribal-and-regional-freedom-fighters-of-mp.html | 4284 | 6 | 6 | none |
| 27-world-heritage-and-historic-monuments-of-mp.html | 4468 | 7 | 6 | none |
| 28-art-architecture-festivals-literature-mp.html | 4741 | 6 | 6 | none |

Fourteen files for thirteen chapters. Chapter 16 exists twice.

## 3. Findings

### 3.1 The legacy Chapter 16 is already quarantined, and the reason matters

`.planning/codebase/CONCERNS.md` lines 45 to 48 record that `16-advent-europeans-expansion.html` contains unverified invented numbers: a Rs 1.77 crore indemnity, a 40,000-strong army, 10 million famine deaths and one third of the Bengal population. The same file records the workaround: the file is quarantined, and authors must reference `16-advent-europeans-expansion-v2.html` instead.

This audit confirms the two files are different documents, not a copy with a suffix. The v2 file is 13,881 words; the quarantined file is 5,448 words. Anyone who picks chapter 16 by glob, by sort order or by shortest name will pick the quarantined file, because the suffix sorts later and the plain name reads as canonical.

This is a live reuse hazard, not a historical note. A book-wide assembly step that collects `history/book/src/16-*.html` would silently include both, and a step that picks the plain name would silently include the one with invented numbers.

### 3.2 Provenance is effectively absent across the corpus

Nine of the fourteen files name no source at all. The five that do name a source once or twice in tens of thousands of words. Nothing in these files is linked to a page, an edition or a hash.

The consequence is direct: these chapters cannot be treated as provenance-linked Our Data and cannot be reused as evidence. They are drafts written from unnamed reading. Reuse means re-deriving each claim from an inspected source, or accepting the chapter as an unsourced narrative draft and labelling it as such.

### 3.3 Depth is wildly uneven

Chapter 17 carries 14,911 words and 27 `h3` subheadings. Chapters 18 to 24 carry roughly 2,750 to 3,200 words each with a single `h3`. The MP chapters 25 to 28 carry about 4,300 to 5,400 words each.

Uniform chapter length is not a goal and the difference is not automatically a defect: the Revolt of 1857 may genuinely need more room than the Justice Party does. But a sixfold difference in size with no visible source ledger in either case means the corpus cannot be compared for coverage until each chapter is mapped against its source chapters.

### 3.4 The structural pattern is uniform, which is itself a risk

Most files carry exactly 6 `h2` elements and the MP chapters carry 7. The earlier `AGENTS.md` rules ban the compulsory phased presentation modules in accepted learner content. This audit did not scan for those class names, so it makes no claim about them either way. It records only that a near-identical section count across thirteen unrelated topics is worth a separate structural check before any of this text is promoted.

### 3.5 Nothing supports the MP chapters from the inspected source books

Chapters 25 to 28 are Madhya Pradesh specific. The two books inspected so far, Spectrum and Tamil Nadu Board, contain no MP dynastic, heritage or regional-freedom-fighter material. Whatever the MP chapters were written from is not in the inspected set, so their provenance is currently unknown rather than merely thin.

## 4. What this audit does not establish

- It does not establish that any chapter is factually correct or incorrect, except where it quotes an existing record that already says so.
- It does not measure teaching quality, readability, accessibility or print behaviour.
- It does not decide whether to keep, rewrite or discard any chapter. That is a Chief and architect decision.
- The word counts come from the de-tagged body text and include navigation and caption strings. They are comparable to each other, not to a published page count.

## 5. Recommended next action (proposal, not a decision)

1. Rename or archive `16-advent-europeans-expansion.html` so that no assembly step can select it, before any book-wide assembly runs. The quarantined file must not be deleted, because `.planning/codebase/CONCERNS.md` cites it as evidence of the defect.
2. Require every promoted chapter to carry a source ledger with edition, hash and locators. A chapter with no ledger stays a draft.
3. Run the structural check for the banned phased modules across these fourteen files as a separate, single-purpose review.
4. Treat chapters 25 to 28 as unsourced until an MP source inspection exists.

# Clarity scan, version 3: the instrument was measuring the wrong thing

Written 26 October 2026, after the implementor asked whether every rail item should be
given a terminal stop so that the scan reads items separately.

**The answer is no.** Punctuating 537 list items to move a number is metric gaming, and a
rail of five items each ending in a full stop reads worse than a rail without them. If the
scan misreads a rail, the scan is wrong. So the instrument is fixed, dated, and every
older count is reproduced so that nothing silently changes meaning.

---

## 1. What was wrong

At `151abef` the scan flagged 211 blocks. The breakdown was CELLPROSE 126, LONG 68,
SENT45 44, METAPHOR 5 and DEBRIS 1. LONG was defined as "more than 30 words a sentence,
on average", applied to every block including table cells.

Two faults followed from that definition, and both are measurable.

1. **It flagged cells, which are not sentences.** Of the 68 LONG flags at `151abef`, most
   sat on table cells, and 69 of the 102 LONG flags at `7c89026` were blocks with no
   sentence stop at all: list fragments the rebuild had just created. A fragment has no
   sentence to be long.
2. **It contradicted the standard.** The writing standard sets a ceiling of 45 words a
   sentence and a paragraph band of 40 to 90 words. A paragraph of 120 words in four
   sentences of 30 is inside both, and version 2 called it long. Once SENT45 reached zero,
   LONG could only fire on paragraphs that comply.

## 2. Version 3, the three rules that changed

| Rule | v1 | v2 | v3 |
|---|---|---|---|
| LONG | above 30 words a sentence, any block | same | **above 38 words a sentence, prose only** |
| WALL | none | none | **a prose block over 140 words** |
| CELLPROSE | a cell of 25 words or more | a cell holding a clause chain | unchanged from v2 |

`CLARITY_VERSION=1`, `=2` or `=3` selects the rules, and `CLARITY_LEGACY=1` still means
version 1. The reason version 3 keeps a threshold at all is that 38 is where the average
sentence stops being readable aloud; the reason it stops measuring cells is that cells are
measured by CELLPROSE, which asks the right question about them.

WALL is new and it is the honest replacement for what LONG was trying to catch. A
paragraph of 205 words is a wall whatever its sentences do, and there are 15 of them.

## 3. The counts under each version, so no number changes meaning

| Tree | v1 | v2 | v3 |
|---|---|---|---|
| `151abef`, Batch 01 start | 224 | 211 | 184 |
| `7c89026`, Batch 01 end | 207 | **121** | **38** |

A fivefold fall between two versions of one instrument is not progress. It is why the
charter now requires every published count to state its version, and why this file exists.

## 4. What version 3 still flags at `7c89026`, and why each one is real

| Flag | Count | What it is |
|---|---|---|
| WALL | 15 | paragraphs of 163 to 205 words: the Flag Satyagraha, the Sixth Schedule, the scheduled areas, 1857 in the region, the mechanism of 1772 |
| CELLPROSE | 15 | cells that still chain clauses |
| METAPHOR | 5 | figures of speech in headings and clauses |
| NOBODY | 2 | blocks with no name and no number in them |
| LONG | 1 | one paragraph averaging 38 words or more a sentence |
| DEBRIS | 1 | three or more citation markers in one block |

Thirty eight blocks, all of them things a reader feels. That is a workable list, and it is
the list the next round should take.

## 5. The rule this sets

An instrument change is allowed. An instrument change made to lower a number is not. The
test, in future: state what the old rule got wrong, show the counts under both rules at
both heads, keep the old rule runnable, and publish the file. This document does that, and
the fivefold fall it produces is the reason the test has to exist.

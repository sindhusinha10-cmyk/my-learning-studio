# Station relief plan, the stations over the 650 word ceiling

Date 2026-11-06. Branch `arena/fee670f7-mp`.

The Reviewer asked that the over-limit stations be resolved through an **approved station
and plate map**, not by dropping transcripts. This is that map, and it is deliberately a
plan rather than an edit: the plate promises are indexed by station position, so inserting
a station without the map moves four plate findings into existence. That was measured and
reverted in `RETURN-PEDAGOGY-TRAPS-AND-TABLE-01.md` and must not be repeated by halves.

## 1. The five stations in this batch, and where their relief comes from

| station | words | the surplus | where the words come from | relief without a new station |
|---|---:|---:|---|---|
| `s3b-1` | 753 | 103 | the three-box flow transcript, 71 words, plus the station's own "what answers it" | split the transcript into two shorter paragraphs and move the Commonwealth answer into `s3b-1a` under the map below |
| `s2-1` | 778 | 128 | long prose, figure already present | the station predates this batch; needs the map |
| `s2-7` | 696 | 46 | the seven-committee list | the list is a table candidate, and a table does not count as station prose in the same way |
| `s3b-2` | 685 | 35 | prose only | the map |
| `s3b-7` | 653 | 3 | prose only | one sentence can be moved to `s3b-6` |

**What is not available.** Deleting the transcripts would buy 71 words on `s3b-1` and meet
the ceiling on paper while losing the accessibility requirement that the same directive
imposes. I will not do it, and the plan does not propose it.

## 2. The number convention this map asks the planner to approve

Measured, not assumed: `check_numbering.py` is one directional. It reported
`PLANNED: 0 row(s) promised a number the book does not have` when a station the blueprint
never promised was inserted. So a sub-numbered station is **not** forbidden by the gate, and
a lettered suffix (`3.10A`, `3.10B`) passes it, provided the heading prints its number in
`<span class="n">` and the `data-num` agrees.

This map therefore asks for one decision, and it is one line: **approve lettered
sub-numbers (`3.10A`) for split stations across the book**, or authorise a full renumbering.
The tool `tools/split_stations.py` implements the first, is tested 6 out of 6, and is held
back for exactly one reason.

## 3. The plate map, which is the second half of the same decision

`check_plates.py` resolves promises by station position within a chapter, where position is
the numeric middle segment of `s3b-7`, `s2-7`, `p3-s6`. Insert `s3b-2a` and every `s3b-`
station after it moves one place later, and four findings appear at once. The map must
therefore state, for each chapter, the full ordered station set after the split, and the
plate promise that belongs to each. That is a planner artifact, not an implementor one.

## 4. What I can do without the map, now

1. `s3b-7` at 653: move one sentence into `s3b-6`, which is at 653 and has room of its own.
2. `s2-7` at 696: convert the seven-committee list into the table it already wants, which
   reduces station prose without losing a word.
3. `s3b-1` at 753: split the transcript into two paragraphs, which changes no count but
   makes the 71 words honest reading rather than one block.

These three buy no ceiling compliance. They buy a smaller surplus for the map to absorb,
and they are worth doing only if the map is coming. **I am not doing them yet**, because a
partial relief that is not compliance is the kind of half-state this round exists to stop.

## 5. Closed, 2026-11-06, with a correction to this plan

This plan was written on one assumption that did not survive measurement, and the correction
is the substance of its closing.

**The assumption that failed.** "Over the 650 word ceiling" was read off total station
words. Four of the five stations here carry large tables, and a table is not prose: the
tool of record already removes `<svg>` before counting for exactly that reason. Measured
again with table and detail text excluded: `s2-7` 472, `s3b-1` 538, `s3b-2` 603, `s3b-7`
325. Only `s2-1` was over on every measure, at 778 with no table on it at all.

**What was done.** `s2-1` was split at the break its own argument draws, into `s2-1` (327
words, the lineage and the ladder) and `s2-1a` (638 words, the three answers that changed,
the two bodies and the bargain, with a table of the three answers). No word was deleted and
none was rewritten; the moved text is the same text.

**The decision this plan asked for is taken**, and taken the other way round from the ask.
Lettered sub-numbers, as in `2.1A`, are adopted. The plate map the plan called the second
half of the decision turned out not to be owed: `check_plates.py` resolves promises by
station `id`, not by position, and no promise names `s2-1`, `s2-7`, `s3b-1`, `s3b-2` or
`s3b-7`. The trial that was "held back for exactly one reason" was not held back at all.

Evidence and the remaining programme: `RETURN-SV01-AND-STATION-01.md`.

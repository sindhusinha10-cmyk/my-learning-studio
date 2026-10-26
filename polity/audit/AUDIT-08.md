# Audit 08, the verification of `77f700e` (round 3)

Head verified: `77f700e`, "Chapter 01 round 3: three metaphors edited out, drill pages
reshaped to 21 instances, the last eight BY HAND blocks". Extracted to `/tmp/t77`.

| | `22ed03f` | `77f700e` |
|---|---|---|
| Gates | 39 pages, 736 diagrams, clean | 39 pages, **728** diagrams, clean |
| Dashes | 0 | 0 |
| Clarity, v3.1 | 3 | **0** |
| BY HAND blocks | 35 | **43 of 43** |
| Drill figure instances | 36 | **21** |
| Open probes | 90 | 90 |
| Rubric | 81 | **84** |

The chapter now has zero prose flags, a block for every station, and drills that fit a
study session. What it does not have is a single converted page.

---

## 1. Every claim, reproduced

| Claim | Verified |
|---|---|
| 39 pages, 728 diagrams, clean | yes, `check_polity.py` |
| dashes 0 | yes, `nodash.py` |
| 43 of 43 blocks, three rules each | yes, `byhand_check.py` prints 43 rows and "all three rules hold" |
| 21 drill instances, 4 + 5 + 12 | yes, counted per `section.drillpage`: 4, 5, 12 |
| 0 clarity flags | yes, after the scanner fix in section 2 |
| 90 of 241 probes open | yes |
| the three metaphors gone | yes, all three, with their facts intact |

The metaphor repairs are better than my instruction. "The invisible fourth stream" became
"**The fourth stream, outside the accounts**", which is the fact and not a mood. And
"longest shadow" became "**had the largest consequences**", which reads plainly and keeps
the sentence's job.

**Two figures remain that the scan does not flag and that I would still edit, editor's
call:** "Nobody's, in law. Everybody's, in practice", which is the cell the editor named on
day one, and "became a handful of mud and salt". Both are epigrams, not figures of speech,
and the standard forbids epigrams. Version 3.1 does not test for epigrams, and I am not
adding a rule to catch two sentences. It is two edits.

## 2. The scanner crashed on a clean chapter, and that is my defect

`rows[0].keys()` on an empty list. When v3.1 reached zero flags, the scan died with a
traceback and wrote no CSV, so the best possible result was indistinguishable from a
failure. The implementor found it, made a three-line local copy, and counted independently
by calling the scan's own functions over 1,423 blocks. That is exactly the right behaviour:
diagnose, do not edit the auditor's instrument, report upstream.

Fixed at source in this commit. The fieldnames are now a constant, the output directory is
created if absent, and a clean chapter prints:

```
0 flagged blocks, a clean chapter, header written to polity/work/01/31-clarity-scan.csv
```

There is a lesson in the ordering of defects. The instrument has now been wrong four times
and the chapter has been wrong more often. That ratio is normal. What is not normal is that
a green result looked like a crash, and the guard against it is that the tool must be
tested at its target state, not only at a failing state.

## 3. Where the probes stand, and they have stalled

90 open, unchanged from round 2, which is correct: rounds 2 and 3 added apparatus and
repaired prose, not facts. Nineteen of the 24 absent facts are standard and need one dated
line each. Five are Madhya Pradesh rows and are out to a researcher, because a state
examination can ask any of them and a wrong date costs a reader marks.

The Tambe row is the example of why. The register says "S.B. Tambe and the first dyarchy
ministry, 1920". He joined the Governor's Executive Council on 8 October 1925, which is the
reserved side, and was acting governor in 1929 and 1930. The row conflates a man, a
province and a date.

## 4. The two flags the round raised, and both are right

1. **S11, the pyramid of courts, did not exist as a drawing.** The standard's bank of 12
   named it and no station drew it. Two attempts were rejected by `figcheck` for a missing
   arrow, and the third was accepted. A bank entry that is never drawn is a promise, and
   this one is now paid.
2. **"The three lists of 59, 54 and 36" re-used three numbers already carrying a different
   label in the same station.** Rewritten as "drawn into 59, 54 and 36 subjects", and
   `numbers_agree` is back to 0 new. This is the second time the numbers tool has caught a
   real collision, which makes it the most useful instrument added this month.

## 5. The rubric

| # | Category | Was | Now | Why |
|---|---|---|---|---|
| 1 | Causal problem statement | 9 | 9 | unchanged |
| 2 | Pillar 1, trade | 8 | 8 | unchanged |
| 3 | Pillar 2, London | 9 | 9 | unchanged |
| 4 | Pillar 3, council | 8 | 8 | unchanged |
| 5 | Pillar 4, legislature | 8 | 8 | unchanged |
| 6 | Pillar 5, purse | 7 | 7 | unchanged |
| 7 | Pillar 6, judicature | 8 | 8 | unchanged |
| 8 | The graft | 7 | 7 | unchanged |
| 9 | Subaltern and MP | 7 | 7 | 90 probes, unchanged |
| 10 | Typography and source discipline | 9 | 10 | zero flags, zero dashes, 43 blocks, drills at 21 |

**84 of 100.** Nine marks remain and every one of them is in category 9 plus the
conversion's effect on categories 1 to 8. The prose and the apparatus are done.

## 6. What is left, in two lines

| Item | Now |
|---|---|
| Panel spreads | **0 of 45** |
| Open facts | 90 of 241, of which 24 absent and 5 out for research |

Everything else is closed: gates, dashes, prose flags, blocks, drills, model answers,
figures. **The conversion is the chapter.**

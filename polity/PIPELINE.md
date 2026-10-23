# The production line

The StudyForge page in `tools/studyforge.html` is the original design, and its
flow is right. This document is that flow applied to the polity course, with the
one thing the page had and we did not: **a gate**.

```
S0 input      polity/resource/*.pdf          the sources
S1 extract    tools/corpus.py                -> polity/corpus/NN-laxmikanth.txt
S2 analyse    tools/pipeline.py analyze NN   -> polity/work/NN/01-analysis.md
S3 split      tools/pipeline.py split NN     -> polity/work/NN/03-parts.md
S4 blueprint  tools/pipeline.py blueprint NN -> polity/work/NN/04-blueprint.md
S5 approve    tools/pipeline.py approve NN   -> polity/work/NN/approvals.json
   check      tools/pipeline.py check NN     blueprint completeness, part by part
   research   tools/pipeline.py research NN  ingests the answer from prompts/responses/
S6 generate   one approved part at a time
S7 validate   tools/pipeline.py validate NN  -> coverage, figures, gates
S8 export     tools/build_polity.py
```

## Where we went wrong

Chapters were being written straight from a plan and a topic list. That skipped
three stages, and each skip has a visible symptom:

| Skipped | Symptom in the pages |
|---|---|
| **S2 analyse** — count what the source actually contains | 13,000 words for chapter 13 against 35,269 source words, one Article in six named. Nobody could see the gap because nothing measured it. |
| **S3 split** — decide the parts before writing | Chapters are one undifferentiated wall; the reader has no unit to revise. |
| **S4 blueprint** — plan each part's figures, cases and pages | Figures were invented at the point of need, so 78 of 79 have no arrow, axis or node. |

The design was not wrong. The sequence was.

## What each stage produces, and why it is cheap

- **S2 analysis** is a dozen numbers and four lists. It takes a minute and it
  tells you the size of the job: 19,052 source words for 08b, 47 Articles, 14
  cases, 34 dates. A blueprint that ignores those numbers is a wish.
- **S3 split** turns the topic list into 6–8 parts of ~550 words. A part is the
  unit of generation and of review; nothing is written across a part boundary.
- **S4 blueprint** names, per part, the blocks, the genesis rows, the figure
  layouts and the **source pages to read first**. It is one page and it is the
  only place where a mistake is still cheap.
- **S5 approve** is the gate. `python3 tools/pipeline.py gate NN` refuses to
  pass until every part is approved. Generation cannot start early, by
  construction rather than by good intentions.

## Why the gate is real

The blueprint costs minutes to change; prose costs hours, and its errors survive
review because a confident paragraph reads like a correct one. Every bad chapter
in this course is a case of prose written before the plan was checked. So the
rule is mechanical: **no approved part, no prose** — `pipeline.py gate` exits
non-zero, and the writer is told to go back to S4.

## Figures are planned, not improvised

The blueprint names a layout from `tools/figkit.py` — ladder, timeline, flow,
tree, matrix, stack, bars, actors, delta — for each part, plus the sentence the
figure has to carry. Nine layouts, one per kind of relation:

| Layout | The relation it can show |
|---|---|
| ladder | a doctrine moving, case by case |
| timeline | how a provision came to exist |
| flow | a process, with the point where it forks |
| tree | a scheme's parts |
| matrix | a trade-off on two axes |
| stack | layered enabling clauses |
| bars | a comparison of numbers |
| actors | two institutions and the traffic between them |
| delta | the same map before and after one instrument |

`tools/figcheck.py` then measures the result: a figure with no arrow, axis or
node is not a figure, and is rejected.

## Source pages, not vibes

`corpus.py` writes each chapter's source text with `[[page N]]` markers. The
blueprint's "read first" line is computed from those markers, so a part starts
from the pages that actually discuss it. A claim that cannot be traced to one of
those pages does not enter the chapter.


## Commands, in the order they are used

```
python3 tools/pipeline.py analyze 01      # count the source, type the lists
python3 tools/pipeline.py split 01        # 5-8 parts
python3 tools/pipeline.py blueprint 01    # plan each part: blocks, genesis, figures, facts, pages
python3 tools/pipeline.py check 01        # is the plan complete? (figures, pages, genesis per part)
python3 tools/pipeline.py research 01     # ingest the answer dropped in prompts/responses/
python3 tools/pipeline.py approve 01 --all
python3 tools/pipeline.py gate 01         # refuses until every part is approved
python3 tools/pipeline.py validate 01     # the built chapter against its plan
```

The blueprint now carries, per part, the **facts it must state** — lifted from its
own source pages with the year intact. Approval is therefore a check on facts,
not on intentions: if a fact in that list is wrong or missing, the plan is wrong
and it is cheap to fix.


## The visual plan — five kinds, chosen by rule

`pipeline.py visuals NN` writes `work/NN/05-visuals.md`, and `combine NN` folds it into
the master blueprint.

| Kind | Use it when | It cannot do |
|---|---|---|
| **SVG · diagram** (figkit: ladder, timeline, flow, tree, matrix, stack, bars, actors, delta) | the point is a relation — order, layers, a fork, a trade-off | show a place, a person or a crowd |
| **SVG · story** | the argument has a sequence that must be watched | carry a fact by itself |
| **SVG · map** | the point is *where* | stay accurate without data |
| **IMAGE · scene** (generated) | the point is an event — a battle, a gathering, a movement | carry a date, a name or a number |
| **CHART · bars** | the point is a comparison of numbers | explain why the numbers are what they are |

Rules that follow, and are enforced in the plan rather than remembered:

1. **A generated image never carries a fact.** No date, number or name inside the
   picture; the caption we write carries it. A scene is atmosphere plus argument, not
   evidence.
2. **One story figure per chapter**, revealed in five to seven steps.
3. **A diagram in every part**, its layout named in the blueprint before writing.
4. **A scene only where something happened.** Articles do not need pictures of
   Articles; battles, gatherings and movements do.
5. **Every event appears in the register** — the curated list, plus everything the
   detector found and the editorial layer declined, so the choice is visible.

### The event layer

`tools/events.py` scans the corpus for event-shaped sentences — battles, revolts,
movements, gatherings, settlements, partitions — and prints year, page and a suggested
visual. `tools/events_curated.py` is the editorial layer: the events the chapter is
*read* for, each with the line that says what it changed.

Local and small events are included when they altered something: the Partition of
Bengal in 1905 is one line of administrative boundary-drawing that produced the
first mass movement and, four years later, separate electorates. That is a
constitutional consequence, so it is in the chapter and it is drawn.

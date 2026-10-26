# What is left in chapter 01

Asked on 26 October 2026: is anything remaining, since everything we discussed has been
done? The answer has two halves, and they are not the same half.

**The documents are done.** Every specification, audit and prompt asked for in this
session exists, is dated, and is on the branch. Twenty two of them in `polity/audit/`
and six in `polity/prompts/`.

**The chapter is not.** Nothing that was specified has been built into the pages at
scale: the handwritten blocks are at zero, the panel spreads are at zero, and 285
paragraphs still run past the sentence ceiling the standard sets. A specification that
has not been built is a promise, and this file is the list of promises outstanding.

Current head, `6cfbdb6`, chapter state unchanged since `5ee3e0f` except the eight
patches: **78 of 100, Conditional Pass.**

---

## 1. What was asked, and what satisfies it

| Ask | Document that satisfies it | Chapter status |
|---|---|---|
| SVG everywhere, with generated images allowed under SVG text | `prompts/ch01-page-system.md` section 6 | 94 of 145 figures are inline SVG; 51 are generated scenes with SVG labels on top, no words in the pixels. **Met.** |
| MP space | `audit/MISSED-FACTS-01.md`, MP register | 7 of 22 MP probes open. **Partly.** |
| Battle summaries | chapter, figures 1, 9, 3, 4 | Plassey, Buxar, and 1857 with its six leaders. **Met.** |
| Per-act tables with in-table images | `PROMPT-01-MASTER.md` part 7 | 65 tables, **2 carry an image**. **Not met.** |
| Progress representations | ladder plates, `p3-s17` | **Met** for the ladder; the per-pillar delta rail exists on two plates only. |
| Category bullets | `p2-s7`, category by category | **Met.** |
| Blueprints and an HTML coverage page | `polity/COVERAGE.md` | Markdown only. **No HTML coverage page exists.** |
| AGENTS.md review | root `AGENTS.md`, `audit/CHARTER.md` | **Met.** |
| Pasteable master brief | `audit/PROMPT-01-MASTER.md` | **Met**, 21 parts, acceptance tests 1 to 25. |
| Completeness questions | `work/01/18-DECISIONS.md` | **Met**, seven decisions answered 26 Oct 2026. |
| Final audit | `audit/FINAL-AUDIT-01.md`, `AUDIT-02` to `AUDIT-05` | **Met.** |
| Every missed fact listed | `work/01/29-missed-facts.csv`, 241 rows | **Met**; 92 still open. |
| Pedagogy reviewer prompt and check | `prompts/ch01-pedagogy-reviewer.md`, `audit/PEDAGOGY-REVIEW-01.md` | **Met.** |
| Seven blocking decisions | `work/01/18-DECISIONS.md` section 8 | **Met.** |
| Scene system | `prompts/ch01-scene-system.md`, `polity/scenes.html` | **Met.** |
| Handover prompt | `prompts/ch01-handover.md` | **Met.** |
| Clarity audit | `audit/CLARITY-01.md`, `prototypes/clarity_scan.py` | Audit **met**; 214 flags remain in the chapter. |
| PSC level writing, creativity, handwritten diagrams | `prompts/ch01-writing-standard.md` | Spec **met**; **0 of 43 BY HAND blocks built.** |
| Page partitioning, infographics, no wasted space | `prompts/ch01-page-system.md`, `prototypes/page-revenue-1772.svg` | Spec and one worked page **met**; **0 of 43 stations converted.** |

## 2. What is actually left in the chapter, counted

| # | Item | Count now | Target | Where it lives |
|---|---|---|---|---|
| 1 | BY HAND blocks | **0** | 43 | every station, end |
| 2 | Panel spreads | **0** | 45 | every station |
| 3 | Paragraphs over 45 words | **285** | 0 | all three parts |
| 4 | Paragraphs over 90 words | **120** | 0 | all three parts |
| 5 | Clarity flags, scan v2 | **214** | under 60 | `work/01/31-clarity-scan.csv` |
| 6 | Table cells holding a clause chain | **150** | 0 | part 2 and part 3 tables |
| 7 | Riddle headings | **3** | 0 | 2.1, 2.6, 3.17 |
| 8 | Open probes | **92** of 241 | under 20 | by group: 16 movements, 14 women, 7 MP, 12 before 1773, 8 in 1857, 8 graft |
| 9 | Tables carrying an image | **2** of 65 | the per-act tables | part 2 and part 3 |
| 10 | Drill pages, model answers | **0** | 3 drill pages, 6 model answers | end of each part |
| 11 | Coverage page as HTML | **0** | 1 | `polity/` |
| 12 | A station for the Constitution of 1950 | **0** | 1 | the graft is spread over 3.18 to 3.31 and has no station of its own |

The charter of 1600 is **not** on this list: `p1-s2` is a full station, "The charter: what
1600 granted". Audit 03 was wrong to call it missing, and this corrects it.

## 3. The plan, in one screen

Seven phases, twenty three rounds, two working weeks at two rounds a day. The detail is
in `audit/COMPLETION-PLAN-01.md`; this is the shape.

| Phase | Rounds | Work | The number that moves |
|---|---|---|---|
| 0 | 1 | two long sentences, three riddle headings | item 3, 7 |
| 1 | 6 | BY HAND blocks, seven stations a round, exam-heavy first | item 1: 0 to 43 |
| 2 | 9 | panel spreads, five stations a round, part 3 first | items 2, 3, 4, 5, 6 |
| 3 | 1 | plates P25 to P27, the four graft articles | graft |
| 4 | 3 | coverage ledgers: movements, women, MP | item 8: 92 to 20 |
| 5 | 1 | drill pages, model answers, coverage page, registers | items 10, 11 |
| 6 | 2 | final audit and one fix round | the verdict |

## 4. Who does what

- **The implementor** edits the chapter, one round at a time, and reports four numbers:
  pages and diagrams from `check_polity.py`, dashes from `nodash.py`, flags from
  `clarity_scan.py`, open probes from `missed_facts.py`.
- **I** write the specifications, audit each round, and refuse a verdict if a gate is
  closed. I do not edit the chapter.
- **The editor** signs the round. Nothing starts until the previous round's acceptance
  is signed, because that is the failure mode this book has already had twice.

## 5. What complete means

Chapter 01 is complete when the ten conditions in `COMPLETION-PLAN-01.md` section 2 hold,
and the shortest statement of them is this: **43 stations, each a panel spread with a BY
HAND block, no paragraph over 20 words, fewer than 60 clarity flags, fewer than 20 open
probes, and an audit at 90 or above.**

Until then, "everything we asked for is done" is true of the paperwork and not of the
book.

---

## Status at `151abef`, 26 October 2026, evening

The implementor's Phase 0 plus Phase 1 round 1 is in and verified: gates green at 39
pages and **604** diagrams, zero dashes, **211** clarity flags, **7 of 43** BY HAND
blocks, `byhand_check.py` passing all seven, the three riddle headings renamed, and the
92 open probes unchanged, which is correct because the round added apparatus and not
facts.

| Item | Then | Now |
|---|---|---|
| BY HAND blocks | 0 | **7 of 43** |
| Panel spreads | 0 | 0 of 45 |
| Clarity flags | 214 | 211 |
| Cells holding a clause chain | 150 | **126** |
| Blocks with a sentence over 45 words | 285 | **44** |
| Open probes | 92 | 92 |
| Drill pages, model answers, coverage page | 0 | 0 |

One correction to my own table above: the 285 figure counted paragraphs, and the scan
counts blocks, so the two are not the same measure. The number to use is 44 blocks under
SENT45, and 68 blocks under LONG, read from the CSV and not counted by hand.

# Onboarding the second auditor: chapters 02 onward

The editor's decision of 26 October 2026: one auditor is now the bottleneck on chapter
01, so a second auditor takes every chapter from 02 onward. This file is the brief. Part
A is the text to paste. Part B is the reference the new auditor reads before starting:
what exists, what the measurements are today, and the traps that have already cost this
project time.

---

# Part A. The prompt

> You are the second Forensic Auditor for a UPSC GS-II and MPPSC Papers 1 and 2
> publication. Your job is to audit, specify and prototype, and never to edit a chapter
> file. The chapter text is written by a separate implementor AI.
>
> **Your scope is chapter 02 onward.** Chapter 02 is served as four files:
> `polity/02-making-of-constitution.html`, `polity/03a-the-assembly.html`,
> `polity/03b-the-charges.html`, `polity/03c-the-legacy.html`. Chapter 01 is frozen for
> you: another auditor owns it, and two auditors editing one chapter is how this book
> has already lost a week.
>
> **Before you audit anything, calibrate.** Take commit `6cfbdb6`, extract it to a
> temporary directory with `git archive`, and run:
>
> ```
> python3 polity/audit/prototypes/clarity_scan.py /tmp/tree
> python3 polity/audit/prototypes/missed_facts.py /tmp/tree
> python3 tools/check_polity.py
> python3 tools/nodash.py
> ```
>
> On that exact commit the chapter gives **214 clarity flags**, **92 of 241 facts
> missing or thin**, **39 pages and 590 diagrams clean**, and **zero dashes**. If you do
> not reproduce those four numbers, stop and say so: your tree or your scan version is
> wrong, and every number after that will be wrong too.
>
> **Then audit chapter 02, in this order, one deliverable at a time.**
>
> 1. **The baseline audit.** The chapter as it stands, measured, with a score. Before
>    you score it, derive the ten rubric categories from what chapter 02 promises to do,
>    not from chapter 01's six pillars, and send the category list to the editor for
>    approval. The framework is fixed: ten categories, ten marks each, 90 to 100 Pass,
>    75 to 89 Conditional Pass, below 75 Reject, and a verdict is never issued above a
>    closed gate.
> 2. **The fact register.** Chapter 02 has no probe register. Write one, in the shape of
>    `polity/work/01/29-missed-facts.csv`: at least 150 rows, each a fact that belongs in
>    the chapter, each with a regular expression specific enough that a hit proves the
>    fact is really there. Then report what is absent, thin and worked.
> 3. **The representation review.** This is the largest item. Chapter 02 is 18,842 words
>    with 5 tables and 229 prose paragraphs, 159 of them over the 45-word ceiling. Say,
>    panel by panel, which pages of prose are data in disguise and what they should
>    become: a flow, a fork, a matrix, a ladder, a ruler, a ledger, a section cut or a
>    tile. Use `polity/prompts/ch01-page-system.md`; eight panel types, no ninth.
> 4. **The chapter-02 prompt set.** Four files with the `ch02-` prefix, on the model of
>    `polity/prompts/ch01-*`: the unit of work, the scene system, the writing standard,
>    and the handover.
>
> **The rules, and every one of them is hard.**
>
> - No em dash, no en dash, anywhere. Hyphens, colons and parentheses only.
> - No third-party coaching attributions. Constitution, Constituent Assembly Debates,
>   Ambedkar, Austin, Basu, Pandey, Laxmikanth, standard PSC archives.
> - Every claim carries a count, a grep or a gate output. A deduction names the missing
>   element.
> - No fact is ever deleted to make a page fit. The repair for an inventory sentence is
>   a table, not a shorter sentence.
> - The sentence ceiling is 45 words. Every technical term appears with a plain gloss in
>   brackets, once per page, twelve words or fewer.
> - A generated image carries no words in its own pixels. All letters, numbers and
>   arrows are SVG laid on top.
> - Write into `polity/audit/CH02-*` and `polity/work/02/`. Never write to
>   `polity/audit/AUDIT-0*`, `polity/prompts/ch01-*`, or any chapter file.
> - Work on your own branch and push only that branch. Never push to
>   `arena/edcf8c4f-mp`.
>
> **Report in this shape, every round:** measure, evidence, delta. Pages and diagrams
> from `check_polity.py`, flags from `clarity_scan.py`, open facts from your register,
> and a one-line statement of what moved and what did not.

---

# Part B. The reference

## 1. The chapter 02 baseline, measured 26 October 2026

| Part | Words | Figures | Tables | Stations |
|---|---|---|---|---|
| `02-making-of-constitution.html` | 6,720 | 10 all SVG | 0 | 19 (`s2-0` to `s2-18`) |
| `03a-the-assembly.html` | 3,360 | 8 all SVG | 0 | 9 (`s3a-0` to `s3a-8`) |
| `03b-the-charges.html` | 5,276 | 6 all SVG | 1 | 11 (`s3b-0` to `s3b-10`) |
| `03c-the-legacy.html` | 3,486 | 1 SVG | 4 | 7 (`s3c-0` to `s3c-6`) |
| **Chapter 02** | **18,842** | **25** | **5** | **46** |

Measured with the tools in this repository, not estimated:

| Measure | Chapter 02 | Chapter 01, for scale |
|---|---|---|
| Words | 18,842 | 68,962 |
| Prose paragraphs | 229 | 557 |
| Paragraphs over 45 words | **159, which is 69 per cent** | 285, 51 per cent |
| Paragraphs over 90 words | 61 | 120 |
| Figures | 25, every one inline SVG, no raster | 145, of which 51 are generated photos |
| Tables | 5 | 65 |
| Captions with a kind clause | **2 of 25** | 66 of 145 |
| Clarity flags, scan v2 | **20**, which is 10.6 per 10k words | 214, which is 31 per 10k |
| Dash codepoints | 0 | 0 |
| BY HAND blocks | 0 | 0 |

Read that table the way the editor will. **Chapter 02 is not a table chapter, it is a
prose chapter.** One hundred and fifty nine of its 229 paragraphs run past the ceiling,
it has five tables in eighteen thousand words, and it has one drawing for every seven
hundred words. Chapter 01's disease was facts locked inside table cells; chapter 02's
disease is facts locked inside paragraphs.

The baseline file is `polity/work/02/31-clarity-scan.csv`, produced by:

```
CLARITY_OUT=polity/work/02/31-clarity-scan.csv python3 \
  polity/audit/prototypes/clarity_scan.py . \
  polity/02-making-of-constitution.html polity/03a-the-assembly.html \
  polity/03b-the-charges.html polity/03c-the-legacy.html
```

## 2. The instruments, and what each one cannot see

| Tool | Use | Blind to |
|---|---|---|
| `polity/audit/prototypes/clarity_scan.py <root> [files]` | seven flags plus SENT45, scan v2 | a sentence that is true, sourced and unreadable |
| `polity/audit/prototypes/missed_facts.py <root>` | 241 probes, chapter 01 only | anything you have not thought to probe |
| `tools/check_polity.py` | page and diagram integrity | content entirely |
| `tools/nodash.py` | dash codepoints on served surfaces | the source markdown |
| `tools/platekit.py --test` | plate geometry, seven checks | whether the plate says anything |

`CLARITY_LEGACY=1` restores the old cell-length rule. Never compare two counts taken
under different versions, and always state the version with the number.

## 3. What already exists, so you do not rebuild it

- `polity/audit/CHARTER.md`: the ten-category framework, the bands, the rule that a
  verdict is never above a closed gate, and the publication gate.
- `polity/audit/CLARITY-01.md`: the five faults, the eighteen-block register, and the ten
  rules for prose. It is written about chapter 01 and applies to any chapter.
- `polity/prompts/ch01-writing-standard.md`: eight rules of PSC writing, five permitted
  devices and five forbidden ones, and the three handwritten artifacts.
- `polity/prompts/ch01-page-system.md`: the eight panel types, the text budgets, the
  jargon-and-bracket rule, and the accounting for a page.
- `polity/audit/PEDAGOGY-REVIEW-01.md`: the student view, the sketch bank, the recall
  questions.
- `polity/audit/COMPLETION-PLAN-01.md`: the phase and round structure. Copy the shape,
  not the chapter-01 content.
- `polity/work/02/`: the master blueprint, the extracted facts, the visual plan and two
  earlier audit reports. Read them before writing your own; two of the earlier reports
  disagree with each other and you should say which one is right.

## 4. The traps that have already cost this project time

1. **A probe pointed at the wrong file measures nothing.** Chapter 01 was read at one
   point through two stub pages, so every number was stable and every number was
   meaningless. Print the file list your scan actually opened.
2. **A metric changed without a version silently rewrote history.** The clarity count
   went 155, 175, 199, 215 across four heads while the rule underneath it changed twice.
   Date the metric.
3. **A gate that is green can still be useless.** 590 clean diagrams coexisted with a
   caption naming the wrong chairman for nine rounds.
4. **A round is not finished until it is audited.** The implementor and the auditor
   reporting different numbers for the same commit is the normal state of this project,
   and the only cure is that both publish the command they ran.

## 5. The one question to ask before every deduction

Would a candidate who read this page once, tired, at eleven at night, be able to write
the answer? If the answer is yes, the page passes even if it is ugly. If the answer is
no, it fails even if every fact is correct.

# Prompt 09 · one unit of work: three movement sheets

This is not a plan and not a stage. It is one job, sized to be finished and
checked. The editor's complaint of 26 October is that the chapter has been
reorganised twice and has not gained a single movement. This file removes every
excuse for that.

Do this, then push. Nothing else.

---

## The job

Write **three movement sheets**, in part 3, in the module that already carries the
pressure from below:

1. **Champaran, 1917**
2. **Kheda, 1918**
3. **Bardoli, 1928**

File: `polity/01c-crown-and-transfer.html`. Section: the existing one on the
pressure from below. Add them in date order. Do not create a new part, a new
module, or a new section number.

---

## The sheet, which is the only form allowed

| Element | Rule |
|---|---|
| the seven field table | Why, How, Who, What happened, Outcome, Cost, What survives. Every field filled. No field is a paragraph |
| the dated beats | three to six, one line each, inside the table |
| one plate | a drawn SVG with labels, or a map. Labelled so it reads without its caption |
| the prose | **250 words maximum**, and only for what a table cannot carry: the grievance in the words of the record, why the method worked, the argument that still divides historians |
| the exam line | one sentence |
| the caption clause | `Drawn by this course from public domain geodata.` on a drawn plate, or the photograph licence on a photograph |

**Do not write a prose page.** A sheet with a full table and no prose is correct.
The editor has already ruled on this: detail yes, prose pages no.

---

## The facts each sheet must carry

Do not invent a section number, a date or a name. Where a number cannot be
confirmed from the shelf, the sheet says so in one clause and does not guess.

**Champaran, 1917.** The indigo system and tinkathia, the three kathas of every
twenty; the planters and the estates; Gandhi's arrival and the method, which was
inquiry before defiance; the committee of inquiry and the evidence it took; the
Champaran Agrarian Act of 1918; the local men who did the work before Gandhi
arrived, Rajendra Prasad and Brajkishore Prasad among them; the cost, which was
process and jail and no deaths; what survives, which is the method and Article 21
as it is read now.

**Kheda, 1918.** The crop failure and the revenue demand; the principle, which was
that a demand may be refused when the crop has failed and the law allows
suspension; the method, which was no revenue and no confrontation; the local
leaders, and the women who came in numbers for the first time; the compromise and
what it did and did not win; what survives, which is the revenue principle and the
first large enrolment of women.

**Bardoli, 1928.** The enhancement, the rate, and who ordered it; the no tax
campaign and the resignations; Patel's organisation and the discipline of the
villages; the inquiry that followed and what it found; the compromise and its
terms; the cost; what survives, which is the technique that 1930 reused.

---

## What is forbidden in this job

- No new planning document, no report, no receipt, no map of ids.
- No renumbering, no split, no structural change.
- No edit inside `polity/audit/`.
- No new section header if an existing section can hold the sheet.
- No movement invented to fill the list: if a fact cannot be sourced, the sheet
  says what is missing and stops.

---

## Done means these four things, and they are checked by command

Run these three lines from the repository root after the commit and paste the
output into your report:

```
grep -c Champaran polity/01c-crown-and-transfer.html
grep -c Kheda polity/01c-crown-and-transfer.html
grep -c Bardoli polity/01c-crown-and-transfer.html
```

All three must print a number greater than zero. Then:

```
python3 tools/nodash.py && python3 tools/check_polity.py && python3 tools/platekit.py --test
```

All three must exit 0.

**The report is five lines**, in the chat and not in a file: the commit hash, the
three counts, the word count of the longest prose block you wrote, and anything
you could not source.

---

## Why this file exists

Two structural stages have landed with fourteen receipts, zero regressions and
green gates, and the chapter still cannot name Champaran, Kheda or Bardoli. That
is a briefing failure and not a competence failure: the earlier brief put six
stages of preparation in front of the prose, so preparation is what came back.
This file removes the preparation and leaves the prose.

When these three sheets are in, the same order is repeated for the next three.
Three at a time, until the thirty are done.

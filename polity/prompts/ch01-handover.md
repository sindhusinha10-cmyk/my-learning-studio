> Superseded in one respect, 27 October 2026: do not merge the auditor branch. Read files
> from it with the fetch and checkout in `polity/prompts/sync-protocol.md`. Everything else in
> this file stands.

# Chapter 01 · the handover, prompt and reference

One file, two parts. **Part A is the prompt.** Copy the block between the markers
into the implementor AI and nothing else. **Part B is the reference**, for the
editor and the auditor, and is not pasted.

Supersedes `prompts/10-handover.md`, which said the same thing in longer form and
is now deleted.

Companions, in this folder: `ch01-unit-of-work.md` (the sheet, in full),
`ch01-scene-system.md` (plates, character cards, sequences),
`ch01-pedagogy-reviewer.md` (the second reviewer). Governing documents, in
`polity/audit/`: `PROMPT-01-MASTER.md`, `STRUCTURE-01.md`, `MISSED-FACTS-01.md`,
`AUDIT-02.md`.

---

## Part A · the prompt

<!-- paste from here -->

Handover, Chapter 01, 26 October 2026.

**Sync first.** Your record of the auditor's branch has been stale twice.

```
git fetch origin +refs/heads/arena/edcf8c4f-mp:refs/remotes/origin/arena/edcf8c4f-mp
git merge origin/arena/edcf8c4f-mp
git rev-parse origin/arena/edcf8c4f-mp
```

The merge is conflict free: since the merge base the auditor has touched only
`polity/audit/`, `polity/prompts/` and `polity/work/01/`, and you have touched only
chapter and book pages. Then read, in this order:
`polity/prompts/ch01-unit-of-work.md`, `polity/prompts/ch01-scene-system.md`,
`polity/audit/AUDIT-02.md`.

**Standing rules.** Push only to `arena/fee670f7-mp`. `polity/audit/` is read only.
One commit per job, with the job named in the message.

**The job. Three movement sheets, and nothing else.**

Place them in `polity/01c-crown-and-transfer.html`, section `p3-s6`, "The pressure
from below", in date order:

1. Champaran, 1917
2. Kheda, 1918
3. Bardoli, 1928

**The form. A sheet, not a page.**

| Field | Content |
|---|---|
| Why | the grievance, with the number or the clause that caused it |
| How | the method: inquiry, no revenue, no tax, the resignation |
| Who | every named person with office and one clause of biography, and the organisation with its year |
| What happened | three to six dated beats, one line each, inside the table |
| Outcome | conceded, refused or suppressed, and the instrument within five years |
| Cost | killed, jailed, fined, dismissed, or the record that there was none |
| What survives | the article, the institution, the memory, or nothing |

Plus one drawn plate with labels, one exam line, and prose of **250 words at
most**, only for what the table cannot carry. A sheet with a full table and no
prose is correct. A prose page is not.

**The facts each sheet must carry.** Where a number cannot be confirmed from the
shelf, the sheet says so in one clause and does not guess.

- **Champaran.** Tinkathia, the three kathas of every twenty; the indigo estates
  and the planters; Gandhi's method, which was inquiry before defiance; the
  committee of inquiry and the evidence it took; the Champaran Agrarian Act of
  1918; the local men who worked before he arrived, Rajendra Prasad and Brajkishore
  Prasad among them; the cost; what survives, which is the method.
- **Kheda.** The crop failure and the revenue demand; the principle, that a demand
  may be refused where the crop has failed and the law allows suspension; the
  method, refusal without confrontation; the local leaders and the women who came
  in numbers; the compromise; what survives.
- **Bardoli.** The enhancement and the rate; the no tax campaign and the
  resignations; Patel's organisation and the discipline of the villages; the
  inquiry and what it found; the compromise and its terms; the cost; what survives,
  which is the technique 1930 reused.

**Forbidden in this job.** No new planning document. No report file. No receipt. No
id map. No renumbering. No structural change. No edit inside `polity/audit/`. No
movement invented to fill a slot. If a fact will not come, write one clause saying
so and ask the editor in three bullets.

**Done is three commands, and they are not negotiable.**

```
grep -c Champaran polity/01c-crown-and-transfer.html
grep -c Kheda polity/01c-crown-and-transfer.html
grep -c Bardoli polity/01c-crown-and-transfer.html
python3 tools/nodash.py && python3 tools/check_polity.py && python3 tools/platekit.py --test
```

The first three must print numbers greater than zero. The baseline today is 0, 0,
0. The tools must exit 0.

**The report is five lines in the chat, no file:** the commit hash, the three
counts, the longest prose block in words, and anything you could not source.

**The queue after this, three at a time, in this order.** Khilafat with
Non-Cooperation as one sheet, then Chauri Chaura, then Moplah. Then Eka, Dharasana
and the interim government of 1946. Then the graft table for Articles 105, 194,
361 and 280. Then the four Madhya Pradesh rows: Sagar and Narmada 1818, Bundela
1842, Tambe 1920, Sunderlal and Modi 1923. Then the eleven women as rows in the
movement register, each with a date.

A plan submitted in place of a sheet is rejected without being read. The auditor
scores one thing now: a probe count that moved.

<!-- paste to here -->

---

## Part B · the reference

### B1. Where the work stands

| | Measured |
|---|---|
| Implementor head | `bc1a3c0`, stage 0.b, no commit since |
| Files | three: 3,149, 22,339 and 56,740 words; 82,228 total |
| Gates | all three green, 39 pages, 578 diagrams |
| Score | 69 of 100, Reject (`AUDIT-02.md`) |
| Facts probed | 241, of which 68 absent and 31 thin |
| Priority one absences | 30 of 30 still absent |
| Baseline for this job | Champaran 0, Kheda 0, Bardoli 0 |

What is already done and verified, and should not be redone: the split into three
parts at 1757 and 1857, with 43 sections moved whole, fourteen merge receipts, and
zero regressions across the probe scan. Figure 55, the reading badges and the three
orphaned images are also fixed.

### B2. Why the prompt is shaped this way

Two structural stages produced fourteen receipts, signature checked block moves and
green gates, and the chapter still cannot name Champaran. The cause is the earlier
brief, which put a shelf manifest, a 900 row fact register, merge receipts, five
ledgers and a split in front of the prose. Preparation is verifiable, so
preparation is what came back.

This prompt therefore has no preparation in it. It names one section, three
movements, one form, three commands, and five lines of report. Everything that
cannot be checked by a command is out of scope.

### B3. The three commands, and what they prove

`grep -c` on the three names proves the sheets exist as text. It does not prove
they are good. That is why the report also asks for the longest prose block: a
sheet that answers in 250 words is compliant, and a sheet that answers in 900 has
ignored the form.

The auditor will run, on the pushed commit: the three greps, the 241 probe scan to
compute the delta, the ten category score, and the three gates. Only the delta is
scored this round.

### B4. What happens if the counts stay at zero

Then the briefing has been shown to work and the failure is the implementor's, and
the auditor will recommend replacing it, in writing, with the measurement attached.
That is the one commitment in this file, and it cuts both ways.

### B5. The section the sheets go into

`p3-s6`, "The pressure from below", is the existing section in part 3 that already
carries the survey of risings and strategies. It is the correct home, because the
three movements are pressure from below on the statute run of 1909 to 1919, and
because adding a new section would renumber everything after it.

If the section turns out to be structurally unable to hold three sheets, the
implementor reports that in the five lines rather than inventing a section.

### B6. The standing documents, by role

| Document | Role |
|---|---|
| `polity/audit/PROMPT-01-MASTER.md` | the contract: 21 parts, 24 acceptance tests, the shelf tiers, the three parts |
| `polity/audit/STRUCTURE-01.md` | the split, the id convention, the migration order, the rulings |
| `polity/audit/MISSED-FACTS-01.md` | 241 facts probed, each with a home section |
| `polity/audit/AUDIT-02.md` | the score of record and the new findings F14 to F18 |
| `polity/prompts/ch01-unit-of-work.md` | the sheet in full, and the 30 sheet list |
| `polity/prompts/ch01-scene-system.md` | plates, character cards, sequences, text rules |
| `polity/prompts/ch01-pedagogy-reviewer.md` | the second reviewer, four areas |

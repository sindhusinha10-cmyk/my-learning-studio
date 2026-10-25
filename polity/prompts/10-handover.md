# Prompt 10 · handover, and the only job that counts

Paste everything between the lines into the implementor AI. It supersedes prompt
09, which said the same thing in longer form.

---

**Handover, Chapter 01, 26 October 2026.**

Your branch is `arena/fee670f7-mp`. Sync it first, because your record of the
auditor's branch has been stale twice:

```
git fetch origin +refs/heads/arena/edcf8c4f-mp:refs/remotes/origin/arena/edcf8c4f-mp
git merge origin/arena/edcf8c4f-mp
git rev-parse origin/arena/edcf8c4f-mp
```

The merge is conflict free: since the merge base the auditor has touched only
`polity/audit/`, `polity/prompts/` and `polity/work/01/`, and you have touched
only chapter and book pages. Read `polity/prompts/09-unit-of-work.md` and
`polity/prompts/08-scene-and-character-spec.md` after the merge.

**Standing rules, unchanged.** Push only to `arena/fee670f7-mp`. `polity/audit/`
is read only. One commit per job, with the job named in the message.

**The job. Three movement sheets, and nothing else.**

Place them in `polity/01c-crown-and-transfer.html`, section `p3-s6`, "3.6 The
pressure from below", in date order:

1. Champaran, 1917
2. Kheda, 1918
3. Bardoli, 1928

**The form. A sheet, not a page.**

| Field | Content |
|---|---|
| Why | the grievance, with the number or the clause that caused it |
| How | the method: inquiry, no revenue, no tax, the resignation |
| Who | every named person with office and one clause of biography; the organisation and its year |
| What happened | three to six dated beats, one line each, inside the table |
| Outcome | conceded, refused or suppressed, and the instrument within five years |
| Cost | killed, jailed, fined, dismissed, or the record that there was none |
| What survives | the article, the institution, the memory, or nothing |

Plus: one drawn plate with labels, one exam line, and prose of **250 words at
most**, only for what the table cannot carry. A sheet with a full table and no
prose is correct. A prose page is not.

**The facts each sheet must carry.** Where a number cannot be confirmed from the
shelf, the sheet says so in one clause and does not guess.

- **Champaran.** Tinkathia, the three kathas of every twenty; the indigo estates
  and the planters; Gandhi's method, which was inquiry before defiance; the
  committee of inquiry and the evidence; the Champaran Agrarian Act of 1918; the
  local men who worked before he arrived, Rajendra Prasad and Brajkishore Prasad
  among them; the cost; what survives, which is the method.
- **Kheda.** The crop failure and the revenue demand; the principle, that a demand
  may be refused where the crop has failed and the law allows suspension; the
  method, which was refusal without confrontation; the local leaders and the women
  who came in numbers; the compromise; what survives.
- **Bardoli.** The enhancement and the rate; the no tax campaign and the
  resignations; Patel's organisation and the discipline of the villages; the
  inquiry and what it found; the compromise and its terms; the cost; what
  survives, which is the technique 1930 reused.

**Forbidden in this job.** No new planning document. No report file. No receipt.
No id map. No renumbering. No structural change. No edit inside `polity/audit/`.
No movement invented to fill a slot. If a fact will not come, write one clause
saying so and ask the editor in three bullets.

**Done is three commands, and they are not negotiable.**

```
grep -c Champaran polity/01c-crown-and-transfer.html
grep -c Kheda polity/01c-crown-and-transfer.html
grep -c Bardoli polity/01c-crown-and-transfer.html
python3 tools/nodash.py && python3 tools/check_polity.py && python3 tools/platekit.py --test
```

The first three must print numbers greater than zero; the baseline today is 0, 0,
0. The tools must exit 0.

**The report is five lines in the chat, no file:** the commit hash, the three
counts, the longest prose block in words, and anything you could not source.

**The queue after this, three at a time, in this order.** Khilafat with
Non-Cooperation as one sheet, then Chauri Chaura, then Moplah. Then Eka,
Dharasana, and the interim government of 1946. Then the graft table for Articles
105, 194, 361 and 280. Then the four Madhya Pradesh rows: Sagar and Narmada 1818,
Bundela 1842, Tambe 1920, Sunderlal and Modi 1923. Then the eleven women as rows in
the movement register, each with a date.

A plan submitted in place of a sheet is rejected without being read. The auditor
scores one thing now: a probe count that moved.

---

## Note for the editor

The baseline was measured here, on the implementor's head `bc1a3c0`: Champaran 0,
Kheda 0, Bardoli 0, Khilafat 0, Chauri 0, Moplah 0, across 82,228 words in three
files. The structural work is done and verified; the content has not begun. This
prompt is sized so that one round produces something that can be counted.

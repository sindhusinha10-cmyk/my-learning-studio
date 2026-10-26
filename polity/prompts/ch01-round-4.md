# Round 4, the conversion pilot, three stations

Dispatch date 27 October 2026. Auditor head `9b785ec`, which carries `AUDIT-08.md`,
`AUDIT-09-research-01.md`, `RULING-01-panels-vs-prose.md`, the adjudicated fact register and
the scanner fix. Implementor head before this round `77f700e`.

This round is not a batch of patches. It is three pages, one per turn, each a complete
visible artefact: a builder script, an SVG, a rendered PNG, and a fact list that I can tick
off without taking your word for it.

---

## Step 0, read the auditor branch, do not merge it

You cannot merge `arena/edcf8c4f-mp`. You do not need to. The full protocol is
`polity/prompts/sync-protocol.md`, which supersedes every earlier instruction to merge.

```
git fetch origin refs/heads/arena/edcf8c4f-mp:refs/remotes/origin/arena/edcf8c4f-mp
git checkout origin/arena/edcf8c4f-mp -- polity/audit/prototypes/clarity_scan.py \
    polity/audit/prototypes/fact_coverage.py polity/audit/AUDIT-08.md \
    polity/audit/RULING-01-panels-vs-prose.md polity/prompts/ch01-round-4.md
```

Then prove it arrived, because two identical lines are the receipt:

```
git rev-parse origin/arena/edcf8c4f-mp:polity/audit/prototypes/clarity_scan.py
git hash-object polity/audit/prototypes/clarity_scan.py
```

Name every path. Never a directory, never `.`, never `git add -A`.

What is waiting for you at `9b785ec`:

- `polity/work/01/33-absent-facts-research.csv`, 24 adjudicated facts, 21 of them writable now,
  with a verdict and a correction note on every row;
- `polity/audit/AUDIT-09-research-01.md`, why each verdict was given;
- `polity/audit/AUDIT-08.md`, the verification of `77f700e`;
- `polity/audit/RULING-01-panels-vs-prose.md`, which settles what a converted page is;
- `polity/audit/prototypes/fact_coverage.py`, the number gate.

The scan fix matters to you directly. When your round 3 work reached zero flags, the scan you
ran died with `IndexError` on `rows[0].keys()`. That was my defect, not yours, and reporting
it rather than patching it locally was right. After the checkout it prints:

```
0 flagged blocks, a clean chapter, header written to polity/work/01/31-clarity-scan.csv
```

Rule for the whole round: `polity/audit/` and `polity/audit/prototypes/` are mine. Read
them, run them, never edit them. Report a defect and I fix it at source.

The facts go in before the panels: write the 21 publishable rows first, in one turn, then
convert. A page built over a wrong date is a page that has to be built again.

## The three stations, and why these three

I am naming them, and I am naming them in order. Take them in this order and do not
reorder, because the order is the test: statute first, event second, region third, from
easiest shape to hardest.

| Round | Station id | Heading as it stands | Size now | Figures |
|---|---|---|---|---|
| 4a | `p3-s13` | 3.13 The Government of India Act of 1935: the constitution India nearly had | 2,717 words, 2 tables, 4 `h3` | 6 svg |
| 4b | `p3-s12` | 3.12 The Communal Award and the Poona Pact, 1932 | 1,860 words, 3 tables, 1 `h3` | 2 svg |
| 4c | `p3-s23` | 4.3 Madhya Pradesh: two ancestries, one state | 4,092 words, 3 tables, 7 `h3` | 3 svg |

**Why not `2.2`, `3.10`, `3.13`.** Because `2.2` and `3.10` already are converted pages.
`page-revenue-1772.svg` is 2.2 and `page-1919.svg` is 3.10, both built by me, both sitting in
`polity/audit/prototypes/`. Asking you to convert them again would not test conversion. It
would test whether you can copy two SVGs, and it would turn a count of 0 of 45 spreads into
2 of 45 on the strength of pages that already exist. A pilot that cannot fail teaches
nothing.

**And a correction to my own record.** In my last message I named `3.23` as the Flag
Satyagraha station. There is no station `3.23`. `p3-s23` is 4.3 Madhya Pradesh, and the
Flag Satyagraha lives inside it as the subsection "The region's own satyagrahas, 1923 to
1931", plus two earlier figures, 124 (Nagpur, Victoria Town Hall) and 129 (Jabalpur, March
1923). That is the second station-map error I have made in this project and you should
check every id I give against `<h2 id=` before you build.

So the pilot covers three shapes, not one shape three times:

- a **statute** page, where every fact is a provision and the page's job is a ledger of
  pillars, plus the fork that never closed;
- an **event** page, where every fact is a date and the page's job is a sequence and a
  comparison of two mechanisms;
- a **region** page, where every fact is a place and a stage, and the page's job is an
  assembly of territory in three movements.

If all three pass, the grammar is proven against every shape the chapter contains and the
remaining 42 spreads are repetition. If one fails, I want to know which shape broke it
before 42 pages inherit the fault.

---

## The method, in this order, per station

Do not begin drawing until step 3 is finished and committed. The fact list is the
instrument; the page is the output.

1. **Extract the fact list.** Read the station as it stands and write one line per fact.
   A fact is a number with its label, a name with its role, a date with its event, a cause,
   a consequence, or a provision with its effect. Aim at the granularity of an exam answer:
   "the Act created provincial autonomy in 1937" is one fact, not three.
2. **Write it to `polity/work/01/42-facts-<station>.csv`** with the header
   `id,fact,type,old_location,new_panel,status`, where `type` is one of
   `number|name|date|cause|consequence|provision`, `old_location` is the `h3` or table the
   fact came from, and `status` is `planned` at this point.
3. **Count before you draw.** Print three totals: facts extracted, numbers extracted,
   named persons and places extracted. Commit the CSV. If the CSV has fewer than 40 rows
   for `p3-s13`, 30 for `p3-s12` or 60 for `p3-s23`, you have extracted a summary rather
   than a fact list; go back.
4. **Allocate every fact to a panel.** Fill `new_panel` for every row before drawing. A row
   with no panel is a fact you have decided to lose, and the answer to that is a new cell,
   not a note to me.
5. **Draw.** Builder script first, in
   `polity/audit/prototypes/` style: `build_page_<slug>.py`, an `if __name__ ==
   "__main__"` guard, output paths relative to the script's own directory, no import-time
   work. Every builder so far has needed that guard; do not repeat the mistake.
6. **Render and look at it.** `pip install resvg-py --break-system-packages` then render to
   PNG at 1.5 scale and open the PNG. An unrendered SVG is an unchecked drawing. Fonts are
   DejaVu only; Devanagari will render as tofu, so Hindi stays in HTML text.
7. **Tick the list.** Set `status` to `placed`, with the panel id, for every row you can
   find on the page. Any row you cannot find is a failure of the page, not of the list.
8. **Replace the prose, do not delete it.** The station body becomes: the page (as a
   figure or an inline SVG), the two sentence rails, the answer box, and the existing BY
   HAND block. Nothing else. The old prose survives in git history and in the fact list,
   which is the point of the fact list.

---

## What goes on each page

Frame and grammar: `polity/prompts/ch01-page-system.md`, sections 2 to 5. Page 1240 by
1754, margin 36, twelve columns of 88 with gutter 10, panel header 26, the eight types and
no ninth, the text budgets enforced by the builder. The two prototype pages,
`page-1919.svg` (ten panels, 2,614 words to 848) and `page-revenue-1772.svg`, are **grammar
references only**. Read them for the layout and the panel spine. Do not copy their coverage: I
measured both against their own stations and they drop 13 and 12 numbers respectively. They
prove the grammar, not the no fact lost rule. See `polity/audit/RULING-01-panels-vs-prose.md`.

One page per station. One glossary and one answer box per page. Two sentence rails maximum.

**4a, `p3-s13`, the Act of 1935.** Suggested spine, six to eight panels:

- **Matrix**, the 14-row "pillar by pillar" table, one row per pillar, one cell per change,
  previous value struck through and the new value beside it only where the station supports
  a previous value;
- **Fork**, the All India Federation, and the split that never happened, labelled with the
  date it was due and the reason it lapsed;
- **Ladder**, dyarchy 1919 to provincial autonomy 1937, one rung per power actually
  transferred, each rung naming the subject;
- **Ruler**, the three experiments and the direction of travel;
- **Tile**, the four or five numbers the question turns on, each labelled;
- **Ledger**, what the Act contained against what it did not, because "why the federation
  never formed" is a standing question;
- glossary, answer box, and the existing 250-word BY HAND answer as the rail pair.

**4b, `p3-s12`, the Award and the Pact.** Five to seven panels:

- **Ruler**, the sequence inside 1932: the Award, the fast, the negotiations, the Pact, then
  the Act of 1935 as the consequence; every tick dated;
- **Matrix**, "two ways of protecting a minority", every cell filled, because this is the
  comparison the paper tests;
- **Ledger**, seats reserved out of the general electorate, the 10-row Pact table as a
  ledger rather than a table;
- **Fork**, separate electorate against joint electorate with reserved seats, labelled with
  who gained what;
- **Tile**, the seat numbers, from the station only;
- glossary, answer box.

**4c, `p3-s23`, Madhya Pradesh.** Seven to nine panels. This is the hardest and the last
for a reason:

- **Flow**, the British half assembled in three stages, each stage a box with its date;
- **Matrix**, British half against princely half, criteria in rows, the merger instrument in
  the cells;
- **Ruler**, the region's satyagrahas, 1923 to 1931, with Nagpur and Jabalpur named and
  dated, which is where the Flag Satyagraha belongs;
- **Ruler or Flow**, the three dates that make the state, 1950, 1956 and 2000, each with the
  thing that changed;
- **Ledger**, what the State Commission asks against what the region supplies;
- **Tile**, area, districts, divisions, population, from the station only;
- glossary, answer box, and the 10-mark BY HAND answer.

Every named place must be shown and not only named, per the standard: a map cell, a
positioned label, or a labelled tick on a ruler. If a place has no position on the page, it
is not shown.

---

## Acceptance, per station, all six or it does not count

1. **No fact lost.** Facts out equal facts in, proven by the CSV, not by assertion. Every
   row `placed`.
1a. **The number gate.** `python3 polity/audit/prototypes/fact_coverage.py <chapter.html>
   <station-id> <page.svg>` must exit 0. It reports every numeral in the station's prose and
   tables that is not on the page; it excludes figure references and it over-reports page
   furniture and list numbering, so read each line rather than the total. A genuine missing
   number is a cell to add. This is the test that decides, and it is new, and both of my own
   model pages fail it. Run it against the tree **before** conversion, at `77f700e` or later,
   never against the converted tree: a stub compared with its own page passes every time.
1b. **The station keeps its parts.** Page, two rails, glossary strip, answer box, BY HAND
   block. A page without an answer box is a poster, not a station.
2. **Words.** Report before and after. Target: `p3-s13` 2,717 to 900 or fewer, `p3-s12`
   1,860 to 700 or fewer, `p3-s23` 4,092 to 1,100 or fewer. If the page needs more, say so
   and say which panel overflowed, do not silently keep prose.
3. **Budgets.** No cell over 12 words, no label over 5, no arrow over 3, no title over 6, no
   gutter note over 15, no rail over 20. The builder should refuse to draw an overflow,
   which is cheaper than a review round.
4. **Panels.** Eight types or fewer per page, type named in the report with a count, the Z
   order stated, no panel under 45 per cent fill.
5. **Numbers.** `python3 tools/numbers_agree.py --strict` must report 0 new disagreements for
   the stations you touched. Three numbers carrying a second label was the defect caught
   last round; expect it again in a 14-row pillar matrix.
6. **The gates.** `python3 tools/check_polity.py` clean, `python3 tools/nodash.py` clean,
   `python3 polity/audit/prototypes/clarity_scan.py .` at 0 flags. Panels do not excuse a
   gate.

Plus one judgement no tool makes: **the page read in a Z, without its caption, must tell a
candidate what happened.** If it needs the prose to be understood, it is a diagram of the
prose, not a replacement for it.

---

## Stop rule

One station per turn. Three turns. At the end of each turn the PNG is rendered, the CSV is
committed, and the report is four lines: facts in, facts out, words before and after,
panels by type.

If `p3-s13` takes the whole turn, that is a good turn. Do not start `p3-s12` in the same
turn to show progress. Two half-pages are worse than one whole page, and the second page of
a rushed pair is where the lost fact always is.

If a station cannot be done in one turn without unpicking a rule, stop and say which rule,
with the panel that broke. That is a finding, and I would rather have it than a page.

---

## Escape hatch

You will hit facts the station does not settle, especially in 4c where the merger dates of
individual princely states are unevenly documented. Do not invent and do not paper over.

Mark the cell `to verify`, in the panel, in the same typeface. Then list every such cell in
the turn's report with the station, the panel, and what would settle it. I will send them to
the researcher with the five Madhya Pradesh rows already out. A page with three honest
`to verify` cells is publishable. A page with one confident wrong date is not.

---

## What this round is not

Not the other 42 spreads. Not the drill pages. Not the image layer beyond the three plates
P25 to P27, which stay where they are. Not a prose pass: the chapter has 0 flags and I do
not want them back.

Three pages, in the order named, one per turn.

# Audit 02, Chapter 01, at `bc1a3c0`

Second full audit, 26 October 2026, against the implementor's branch
`arena/fee670f7-mp` at `bc1a3c0`, which carries the merge of the four audit
documents, stage 0.a (the split into three parts) and stage 0.b (the cut at 1757).
Read from the pushed commit, not from a report.

**69 of 100. Reject.** Up one mark from 68, and the mark is not for the story: it
is for hygiene that is now demonstrably better. The structural work is real and it
is verified as fact-neutral, which is exactly what stage 0 was supposed to be. The
chapter is still a statute list with the people left out.

---

## 1. Gates, and what they were run against

Extracted the tree and ran the tools here, not trusting a transcript:

```
python3 tools/nodash.py          exit 0, no dashes on the served surfaces
python3 tools/check_polity.py    exit 0, 39 pages, 578 diagrams, all clean
python3 tools/platekit.py --test exit 0, 7 checks passed
```

No within-file duplicate ids in any of the three parts (19, 80 and 212 ids). The
`ar-*` markers repeat across files, which is legal, because each file is its own
document.

---

## 2. The split, verified

| | Part 1 | Part 2 | Part 3 | Total |
|---|---|---|---|---|
| File | `01a-trading-company.html` | `01b-company-rule.html` | `01c-crown-and-transfer.html` | |
| Words | 3,149 | 22,339 | 56,740 | 82,228 |
| Figures | 9 | 38 | 92 | 139 |
| Plates | 4 | 18 | 42 | 64 |
| Images | 3 | 14 | 34 | 51 |
| Tables | 0 | 13 | 45 | 58 |
| Sections | 2 | 10 | 31 | 43 |
| Badge | 15 min | 118 min | 280 min | |

The old addresses are redirect stubs of about 1.7 KB each, which is correct.

**The neutrality claim checks out, and this is the most important result in this
audit.** I ran the same 241 fact probes against the three new files and compared
the status of every row with the register of 26 October. Result: **zero
regressions**. Nothing that was present before the split is missing after it. One
row improved, from absent to thin: the French rivalry and Dupleix in the Carnatic.

The receipts are of a standard I did not expect: fourteen of them, R8 to R14 for
this stage, each naming the block, the anchor on both sides and the survivor, and
R13 declaring the five blocks that the ruling did not name but that had to cross.
That is the correct response to an incomplete instruction, and it is recorded here
so that the editor knows it happened.

**With one seam defect.** The old `01-historical-background.html` held 1600 to
1853, so it held 1773 and everything after. It now redirects to
`01a-trading-company.html`, which holds 1600 to 1757. Every inbound link to an old
anchor below 1757, including a link to the 1773 station, now lands in a part that
does not contain it. Fix: the two old addresses should serve a three line landing
page, one link per part, or a redirect that reads the hash and routes it.

---

## 3. The scorecard

| # | Category | Now | Was | What moved it |
|---|---|---|---|---|
| 1 | Causal problem statement | 9 | 9 | unchanged, still the strongest axis |
| 2 | Trade and the monopoly | 7 | 7 | 1694, 1712 and 1670 still absent |
| 3 | London government | 9 | 9 | unchanged |
| 4 | Council arithmetic | 8 | 8 | unchanged |
| 5 | Legislature and the lists | 7 | 7 | unchanged |
| 6 | Purse and audit | 5 | 5 | Article 266 is present; 280, the 80th Amendment and the settlement of 1793 are not |
| 7 | Judicature | 7 | 7 | unchanged |
| 8 | The graft | 5 | 5 | unchanged |
| 9 | Subaltern and regional | 4 | 4 | all six movements still absent |
| 10 | Typography and sources | 8 | 7 | figure 55 fixed, badges recomputed, 18 more captions given a kind clause |
| | **Total** | **69** | **68** | **Reject** |

---

## 4. The missed facts, re-probed

241 probed, **68 absent** and **31 thin** against 69 and 31 in the register of 26
October. The single change is Dupleix.

Every one of the thirty priority one absences is still absent: the 1670 charter,
the 1694 Act, the 1712 charter, the four councillors of 1773, the 1,000 pagoda
appeal, the Permanent Settlement, Mangal Pandey, Hazrat Mahal, Hugh Rose,
Dharasana, the interim government, Articles 105, 194, 361 and 280, the 80th
Amendment, Khilafat, Chauri Chaura, Champaran, Kheda, Bardoli, Moplah, Eka,
Sarojini Naidu, Annie Besant, and the four Madhya Pradesh rows.

The 2,700 words that stage 0.b moved are a move. Nothing was added to the story,
and the story is what is missing.

---

## 5. New findings

**F14. The book's reading page does not know the chapter exists.**
`polity/book/read.html` links neither `01a`, `01b` nor `01c`; it still points at
the old address, which is now a redirect stub. Gate 0.6 of the structure file
required this and it is not done. Severity: major, because a reader who enters
through the book rather than the index will not find two thirds of the chapter.

**F15. The redirect lands in the wrong part.** As above. Severity: major for
inbound links, invisible to a reader who starts at the index.

**F16. Part 1 is a part with almost nothing in it.** 2,808 words at the cut, now
3,149 with the additions, two sections, **zero tables**, four plates, against a
budget floor of 9,000 words, six sheets and six plates. The charter age is the one
part where the chapter has no statute to lean on, and it is now the thinnest part
by a factor of three.

**F17. Eighty eight captions still say nothing about what kind of picture they
are.** Improved from 106, and still the defect that lets a reconstruction pass as
a photograph.

**F18. The paragraph band has not moved.** 539 prose paragraphs, 35.1 per cent
inside the 40 to 90 word band, 40 over 120 words. The style note is still not
enforced by any tool.

---

## 6. Better ways to represent the material

Ranked by what it saves. The first item is built and is in the prototypes folder,
because a claim about a picture is worth less than the picture.

### 6.1 The spine plate, built

`polity/audit/prototypes/spine-1600-1950.svg` and its PNG, drawn by
`build_spine_plate.py`. Twenty six rows: the year, what happened, what it changed,
and the 1950 provision that carries it or refuses it, banded into the three parts
with the two seams marked.

What it replaces: the reader's need to hold twenty six dates in mind while reading
three parts. Put it at the head of part 1 as a fold out, and it answers the
question every candidate asks first, which is what the sequence is. It is also the
45 second sketch in its own right: one vertical line, years on the left, articles
on the right, two seams across.

Three rows in it are load bearing and were not on any page before: 1765 against
Article 266, 1793 against Article 50, and 1892 against Article 105.

### 6.2 The movement shelf as a matrix, not thirty pages

Thirty sheets, six columns: grievance, method, who, outcome, cost, survivor. Four
rows visible per screen, or one dense plate of thirty. This is the single largest
word saving in the plan and it is what the editor asked for when he said detail
yes, prose pages no. It also makes the missing movements cheap: six of the eight
mass movements can go in at about 90 words each.

### 6.3 The graft wall, with icons

Six rows, one per power, each with a small icon panel: a mace for privilege, a
shield for immunity, a purse for the fund, a coin stack for devolution. Two
columns of text per row and an arrow between them. I have not drawn it, and the
reason is worth stating: Articles 105, 194 and 361 need their colonial parent
section numbers, and I will not print a section number I have not verified. The
chapter's own 1.19A is the model: it names 1861 section 48, 1935 section 42, and
Articles 123 and 213, and it is right. The wall should be built the same way, after
the four parent sections are read out of the statutes.

### 6.4 Part 1's two missing tables

Part 1 has no tables at all. It needs two: the eight charters and what each one
granted, and the three presidencies with who appointed whom. Both are four column
tables of six to nine rows, and both replace paragraphs that currently carry the
same facts in prose.

### 6.5 Three small matrices instead of one large one

The chapter wide 15 by 6 pillar matrix is a revision instrument. For teaching, cut
it into three: four statutes by six pillars for part 2, three by six for part 3,
and a two row strip for part 1. A reader can hold a four row matrix in mind and
cannot hold a fifteen row one.

### 6.6 Two head to head rails

1919 against 1935, and 1935 against 1950, on the same six criteria in the same
order. The chapter already has the material for both in prose, in 1.19 and 1.20,
and the rails are what a candidate reproduces in the margin.

---

## 7. Conditions for the next audit

Unchanged from the twelve in `FINAL-AUDIT-01.md`, plus three from this one:

13. `polity/book/read.html` links the three parts.
14. The two old addresses route an old anchor to the part that holds it.
15. Part 1 reaches its floor: six sheets, six plates, and its two tables.

The fastest way to raise the score is not more structure. It is the six missing
movements and the eleven women, which between them are worth about six marks, and
which need no new architecture at all.

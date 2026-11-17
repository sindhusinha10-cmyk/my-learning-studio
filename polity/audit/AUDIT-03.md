# Audit 03, the final audit of chapter 01

Head audited: `04f5929`, "Three movement sheets: Champaran 1917, Kheda 1918, Bardoli 1928",
on the implementor branch. Read at `/tmp/ai3`, extracted with `git archive` so the
tree is exactly the commit and not a working copy.

| | |
|---|---|
| Served words, three parts | 84,850 |
| Figures | 142, of which 67 are plates with a declared kind |
| Tables | 61 |
| Gates | all three green (section 2) |
| Probe register | 96 of 241 facts missing or thin, from 99 at the previous head |
| Rubric | **70 of 100** |
| Categories at or below 5 | 3 of 10: purse 5, graft 5, subaltern 5 |
| Verdict | **Reject** |

The previous audit scored 69. One mark has been earned, by the three movement
sheets. Nothing else moved, and one measurement from the previous audit turns out
to have been wrong, which is section 2.1 and the reason this document exists.

---

## 1. What the three sheets earned

They are the best work in the chapter, and they are the template for everything
after them.

**1.1 The template is right.** Each sheet is a single table with the seven fields
in the order set by the brief: Why, How, Who, What happened, Outcome, Cost, What
survives. Each carries a drawn plate to scale: twenty kathas with three in indigo;
sixteen annas with four marked; two bars at 22 per cent and 6.03 per cent. Each
closes with a "For the paper" note that names the mark-earning sentence. No field
is empty, no person acts before he is introduced, and no plate is decorative.

**1.2 The numbers are on the plate, not gestured at.** `69 of 90 patels`, `11 of 35
talatis`, `13 camps`, `4 October 1917`, `6.03 per cent`. A reader can check the
plate against the statute without reading the paragraph.

**1.3 What the sheets moved in the register.** Exactly three probes:

```
Champaran, 1917   absent -> worked
Kheda, 1918       absent -> worked
Bardoli, 1928     absent -> worked
```

Three of the six named movements are now in the chapter. Khilafat, Chauri Chaura and
Moplah read zero in `01c`, and Khilafat is a locked plate with Non-Cooperation.

## 2. The measurement that was wrong

**2.1 The probe was reading stub pages.** The scan at
`polity/audit/prototypes/missed_facts.py` had two hardcoded paths,
`polity/01-historical-background.html` and `polity/01b-crown-rule.html`. On the
implementor branch those two files are 1.7 KB stubs left behind when the chapter
split into `01a`, `01b`, `01c`. The scan therefore measured two redirects, ignored
its own argument, and wrote the same numbers for every tree it was pointed at. The
"zero regressions" line in the previous audit was produced by that bug and should
not be trusted.

Fixed in this audit: the scan now takes a tree root, reads the three split parts,
falls back to the combined file only for the pre-split layout, and writes its CSV
outside the repository when it is pointed at a foreign tree. Re-run at both heads:

```
bc1a3c0  checked 241 facts: absent 68, thin 31, worked 142   missing or thin 99
04f5929  checked 241 facts: absent 65, thin 31, worked 145   missing or thin 96
```

The three-sheet delta above is the only change between the two heads. Every other
number in this document is now measured on the tree it names.

**2.2 The clarity count rose, and the rate rose slightly.** 155 flagged blocks at
`bc1a3c0` over 82,228 words, 18.9 per ten thousand. 175 flagged blocks at `04f5929`
over 84,850 words, 20.6 per ten thousand. The new sheets are themselves clean; the
rise is that the backlog in the old table cells was not touched while the base grew.
The worst block in the chapter is unchanged and is not in the new work:

> `p2-s6`, a single cell of 112 words: "(a) The Company may raise its dividend to ten
> per cent ; (b) the Board of Control and its staff are paid from Indian revenues ;
> (c) after expenses, interest, dividends and salaries, the Company must pay the
> British government £500,000 (five lakh pounds) a year out of the Indian surplus..."

That is an Act's financing clause written as one sentence, and it is the same fault
as the revenue heading the editor named.

## 3. The gates

```
python3 tools/nodash.py           exit 0, no dashes on the served surfaces
python3 tools/check_polity.py     exit 0, 39 pages, 584 diagrams, all clean
python3 tools/platekit.py --test  exit 0, 7 checks passed
```

Three gates green, and they are genuine: the live pages carry zero dash codepoints,
against 7,894 in the source and archive material that is not served.

A green gate is not a verdict, and these three have never been able to see the
things this audit deducts for: a fact that is absent, a table cell doing the work of
five clauses, a caption that misdescribes its own plate.

## 4. The rubric, with the evidence for every mark

| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Causal problem statement | 9 | all seven anchors present: 1772, 1857, 1909, 1919, 1935, 1942, 1946; every Act has a section with a why, a date and a named actor |
| 2 | Pillar 1, trade and commercial extinction | 7 | 7 of 9 required items present; **1694 and 1712 absent** from the served text, so the interloper Act and the post-union charter are missing from the sequence they belong to |
| 3 | Pillar 2, London home government | 9 | Court of Directors, Board of Control 1784, legislative member 1853, Secretary of State 1858, Council of India, and both 1919 and 1935 routings stated; the two-master mechanism is drawn |
| 4 | Pillar 3, executive council arithmetic | 8 | council of four 1773, override clauses 1781 and 1784, council of three 1786, 1853 separation, 1919 dyarchy, 1935 council of three, 1947 adaptation, all with numbers |
| 5 | Pillar 4, legislature and federal dynamic | 7 | every required statute present, but three of the densest cells are 54 to 73 word inventories, and the three Lists are stated in a cell rather than drawn |
| 6 | Pillar 5, purse | 5 | **Article 270 and the 80th Amendment absent**; 10 of 12 required items present; the 1935 Auditor General and Article 148 are there, the devolution line is not |
| 7 | Pillar 6, judicature | 7 | 10 of 11 present; **Article 215 absent**, so the High Court's own power of superintendence is named nowhere |
| 8 | The constitutional graft | 5 | **Article 361 absent**; 8 of 12 probes missing or thin; the chapter's stated purpose is the graft and the graft is its thinnest section |
| 9 | Subaltern and MP footprint | 5 | three of six movements landed; **19 of 30 movement probes and 14 of 15 women probes missing or thin**; MP register 7 of 22 missing; Khilafat, Chauri Chaura and Moplah at zero |
| 10 | Typography and source discipline | 8 | zero dash codepoints on the served surfaces; but the paragraph band is 28.8 per cent inside 40 to 90 words, 66 of 142 captions carry a kind clause, and Pandey is named nowhere as a source |

**70 of 100. Verdict: Reject**, on the charter's own band. Three categories sit at 5,
which is "a required element is missing" and not "the treatment is thin". The gap to
75 is six marks, and the shortest route is the three categories with a named absent
article.

## 5. What the sheets got wrong

Three defects, all in text that the plate or the caption asserts.

**5.1 A sentence that inverts its own fact.** The Champaran plate reads:

> "The other seventeen, eighty five per cent of the holding, grew the tenant the food
> he ate."

The arithmetic is right (17 of 20 is 85 per cent). The sentence is broken: it says
the holding grew the tenant. The repair keeps the fact and fixes the grammar: "The
other seventeen kathas, 85 per cent of the holding, grew the food the tenant ate."

**5.2 A provenance clause that is not true.** All three plates carry the same
caption clause: "Drawn by this course from public domain geodata." The plates are
twenty katha squares, sixteen anna squares and two percentage bars. There is no
geodata in them. A caption that claims a data source it does not use is the same
offence as a generated image used as evidence, and it will teach the implementor
that the clause is boilerplate to be pasted.

**5.3 A name in the wrong box.** The Bardoli plate lists "Broomfield, Maxwell" under
the inquiry of 1928 to 1929. Maxwell was the revenue officer whose enhancement was
challenged; he did not sit on the inquiry that cut it. The row needs one name and one
office, or two rows.

One item needs a decision rather than a repair: the Kheda plate states the rule as
"four or fewer annas", where the revenue rule the campaign argued over was a yield
below one quarter. The difference is one word and it is the word the case turns on.

## 6. What the chapter cannot pass without

Ranked by marks per hour, because the verdict is six marks away.

| Rank | Item | Marks it can move |
|---|---|---|
| 1 | Article 361, the Governor's immunity, with its 1950 parent clause | graft 5 to 7 |
| 2 | Article 270 and the 80th Amendment, on one devolution line | purse 5 to 7 |
| 3 | Khilafat with Non-Cooperation as the locked single plate, then Chauri Chaura and Moplah | subaltern 5 to 7 |
| 4 | The women's rows: 14 of 15 missing, including the 1917 deputation and the 1942 women's detachments | subaltern, with 3 |
| 5 | Three family names for the MP register: Mhow 1923, Gadar, jungle satyagraha | subaltern, with 3 |
| 6 | Article 215 in the judicature pillar, one sentence | judicature 7 to 8 |
| 7 | 1694 and 1712, one sentence each in the trade sequence | trade 7 to 8 |

The BY HAND block is not in that table, because no score can be earned for it yet:
the chapter has **0 of 43**. It is required by
`polity/prompts/ch01-writing-standard.md`, and its absence is now a gate rather than
a mark, because a candidate cannot carry 84,850 words into a hall.

## 7. Answers to the two questions asked with this audit

**Does the station plan cover every Act?** Yes for the fifteen statutes, no for the
instrument the chapter starts with and the one it ends with. Every Act from 1773 to
1947 gets the same shape: the nine field dossier, the pillar delta, the plate, the
exam trap, the 1950 link. The charter of 1600 is a station on the spine plate but
has no dossier row, and the 1950 Constitution, which is the terminal instrument and
the object of the graft, has no dossier either. Two rows are missing from the
station list, and this is why section 4 scores the graft at 5.

**Is anything left after this for chapter 01?** Four things, and they are not small.
The 43 BY HAND blocks. The last of the four pillars: the purse, which is the chapter's
weakest number. The graft, which is the reason the chapter is written. And the
movement sheets after the first three, with Khilafat, Chauri Chaura, Moplah, Eka,
Dharasana and the interim government still at zero.

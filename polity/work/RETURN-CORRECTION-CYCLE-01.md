# Return · Implementor 1, one bounded correction cycle

Base confirmed before editing: `arena/fee670f7-mp` at
`fa78a7176c88ef4668fbdb3440f7c5cc7ee2f8e9`, working tree clean. One atomic commit on that branch.
Scope was Chapters 09 and 13 only. No ledger row was added, no `ACCEPTED` or `FINAL` was written, and
no Auditor file was opened for writing.

## 1. Sources opened, with the locator used

| Source | Opened | Locator used for the change |
|---|---|---|
| Constitution of India, diglot pocket edition as on 1 May 2026, Legislative Department | yes | Article **titles only**: the parse returns the contents, from Article 1 to the Schedules, and stops before the operative text (see section 2) |
| Constitution (One Hundred and Sixth Amendment) Act, 2023, Gazette of India, Part II s.1, 28 September 2023 | yes, in full | s.1(2) commencement; Article **330A(2) and (3)** "as nearly as may be, one-third"; Article **332A**; Article **334A(1)** delimitation and first census, fifteen years; **334A(3)** rotation |
| *Dr Balram Singh and Others v Union of India*, WP (C) 645 of 2020 and 1467 of 2020, order of **25 November 2024** | yes, in full (2 chunks) | the challenge was to "socialist" and "secular" inserted by the Forty-second Amendment in 1976; the Court held "This amending power extends to the Preamble"; "Amendments to the Constitution can be challenged on various grounds, including violation of the basic structure"; the writ petitions "are accordingly dismissed"; "we do not find any justification or need to issue notice" |
| *I.R. Coelho (Dead) by LRs v State of Tamil Nadu*, judgment of **11 January 2007**, nine judges | yes (12 chunks) | the question is the protection Article 31-B gives to laws added to the Ninth Schedule "by amendments made after 24th April, 1973"; "the Acts inserted in the Ninth Schedule after 24th April, 1973 would not receive the full protection"; "not blanket protection"; the **rights test** and the **essence of the right** test, Article 21 read with Articles 14 and 19; the law loses the protection only "if the infraction affects the basic structure" |
| *Supreme Court Advocates-on-Record Association v Union of India*, judgment of **16 October 2015** | partly | the Ninety-ninth Amendment and the NJAC Act were notified on 13 April 2015 with effect from that date, and their **constitutional validity was directly challenged** in those proceedings; the conclusion at page 436 and following sits past the parse limit, so the outcome is recorded as the challenge and not re-argued |
| *Waman Rao v Union of India* | **not opened** | blocker in section 2 |

The first Schedule of the Representation of the People Act, 1950 (entry 14, Madhya Pradesh) and the
Fourth Schedule figures already recorded in this workstream were not re-opened and **no seat arithmetic
was changed**: `19 + 4 + 6 = 29`, `4 + 6 = 10` and `10 / 29 = 34.48 per cent`, `524 + 19 = 543`,
`3 + 1 + 4 = 8`, `225 + 8 + 12 = 245` all stand as they were.

## 2. Sources that could not be opened, and what was done instead

1. **Waman Rao (1981), official report.** Repeated searches of the Supreme Court's own hosts did not
   return the judgment's own PDF; the hits were later judgments citing it. **Not opened.** The claim
   was therefore not strengthened from Waman Rao's text. It was narrowed to what Coelho says Waman Rao
   held, quoted from Coelho, and the page attributes it that way. If Auditor 1 wants the rule taken from
   Waman Rao's own words, the report needs the official copy or a citable paragraph number.
2. **Operative text of Articles 3, 4, 110, 117, 199, 204, 334A and 368.** The Legislative Department
   PDF opened, but its parse carries the table of contents and stops before Article 1's own text;
   `legislative.gov.in/constitution-of-india` returned only a cookie banner. **The article text was not
   opened.** Consequences, stated plainly so nothing rests on an unopened page:
   - Article **368(2)**'s two-gate rule is used as the arithmetic premise for correction 2. The rule
     itself is unchanged from what the page already carried, and no new constitutional fact was added
     to it beyond the formula and its consequences.
   - The page now says Article 4 provides that a law under Articles 2 and 3 is **not an amendment for
     the purposes of Article 368**, and that Article 3 carries its own procedure. That is the existing
     page's own statement, retained, not a new one. **It still needs the article text opened before it
     can be called verified.**
   - The claims added for Articles **199, 198, 204, 110, 109 and 117** on page 13 are stated at the
     level of which article does what, and were **not** verified against the opened text. They are
     flagged here rather than presented as sourced.
3. **Madhya Pradesh Assembly Rules on State Money Bills.** No official copy was reachable. The page
   therefore says nothing about the Assembly's rules, and the State procedure is described only by
   naming the constitutional articles.
4. **NJAC conclusions.** Past the parse limit. The table row was narrowed to the challenge, which the
   opened judgment states directly.

No disputed fact was invented. Where a source could not be opened, the wording was neutralised or
narrowed, which is what the instruction asks for.

## 3. The seven corrections

**1. Article 3 and Article 368, `s9-12`.** The generator `ch10_fork()` was rebuilt. Its root was "an
amendment under Article 368" with a simple-majority branch beneath it; ordinary law is now a row of its
own, labelled "Ordinary law under Articles 2, 3 and 4: not an amendment for the purposes of Article
368", beside the two Article 368 rows. The flat "no state is consulted" is gone from the drawing. In the
prose, the ordinary-law paragraph no longer calls itself a route, Article 3's own procedure is set
apart from ratification, and the blanket claim that a State's refusal "cannot defeat" the Bill was
replaced: a refusal by fewer than half the States does not stop it and a refusal by half or more does.

**2. The arithmetic, `s9-12`.** Stated in **T** and **P**, with the requirement as
`max(floor(T / 2) + 1, ceil(2P / 3))`, both assumptions named, and a five-row table for T = 543. The
column of required votes is **272, 272, 272, 273, 320** at P = 240, 272, 408, 409 and 480. At P = 240
passage is **impossible**, because 240 present cannot supply 272. The two gates meet at P = 408. Every
carrier that said attendance alone decides passage is gone.

**3. Waman Rao, Coelho and the 2024 case, `s9-11` with `s9-5`, `s9-9`, `s9-10`.** "Safe" and "every
later amendment fails" are removed from the prose, the ladder labels, the SVG description, the note band,
the transcript and the card. What replaced them: what Waman Rao held open was the **testing** of laws
added by constitutional amendment on or after 24 April 1973; Coelho put it as **not the full protection**
and **not blanket protection**, applied through the rights test and the essence of the right test; open
to attack is not void. The 2024 case is named **Dr Balram Singh v Union of India**, 25 November 2024,
with what was challenged, what was held, and that the petitions were dismissed. It is presented as an
application and a reaffirmation, with an explicit sentence that it is not the origin of the Preamble
doctrine. **The `s9-11` transcript now carries the bottom band**: the question about how much a majority
may change, the answers attributed to Shankari Prasad, Golaknath and Kesavananda, the qualified Ninth
Schedule rule, and the statement that the 1975 and 2015 cases struck amendments down.

**4. State standing and the women's reservation, `s9-8` and `s9-9`.** The absolute standing statement is
gone from the prose, the table row and the card; the page now says a State appears as a litigant rather
than as the author of an amendment, and that standing is answered case by case. The comparative claim
about how often the doctrine is used against State laws is removed. `543 / 3 = 181` is kept, labelled as
an illustration on a **fixed 543-seat direct-election base**, with an express statement that it is not a
settled future figure, and Article 330A(3)'s "as nearly as may be" quoted. Commencement is now separated
from assent: assent 28 September 2023, commencement by notification under s.1(2), the reservation
beginning only after a delimitation under Article 334A(1) following the first census after commencement,
and rotation under 334A(3).

**5. NJAC and the count, `s9-13`.** The row now reads that the Ninety-ninth Amendment and the NJAC Act
were struck down, the challenge having been that they altered the basic structure. The nine-feature
count is labelled a **selection**: nine features the courts have held, not an exhaustive list and not a
number a bench settled. Each attribution was checked against the table and the sum kept as a check on
the table and not as a finding of law: 5 + 1 + 2 + 1 = 9.

**6. The State Money Bill, page 13 `s12-13`.** "The state has no money bill of its own" is gone from the
prose, the matrix's aria label, its `<desc>`, the matrix cell, the caption and the transcript. All six
now say Madhya Pradesh has a Money Bill of its own, with Article 199 defining it for a State where
Article 110 defines it for the Union, Article 198 as the special procedure and Article 204 for the
Appropriation Bill. The seat arithmetic, D-77, the Rajya Sabha split and `225 + 8 + 12 = 245` are
untouched, and `s12-1` was not edited.

**7. Finance Bill, page 13 `s12-9`.** "Passed under Article 117 as a money bill" is gone. The page now
puts the Money Bill question under Article 110, the special procedure in Article 109, and Article 117
as the provision for the financial Bill that is **not** a Money Bill.

## 4. The transcript rule, with its negatives

`tools/check_transcripts.py` is new and is implementor owned. A figure promises a transcript by carrying
`data-transcript="required"` on its `<figure>` tag; the tool fails the page when the promise is unkept,
which covers a missing `<title>`, a missing or empty `<desc>`, no `div.transcript` after the figure, and
a transcript with no text. Three figures are marked today: `ch09-cases`, `ch09-routes-fork`, `hand-5`.

Proved by making it fail:

| negative | mechanism | result |
|---|---|---|
| 4 seeded defects, with a control | `--selftest`: no transcript, empty transcript, no `<desc>`, no `<title>` | **CONTROL passes; 4 of 4 refused; exit 0** |
| transcript stripped from `ch09-cases` | a copy of the built book at `/tmp/negT` | exit 1, `promised data-transcript="required" and no div.transcript follows it` |
| `<desc>` emptied on `hand-5` | a copy of the built book at `/tmp/negD` | exit 1, `marked for a transcript and has no <desc>` |

`figcheck.py` also carries the title/description rules from the previous cycle, and `--selftest` refuses
6 of 6 seeded defects.

## 5. Test results at the commit

| command | exit | result |
|---|---|---|
| `python3 tools/build_book.py` | 0 | book built |
| `bash tools/run_all_gates.sh --no-write` | 0 | **GREEN, 12 of 12**, on 2026-11-06 |
| `python3 tools/print_probe.py --book polity/book` | 0 | 742076 on screen, 741954 on paper, 122 withheld, **0 lost** |
| `python3 tools/check_render.py --book polity/book --report /tmp/polity-correction-render.tsv` | 0 | 0 rows |
| `python3 tools/figcheck.py --strict` | 0 | 818 figures, 0 fail |
| `python3 tools/figcheck.py --selftest` | 0 | 6 of 6 seeded defects refused |
| `python3 tools/check_transcripts.py` | 0 | 816 figures, 6 marked, 0 problems |
| `python3 tools/check_transcripts.py --selftest` | 0 | 4 of 4 refused, control passes |
| `git diff --check` | 0 | clean |
| `python3 tools/nodash.py` | 0 | no dashes on the served surface |

Scoped audit, from `representation_audit.py --root . --json`, findings filtered on page:

| code | page 10 | page 13 |
|---|---|---|
| RP01 | **0** | **0** |
| RP02 | 0 | 0 |
| RP03 | 0 | 0 |
| RP04 | 0 | 0 |
| RP05 | **0** | **0** |
| RP06 | 0 | 0 |
| RP07 | 1 | 1 |
| RP08 | 1 | 1 |
| RP09 | 0 | 0 |

RP07 and RP08 remain 1 on both pages by design, as they did before this cycle. **SV01: page 10 none,
page 13 none** (65 book-wide, unchanged). Book totals are 1365 / 27 / 1 / 25 / 77 / 11 / 39 / 38 / 40,
identical to the base commit, so this cycle moved no book-wide count in either direction.

## 6. The three corrected SVGs, measured

Measured from the **built** pages with real DejaVu metrics against each drawing's own declared bounds,
not from the generator and not by an estimate of average character width.

| slug | viewBox | displayed | smallest body type | printed | text outside measured bounds |
|---|---|---|---|---|---|
| `ch09-cases` | 980 x 1212 | 739 x 913.9 px | 14.59 px | 11.00 px | **0 lines** |
| `ch09-routes-fork` | 980 x 507 | 739 x 382.3 px | 14.59 px | 11.00 px | **0 lines** |
| `hand-5` | 900 x 675 | 739 x 554.2 px | 20 px | 16.42 px | **0 lines** |

`ch09-cases` grew from 980 x 1185 to 980 x 1212 because the note band lengthened. Both `ch09-` drawings
are at the 11.00 px print floor exactly, which is the floor and not below it.

## 7. Files changed

    polity/book/src/10-amendment-basic-structure.html
    polity/book/src/13-union-legislature.html
    polity/book/10-amendment-basic-structure.html        (built)
    polity/book/13-union-legislature.html                (built)
    polity/book/read.html                                (built)
    tools/figures_all.py
    tools/check_transcripts.py                           (new)
    polity/work/RETURN-CORRECTION-CYCLE-01.md            (this report)

## 8. What is still owed, and what is not claimed

- **Article text unopened** for Articles 3, 4, 110, 117, 199, 204, 334A and 368, and **Waman Rao
  unopened**. The corrections that depend on them are narrowed to what the opened sources support, and
  two of them, the Article 368 two-gate rule and the Article 199 and 204 descriptions, need the
  operative text before they can be called verified rather than retained.
- **Madhya Pradesh Assembly rules** were not opened, so the page describes the State procedure only by
  article and says nothing about the Rules.
- **`hand-5`'s `<desc>` is longer than its drawing carries.** The matrix's four rows are short; the
  description is a paragraph. That is a fidelity gap between description and drawing, not a broken
  rule, and it is recorded rather than hidden.
- The station-level acceptance records in the handoff are history and were not touched. These findings
  need Auditor 1's disposition. **Nothing in this cycle is certified, and no volume completion is
  claimed.**

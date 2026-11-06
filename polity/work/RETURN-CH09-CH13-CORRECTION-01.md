# RETURN, chapter 09 and chapter 13, one bounded correction cycle

Date 2026-11-07. Branch `arena/fee670f7-mp`. Status `DEV_DONE`. Not `ACCEPTED`, not `FINAL`, and
not a claim of volume completion or publication certification: Auditor 1 disposes of every finding
below.

## 0. The tip this cycle started from

The directive named base `fa78a717`. **The branch tip was `f45df30`**, and it was confirmed before
any file was opened:

    git log --oneline -1   ->  f45df30 Station ceiling: the numbering decision taken, and s2-1 split

`fa78a71` is in the branch's history behind several commits, including the SV01 batches that closed
64 findings and this one. Work proceeded from `f45df30`, and the return commits on top of it.

## 1. Sources opened, and what each one gave

Primary text first, in the order it was read.

| Source | Locator | What it settled |
|---|---|---|
| Constitution of India, diglot pocket edition, 1 May 2026 | `legislative.gov.in/static/uploads/2025/07/88cca69e868e50b217f855be2fb8bdba.pdf`, chunks 0 and 4 | **Blocker.** The rendered text reaches the contents only (5 chunks, 30 page parse). It confirms that arts 3, 4, 110, 117, 199, 204, 368 and 334A exist in the places the pages say, and it gave no operative text |
| Article 3 (as substituted by the Constitution (Fifth Amendment) Act, 1955; Explanations by the Eighteenth) | `indiankanoon.org/doc/1659104/` | The five clauses; the proviso: no Bill "except on the recommendation of the President and unless, where the proposal contained in the Bill affects the area, boundaries or name of any of the States, the Bill has been referred by the President to the Legislature of that State **for expressing its views thereon** within such period as may be specified"; Explanation I, "State" includes a UT in (a) to (e) but not in the proviso |
| Article 4 | reproduced verbatim at `lawsisto.com` and `advgyan.com`, cross-read | 4(1) the First and Fourth Schedules; 4(2) "No such law as aforesaid shall be deemed to be an amendment of this Constitution for the purposes of Article 368" |
| Article 368 | `indiankanoon.org/doc/594125/` | 368(2) two gates in each House; the proviso (a) to (e) and ratification by "not less than one-half of the States"; 368(3), (4) and (5) |
| Article 169(1) | `indiankanoon.org/doc/65814/` | Parliament may create or abolish a Council "if the Legislative Assembly of the State passes a resolution to that effect by a majority of the total membership of the Assembly and by a majority of not less than two-thirds of the members present and voting" |
| Article 82 | `indiankanoon.org/doc/1682669/` | readjustment "by such authority and in such manner as Parliament may by law determine" |
| Article 110 | `indiankanoon.org/doc/72095/` | "contains **only** provisions dealing with" (a) to (g); 110(2) the exclusions; 110(3) the Speaker's decision final; 110(4) the certificate |
| Article 117 | `indiankanoon.org/doc/1704729/` | 117(1) President's recommendation and "shall not be introduced in the Council of States", with the proviso for an amendment reducing or abolishing a tax; 117(3) expenditure from the Consolidated Fund |
| Article 199 | `indiankanoon.org/doc/1862193/` | 199(1)(a) to (g) for a State; 199(2); 199(3) the Speaker of the Assembly final where there is a Council; 199(4) the certificate under art 198 and art 200 |
| Article 204 | `indiankanoon.org/doc/547986/` | appropriation after grants under art 203; no amendment varying amount or destination; no withdrawal except under appropriation made by law |
| Constitution (One Hundred and Sixth Amendment) Act, 2023 | `legislative.gov.in/static/uploads/2025/08/415c4ac11019eeed37d4e87e4e8a6831.pdf`, Gazette of 28 September 2023 | s.1(2) commencement by notification; arts 239AA(ba)–(bc), 330A(1)–(3), 332A(1)–(3), 334A(1)–(4); s.6. "As nearly as may be" is the operative phrase three times |
| *I.R. Coelho (Dead) by LRs v State of Tamil Nadu*, 11 January 2007, nine judges | `api.sci.gov.in/jonew/judis/28469.pdf`, chunks 0, 10, 11 | The Waman Rao recital; "post-Kesavananda Bharati's case or after 24th April, 1973, the Ninth Schedule laws will not have the full protection"; the rights test, "tested on the touchstone of the basic or essential features of the Constitution as reflected in Article 21 read with Article 14, Article 19 and the principles underlying them"; paras 13 to 284 and the absence of guidelines |
| *Supreme Court Advocates-on-Record Association v Union of India*, 16 October 2015, Khehar J. | `api.sci.gov.in/jonew/judis/43070.pdf`, chunk 0 | The bench, the date, WP(C) 13 of 2015, and the challenge as framed: the 99th Amendment and the NJAC Act alter the basic structure |

### The sources that could **not** be opened, and what was done about each

1. **Waman Rao itself.** No official file of (1981) 2 SCC 362 was reachable. The rule the page
   states is therefore taken from **Coelho's own recital of it**, quoted above, and the page says so
   in those terms: what Waman Rao held open was the *testing* of laws added on or after 24 April
   1973. Nothing that depends on Waman Rao's own words beyond that recital is asserted.
2. **The operative order in the NJAC case.** The official PDF is 439 pages and the rendered text
   stops at chunk 7 of 8, around the recusal order; the conclusions at paras 254 to 256 sit at pages
   436 to 438 and are not reachable. The page therefore no longer says "the Ninety ninth Amendment
   and the NJAC Act were struck down". It says what the challenge was and that it succeeded, which
   is what the opened pages and the reported order of the Court support, and this blocker is
   recorded here rather than closed.
3. **The Madhya Pradesh Assembly's own rules on Money Bills.** Not opened. The State Money Bill
   passage is therefore written to Articles 199, 198, 200 and 204 alone, with no claim about the
   Assembly's rules.
4. **Article-level text in the official edition.** Reached through the consolidated reproductions at
   Indian Kanoon and two agreeing reproductions of Article 4, not through the diglot, for the reason
   in the first row of the table. This is a limitation on the source and is reported, not hidden.

## 2. The seven corrections

### 1. `s9-12`, Article 3 and the Article 368 routes — figure `ch09-routes-fork` and the prose

The drawing's root was "an amendment under Article 368" with ordinary law beneath it, and its
transcript read "not Article 368 at all, and no state is consulted".

* The root is now **a change to the Constitution's text**, and the three rows are: ordinary law,
  which is **not an amendment for the purposes of Article 368**; Article 368(2); and Article 368(2)
  with the proviso. The ordinary-law row is not a branch of the Article 368 power at all.
* The blanket claim is gone. Article 3 is stated with its proviso: the President's recommendation,
  and where the proposal affects the area, boundaries or name of a State, a referral to that
  State's Legislature **for its views** within a period that expires.
* **Views are distinguished from ratification** in the prose and in the figure's description: a
  referral is a hearing, ratification is a consent, and the two are counted differently.
* **Examples verified, and two removed.** Verified and kept: Article 3 (a new State), Article 4
  (the First and Fourth Schedules), Article 82 (delimitation), Articles 341 and 342 (the caste
  lists) and Article 169 (a legislative council, which needs the Assembly's resolution first).
  **Removed:** "the official language", because a language enters the Eighth Schedule by amendment
  and not by ordinary law, and "scheduled areas", which could not be verified inside this cycle.

### 2. `s9-12`, the special-majority arithmetic

The formula and the five worked values were already right; what was missing was the statement that
made them checkable. The station now names T and P, prints
`max(floor(T / 2) + 1, ceil(2P / 3))`, states that with T = 543 the first gate is 272, keeps the
table for P = 240, 272, 408, 409 and 480, and says that a House in which P is below 272 cannot pass
the Bill at all. It adds that **attendance is not the measure**: P is members present and voting,
and an abstention is in neither number. The card (`s9-10`) was the carrier that said "543 divided
by 2 is 271.5, so 272 votes are the first gate" with the second gate described only in words, and
it now carries the same formula.

### 3. `s9-11`, the ladder, the Ninth Schedule and the 2024 case

* The ladder is redrawn. The old `F.ladder` drew three text nodes a rung: 30 nodes on a 980 canvas
  against figcheck's ceiling of 26, so the drawing the audit calls a panel rather than a figure was
  also a figure figcheck refuses. It is now one text node a rung, with the rungs, their colours and
  their answers unchanged, and it passes `figcheck.check()`.
* Labels qualified: "entries from 24 April 1973 are open to test" for Waman Rao, "no full
  protection after that date" for Coelho, and the note band says that **open to attack is not the
  same as void** and that an earlier entry is not thereby declared safe in every respect.
* **The transcript now carries every line the drawing prints, including the "WHAT THIS SHOWS"
  band**: the question, the three short answers attributed to Shankari Prasad, Golaknath and
  Kesavananda, the qualified Ninth Schedule rule, and the statement that 1975 and 2015 struck an
  amendment down. That was the defect the auditor named, and the omission is closed.
* The 2024 case is named after the judgment was opened in the previous cycle: *Dr Balram Singh v
  Union of India*, 25 November 2024, the petitions dismissed, no notice issued, Article 368 held to
  reach the Preamble. The page calls it an application and a reaffirmation and says in terms that it
  is not the origin of the doctrine.

### 4. `s9-8` and `s9-9`, State standing and women's reservation

* The absolute standing sentence was already hedged at `f45df30` and stays hedged: standing "is a
  question that the cases answer one at a time; the page does not generalise it". The comparison of
  the doctrine's use against State laws and against amendments is kept as a distinction of
  proceedings, with no claim about outcomes.
* **The 106th Amendment is now stated as the Act states it.** `s9-8` no longer says the Amendment
  "will reserve one third of the 230 seats"; it quotes Article 332A(3), "as nearly as may be one
  third of the seats to be filled by direct election", and records that the Act is **not in force**,
  because section 1(2) leaves commencement to a notification.
* `s9-9` keeps `543 / 3 = 181` **only as a labelled illustration** on a fixed 543-seat direct
  election base, and says in terms that 181 is not a settled future figure, because "as nearly as
  may be" keeps the number open until the delimitation is done. No State rounding and no future
  delimitation result is invented anywhere on either page.

### 5. `s9-13`, the NJAC row and the count of nine

* The NJAC row no longer states the disposal it cannot source from the opened file. It states the
  challenge and that it succeeded.
* The nine are labelled a **selected illustration** in the prose and in the figure: "the selection
  is this page's, and the number is an illustration: no bench has held that the features number
  nine". The sum `5 + 1 + 2 + 1 = 9` is kept, each attribution checked against the row it sits in,
  and the figure `ch09-features` draws the same arithmetic as four bars.

### 6. `s12-13`, the State Money Bill

The station already said the State has a Money Bill of its own at `f45df30`; this cycle completes
the citation. The prose now names **Article 199(4)**: the Speaker's certificate "when it is
transmitted to the Legislative Council under article 198, and when it is presented to the Governor
for assent under article 200". Article 199 is distinguished from Article 110, Article 198 from
Article 109, and Article 204 carries the Appropriation Bill. Nothing is claimed about the
Assembly's rules, which were not opened.

*Preserved, untouched:* `19 + 4 + 6 = 29` with the reserved seats inside 29; `524 + 19 = 543`;
`225 + 8 + 12 = 245`; the Rajya Sabha UT split `3 + 1 + 4 = 8`. `s12-1` was not opened for edit.

### 7. `s12-9`, the Finance Bill

The station distinguished the two categories at base; this cycle supplies the article text. Under
Article 117(1) a Bill making provision for the matters in Article 110(1)(a) to (f) needs the
President's recommendation and **cannot be introduced in the Council of States**, and its proviso
waives the recommendation for an amendment that reduces or abolishes a tax. Article 117(3) adds the
recommendation for consideration where the Bill involves expenditure from the Consolidated Fund. No
sentence on the page now treats every Finance Bill as a Money Bill.

## 3. Every station on the two pages now carries a drawing, and the text is broken up

Ten stations had no figure. Ten new drawings were made, registered and wired in, and each carries
its own `data-transcript="required"`, `<title>`, `<desc>`, `aria-label` and an adjacent linear
transcript:

| slug | station | what it draws |
|---|---|---|
| `ch09-twoquestions` | s9-0 | what Article 368 answers, and what it leaves open |
| `ch09-preamble2024` | s9-5 | the 2024 challenge, holding and disposal |
| `ch09-paperlists` | s9-7 | the two gates as two bars, 123 against 160 |
| `ch09-mpamend` | s9-8 | the four places Madhya Pradesh meets the amending power |
| `ch09-windows` | s9-9 | assent, effect and expiry of the women's reservation |
| `ch09-card` | s9-10 | 272, two thirds of P, half the States, 1973 |
| `ch09-features` | s9-13 | 5 + 1 + 2 + 1 = 9, by case |
| `ch12-clocks` | s12-2 | the permanent House and the five year House |
| `ch12-schedule2` | s12-16 | what the Second Schedule prices, and how each figure changes |
| `ch12-card` | s12-15 | 245, 543, 550, 3 |

`s9-12` was restructured into the shape the brief asks for: an `h3` per route, a bullet list of the
verified items, short paragraphs, the worked table and the drawing. `s9-11`, `s9-13`, `s9-10` and
the four chapter 13 stations it touches gained the drawing each already wanted.

**Measured, every one of the twelve drawings this cycle touched** (canvas 980, page column 739 px):

| slug | viewBox | rendered w × h | smallest printed type | text inside bounds |
|---|---|---|---:|---|
| `ch09-cases` | 980 × 728 | 739.0 × 549.0 | 11.00 px | yes |
| `ch09-routes-fork` | 980 × 580 | 739.0 × 437.4 | 11.00 px | yes |
| `ch09-twoquestions` | 980 × 430 | 739.0 × 324.3 | 11.00 px | yes |
| `ch09-preamble2024` | 980 × 498 | 739.0 × 375.5 | 11.00 px | yes |
| `ch09-paperlists` | 980 × 368 | 739.0 × 277.5 | 11.00 px | yes |
| `ch09-mpamend` | 980 × 308 | 739.0 × 232.3 | 11.00 px | yes |
| `ch09-windows` | 980 × 414 | 739.0 × 312.2 | 11.00 px | yes |
| `ch09-card` | 980 × 410 | 739.0 × 309.2 | 11.00 px | yes |
| `ch09-features` | 980 × 448 | 739.0 × 337.8 | 11.00 px | yes |
| `ch12-clocks` | 980 × 460 | 739.0 × 346.9 | 11.00 px | yes |
| `ch12-schedule2` | 980 × 574 | 739.0 × 432.8 | 11.00 px | yes |
| `ch12-card` | 980 × 410 | 739.0 × 309.2 | 11.00 px | yes |

All are pure vector, no `<image>`, no `<foreignObject>`, no script, no external font and no
remote asset. `check_render.py` measured 420 figures and 12,729 text runs with **0 below 11.00 and
0 unmeasured**.

## 4. The implementor check on a missing transcript, and its seeded negatives

`tools/check_transcripts.py` is the implementor-owned rule: a `<figure>` carrying
`data-transcript="required"` must have a `<title>`, a non-empty `<desc>`, and a following
`<div class="transcript">` whose text is not blank. It was **wired into the gate routine this cycle**
as a reported gate, so it runs on every commit rather than on request.

`python3 tools/check_transcripts.py --selftest` seeds five cases and refuses four:

    CONTROL  a marked figure with a transcript passes
    SEEDED   no transcript     refused: promised data-transcript="required" and no div.transcript follows it
    SEEDED   empty transcript  refused: has a transcript and it carries no text
    SEEDED   no description    refused: marked for a transcript and has no <desc>
    SEEDED   no title          refused: marked for a transcript and has no <title>
    SELFTEST: 4 of 4 seeded defects refused

Whole book: **854 figures on 46 pages, 44 marked as requiring a transcript, 0 problems.**

## 5. Exact exits

    python3 tools/build_book.py                                         0
    bash tools/run_all_gates.sh --no-write       (GATE_DATE=2026-11-07) 0   GREEN, 12 of 12
    python3 tools/print_probe.py --book polity/book                     0
    python3 tools/check_render.py --book polity/book \
        --report /tmp/polity-correction-render.tsv                      0   420 figures, 0 below floor
    python3 tools/figcheck.py --strict                                  0   818 figures, 0 fail
    python3 tools/check_transcripts.py --book polity/book               0   854 figures, 0 problems
    python3 tools/check_transcripts.py --selftest                       0   4 of 4 refused
    python3 tools/nodash.py                                             0
    git diff --check                                                    0

Scoped, both pages, by the Auditor's own instruments:

    representation_audit.py --root .
      RP01  0    (16 introduced by the new transcript paragraphs, then cleared by split_long.py:
                  44 cuts on these two pages, 0 paragraphs left whole, verification passed)
      RP02 27 · RP04 25 · RP05 76 · RP07 39 · RP08 38 · RP09 40
    census_built_surface.py --root polity/book
      SV01  0 · DV01 0 · QP01 0 · FC01 31 · IX01 40 · LS01 25 · MD01 12 · PW01 2 · RF01 31 · SC01 7

Every class is at or below its value at `f45df30`, and RP05 improved from 77 to 76 in the previous
cycle. **No class rose.**

Two interim failures were created and fixed inside this cycle, and are recorded because a report
that hides them is worth less than one that does: the first drawing of the ladder set its rungs at
12 units on a 980 canvas, which renders at 9.00 px on the page column and put 10 runs under the
11 px floor (`check_render.py` exit 1); and the ten new figures first carried six labels or fewer,
which RP09 refuses as a titled box (RP09 46 against a baseline of 40). Both were measured, corrected
and re-measured, and the numbers above are the re-measurement.

## 6. What is still wrong, stated rather than buried

* **Five stations on these two pages are over the 650 word ceiling**: `s9-8` 717, `s9-11` 870,
  `s9-12` 880, `s12-9` 677, `s12-13` 1079. Three of them were over at base (`s9-11` 891, `s9-12`
  935, `s12-13` 1046) and two rose: `s9-8` from 599, because a drawing and its transcript now sit in
  it, and `s12-9` from 655, because Article 117(1) and (3) were opened and stated. The ceiling is
  not met here; it is not met book wide either, and that scope question is on the record in
  `RETURN-SV01-AND-STATION-01.md` section 6.
* **Waman Rao was read through Coelho's recital**, not from its own file, and the NJAC operative
  order was not reachable in the official PDF. Both are above, in the source table.
* **The rest of the book is not rebuilt to this pattern.** Ten stations got a drawing because they
  had none; the other stations on these two pages that already had one were left as they were,
  apart from the four the corrections touch. "All svg" is not true of the whole book, and this
  return does not say it is.

## 7. Files changed

    polity/book/src/10-amendment-basic-structure.html
    polity/book/src/13-union-legislature.html
    polity/book/10-amendment-basic-structure.html        (built)
    polity/book/13-union-legislature.html               (built)
    polity/book/read.html                               (built)
    tools/figures_all.py                                ten new figures, the ladder redrawn, the fork rebuilt
    tools/run_all_gates.sh                              the transcript rule added to the reported band
    polity/work/RETURN-CH09-CH13-CORRECTION-01.md       this report

One atomic commit on `arena/fee670f7-mp`, pushed only to that branch.

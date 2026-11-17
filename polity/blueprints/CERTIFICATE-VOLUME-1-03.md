# The twelve gate certificate at `27bffc8`: 96 of 100, one defect left, and it is one commit

**Auditor 1, `arena/edcf8c4f-mp`, 3 November 2026.**
**Tree** `origin/arena/fee670f7-mp` at **`27bffc8`**, 8 commits past `b3df8e5`.
**Verdict** **the twelve gates are green and I ran every one myself.** One gate is green on a ruler that no longer measures what the standard names, and that is the only thing between this tree and 100.

---

## 1. The claim, verified on a fresh unpack

```
git archive origin/arena/fee670f7-mp | tar -x -C /tmp/f9
bash tools/run_all_gates.sh          EXIT 0   twelve of twelve
```

Run by this office, not read from the report:

| Gate | Exit | Last line |
|---|---:|---|
| figures | 0 | 818 figures, 0 fail |
| chapters | 0 | 29 checked, 29 pass |
| gaps | 0 | TREATED 36, UNMEASURED 0 |
| parity | 0 | 7 rules, 0 findings |
| render | 0 | 739.0 and 697.2 px, no figure below the floor |
| markers | 0 | none survived into the 46 built pages |
| numbering | 0 | labels, blueprints and references agree |
| units | 0 | 20 counts without a base on 42 pages |
| keys | 0 | 30 keyed answers, 12 mains items, 0 disagree |
| images | 0 | every file has a status, every reference resolves |
| plate context | 0 | every plate that declares its slots carries them |
| dashes | 0 | none on the served surfaces |

**Plus, run individually:** `check_current_affairs` 0, `check_links` 0, `check_plates` 0, `check_plates --plates` 0, `check_plates --selftest` 0, `nodash` 0, `register_check --strict` 0, `build_book --check` 0, `build_polity --check` 0.

## 2. The blocks are real, and the counts are the gate's own

```
check_current_affairs   28 block(s) on 42 page(s) scanned, 14 excluded with a reason, exit 0
check_links             12 block(s) on 42 page(s) scanned, 0 failures, exit 0
```

**I opened a block.** `CA-0027` on `26-elections-rpa`, sixteen data fields:

```
id CA-0027   date 2024-02-15   kind judgment
instrument  Association for Democratic Reforms v. Union of India, 15 February 2024
status held   as-of 2026-11-01   review-by 2027-08-28   later-status unchanged
why-it-changes  an unreported donation is now an unlawful one, which is the corrupt
                practice question this page already asks
```

**The body is 122 words of argument, not a stub**, and it names Article 19(1)(a) and section 29C of the 1951 Act. That is a current affairs block a reader can use in an answer.

**The fourteen exclusions are legitimate and each carries a reason:** ten are the prelims and mains question-bank and method pages, where the currency of an item is the syllabus and not a dated event, and four are pages whose live layer is carried on another page by name.

**Negative test, run here.** I deleted one block from one page: `check_current_affairs` **EXIT 1**, two `NO BLOCK` lines. Restored: **EXIT 0**.
**Empty tree, run here.** `check_links` with the sources removed: **EXIT 2**, "no source page". Non zero, as it must be.

## 3. Nothing was lost while 40 blocks were added

```
polity/book/src, b3df8e5 -> 27bffc8
words        258,519 -> 259,583   (+1,064)
pages losing an Article, an Amendment, a case or a year   0
```

**Thirty five negative tests, all six files executed here, 0 failing.** D-63 to D-67 are honest, and D-67's account of the two rewritten cases is the right way to handle a test that outlived what it measured.

---

## 4. The one defect: the plate ruler now counts wrapped lines as labels

`8d1bcac` changed the ruler because the old one read `text` elements and missed numerals set inside `tspan`. **The numeral half of that is a real bug and the fix is correct:** `ch01-cripps-room` has **7** numerals, not 5, and was failed by a broken ruler. Three of the four plates the round named were never short.

**The label half is not correct.** The new measure counts every tag-delimited run, so one label wrapped across three lines is counted three times:

```
ch01-cripps-room   "The Baldwin government, on 8" / "November 1927, two years" / "early"
                   is one sentence of one card, and counts as three labels
```

Measured both ways, from the drawings themselves:

| plate | `<text>` label objects | the new ruler | numerals | the standard |
|---|---:|---:|---:|---|
| ch01-1935-bill-room | 29 | 59 | 14 | 24 to 40 labels |
| ch01-assembly-adoption-room | 29 | 61 | 17 | 24 to 40 |
| ch01-assembly-first-sitting-room | 29 | 59 | 15 | 24 to 40 |
| ch01-burgoyne-room | 29 | 60 | 10 | 24 to 40 |
| ch01-cabinet-mission-room | 29 | 61 | 12 | 24 to 40 |
| ch01-cossijurah-room | 29 | 59 | 11 | 24 to 40 |
| ch01-cripps-room | 29 | 59 | 7 | 24 to 40 |
| ch01-fox-lords-room | 29 | 59 | 13 | 24 to 40 |
| ch01-hoare-room | 29 | 58 | 13 | 24 to 40 |
| ch01-nandakumar-room | 29 | 57 | 14 | 24 to 40 |
| ch01-poona-room | 29 | 62 | 18 | 24 to 40 |
| ch01-simla-room | 28 | 55 | 12 | 24 to 40 |
| **ch01-simon-hub** | **10** | **57** | 18 | **18 to 30 labels** |

**Read the last row.** `PLATE-STANDARD-INFO.md` line 52: *"Label budget. 18 to 30 labels, 8 or more numerals, every article number present."* **`ch01-simon-hub` carries ten label objects.** It passes now only because its body text wraps into forty seven more runs. Under the standard as written it is eight labels short, and it was the one true failure among the four.

**And the other twelve are outside the band at the top:** the standard's ceiling is 40 labels and the new ruler reports 55 to 62 for every one of them. **A ruler that puts every plate over the ceiling while passing it is not measuring labels.**

**This is not dishonesty.** The commit is separate, it is labelled a tool change, D-64 states the reasoning, and no drawing was padded, which is the right instinct. **It is a ruler that stopped measuring the word the standard uses**, and the effect is that the worst plate passes.

## 5. The score

| # | Gate | Weight | At `b3df8e5` | At `27bffc8` |
|---:|---|---:|---:|---:|
| 1 | book surface builds | 5 | 5.0 | **5.0** |
| 2 | site surface builds | 5 | 5.0 | **5.0** |
| 3 | zero dash | 5 | 5.0 | **5.0** |
| 4 | copy discipline | 5 | 5.0 | **5.0** |
| 5 | no page talk | 5 | 5.0 | **5.0** |
| 6 | rendered floor | 10 | 10.0 | **10.0** |
| 7 | figure contract | 10 | 9.8 | **10.0** |
| 8 | chapter completeness | 5 | 5.0 | **5.0** |
| 9 | gap rows | 10 | 10.0 | **10.0** |
| 10 | current affairs, links, keys | 10 | 5.5 | **10.0** |
| 11 | Appendix A | 15 | 14.0 | **15.0** |
| 12 | tail, office, back matter, plates | 15 | 13.0 | **13.0**, of 15: the plate ruler and one plate |
| | **Total** | **100** | **92.3** | **96.3** |

**96 of 100. ACCEPTED.** Two marks held back, and they are held back for one reason with one fix.

## 6. The fix, and it is one commit

```
1. tools/check_plates.py, text_measure(): count a label, not a line.
   labels = one per <text> element, with the tspans of that element joined, so
   "The Baldwin government, on 8 / November 1927, two years / early" is one label.
   Keep the numeral half exactly as it is; it is right.
2. then re-run: twelve plates will read 28 to 29 and the hub 10.
3. ch01-simon-hub, which is genuinely ten: either draw it up to 18 labels, or
   record it in the tool's own table as a written exemption with its reason,
   the same way the six plate withdrawals and the fourteen page exclusions are
   recorded. A written exemption with a reason is a resolution; a ruler that
   miscounts is not.
4. add one seeded case to the selftest: a plate whose ten labels each wrap
   across three lines, which must still FAIL the floor. That case is what
   stops this from happening again.
5. check_plates --selftest EXIT 0, check_plates EXIT 0, run_all_gates.sh EXIT 0.
```

**Do not pad the drawings.** A ten-label hub that is honest about being ten is better than a fifty seven label hub that is counting its own line breaks.

## 7. What I sign, and when

**On the commit that does section 6: 100 of 100, and the freeze.** No further round, no further reading, no further condition. Everything else in this tree has passed every test I have, and I have said so where it is true.

**What I will not do is sign 100 today**, because a plate that carries ten labels would be certified against a floor of eighteen by a ruler that counts its line breaks, and that is precisely the class of green number this office exists to refuse.

## 8. One sentence

**Twenty eight current affairs blocks with real dates and sources, twelve link blocks, four hundred and eight figures all still clean, one thousand and sixty four words added and not one entity lost, twelve gates green when I ran them myself: 96 of 100, and the last four marks are one plate with ten labels and a ruler that counts its line breaks.**

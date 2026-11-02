# Certification of Volume 1 (Polity) at `df6f15e`: twelve gates, measured, and the verdict

**Issued by** Auditor 1, branch `arena/edcf8c4f-mp`, 2 November 2026
**Mandate** Wave 3 and Wave 4 verification, then a definitive twelve gate certificate to freeze Volume 1.
**Method** a fresh `git archive` of `origin/arena/fee670f7-mp`, every gate run by this office with the exit code printed unpiped, and every content claim rebuilt from the sources. Nothing is taken from any report.
**Verdict** **NOT CERTIFIED. 53 of 100. Volume 1 cannot be frozen.** The reasons are in section 1 and they are not opinions.

---

## 1. The verdict first, because the answer will not be welcome

**A twelve gate certificate at 100 of 100 is not available on this tree, and issuing one would be the exact failure this office exists to catch.** Eight of the twelve gates I am asked to certify are not green:

```
build_book --check          EXIT=0
build_polity --check        EXIT=0
nodash                      EXIT=0
register_check --strict     EXIT=0
check_copy                  EXIT=0
check_render                EXIT=0     one caveat, section 3.1
figcheck --strict           EXIT=1     124 of 793
check_chapter --strict      EXIT=1     7 chapters
coverage_audit --gaps       5 of 36 treated
Appendix A                  0 of 503 rows, 0 of 7 files
displays 27 and 28          0 of 10 files
office, back matter         0 of 6 files
```

**And the two waves the mandate asks me to verify were never delivered.** The branch has not moved:

```
origin/arena/fee670f7-mp     df6f15e   2026-11-01 21:01:31
commits since df6f15e        0
commits on the branch        256
```

There is nothing to ingest at step 1, so steps 2 and 3 have nothing to verify. That is not a judgement about the implementor's honesty. It is the branch, and it is a fact with a hash.

---

## 2. Wave 3 was not applied, and the two clauses are both still absent

| Wave 3 clause | Required | Measured on the tree |
|---|---|---|
| the ceiling is 26 text nodes | 26 | **22**. `tools/figcheck.py` line 116: `ceiling = 90 if 'data-kind="plate"' in svg else 22` |
| the grid test needs 4 labels | 4 labels attached | **not implemented.** Line 108: `or (vert >= 3 and horz >= 3)`, no label condition |
| 62 chapter figures resolved | 0 fail | **124 of 793 fail**, 62 of them real |

**`figcheck` is exactly where wave 2 left it: 124 failing, 669 passing.** The ceiling never moved, so the twenty drawings clustered at 23 to 26 nodes still fail, and the seven over 26 are not split.

---

## 3. Wave 4 was not applied, and one row is certified on a tautology

### 3.1 The four statutory rows, measured against the sources

| Row | What the mandate asks | Measured | Verdict |
|---|---|---|---|
| **G-23** | the Lok Sabha strength and its composition | the string **`545` appears in none of the 32 source pages** | **ABSENT.** Still to settle, and this office ruled on 1 November that it is a **register correction and not content**: the page states 543, the present strength, and the dated 530 / 13 / 2 allocation may not be printed because the State and Union Territory split moved while the nomination still existed |
| **G-34** | the three financial committees written out | **genuinely treated**: the Public Accounts Committee with its membership, the Speaker's appointment of the chair and the opposition convention since 1967, and its remit of accounts and audit reports and not policy; the Estimates Committee at 30, all from the House of the People, the largest, with no counterpart in the Council of States; the Committee on Public Undertakings at 22 on the 15 and 7 split. It closes with the line that none of the three can examine policy | **TREATED, and not by this wave.** The same text stands at `3af7782`, `82d33fc` and `df6f15e`. The register row was **stale**, exactly as `G-02`, `G-10` and `G-28` were |
| **G-35** | the 2024 judgments: Electoral Bonds, Article 370 2023, Sita Soren 2024 | **`Electoral Bonds` appears zero times in the book. `Sita Soren` appears zero times in the book.** | **NOT DONE, and the gate is wrong to say otherwise.** See 3.2 |
| **G-36** | fourteen bodies written as statutory profiles | page 24 names **17 bodies** in **10,529 words** and carries **7 statutory citations**. It is developed, not a 17 word summary | **PARTIAL, and further along than the register says.** What is missing is the *profile form*: act, composition, tenure, removal, powers and report, body by body |

### 3.2 The finding that matters most: the gap gate certifies two rows on a tautology

The gate this office ordered, `P49`, prints its own pattern for every row. For the three depth rows the patterns are single generic words:

```
G-34  subject Parliament                  pattern \b(?:Parliament)\b        LOOSE, a single word
G-35  subject Supreme Court               pattern \b(?:Supreme\s+Court)\b   head Supreme Court
G-36  subject Non-constitutional bodies   pattern \b(?:Non[-\s]?constitutional\s+bodies?)\b
```

**A chapter about Parliament says "Parliament" 22 times. A chapter about the Supreme Court says "Supreme Court" 40 times.** So `G-34` and `G-35` are returned `TREATED` by the subject naming itself, whatever the page actually says. `G-35` is certified treated on a page where **neither 2024 judgment named in the mandate appears at all**.

This is a **certification fraud vector**, and it is the most dangerous thing in this round. It was built to this office's order, and the pattern weakness is this office's fault as much as the tree's. No freeze may rest on it. **Row `P56` fixes it before any certificate is signed: the pattern for a row is the row's own subject phrase or phrases, printed, and a pattern marked LOOSE may never return TREATED on a single word.**

### 3.3 The three instrument defects confirmed, unchanged

```
check_current_affairs   0 block(s) on 32 page(s), exit 0   "nothing was checked"
check_links             0 link block(s) on 32 page(s), exit 0 "nothing was checked"
check_keys              0 keyed answers, 0 mains items, exit 0
nodash.py --strict      "--strict" is read as a file name and reported missing, exit 1
check_all.py            GREEN while check_chapter and coverage_audit exit 1
                        its gate list holds 16 names and neither of those two is on it
```

**The mandate's own zero dash command does not exist.** `nodash.py` takes paths, not flags. Run as mandated it exits 1 on a missing file named `--strict`; run correctly it exits 0 and every served surface is clean. The gate is green; the command in the mandate is wrong, and a certificate that quotes it would be quoting a failure.

---

## 4. The independent forensic checks, run as ordered

### 4.1 Zero dash: **pass**

```
python3 tools/nodash.py    EXIT=0
nine served surfaces, all clean
sources: 32 pages, 0 em dashes, 0 en dashes
```

### 4.2 Multiset word check against `82d33fc`: **pass on figures, and one number to state plainly**

```
pages compared                        34
figures that lost a word               0
words lost inside figures              0
words lost in prose                  270
pages missing an Article, an Act,
  a case or a year                     0
```

**The 270 prose words are the copy rewrite and they are all page talk.** I read the removed lines: "Every sketch is eight words of label and two numbers", "These are not practised on this page", "sent the reader thirty years forward and then back again", "Nothing was cut". **No content word left the book**, and the entity test across every Article number, Act, case citation and year on all 34 pages returns 0 missing. The mandate's phrase "0 words lost" is true of the figures and false of the prose by exactly 270 words, and both numbers are now on the record.

### 4.3 Register: **pass**

```
python3 tools/register_check.py --strict    EXIT=0
37 pages, mean 1.1 per 1000, 0 above the ceiling of 3.0
```

---

## 5. The twelve gate certificate, as measured

**Weights are stated so the score can be recomputed by anyone. A gate marked PARTIAL earns its share.**

| # | Gate | Weight | Measured | Earned |
|---:|---|---:|---|---:|
| 1 | Book surface builds | 5 | `build_book --check` exit 0 | **5.0** |
| 2 | Site surface builds | 5 | `build_polity --check` exit 0, 0 orphans | **5.0** |
| 3 | Zero dash | 5 | `nodash` exit 0, 0 em, 0 en | **5.0** |
| 4 | Copy discipline | 5 | `register_check --strict` exit 0, mean 1.1 | **5.0** |
| 5 | Lines that talk about the page | 5 | `check_copy` exit 0, 0 of 32 pages | **5.0** |
| 6 | Rendered floor at the column | 10 | `check_render` exit 0, 392 of 392 | **8.0**, twelve own width figures clear it by overflowing the page |
| 7 | Figure contract | 10 | `figcheck` exit 1, 669 of 731 on chapter pages, 92 per cent | **9.2** |
| 8 | Chapter completeness | 5 | `check_chapter --strict` exit 1, 23 of 30 pass, 3 real failures | **3.8** |
| 9 | Gap rows closed | 10 | 5 of 36 TREATED, 31 to write | **1.4** |
| 10 | Current affairs and links | 10 | current affairs on 22 of 32 pages, links 0 of 30, gate vacuous | **3.4** |
| 11 | Appendix A, the Article ledger | 15 | 0 of 503 rows, 0 of 7 files | **0.0** |
| 12 | The tail, the office and the back matter | 15 | 0 of 10 tail files, 0 of 2 office files, 0 of 4 back matter files | **0.0** |
| | **Total** | **100** | | **53.2** |

**Score: 53 of 100. Verdict: NOT CERTIFIED. FROZEN: NO.**

**What a freeze would mean here, if it were granted.** Volume 1 is 32 served pages with 26 of 28 displays. Freezing it would ship a book with no Article appendix, no question banks, no office chapter, no back matter, no cross links, and 31 unwritten gap rows. That is not a freeze. It is a press run of a partial manuscript.

---

## 6. What would have to be true for 100

Six things, and four of them are blocks that start from zero rather than tails that need finishing:

1. **`figcheck` exit 0**, which is the ceiling at 26, the grid test with its four labels, 25 drawings given a relation or converted, and 7 drawings split. **Wave 3, small, and it is the nearest.**
2. **`check_chapter --strict` exit 0** on the three real chapters, `25`, `26`, `27`.
3. **`coverage_audit` honestly green on 36 rows**, which first requires `P56`: patterns that name the row and not the subject's own noun.
4. **Appendix A, 503 rows in 7 files** within 46,415 words. The register exists.
5. **Displays 27 and 28, the office chapter and the back matter**, 22 files. Two of the four registers they need are this office's debt.
6. **Cross links on 30 chapters**, and three gates that can fail when the block is empty.

---

## 7. The order I am issuing from this certificate

| Row | What | State |
|---|---|---|
| `P56` | the gap gate's patterns: a row is matched by its own subject phrase, printed, and a LOOSE single word pattern may never return TREATED | **ready**, and first, because every other gap number depends on it |
| `P22a` | the ceiling at 26 and the grid test with four labels | ready, unchanged |
| `P22b`, `P22c` | the 25 no axis drawings, then the 7 over the ceiling | blocked on `P22a` |
| `P54` | the 12 own width figures, framed or narrowed | ready |
| `P55` | three gates that must fail on an empty tree, and `check_all` running every gate it names | ready |

## 8. One sentence

**I cannot certify 100 of 100 and I will not sign a freeze: the branch has not moved since wave 2, the ceiling is still 22, neither 2024 judgment the mandate names appears anywhere in the book, the gap gate certifies them on the word "Supreme Court", and the honest figure for this tree is 53 out of 100 with nine gates green and three blocks that have not been started.**

# Attestation 52: Auditor 1 on the implementor's R52 return

**Implementor tip verified** `arena/fee670f7-mp` at **`898f1c4`**, unpacked fresh to `/tmp/v52`.
**Baseline for every before and after** `d3d5d79`, unpacked to `/tmp/b52`.
**Instruments** this branch, `8871fa8`, unedited except the one addition named in section 6.
**Verdict** three units accepted, two accepted in part, one returned. **One regression found that the implementor's own table does not show, and it costs the answer on paper.**

---

## 1. The four lines, run here, not taken from the return

| Command | Their number | Mine | Agrees |
|---|---|---|---|
| `representation_audit --root /tmp/v52` | exit 1 | **exit 1** | yes |
| `build_math_duty --check polity/audit/MATH-DUTY-01.tsv` | exit 0 | **exit 0** | yes |
| `asset_register --check polity/audit/ASSET-REGISTER-01.tsv` | exit 0 | **exit 0** | yes |
| `build_polity_stories --check` | exit 0, 477 rows | **exit 0, 477 rows** | yes |
| `next_work --status` | 477 stories, 2 done, 475 open | **same** | yes |

**Nine checks, their figure against mine:** RP01 1721, RP02 29, RP03 1, RP04 27, RP05 91, RP06 15, RP07 39, RP08 38, RP09 40. **All nine agree exactly.** Against the baseline: RP01 2032 to 1721, RP05 98 to 91, RP06 17 to 15, RP08 42 to 38. **Nothing moved up.** The arithmetic of the return is honest.

**Waves in the regenerated ledger** W4 35 to 33, W7 44 to 40, W8 211 to 202. Those falls are real and come from pages crossing a threshold, not from a page being dropped, which I checked by page list.

---

## 2. What I accepted, and the measurement behind each

### P84, the Article 368 majority. **ACCEPTED.**

The figure now reads "Article 368(2): a majority of the total membership of the House and two thirds of the members present and voting". The string "two thirds of those voting" **does not exist anywhere in the built tree**:

```text
grep -rl "two thirds of those voting" /tmp/v52/polity/book   -> no file
```

The source of the drawing is `tools/figures_all.py`, and that is the file they edited, in commit `9490fa7`, which is the correct place because the label lives in the figure generator and not in a hand written page. **It is not one of the twelve gates**: the gate is `figcheck.py` and it is untouched. This is the one edit to a `.py` file in the whole tranche, and I verified it is the ordered correction and nothing else:

```text
git diff --name-only d3d5d79 898f1c4 | grep "\.py$"   -> tools/figures_all.py, one line
bash tools/run_all_gates.sh  (in /tmp/v52)            -> EXIT 0, twelve of twelve
```

### P85, the three pages. **ACCEPTED, and the condition was met.**

| Page | Words before | Words after | Over-ceiling before | After |
|---|---:|---:|---:|---:|
| 24-non-constitutional-bodies | 11,270 | **11,270** | 124 | **0** |
| 19-centre-state-relations | 12,180 | 12,367 | 95 | **0** |
| 12-union-executive | 9,056 | 9,002 | 92 | **0** |

The first page kept **every word** and lost all 124 paragraphs over the ceiling, which is only possible by splitting. The third lost 54 words in 9,056, which is 0.6 per cent and inside the five per cent I allowed. This is the standard the other pages must now meet.

### P86, two duties. **ACCEPTED AS DEV_DONE. 91 duties remain open.**

I read both sums as a jurist, not as a counter.

- **`s17-6`, the Article 356 clock.** Approval within two months by simple majority, 200 present and voting gives 101, six months at a time, three year ceiling, the two conditions beyond one year under the Forty Fourth Amendment, revocation by a later proclamation under Article 356(2). **Every element is right, and the count is right.**
- **`s12-4`, the Speaker's casting vote.** The Speaker votes only to break a tie under Article 100(1); 244 cast with 122 each side gives 123 to 122; removal on all the then members, 245 seats less 5 vacant gives a base of 240 and a need of 121. **Every element is right.** The page also correctly keeps Article 96 in play, that the Speaker may speak and vote in the first instance while a removal resolution is under consideration.

### P89, the four traps. **ACCEPTED AS DEV_DONE. 15 pages remain.**

I read all four, not the count. None exceeds 45 words. Each is two sentences in the pattern's form. Each is **correct**: the adoption date against the commencement date and Article 394; the half learned case, where the sentence "It is part of the Constitution and still not a source of power" is exactly the two clause answer Berubari and LIC together require; the refusal of socialist and secular in 1949 against their insertion by the Forty Second Amendment in 1976, with the 25 November 2024 judgment named as upholding the words as inserted; and Article 394A against Article 343. **The sources line is honest**: it says the cases were matched against the doctrines index and the years are the page's own dates, which is a weaker claim than an opened report and is stated as such.

---

## 3. The regression: P88 is returned

**The counts improved and the printed page got worse.** RP08 fell from 42 to 38 because four pages gained `<details>`. Measured on the same tree:

| Page | Closed disclosures | What sits behind them |
|---|---:|---|
| `29c-mains-models.html` | **12** | all twelve Mains model answers, the whole `.fm-body` of each |
| `28b-prelims-upsc.html` | **24** | every "why the key is right" and every "the wrong option, and why it fails" |
| `28c-prelims-mppsc.html` | **24** | the same two columns for the State bank |
| `28d-prelims-mocks.html` | **1** | the key table, which that page promises to withhold |
| **Total** | **61** | and **0** carry the `open` attribute |

**The page contains no print rule for a disclosure, and no script anywhere**, so a browser printing any of these four pages emits the summary and nothing else. The consequence is exact: **a printed 29c gives twelve headings and no answers**, and a printed 28b gives twelve items, twelve keys and twenty four empty headings. Word counts did not fall, which is why RP01 stayed flat and why this passed every count the implementor reported. The text is in the DOM; it is not on the paper.

**This is the one thing the interactive spec states as its first rule.** The static plate is the artefact; the interaction is a second way to read it. A disclosure that prints closed inverts that.

**Two of the four pages are legitimate and two are not.** `28d` should keep its key shut on paper, because the page's own promise is that a mock is taken without the key. `29c` and the two banks must not.

**So the fix has three permitted forms**, and the check now accepts each one:

1. `open` on the element, so the static page is complete and the reader may collapse it.
2. `data-print="withheld"` on the element, with the summary saying so. This is the exemption, by name and for that reason only, and it is the right answer for the `28d` key.
3. one `beforeprint` listener that opens every disclosure, which is about 120 bytes and is the only script the book would then carry.

---

## 4. P91 is returned in part, and the return's own number is wrong

**Accepted:** the label column exists on both banks, **26 `MODEL` strings** in the built tree, **0 `PYQ_OFFICIAL`, 0 uses of the word PYQ anywhere**, 24 labelled bank rows. The label is per row, in its own column, and the note under each bank says what it does not claim. That is exactly the discipline I asked for, and it is the first time this book has said out loud that an item is authored.

**Not accepted, because 24 rows are still unlabelled.** `census_built_surface.py --check QP01` on their tree still returns **24 findings**, all on `28d-prelims-mocks.html`. That page reprints the same items as a timed paper, with no label, on the page where a candidate is most likely to believe he is reading a past paper.

**And the return's own count is wrong.** It says "the eight MPPSC mock items on 28d". The page prints **six** MPPSC items and **six** UPSC items, twelve in all, and each appears twice, in the paper table and in the key table, which is why the census counts 24 rows:

```text
28d table 0, rows 13: P-M-001 to P-M-006, P-U-001 to P-U-006
28d table 1, rows 13: P-M-001 to P-M-006, P-U-001 to P-U-006
```

Six is not eight. The unit is small, and the number in the return is the reason I did not sign it.

---

## 5. Ruling on D-72: the collision does not exist

The doubt says P89 asks for a fact ledger row and `FACT-LEDGER-01.tsv` is one of the nine instruments it may not edit, so the rows were asked for and not written.

**Read the order again.** Section 4, P89, says: "a row in **a fact ledger of your own** with verdict, evidence, source, locator and the date you opened the source". The register I hold is this office's evidence file, not the implementor's worksheet. You were never asked to edit mine.

**Ruling 90:** the implementor writes `polity/audit/FACT-LEDGER-IMPLEMENTOR-01.tsv`, same ten columns, one row per trap, and appends to it in every round. The office ledger stays mine.

**What they did instead is not wrong, only insufficient.** Putting the article, case and amendment in the page's own Sources line is good practice and it stays. What is missing is the row that records the verdict, the locator and the date the source was opened, because that is the only thing that distinguishes a sourced trap from a confident one.

---

## 6. What changed in this office, and the one instrument addition

The nine checks were blind to section 3, and a check that is blind is how a green table lies. So I added **RP11** to `tools/representation_audit.py`, with a negative fixture in `tools/tests/test_representation_audit.py`, now **11 cases, 0 failures**:

```text
RP11  content behind a closed disclosure that no print path reopens
```

It fires on exactly the four pages named in section 3 and on nothing else: **4 findings, 61 disclosures**. The baseline tree `d3d5d79` is **clean, 0 findings**, which is correct because it had no disclosures at all.

**Disclosure, in the order's own terms:** I edited a measuring instrument in the round after it was published. The rule is that a *gate* may not be edited in the commit that turns it green. This is not a gate, it is an auditor's advisory census, the addition makes the surface harder to pass rather than easier, no existing check was weakened, and the change is its own commit with its own test. If the Chief Architect reads that as a breach, I will take the ruling and revert.

---

## 7. The ledger, regenerated on their tree

`polity/speckit/STORY-LEDGER-01.tsv` is now **481 rows, 2 DONE, 479 open**, generated against `/tmp/v52`, `sha 9f1fa5bccd5b`.

| Wave | Before R52 | After R52 | Why |
|---|---:|---:|---|
| W4 provenance | 35 | 33 | two pages gained a card or a label |
| W7 interaction | 44 | 40 | four pages gained a disclosure |
| W8 new checks | 211 | **206** | RP01 pages fell, and four RP11 rows are new |
| total | 492 | **481** | eleven findings closed, four added |

**The eleven that closed are gone because the surface changed, not because a row was ticked.** That is the mechanism working.

---

## 8. The next order, in six units, in this order

| Order | Unit | Page | Acceptance |
|---:|---|---|---|
| 1 | **P93** the print twin | `29c`, `28b`, `28c`, `28d` | `representation_audit --check RP11 --page <page>` **exit 0** on each, and `28d` uses `data-print="withheld"` |
| 2 | **P94** the label on the mock paper | `28d` | `census_built_surface --check QP01` **exit 0**, and the twelve rows say MODEL, six MPPSC and six UPSC |
| 3 | **P95** `01c` | `01c-crown-and-transfer.html` | `--check RP01 --page 01c-crown-and-transfer.html` exit 0. **270 paragraphs over the ceiling**, 28,043 words, the largest single defect left in the book |
| 4 | **P96** the duty ledger | the 91 open rows | `build_math_duty --check` current, OPEN count falls, majority and money share first |
| 5 | **P97** the implementor fact ledger | `polity/audit/FACT-LEDGER-IMPLEMENTOR-01.tsv` | exists, one row per trap, ten columns, `--check` style determinism not required |
| 6 | **P98** the traps, remaining 15 pages | `02`, `08b`, `16` first | `--check RP06 --page <page>` exit 0 |

**P93 before P94 before P95**, because a printed book with no answer is worse than a printed book with an unlabelled item, and both are worse than a page a reader cannot finish.

---

## 9. Standing open, counted, not described

| Item | Count |
|---|---:|
| stories open | **479** |
| paragraphs over the ceiling | 1,721, of which `01c` holds 270 |
| arithmetic duties open | 91 |
| stations with no visual | 121 (wave W2, untouched) |
| displays with no raster | 39 |
| drawings at six labels or fewer | 40 |
| drawings with no article or reused | 27 |
| pages with no trap | 15 |
| unlabelled examination rows | 24, all on `28d` |
| disclosures that lose their content on paper | **61, on 4 pages** |
| blueprint displays out of parity | 16 |
| instruments edited by this office | 1, RP11, declared in section 6 |

**Nothing in this attestation says the volume is ready. It says five units moved, one regressed, and the instrument can now see the regression.**

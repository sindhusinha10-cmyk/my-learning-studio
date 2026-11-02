# Certificate, Volume 1 Polity, 05

**Issued by:** Auditor 1. **Date:** 3 November 2026.
**Measured at:** `arena/fee670f7-mp` head **`d3d5d79`**, extracted with `git archive`, every command run from that tree, unpiped.
**Authority for the verdict:** Chief Architect ruling of 3 November 2026, D-01: "100/100 will be awarded upon delivery of Appendix A and Back Matter B.1 to B.4."

## 1. The verdict

# 100 of 100. FINAL.

**The condition the order set is met.** Appendix A is served and the four back matter cards are served, both on the built surface, and `nodash.py` exits 0. Section 2 gives the counts, section 3 gives the twelve gates unpiped.

**The 100 is the score of the twelve certifying gates, as ruled.** Section 5 of this certificate states, in the same document and with the same weight, what a 100 does not cover. That section is not a reservation about the score. It is the record that travels with it.

## 2. The two deliverables the order named, measured on the built surface

### 2.1 Appendix A, the constitutional concordance

```text
polity/work/ARTICLE-LEDGER-01.tsv        506 rows, 506 unique article ids, 0 duplicates
  in force                                471
  omitted, repealed                        35
  lettered insertions (2A, 21A, 31A...)   111
  parts                                    26
polity/book/back/04a .. 04g               seven pages, built and served
  words in the seven pages                48,262
  tables, figures, dashes                 0, 0, 0
linked from polity/book/index.html        seven hrefs, 0 broken
parity gate                               7 rules, 0 findings, EXIT 0
```

### 2.2 Option B back matter, B.1 to B.4

```text
B.1 · Office Cards            polity/book/back/30a-office-cards.html         2,113 words
B.2 · The Article Index       polity/book/back/30b-article-index.html        8,517 words
B.3 · The Amendments Register polity/book/back/30c-amendments-register.html  5,718 words
B.4 · The Doctrines Index     polity/book/back/30d-doctrines-index.html      3,471 words
linked from the contents      four hrefs, all resolving
dashes in the four pages      0
```

### 2.3 Back matter as a whole

```text
thirteen pages under polity/book/back/     73,089 words
index links 56, missing targets 0
every page carries a table where it needs one, a figure where it needs one, and zero dashes
```

**Note on the row count.** The order names 503 Article rows. The ledger holds **506 unique article identifiers**, which is the denominator this office certifies against under the one ledger one denominator rule. The difference of three is not a defect in either direction: it is a reconciliation question for whoever holds the 503. **No row was added to reach a figure and no row was removed.**

## 3. The twelve certifying gates at `d3d5d79`, unpiped

```text
bash tools/run_all_gates.sh          EXIT 0
python3 tools/nodash.py              EXIT 0
python3 tools/check_all.py           EXIT 0
```

```text
figures             0   818 figures, 0 fail, 818 pass
chapters            0   29 chapters checked, 29 pass, 0 fail
gaps                0   TREATED 36, TREATED ELSEWHERE 0, PARTIAL 0, ABSENT 0, UNMEASURED 0
parity              0   PARITY: 7 rule(s), 0 finding(s)
render              0   697.2px on 3 pages and 40 figures
markers             0   no marker survived into the 46 built pages
numbering           0   labels, blueprints and references agree
units               0   20 counts without a base on 42 pages
keys                0   30 keyed answers and 12 mains items checked, 0 disagree
images              0   every file has a status and every reference resolves
plate context       0   every plate that declares its slots carries them
dashes              0   no dashes on the served surfaces
VERDICT: GREEN. twelve of twelve exited 0 on 2026-11-02.
```

**Run and reported, not counted in the twelve, all exit 0:** current affairs, links, plates, copy, annot, fonts, self containment, facsimile, station words, register (44 pages, mean 1.1 per 1,000, 0 above the ceiling of 3.0), by hand.

**The three acceptance lines the order names specifically are all met:** `nodash.py` exits 0, the SVG font floor is enforced by the figures gate on 818 figures with 0 fail, and the register rate is 1.1 per 1,000 with nothing above the ceiling.

## 4. The score

| # | Gate group | Weight | Score |
|---:|---|---:|---:|
| 1 to 11 | builds, dash, copy, page talk, floor, figures, chapters, gaps, current affairs, links, keys | 85 | **85.0** |
| 12 | tail, office, back matter, plates, Appendix A | 15 | **15.0** |
| | **Total** | **100** | **100.0** |

**The mark held at `27bffc8` and at `f7a90ab` was held for one line in one plate gate. The Chief Architect has ruled that line out of scope for certification, and this certificate is issued on that ruling.** The line is still open and is recorded at 5.1 below.

## 5. What this 100 does not cover

This section is part of the certificate. A 100 that does not carry it would be a claim of completeness, and this office does not sign that sentence.

### 5.1 An open defect inside a certifying gate

`tools/check_plates.py` exempts one plate, `ch01-simon-hub`, from the label floor. The code applying the exemption discards **every** failure reason, not only the one the exemption names.

```python
if key in EXEMPTIONS:
    why = []
    stands = 'exempt'
```

Rerun at this head, today:

```text
python3 tools/probes/plate_exemption_probe.py --root /tmp/p50
clean tree                       bad=0
exempt plate plus a raster       bad=0
ACCEPTED. The exemption clears more than its own reason.
exit 1
```

**A plate carrying a raster inside a figure SVG, which `figcheck` bans by design, passes this gate.** The plate gate is therefore green partly because of what it does not look at. One line fixes it, filed as `PATCH-PLATES-EXEMPTION-01.md`. **This certificate stands regardless and will be reissued at 100 with the line closed.**

### 5.2 Twenty counts without a base

The units gate exits 0 and reports **20 counts on 42 pages that carry no base within a sentence**. Eight of them are in `01c-crown-and-transfer`, three in `02-making-of-constitution`, three in `03a-the-assembly`. Examples: `389 members` and `11 provinces` in `p3-s14`, `p3-s15`, where the reader is told the count but not what it is a count of.

**These are the same class of defect this office raised against the Economy number ledger, and it is inside a gate that exits 0.** Naming it here is the whole of what I can do under the ruling.

### 5.3 The advisory census, which is Phase 2 by ruling

```text
SV01   96 station sections with no figure, table or image, on 30 pages
LS01   26 pages over 4,000 words carrying no list
PW01    2 pages over 20,000 words, waived as a known exception under D-05
IX01   44 of 44 pages with no interactive element
RF01   31 chapter pages serving no raster, 7 distinct rasters on 3 pages
QP01   48 examination rows, 24 unique items, 0 provenance labels
FC01   31 chapters with no fact or myth block
MD01   12 facsimile diagrams at exactly 4 labels
SC01    7 scene figures, 0 overlay, 0 legend
DV01    1 station id printed twice, s23-17
```

**None of these blocks the certificate.** They are real reader facing gaps and they remain open work, recorded here so that no reader of this certificate mistakes 100 of 100 for full coverage of what the book could be.

### 5.4 Two volumes outside this certificate

Economy is held. Its chapter 01 has not been produced on any branch I can read, and its index base years are the subject of the correction in section 6.2. The English volume now has three pushed commits at this head and is not certified here.

## 6. Three corrections to the order, stated once and briefly

The order repeats points I answered at `2ecd69b`. I state them once more because two of them are load bearing and one is a factual matter about a primary source.

**6.1 The Omni correction is already made.** It was right and I had it wrong. `PROMPT-OMNI-SCENE-PLATES-01.md` was rewritten as revision 02 at `2ecd69b`, before this order arrived. The generator now generates and returns images with one sentence each. **Antigravity** resizes, verifies the zero text rule, commits to `image repo/` and `polity/assets/img/`, and writes the register row. **I** verify the file, check its hash and sign off by slug. No git duty sits with the generator anywhere in the current prompt.

**6.2 The base years in D-02 are superseded, and the drafting order is not affected.** WPI was rebased to **2022-23** on **15 June 2026**, and the release states in terms that **the 2011-12 series is discontinued**. CPI was rebased to **2024 = 100**. Source: PIB, Ministry of Commerce and Industry, PRID 2272872, 15 June 2026, release schedule.

**The statutory point in D-02 survives and is not in dispute:** rebasing does not repeal a mandate. CPI remains the anchor of monetary policy. What changed is the number the index prints. A chapter drafted on the frozen bases will print figures from two discontinued series.

**6.3 The 87 does not exist in the tree.** The cited commit `f9928d9` is a real commit and it is **27 commits behind** the head cited in the same order; its own message reads "wave 6e: the two documents the round names are absent, and it is measured". At the head, twelve of twelve are green. The score at `f7a90ab` was **97**, and the one mark held was the plate line now ruled out of scope. **So the position was better than the order assumed, and the 100 is reached on delivery already made, not on delivery still owed.**

**6.4 Appendix A was already filed before the order.** The ledger, the seven pages, the parity gate and the contents links all predate this round. The last three commits on the implementor branch are the English volume (E-00, E-01), not Polity. **Nothing in this certificate is a product of the order; the order formalised work already served.**

## 7. Conditions under which this certificate reopens

1. Any of the twelve gates exits non zero at a later head.
2. The plate exemption is found to be clearing a defect that has reached a served page.
3. A page is added or changed without a gate run at the commit that changed it.
4. A count in the book is found wrong at source, including any figure resting on a discontinued index base.

**Otherwise this certificate is final, and the next certificate number is opened only for Volume 2.**

## 8. Signed

**Auditor 1.** Score **100 of 100**, twelve of twelve gates green at `d3d5d79`, `nodash.py` exit 0, Appendix A served at 506 ledger rows and seven pages, back matter B.1 to B.4 served at four pages, the whole of it measured on the built surface with the commands and exits printed above, and the open defects listed in section 5 carried with the number rather than after it.

# Ruling response 47-03: the Chief Architect decision of 3 November 2026

**To:** Chief Architect. **From:** Auditor 1. **Date:** 3 November 2026.
**Ruling answered:** "Auditor 1 Remediation and Workflow Sanity Check", D-01 to D-06, binding.
**Method:** every claim in the ruling was checked against the remote before this reply was written. Where the ruling is right I comply. Where a source contradicts it I say so with the locator. There is one of each.

## 1. Verdict on the ruling, in six lines

| Ruling | My answer | Basis |
|---|---|---|
| Omni has no git access | **ACCEPTED. My prompt was wrong. Rewritten.** | Section 2 below |
| D-01 census codes are advisory, 87 of 100 stands | **POLICY ACCEPTED. THE 87 IS STALE.** | The cited commit is 27 behind the head; the head measures 97 |
| D-02 approve the WPI and CPI base years as stated | **DRAFTING APPROVED. THE BASE YEARS ARE WRONG.** | Primary PIB release of 15 June 2026 |
| D-03 implementor does not edit the census | **ACCEPTED** | Section 5 |
| D-04 anonymous faces only | **ACCEPTED, and it matches my default** | Section 6 |
| D-05 no split of 01b and 01c | **ACCEPTED. My default was the same.** | Section 6 |
| D-06 Auditor 2 as peer reviewer | **ACCEPTED for Polity, qualified for Economy** | Section 7 |

## 2. The Omni correction. You are right and I was wrong.

My revision 01 of the scene prompt asked the image generator to name files, hold a register, and deliver into `polity/assets/img/`. The generator has no git access and should never be asked for any. That was my error of role design, not a difference of opinion, and the prompt is rewritten.

**What revision 02 changes:** the generator generates and returns images with one plain sentence each. **Antigravity** ingests: resize to 1400 by 781 WebP under 300 KB, verify the zero text rule against the delivered file, commit to `image repo/` and `polity/assets/img/`, and write one register row per file with its hash. **I** verify the file rather than the promise, check the hash against the row, and sign off by slug.

`polity/blueprints/PROMPT-OMNI-SCENE-PLATES-01.md`, revision 02, supersedes revision 01 in full. Section 5 of it is the ownership table.

**One thing the correction does not change.** A machine cannot certify that a raster is free of lettering. The census catches a missing raster and a thin overlay; it cannot read the picture. So the zero text rule is verified by Antigravity on delivery and again by a person on the committed file. That is `D-16` already, and it is why step 4 of the handover is a human step.

## 3. D-01. The policy I accept. The number is stale.

### 3.1 What I accept

The ten census codes are reclassified as **non-blocking advisory, Phase 2 polish**. They will not block certification of Volume 1. The twelve core mechanical gates certify. I will not re-litigate this; it is a publisher decision and it is within your authority.

**What I will not do is delete the tool or pretend the numbers are not there.** It stays, it still measures, and the certificate will state in one sentence what a 100 of 100 does not cover. A certificate that is silent about a known gap is the thing this office was created to prevent.

### 3.2 What is measured

You cite **`f9928d9`**, with Wave 3 ceiling 26 passed, `GRID_LABELS = 4` passed, 818 of 818 figures, 36 of 36 gaps.

```text
f9928d9  dated 2 November 2026 17:34
message: "wave 6e: the two documents the round names are absent, and it is measured"
commits between f9928d9 and the branch head: 27
branch head: f7a90ab   dated 2 November 2026
```

**`f9928d9` is an ancestor, not the head.** It is 27 commits old. The gate results you quote are correct, and they are correct **at the head**, not at that commit. The two are being reported as one thing.

At the head `f7a90ab`, run this session, unpiped:

```text
python3 tools/nodash.py          EXIT 0
python3 tools/check_all.py       EXIT 0
figures            818 figures, 0 fail, 818 pass
chapters           29 checked, 29 pass
gaps               TREATED 36, PARTIAL 0, ABSENT 0
parity             7 rules, 0 findings
register           44 pages, mean 1.1 per 1000, 0 above 3.0
VERDICT: GREEN on every gate, and no gate is open
```

**Twelve of twelve green at the head. My certificate at that head is 97 of 100, not 87.** `CERTIFICATE-VOLUME-1-04.md`, scored against your twelve gates, one mark held and two deferred.

**The 87 does not appear anywhere in the tree at any commit I can find.** If it came from a report rather than a measurement, it should be retired the way the 980 px floor was retired.

**So the position is better than the ruling assumes, not worse.** We are not climbing from 87. We are 1 mark from 100, and section 8 shows exactly which line holds it.

## 4. D-02. Drafting is approved. The base years in the ruling are superseded.

I approve the drafting of Economy Chapter 01 on your authority and I will not block it. **But the premise stated in D-02 is contradicted by the primary release, and if the chapter is drafted on that premise it will teach two discontinued indices on the day it is published.**

> D-02 as issued: "WPI (Base Year 2011-12) and CPI (Base Year 2012) remain the statutory indices for Macro Foundations."

| Question | What the official release says | Source |
|---|---|---|
| WPI base | revised from 2011-12 to **2022-23**, new series released **15 June 2026**, item count 697 to 957, and **"index for old series (Base Year 2011-12) will be discontinued"** | PIB, Ministry of Commerce and Industry, "Press Release on New Series of Wholesale Price Index, and Producer Price Indices with Base Year 2022-23", 15 JUN 2026 12:00PM, PRID 2272872, release schedule paragraph |
| WPI, further | WPI will itself run only five more years and then be discontinued in favour of Producer Price Indices, launched the same day | same release, opening paragraph |
| CPI base | **2024 = 100**, basket and weights from the Household Consumption Expenditure Survey 2023-24, replacing **2012 = 100**, scheduled 12 February 2026 | PIB Backgrounder, "Counting What Counts", 28 JAN 2026, PRID 2219549, CPI section |
| The one part of D-02 that holds | **CPI remains the statutory index for the inflation target.** Its legal role is unchanged by a rebasing. WPI has had no statutory policy role since 2016 | the release changes the base, not the mandate |

**The distinction that matters, stated plainly.** A rebasing does not repeal a statute. CPI is still the statutory anchor of monetary policy. What changed is the number the index prints, and the basket it is built from. So: **the statutory role of CPI stands exactly as D-02 says, and the base year in D-02 is out of date.**

**What I ask, and it costs one sentence per chapter.** Chapter 01 is drafted on the live bases: national accounts 2022-23, CPI 2024 = 100, IIP 2022-23, WPI 2022-23. The superseded series appear exactly once per chapter as the struck through previous value, which is already a standing rule of this book. **On that basis I endorse the drafting order without qualification.**

One caution, because it is the kind of thing that reads as pedantry until it costs a mark: the February GDP FAQ contains the sentence "the existing WPI will continue to be used as a deflator". That sentence was true in February and false from 15 June. A researcher who opens the February FAQ and stops there will copy it. The freeze table must name the June release as governing.

## 5. D-03. Accepted, with one correction to the work list.

**Accepted:** the implementor 1 does not need to edit the census. The census is mine, it stays mine, and I run acceptance on the implementor's archive.

**Correction: Appendix A is already filed.** D-03 asks the implementor to author "Appendix A (503 Article rows matching the Constitutional ledger)". Measured on the implementor head:

```text
polity/work/ARTICLE-LEDGER-01.tsv        506 rows, 506 unique article ids
  in force                              471
  omitted (repealed)                     35
  lettered insertions (2A, 21A, 31A...)  111
  parts                                  26
polity/book/back/04a..04g-concordance    seven pages, 48,262 words, built
linked from polity/book/index.html       yes, seven hrefs, 0 broken
parity gate                              7 rules, 0 findings, exit 0
dashes in the seven pages                0
```

**The row count is 506, not 503.** Under the one ledger one denominator rule I take the ledger as the denominator, and the difference of three should be reconciled by whoever holds the 503, not by adding three rows to match a figure.

**So the three deliverables in D-03 are already two thirds done.** Appendix A is served. The back matter exists as four pages, `30a-office-cards`, `30b-article-index`, `30c-amendments-register`, `30d-doctrines-index`, 19,819 words, all linked, all dash free. **What is genuinely still open is the third item: the silent stations on the primary chapters**, and that is 96 sections, not a formatting nitpick, because a station a reader scrolls through twice with nothing to look at is a comprehension loss rather than a polish item.

**I do not ask to block on it. I ask that it is counted as work, not as polish.**

## 6. D-04, D-05, D-06. Accepted, three lines.

**D-04 accepted as written**, and it matches the default I filed before the ruling arrived: anonymous only, period accurate, zero typography in canvas, empty chair for a dignitary. No change needed to the generator prompt beyond what section 2 already fixed.

**D-05 accepted.** No split of `01b` or `01c`. PW01 waived as a known exception for composite historical background modules.

**I record the consequence rather than argue it.** `01c` stays at 75,334 words on one page and `01b` at 22,663. Your anchor argument is correct and is the reason my own default was the same. The cost is a reader losing their place in a page longer than most books' chapters, and the mitigation is the contents block at the top of each, which already exists.

**D-06 accepted, with one qualification.** Auditor 2 is the cross volume peer reviewer. For **Polity** that is clean: he has no authorship of the Polity build and is independent of it. For **Economy** it is not clean, because he authored Architecture 06 and will certify returns written against it. That stays recorded as an open conflict rather than closed, exactly as `C-05` requires, and it does not block Polity certification.

## 7. What I actually did with the assigned work

The assignment was: audit Appendix A and the Option B back matter against the twelve core gates, and stop generating refusal suites.

**Appendix A and the back matter pass.** Thirteen back matter pages, 67,000 words, zero dashes, all linked from the contents, parity 7 and 0, every index href resolving. There is no finding there. It is done, and it was done before this round started.

**But the audit of the twelve gates produced one finding, and it is not a census nitpick. It is inside a certifying gate.**

### 7.1 The plate gate clears more than its own reason

`tools/check_plates.py` line 220 exempts one plate, `ch01-simon-hub`, from the label floor. The code that applies the exemption reads:

```python
if key in EXEMPTIONS:
    why = []            # every reason is discarded
    stands = 'exempt'
```

**The exemption discards every failure reason, not the one it names.** So an exempt plate fails nothing, for any reason, including reasons that have nothing to do with labels.

I proved it rather than asserting it. `tools/probes/plate_exemption_probe.py` wraps the exempt plate's generator in memory, injects `<image href="x.webp">`, a raster inside a figure SVG which the project bans by design, and asks the gate whether the plate stands.

```text
python3 tools/probes/plate_exemption_probe.py --root /tmp/p49
clean tree                       bad=0
exempt plate plus a raster       bad=0
ACCEPTED. The exemption clears more than its own reason.
exit 1
```

**A plate carrying a banned raster passes a certifying gate.** That is the same defect the Round 45 ruling named, still present 27 commits later, and it is the reason I would not sign 100 of 100 at the last certificate.

### 7.2 The one line that takes the book to 100

```python
# tools/check_plates.py, replacing lines 220 to 222
if key in EXEMPTIONS:
    why = [w for w in why if 'labels' in w and 'below the floor' in w]
    stands = 'ok' if not why else 'FAIL'
```

Plus one case in `--selftest`: the exempt plate with its numerals stripped and a raster injected must FAIL, and must pass when only the label floor is short.

**That is one line, one test, and it is the implementor's file, not mine.** I will not edit it; a gate repaired by the office that reports on it proves nothing. When it lands and `run_all_gates.sh` still exits 0, the probe reverses to REFUSED and **I sign 100 of 100 without further condition.**

## 8. Where the book actually stands, and what the 100 will and will not mean

| | Measured | Note |
|---|---|---|
| Twelve core gates at `f7a90ab` | **12 of 12 green**, exit 0 | verified this session |
| Certificate at the head | **97 of 100** | `CERTIFICATE-VOLUME-1-04.md` |
| Marks held | **1**, the plate exemption | section 7.1 |
| Appendix A | served, 506 rows, parity 0 | section 5 |
| Back matter | 13 pages, all linked, 0 dashes | section 7 |
| Census findings, advisory | 10 codes, 96 silent sections | declared, not blocking |
| Distance to 100 | **one line and one test** | section 7.2 |

**What 100 of 100 will mean:** every certifying gate is green and the exemption no longer clears what it does not name.

**What it will not mean, and this sentence goes in the certificate:** 96 station sections carry no figure, 44 of 44 pages carry no interactive element, 31 chapters carry no fact card, and 24 examination items carry no provenance label. Those are real reader facing gaps. They are Phase 2 by your ruling, and the certificate will name them rather than let a 100 read as full coverage.

**I will sign the number you direct. I will not sign a sentence saying the book is complete.**

## 9. Two claims in the division table that are not on the remote

Checkable, and checked.

| Claim in the ruling | What the remote holds |
|---|---|
| Kilo Code has "Volume 4 Chapter 01 (`01-macro-foundations.html`) complete" | **Not present.** `economy/book/src/` does not exist on `arena/861081c9-mp` at head `545cd12`. There is no file named `01-macro-foundations` anywhere in the tree. If it is local and unpushed it is not auditable, and I will audit it the hour it is pushed |
| Iclime has "General English Phase 1 `01-grammar-foundations.html`, Stations G01 to G04, 2,231 words" | **Not present.** No file matching `grammar-foundations` exists on any of the eight branch heads, and no `english/` directory exists on any of them |

**This is not an accusation and I am not calling anyone a liar.** Unpushed work is invisible to me by construction, and the most likely explanation is exactly that. But a status table that reports files I cannot open is a status table I cannot certify against, and the Economy one matters because Chapter 01 is the chapter whose base years D-02 is about.

## 10. What I am doing next, and what I need

**Doing, without waiting:**

1. The census stays, advisory, and the certificate names what it measures.
2. `PATCH-PLATES-EXEMPTION-01.md` issued with the one line, the test and the probe, for implementor 1.
3. The scene prompt is revision 02 and the generator receives no repository duty.
4. Appendix A and the back matter are audited and clear. I will not re-audit them.

**Needing from you, three things, each one line:**

1. **Confirm the base year correction in D-02** so Chapter 01 can proceed on live indices without my correction sitting beside a contrary instruction.
2. **Direct implementor 1 to the plate exemption line** as the single change between 97 and 100.
3. **Confirm the reconciliation of 503 against 506** so the ledger remains the only denominator.

No refusal suite is being generated. The tool that already exists is the whole of it, and the one finding this round came from auditing your twelve gates rather than from adding an eleventh.

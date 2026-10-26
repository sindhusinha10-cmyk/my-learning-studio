# Chapter 01 · Historical Background: Second Auditor Review of arena/fee670f7-mp

Reviewer: Second Auditor (Chapter 02 auditor), reviewing Chapter 01 at the editor's invitation on 27 October 2026.
Branch reviewed: `arena/fee670f7-mp` at head `c0eccef` ("3.13 page rebuild committed"), https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp
This review branch: `arena/861081c9-mp`, https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
Scope: read only. The fee branch was checked out into a detached worktree and measured. No production file on either branch was edited by this review.
Files in scope: `polity/01a-trading-company.html` (Part 1, A Licence Becomes a Power, 1600 to 1757), `polity/01b-company-rule.html` (Part 2, A Power Becomes a Government, 1757 to 1857), `polity/01c-crown-and-transfer.html` (Part 3, A Government Becomes a Constitution, 1857 to 1947). The two stub files `01-historical-background.html` and `01b-crown-rule.html` are honest redirects and are not scored.

---

## 1. Verdict

**Second auditor re-score: 75.5 of 100. Conditional Pass band, with one gate breached.**

The statute line of this chapter is now strong and the apparatus (BY HAND blocks, drills, registers) is genuinely finished. Three things hold the score down: one attribution breach in the exam hall, one unfinished fact layer (88 of 241 probes still open, most of them thin one-line mentions), and one structural problem (Part 3 has become two books in a single 1.2 MB file). None of the three needs a rebuild. All three need named fixes before anyone calls Chapter 01 complete.

The attribution breach (S1 below) caps the verdict. Under the house rule applied to Chapter 02 (no verdict above a breached gate), Chapter 01 cannot be called Pass while that line stands. The fix is one sentence plus re-sourcing of the previous year questions.

## 2. MEASURE: the chapter as it stands at c0eccef

| Measure | Part 1 (01a) | Part 2 (01b) | Part 3 (01c) | Chapter |
|---|---|---|---|---|
| File size | 122,832 bytes | 426,192 bytes | 1,208,836 bytes | 1.76 MB |
| Lines | 850 | 3,385 | 9,736 | 13,971 |
| Visible words, SVG text excluded | 3,888 | 21,940 | 59,558 | 85,386 |
| Stations (h2) | 2 | 10 | 31 | 43 |
| Figures | 17 | 54 | 133 | 204 |
| Inline SVG | 14 | 41 | 105 | 160 |
| Raster images (webp scenes) | 3 | 13 | 28 | 44 |
| Tables | 2 | 23 | 82 | 107 |
| Paragraphs over 90 words | 2 | 23 | 65 | 90 |
| Sentences over 45 words | 2 | 6 | 20 | 28 |
| Em dashes / en dashes | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Index reading time badge | 26 min | 144 min | 367 min | 537 min (about 9 hours) |

Gates run on the fee tree itself: `tools/check_polity.py` reports 39 pages, 722 diagrams, all clean. `tools/nodash.py` on the three parts: clean. `tools/byhand_check.py`: 43 BY HAND blocks, all three rules hold on every block. `tools/numbers_agree.py --strict`: 135 numbers under 95 labels, 13 labels disagree, 0 of them new (all 13 are on a known list).

Fact probes (the fee branch's own 241 probe register, run fresh): **Absent 25, Thin 63, Worked 153.** Missing or thin: 88 of 241.

## 3. Scorecard (Auditor 1 categories, second auditor scores)

| # | Category | Auditor 1 at 77f700e | Second auditor at c0eccef | Basis for any change |
|---|---|---|---|---|
| 1 | Causal problem statement | 9 | 9 | agree; every Act still opens on its crisis |
| 2 | Pillar 1, trade and the monopoly | 8 | 8 | 1694 and 1712 now present; Part 1 still thin (6 pre-1773 probes absent, S5) |
| 3 | Pillar 2, London government | 9 | 9 | agree |
| 4 | Pillar 3, council arithmetic | 8 | 8 | agree; 13 number labels still disagree under shared nouns (S9) |
| 5 | Pillar 4, legislature and the lists | 8 | 7 | the words Federal List and Provincial List occur 0 times today; only the counts 59, 54, 36 are taught (S4) |
| 6 | Pillar 5, purse and audit | 7 | 6.5 | Article 280 and the 80th Amendment named once each; Article 266 still 0 |
| 7 | Pillar 6, judicature | 8 | 7.5 | Indian Contract Act 1872 and Specific Relief Act 1877 still absent from the codes group |
| 8 | The constitutional graft | 7 | 6.5 | Articles 105, 194, 361, 246 now named (1 to 2 hits each) but graft probes are Worked on only 4 of 12 |
| 9 | Subaltern and Madhya Pradesh record | 7 | 7 | movements largely repaired; women are Thin on 13 of 15 probes (S3) |
| 10 | Typography and source discipline | 10 | 7 | dashes and blocks are perfect; attribution, footer accuracy, captions and instrument reporting are not (S1, S2, S6, S7, S8) |
| | **Total** | **84 claimed** | **75.5** | |

One arithmetic correction for the record: the category table in `polity/audit/AUDIT-08.md` section 5 sums to 81, not 84 (and its "Was" column sums to 80, not 81). The headline scores of that audit should read 80 and then 81. This does not change its findings, but the book's score history should not carry a total its own table does not support.

For comparison, the trajectory is: 68 Reject (FINAL-AUDIT-01, at `8d2f6ac`), 81 by table sum (AUDIT-08, at `77f700e`), 75.5 second auditor (at `c0eccef`). The difference between 81 and 75.5 is almost entirely category 10 and the lists, where this review measured things the first audit's instruments do not test.

## 4. Suggestions, in priority order

### S1 (Gate). Remove the coaching compilation from the exam hall and re-source the questions
Station 4.8 (`01c` line 8699, text at line 8702) says: "Items marked with a year are previous year questions reprinted from *Ghatna Chakra, Previews Purvavlokan, Polity 2026*". Ghatna Chakra Purvavlokan is a commercial previous-year compilation, not an official archive. The house rule (canonical sources only, official UPSC and MPPSC archives for questions) makes this the same class of breach as the StudyIQ footer that closed the attribution gate in Chapter 02. It survived three audits because the attribution sweeps list StudyIQ-type names and never listed this one.
Measured inside 4.8: only 7 items carry an exam and year label (UPPCS 3, IAS 2, PCS 2), 34 are marked practice, and the strings UPSC and MPPSC occur 0 times in the exam hall of a book written for UPSC GS-II and MPPSC.
Fix: delete the compilation line, reprint questions from official UPSC and MPPSC papers only, and label every item with exam, year and paper. Add UPSC and MPPSC items until they are the majority of the forty.

### S2 (Accuracy of a printed claim). Correct the footer source line on all three parts
All three parts print the identical line (01a line 843, 01b line 3378, 01c line 9729): "Sources: M. Laxmikanth, Indian Polity, 8th edition, chapter 1, pages 25 to 35; the Government of India Act 1935 as printed; Constituent Assembly Debates, volume VII. Every figure is hand authored SVG and prints at A4."
Two problems. First, 44 of the 204 figures are raster webp scene images in `polity/assets/img/` (51 chapter images, 9.5 MB), so "every figure is hand authored SVG" is not true as printed; the honest line is SVG plates plus generated scenes carrying SVG labels. Second, an 85,000 word chapter covering movements, women and Madhya Pradesh rows cannot rest on eleven pages of Laxmikanth; the movements and MP material needs its own named canonical sources in the line, or a per-part source line.

### S3 (Biggest mark gain). Work the thin facts; stop counting a name-drop as coverage
Thin is now the chapter's main defect: 63 probes at one or two hits. The pattern is clearest for women (Worked 2, Thin 13 of 15) and associations (each inserted once since 77f700e: Ghadar, AITUC, CPI, Kakori, Indian Association, Servants of India, Justice Party, Hindu Mahasabha, Congress Socialist Party, Forward Bloc). Between `77f700e` and `c0eccef`, 21 facts moved from Absent to Thin and only 3 reached Worked, which is why the open count barely moved (90 to 88).
Fix with the device already specified for Chapter 02 (the Framers Tile and the fifteen women Tiles at s3a-3): one tile per person or body carrying name, date, what they did, and the exam line. Fifteen women tiles in station 3.6 or 3.7 would close most of the women group in one station and give MPPSC its named-people layer.

### S4 (Exam core). Name the three lists of 1935 in words, not only in numbers
"Federal List" and "Provincial List" occur 0 times in the chapter today; "Concurrent List" occurs twice. The counts are taught well ("59, 54 and 36 become 97, 66 and 47 in 1950"), but prelims questions are phrased with the list names, so the names must appear in the text and in the 3.13 panel page, each with two example subjects. Note the mechanism of the loss: at `77f700e` the words lived only inside a figure aria-label (which also wrongly called them "Schedules Seven, Eight and Nine"); the 3.13 conversion correctly fixed the schedule error (now "Seventh Schedule", 24 hits) and in doing so deleted the only copy of the list names. Lesson for every conversion: aria-labels carry facts and must be proofread and probe-checked as text.

### S5 (Named absences). Close the 25 absent probes, starting with these seven
Absent today includes facts a prelims paper asks directly: Mangal Pandey (Barrackpore, 29 March 1857), the Permanent Settlement of 1793 with zamindari and ryotwari, Dharasana (May 1930), the August Offer (1940), the Interim Government (September 1946), Eka (1921), and the Sagar and Narmada territories (1818, a Madhya Pradesh P1 row). Part 1 also still lacks 1609, Sir Thomas Roe (1615), Bombay 1668, the 1670 charter, and Job Charnock (1690), which is why Part 1 reads thin against Parts 2 and 3.
The Interim Government matters beyond its own probe: it is the bridge into Chapter 02 · Making of the Constitution. Suggest a closing handover panel in 3.14 (Cabinet Mission, Interim Government of 2 September 1946, first sitting 9 December 1946) that points forward, with detail owned by Chapter 02.

### S6 (Structure). Split Part 3: the examination part is a second book inside the file
`01c` holds stations 3.1 to 3.20 and then 4.1 to 4.11 (ids p3-s21 to p3-s31) in one 1.2 MB, 9,736 line, 367 minute file. A Part 1 reader must load all of it to reach a drill. Splitting 4.1 to 4.11 into its own file (for example `01d-examination-and-revision.html`) would halve the heaviest page in the book, give the numbering an honest home, and let Parts 1 and 2 link to drills without swallowing Part 3. If the three-part shape is frozen by an earlier decision, then at minimum the index should present Part 4 as its own entry with its own reading time.

### S7 (Broken link, site wide). Fix the sidebar chapter link and add a link gate
Every part links once to `03-preamble.html` (for example 01a line 61), a file that does not exist (the Preamble lives at `05-preamble.html`). The same dead link appears in 35 served pages, and `check_polity.py` reports all clean because it does not test that internal hrefs exist. Fix the sidebar target and add an internal-link existence check to `check_polity.py` so the gate can catch the next one.

### S8 (Instrument honesty). Report clarity under both rule versions, and regenerate the probe CSV every round
`clarity_scan.py` version 3 reports "0 flagged blocks, a clean chapter". Under version 2 rules (the version of the published 214 count) the same chapter today reports 134 flagged blocks, and under the Chapter 02 standard it still carries 28 sentences over 45 words and 90 paragraphs over 90 words. The improvement is real (214 to 134 under one ruler) and the zero is an artefact of relaxing LONG from 30 to 38 average words and setting WALL at 140, exactly the chapter's longest paragraph. Publish both counts in each round return and freeze thresholds during the conversion rounds.
Separately, the committed `polity/work/01/29-missed-facts.csv` is stale: it says 100 open (69 absent, 31 thin, at `bb313b7`) against a live 88 (25 absent, 63 thin), and AUDIT-08's "24 absent" does not match its own instrument at the same head (48 absent at `77f700e`). The cause is in the tool: when given a root argument it writes results to `/tmp` instead of the register. Regenerate and commit the CSV in the same commit as any fact-moving round.

### S9 (Conversion discipline). Require a probe delta in every conversion return
The Round 4a method (fact list first, then panels, prose out) is the right method, and the 3.12 return correctly ran the number gate against the pre-conversion tree. But the 3.13 conversion still regressed two probes (the three lists Thin to Absent; the Joint Select Committee Worked to Thin), and `numbers_agree` passes with 13 disagreeing labels permanently parked on a known list (for example p3-s10 "members" 12 and 120, "seats" 30, 41, 150, 205 sharing one noun across different bodies). Adopt the Chapter 02 rule: any Worked probe regression rejects the tranche, and qualify number labels by body and year until the known list reaches zero. Also restore captions on the 14 figures that now print bare in 01c (fig-94, fig-99 to fig-110, fig-123); a print reader cannot hear an aria-label.

### S10 (Cross-chapter). Give the borrowed-features verdict one home across Chapters 01 and 02
Station 3.18 "What the Constitution took, and what it refused" covers the same ground as Chapter 02 · Making of the Constitution station s3b-4 (Chapter 03B · "An Elite Document"? The Six Charges), which the Chapter 02 specification makes the single home with verdict "borrowed in machinery, original in principle". Keep 3.18 as the 1935-to-1950 graft summary, align its verdict wording with s3b-4, and cross-link rather than maintaining two lists that can drift. The same applies to 3.19 and 3.20 against Chapter 02's enactment stations.

## 5. What is genuinely strong (keep, do not redesign)

1. The statute spine is exam-complete on headline facts: separate electorate (72 hits), portfolio system (31), dyarchy reserved and transferred (23), double government (23), 321 sections (8), Poona Pact arithmetic (74), Simon (25), Federal Court (26). Independent spot checks of 25 classic prelims one-liners found all but one phrasing worked.
2. Gates discipline: zero dashes, 39 pages and 722 diagrams clean, BY HAND 43 of 43 with all three rules, honest reading-time badges (367 minutes is painful but true), the Hoare-to-Linlithgow caption error fixed, and the "Schedules Seven, Eight and Nine" error self-corrected during conversion.
3. The social layer is no longer absent: Khilafat 19, Champaran 13, Chauri Chaura 12, Bardoli 15, Kheda 11, Madhya Pradesh Worked on 16 of 22 probes. FINAL-AUDIT-01 finding F1 is half closed; S3 above is the other half.
4. The registers whose absence failed gates in STATUS-01 now exist (fact register, four ledgers, plate and image registers), and the conversion method (fact list before drawing, numbers checked against the baseline tree) is better than the method Chapter 02 started with.

## 6. EVIDENCE (commands run on a detached worktree of c0eccef)

```
git fetch origin +refs/heads/arena/fee670f7-mp:refs/remotes/origin/arena/fee670f7-mp
git worktree add --detach /tmp/fee-wt refs/remotes/origin/arena/fee670f7-mp   (head c0eccef)
python3 tools/check_polity.py        -> checked 39 pages, 722 diagrams, all clean
python3 tools/byhand_check.py        -> 43 BY HAND blocks, all three rules hold
python3 tools/nodash.py 01a-trading-company.html 01b-company-rule.html 01c-crown-and-transfer.html -> clean
python3 tools/numbers_agree.py --strict -> 135 numbers, 95 labels, 13 labels disagree, 0 new
python3 polity/audit/prototypes/missed_facts.py . -> missing or thin: 88 of 241 (Absent 25, Thin 63, Worked 153)
python3 polity/audit/prototypes/missed_facts.py /tmp/t77 -> 90 of 241 at 77f700e (Absent 48, Thin 42, Worked 151)
CLARITY_VERSION=3 clarity_scan -> 0 flagged blocks
CLARITY_VERSION=2 clarity_scan -> 134 flagged blocks
CLARITY_VERSION=1 clarity_scan -> 251 flagged blocks
grep Ghatna Chakra -> 01c line 8702; grep 03-preamble.html -> 35 served pages, target missing
```

## 7. DELTA since the last verified head (77f700e to c0eccef)

Worked probes 151 to 153. Absent 48 to 25, Thin 42 to 63 (21 facts gained a first mention; almost none gained a second). Two regressions, both in converted ground (three lists, Joint Select Committee). One real accuracy gain: the Seventh Schedule correction. Apparatus unchanged and complete (BY HAND 43 of 43). Panel conversions done: p3-s13 and p3-s12, with 3.13 rebuilt; roughly 40 stations still in prose form.

## 8. Decisions requested from the editor

1. Rule on S1 as a gate breach (second auditor position: yes) and order re-sourcing of station 4.8 to official UPSC and MPPSC archives before any Chapter 01 Pass claim.
2. Approve or reject the Part 3 split (S6). If rejected, approve the fallback: Part 4 shown separately in the index.
3. Set the Chapter 01 completion bar in one line. Suggested: Absent 0, Thin under 15, Worked at least 226 of 241, clarity reported under v2 and v3, zero Worked regressions per conversion.
4. Correct the AUDIT-08 totals (80 and 81) in the score history.

Claim permitted on current evidence: **Chapter 01 · Historical Background: Conditional, 75.5 of 100 at c0eccef, one gate line to remove, thin-fact layer and conversions outstanding.** Nothing stronger.

# Chapter 02 · Making of the Constitution: Master Implementor Prompt for `arena/fee670f7-mp`

Copy everything from "PROMPT STARTS HERE" to "PROMPT ENDS HERE" into the implementor AI in one message.

---

## PROMPT STARTS HERE

```markdown
# Chapter 02 · Making of the Constitution: Master Implementation Order

You are the Implementor AI for this package. You build production code. You do not audit, you do not re-score, and you do not redesign the plan. Execute the specification below exactly, in the repository, in small verified commits. Do not reply with a plan only. Implement.

## Chapter 02 · Making of the Constitution: names you must always use

Overall package name (use this exact label in every reply heading, every tranche report, every commit subject and every pull request title):

**Chapter 02 · Making of the Constitution**

The package is served through four production files. Always name the subchapter with its number and full name, never by file name alone:

| Label to use in all reports and commits | Production file | Stations |
|---|---|---|
| Chapter 02 · Making of the Constitution, 1946 to 1950 | `polity/02-making-of-constitution.html` | `s2-0` to `s2-18` (19) |
| Chapter 03A · The Assembly: Who Was in the Room | `polity/03a-the-assembly.html` | `s3a-0` to `s3a-8` (9) |
| Chapter 03B · "An Elite Document"? The Six Charges | `polity/03b-the-charges.html` | `s3b-0` to `s3b-10` (11) |
| Chapter 03C · The Legacy, the Exam and the Present | `polity/03c-the-legacy.html` | `s3c-0` to `s3c-6` (7) |

Required line format everywhere (reports, commits, checklists):
`Chapter 02 · Making of the Constitution | <subchapter label from the table> | <station id> | <work done>`
Example commit subject:
`Chapter 02 · Making of the Constitution | Chapter 03B · "An Elite Document"? The Six Charges | s3b-4 borrowed features set`

## Chapter 02 · Making of the Constitution: branches and where the specification lives

1. You work ONLY on the implementor branch **`arena/fee670f7-mp`**:
   https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp
   Commit to it and push only to it. Never create, switch to, rebase onto, or push to any other branch. Never force push. Never rewrite history.
2. The complete specification was authored by the Second Auditor on branch **`arena/861081c9-mp`**:
   https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
   Reference commit at the time of this prompt: `d254e0b`. Whenever anything below is unclear, open the auditor files on that branch and follow them. Do not improvise a replacement design.
3. The two branches share base `9bb93b6` and have diverged (implementor side about 79 commits, auditor side 3 commits). Your branch production files are the live truth: current navigation, previous and next links, `polity/assets/notes.css` and `tools/check_polity.py` on `arena/fee670f7-mp` always win over auditor base copies. Never copy production HTML from the auditor branch.
4. The Chapter 02 specification files do NOT exist on your branch yet. Import them read only into `/tmp`, outside the repository. Never commit them on your branch. Warning: your branch already contains different Chapter 01 files with the same names (`polity/audit/prototypes/clarity_scan.py`, `polity/audit/prototypes/missed_facts.py`, `tools/nodash.py`). Never overwrite any of them with auditor copies.

Run this import first:

    git branch --show-current   # must print arena/fee670f7-mp, else stop and report
    git fetch origin "+refs/heads/arena/861081c9-mp:refs/remotes/origin/arena/861081c9-mp"
    AUDIT_REF=refs/remotes/origin/arena/861081c9-mp
    mkdir -p /tmp/ch02-specs /tmp/ch02-harness
    git archive "$AUDIT_REF" -- \
      polity/audit/CH02-ROUND-01.md \
      polity/audit/CH02-REPRESENTATION-REVIEW.md \
      polity/audit/CH02-CREATIVE-MASTERPLAN.md \
      polity/audit/CH02-BORROWED-FEATURES-SPEC.md \
      polity/prompts/ch02-unit-of-work.md \
      polity/prompts/ch02-scene-system.md \
      polity/prompts/ch02-writing-standard.md \
      polity/prompts/ch02-handover.md \
      polity/work/02/29-missed-facts.csv \
      polity/work/02/30-representation-map.csv \
      polity/work/02/31-clarity-inventory.csv \
      polity/work/02/32-creative-prototype.html \
      polity/work/02/33-borrowed-features-prototype.html \
      | tar -x -C /tmp/ch02-specs
    git show "$AUDIT_REF:polity/audit/prototypes/clarity_scan.py" > /tmp/ch02-harness/ch02_clarity_scan.py
    git show "$AUDIT_REF:polity/audit/prototypes/missed_facts.py"  > /tmp/ch02-harness/ch02_missed_facts.py

Authority order when documents appear to conflict: (1) this prompt for branch handling, naming and the 196 probe acceptance numbers; (2) `CH02-ROUND-01.md` patch directives P-01 to P-10; (3) `30-representation-map.csv` for station panels; (4) `CH02-BORROWED-FEATURES-SPEC.md` for station s3b-4; (5) creative masterplan, scene system, unit of work and writing standard; (6) prototypes 32 and 33 as visual standards only (translate them into production figure and table architecture, never paste their HTML or CSS into production). Line numbers in auditor documents came from the audit base and may have drifted on your branch: always locate work by station id and quoted text, never by line number alone.

## Chapter 02 · Making of the Constitution: baseline and target

Auditor baseline on the audit tree: score 55.5 of 100 (Reject), clarity flags 143 (SENT45 12, PARA90 47, INVENTORY 12, UNGLOSS 68, DASH 0, ATTRIB 4), fact probes register v2: 196 probes, Absent 56, Thin 43, Worked 97. Before editing, re-measure on your current branch head and record the real starting numbers in your first report. Your branch has already replaced the StudyIQ footer line, so ATTRIB may start at 0: verify, do not assume, and do not claim auditor numbers as your baseline.

Save your baseline probe detail (`--detail` output) to a file outside the repository. No probe that is Worked at your baseline may ever regress to Thin or Absent. A regression rejects the tranche that caused it.

Final acceptance (all lines together, measured with the /tmp Chapter 02 harness and your branch checker):
- `tools/check_polity.py` (your branch version, including its BY HAND gate): all clean.
- Chapter 02 clarity flags: below 25 total, with SENT45 = 0, PARA90 = 0, UNGLOSS = 0, DASH = 0, ATTRIB = 0, paragraphs over 45 words below 60.
- Probes (196): Absent = 0, Thin below 10, Worked 186 or more. Every probe served by a P0 station must be Worked (two genuine teaching contexts, for example panel plus prose, or teaching plus exam card; repeating a keyword twice is not a context).
- Accuracy defects E2 to E6 closed, coaching attribution at zero.
You never award yourself a score. Your final claim is only: "Chapter 02 · Making of the Constitution: ready for Auditor Round 02", and only if every line above holds.

## Chapter 02 · Making of the Constitution: file permissions

You may edit only: the four production HTML files in the naming table, and `polity/assets/notes.css` only if a Chapter 02 device strictly needs new styling (scope every new selector with a `ch02` prefix, add it in one clearly commented Chapter 02 block, never alter or remove the existing `/* byhand:start */` block or any `.bh-` rule, and verify no other chapter changes appearance).

You must never edit: any Chapter 01 file (`01a`, `01b`, `01c` are frozen and owned elsewhere), any other production chapter, generated book output by hand, any auditor document, the fact register, the representation map, prototypes, checkers or tools. Never rename files, stations, `h2` ids, `data-num`, `data-nav` or `data-group`. Keep figure ids unique and figure numbering sequential inside each file, updating sidebar figure links to match.

## Chapter 02 · Making of the Constitution: creative system to implement

Thesis, one line: **enter the room, check the record, judge the reckoning, carry the card.**
Movements and lead house colours: Chapter 02 file is The Room (indigo `#33475b`, structure); Chapter 03A is The Record (old gold `#8b7434`, evidence); Chapter 03B is The Reckoning (oxblood `#74383c`, what was struck out); Chapter 03C is The Afterlife (bottle green `#3e5a4c`, what followed). Burnt sienna `#96603f` carries the Madhya Pradesh thread. Use existing CSS variables and figure conventions. Device names below are production labels: student facing headings stay literal (actor, date, mechanism), in line with this branch Chapter 01 standard.

Implement all eight devices, using only the eight permitted panel types (Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile; no ninth type):
- D1 Chain of Custody spine: six link Ladder strip on every station (Design, Election, Room, Draft, Text, Afterlife), current link filled. One shared construction, six states.
- D2 Number Board with source chips: every examinable number lives once in large type in Chapter 03A (389; 296 as 292 plus 4; 93; 210, 78, 4; 208, 73, 15; 299 as 229 plus 70; 207; 9 and 15 women; 165 and 114; 141; 7,635 and 2,473; 284; 395 articles, 22 Parts, 8 Schedules), each with its settling source named. Other files point to the board in one line instead of re-teaching arithmetic.
- D3 Trap Pair cards (Fork cards, maximum twelve): 165 against 166; 207 against 211; 389 against 299; adopted 26 November 1949 against signed 24 January 1950 against commenced 26 January 1950; official language against national language; temporary Chairman against President. Correct side stamped SUSTAINED with settling source, trap side OVERRULED.
- D4 Verdict stamps and Ledgers in Chapter 03B: each charge station s3b-1 to s3b-6 ends with a debit and credit Ledger and a rotated SVG text stamp (TRUE, HALF TRUE, FALSE OF THE CONTENT) over the existing verdict sentence, which is preserved. The s3b-10 card gathers all six stamps.
- D5 Framers Tiles, fixed fields (name; role in this chapter; one date; one intervention; one exam line): first sitting officers including Frank Anthony (s2-4); Drafting seven plus two replacement tiles with arrows (s2-7); fifteen women (s3a-3); drafting room staff Rau, S. N. Mukherjee, H. V. R. Iengar (s3a-6); makers of the originals Raizada, Vaidya, Bose, Sinha (s2-13); Madhya Pradesh persons (s3c-3).
- D6 Madhya Pradesh Thread: sienna margin marker wherever Central India touches the story (Kamath and Karimuddin amendments, Seth Govind Das, s2-16, s2-13, s3c-3), ending at Beohar Rammanohar Sinha of Jabalpur, illuminator of the Preamble page. An abstract letter free SVG border motif drawn from that page may ornament movement title bands and closing cards only.
- D7 Memory Hall plus six 45 second sketches at s3c-5 (seat ruler 389 to 299; two filters of indirect election; eight committees and four chairs; three readings steps; Objectives Resolution to Preamble arrows; charge ledger with stamp), built in this branch BY HAND grammar (see BY HAND rules below), followed by the one sheet A4 landscape wall chart "The Constituent Assembly in One Sheet" at s3c-5 using only facts already taught, each element keyed to its station anchor.
- D8 Voice of the Floor rails: at most one per station, serif italic, always with speaker, date and CAD forum. Must include Nehru of 13 December 1946, Ambedkar mechanism against manifesto of 15 November 1948, and Ambedkar of 25 November 1949 (life of contradictions, grammar of anarchy, bhakti or hero worship warnings). Quote the two Austin sentences only as a pair.

Scenes: build the fifteen SVG freeze frame plates exactly as listed in `/tmp/ch02-specs/polity/prompts/ch02-scene-system.md` (homes: s2-1 twice, s2-3, s2-4, s2-5 twice, s2-6, s2-10, s3a-6 twice, s2-8, s3b-2 twice, s2-9, s2-13). Scene shows the room, the paired panel carries the numbers. Captions state date, place, decision in that order. Flags by date (no national flag before 22 July 1947; wheel design after). Draw the office, not a risky likeness. Do not commission or wait for raster art: the Chapter 02 raster folder does not exist. If the editor later commissions raster, it must carry zero readable typography in its pixels, with all annotation as vector overlay.

BY HAND rules on this branch (from `tools/byhand_check.py`, which `tools/check_polity.py` enforces for Chapter 01 pages): any `<section class="byhand">` you create must obey all three rules voluntarily for Chapter 02: note card exactly 6 bullets and at most 60 words total; sketch SVG at most 8 words of label and at most 2 numbers; the marks and words order table totals exactly match the stated question marks ("carries 2 of the N marks") and stated word count. Reuse the existing structure and classes (`bh-tag`, `bh-q`, `bh-say`, `bh-card`, `bh-list`, `table.tbl.bh-order` inside `div.tablewrap`) copied from a Chapter 01 block on your branch. Self check every Chapter 02 block by importing `tools/byhand_check.py` and calling `check_page` on the four files. Never edit `byhand_check.PAGES`. Never put a decorative sketch inside a byhand section without question, card and order table.

## Chapter 02 · Making of the Constitution: writing and figure law (applies to prose, panels, tables, captions)

1. No sentence over 45 words (semicolons do not reset the count). No prose paragraph over 90 words; working band 45 to 75 words, one idea each. No inventory sentences: a list of four or more names, dates or items belongs in a panel or table.
2. No fact may be lost. Before deleting any paragraph, map each of its facts to the panel cell or residue sentence that now carries it, and list that mapping in your tranche return. The only permitted deletion is a duplicate teaching removed under the single home rule (Chapter 03A holds numbers; Chapter 02 file points in one line), and each such deletion is declared the same way.
3. First use of a tracked technical term in each station carries a plain bracketed gloss of at most twelve words, verbatim from the gloss bank in `/tmp/ch02-specs/polity/prompts/ch02-writing-standard.md` (Constituent Assembly, Dominion Legislature, Paramountcy, separate electorates, single transferable vote, judicial review, due process, procedure established by law, and the rest of the bank). New glosses are reported, never silently varied.
4. Dates in full at first use per station (29 August 1947). Prelims numbers in figures with unit and year at first use. Known variant pairs always show both forms with the settling source. Every factual paragraph names an actor, institution, date, place or number. Table cells carry one clause each; no clause chains hidden in cells.
5. Canonical sources only, named on the panel or caption: Constituent Assembly Debates with volume and date; the Constitution of India by Article; Ambedkar writings; Granville Austin, Cornerstone of a Nation; D. D. Basu; J. N. Pandey; M. Laxmikanth; official UPSC and MPPSC archives. Zero naming or citation of any coaching imprint, channel, handle or handout (including StudyIQ, Vision IAS, Drishti IAS, Bookstawa, Unacademy, BYJU'S, Khan Sir, Physics Wallah or YouTube) anywhere in production text, footers, captions, alt text or aria labels. The standard borrowed features table is sourced to Basu and Laxmikanth on its face, never to any coaching book.
6. Zero em dash (U+2014) and zero en dash (U+2013) in everything you write in production. Write ranges with the word "to". No silent mechanical replacement: rewrite the sentence.
7. Station anatomy, in order: unchanged H2; Chain of Custody spine; trigger paragraph (at most 90 words); panel or table with a WHAT THIS SHOWS strip of at most two sentences inside the figure artwork where the house figure format carries it; outcome prose, at most two paragraphs; trap line where a variant exists; at most one Voice of the Floor rail; Hindi terminology strip in Devanagari for terms taught in the station (at s2-13, Hindi gloss tiles beside the English ones, teaching Article 394A authority).
8. Budgets (total words per station, prose plus panel and table text plus captions): Chapter 02 file 550 to 750, prose at most 350; Chapter 03A 550 to 700, prose at most 250; Chapter 03B 650 to 900, verdict prose at most 500 and protected in substance; Chapter 03C 550 to 800, prose at most 300; closing cards 300 to 450. Report instead of padding below the floor; never exceed 900 or split a station without auditor approval, because anchors are navigation targets.
9. Figures: hand authored inline SVG in the existing house format (`figure.fig`, viewBox width 980 unless a margin sketch follows the BY HAND size, `data-layout` matching the panel type, `role="img"`, honest `aria-label`, numbered `figcaption` with `fignum`). Dense Matrices become real HTML tables in the existing house table dress, following the exemplar table at s3b-7 and the Chapter 03C tables, never tiny SVG text. Sixteen existing strong figures named keep or exemplar in the representation map may gain annotations but are not redrawn without auditor approval. Every new SVG must pass the overflow and collision checks in your branch `tools/check_polity.py` at A4 print size, and must be visually inspected (see verification).

## Chapter 02 · Making of the Constitution: Tranche 0 accuracy corrections (before any panel work, one file at a time)

- P-01: search all four files for every banned attribution string. Your branch may already have removed the StudyIQ line: verify zero hits, then standardise each footer source line to canonical Chapter 02 form naming Constituent Assembly Debates; Austin, Cornerstone of a Nation; Basu; Pandey; Laxmikanth, retaining the hand authored SVG sentence.
- P-02 (Chapter 02 | s2-4): Sachchidananda Sinha presided as temporary chairman by the French practice (oldest member in the chair). Remove the House of Commons senior member version and make all four files consistent, including the s3c-2 prelims table.
- P-03 (Chapter 02 | s2-16): Bhopal was a princely state under its Nawab; after the 1949 merger it became a Part C Chief Commissioner's province. The two statuses are successive, never one fused status.
- P-04 (Chapter 02 | s2-0 and Chapter 03A | s3a-6): adoption 26 November 1949 to signature 24 January 1950 is 59 days, just under two months. Replace both wrong intervals.
- P-05 (Chapter 03A | s3a-5): rebuild the spine figure text so 26 November 1949 reads adopted only, and signed by 284 sits at 24 January 1950.
- P-06: the League absence at s2-6 underlies the fifth charge, not the third; at s2-7 the first working draft is B. N. Rau's (Ambedkar chaired its reworking, not its first authorship); the three dangling "chapter 4" references for Preamble matter point to the Preamble chapter file used on your branch (`03-preamble.html`), named on the page by its chapter number and name.

## Chapter 02 · Making of the Constitution: build sequence

Work one station at a time. Finish and verify one production file before starting the next, with only two exceptions: Tranche 0 verification and the gold checkpoint below. Commit after each station (or after one tightly related device inside one file), using the mandatory commit format.

Step 1, gold checkpoint (build these three first, in this order, verify and render each, then continue without waiting unless a check fails or a specification conflict appears):
- Chapter 02 | Chapter 02 · Making of the Constitution, 1946 to 1950 | s2-7: committees Matrix plus Drafting Tiles (gold standard: prototype 32, Exemplar 2).
- Chapter 02 | Chapter 03A · The Assembly: Who Was in the Room | s3a-3: fifteen women Tiles plus the 207 dot emblem.
- Chapter 02 | Chapter 03B · "An Elite Document"? The Six Charges | s3b-2: evidence Matrix; first split the 98 word language sentence and the 219 word due process paragraph without dropping any fact.

Step 2, complete Chapter 03B · "An Elite Document"? The Six Charges (all remaining stations, P0 then P1 then P2), including the full borrowed features set at s3b-4 specified in its own section below, Ledgers and stamps for every charge, and preservation of s3b-0 and s3b-7 as exemplars.
Step 3, complete Chapter 02 · Making of the Constitution, 1946 to 1950.
Step 4, complete Chapter 03A · The Assembly: Who Was in the Room.
Step 5, complete Chapter 03C · The Legacy, the Exam and the Present (including the Master Matrix card echo at s3c-2, the sketch bank and wall chart at s3c-5).
Step 6, chapter wide layer, one file per commit: Chain of Custody spines, Madhya Pradesh thread markers, Trap Pair cards, Voice of the Floor rails, Hindi strips and tiles, and any scene plates not already placed with their stations.
Step 7, final sweeps per file: split every remaining SENT45 sentence, gloss every flagged first use, break every paragraph over 90 words by panel conversion or honest paragraph division, then give every Thin probe a genuine second teaching context.

P0 station queue (panel in brackets; the CSV row in `/tmp/ch02-specs/polity/work/02/30-representation-map.csv` is the controlling specification and lists probes served):
Chapter 02 file: s2-1 (Ladder, full 1895 to 1946 demand lineage), s2-2 (Ruler, add communal split 210, 78, 4), s2-4 (Tile, officers including Frank Anthony), s2-5 (Matrix, Objectives Resolution destinations including autonomous units and world peace clauses), s2-7 (Matrix plus Tiles, eight committees with mandates and outputs, Drafting seven and both replacements with reasons, minor committees named), s2-9 (Ladder plus stat Tiles: 165, 114, 141, 7,635, 2,473, about 64 lakh rupees), s2-10 (Fork, Prasad constituent sittings against G. V. Mavalankar legislative sittings), s2-11 (Flow plus last sitting Tiles: 284 signatures, first President, Jana Gana Mana, Vande Mataram), s2-13 (Tile, Raizada, Vaidya, Bose, Sinha, sheet size about 16 by 22 inches, 251 pages, helium cases), s2-16 (Matrix, quantified delegation including 17 Central Provinces and Berar seats, Gour contribution, Frank Anthony, corrected Bhopal row).
Chapter 03A: s3a-3 (Tile), s3a-4 (Section Cut, all four Advisory sub committees: Kripalani, Mookherjee, Bardoloi, Thakkar), s3a-5 (Ladder, P-05), s3a-6 (Section Cut, drafting room with Rau, the seven, S. N. Mukherjee, H. V. R. Iengar, secretariat).
Chapter 03B: s3b-2 (Matrix), s3b-4 (borrowed features set below).
Chapter 03C: s3c-3 (Tile groups: people, state formation units with years, institutions today with numbers).
P1 stations: s2-0, s2-3, s2-6, s2-8, s2-14, s3a-1, s3a-2, s3b-1, s3b-3, s3b-5, s3b-6, s3b-8, s3b-9, s3c-0, s3c-1, s3c-2, s3c-5. P2 stations: s2-12, s2-15, s2-17, s2-18, s3a-0, s3a-7, s3a-8, s3b-0, s3b-7, s3b-10, s3c-4, s3c-6. Build every one to its CSV row. No station is optional.

Fact completion duty: for each station, extract its probes from `/tmp/ch02-specs/polity/work/02/29-missed-facts.csv` before writing, and land each fact with trigger, mechanism and outcome in the panel or prose. The heaviest absent clusters today are: the pre-1934 demand lineage and Cabinet Mission membership and grouping; the 210, 78, 4 split; Mavalankar and the dual chairs; the Objectives Resolution federal and world peace clauses; minor committees; Bardoloi, Thakkar, S. N. Mukherjee, H. V. R. Iengar, the elephant seal, Frank Anthony (deputy chairman and Article 30 voice), the Frankfurter warning; 7,635 and 2,473 amendments and the cost; Article 343 by number; Article 394 immediate commencement list and Article 395 repeals; Article 44 placed in Part IV; the grammar of anarchy and bhakti warnings; quantified Central India delegation and Hari Singh Gour contribution; Nandalal Bose, Beohar Rammanohar Sinha, parchment specifications, helium preservation, flag adoption of 22 July 1947, anthem and song decisions of 24 January 1950; and the full borrowed features mapping. Numbers are taught first and revised later: no card, stamp wall or memory pass may introduce a number.

## Chapter 02 · Making of the Constitution: the borrowed features set at Chapter 03B, station s3b-4

Build all four layers, exactly per `/tmp/ch02-specs/polity/audit/CH02-BORROWED-FEATURES-SPEC.md` and prototype 33. Single home is s3b-4; only echoes are a one line pointer at s2-9 and the Master Matrix as a revision card at s3c-2. Form tags on every feature: ADOPTED (bottle green, intact), ADAPTED (indigo, Indian modification stated), TRANSFORMED (old gold, principle narrowed, hardened or reversed), REFUSED (oxblood, rejected on the Assembly record). Origin tag on every feature: 1950, or the amendment year when the borrowing entered later. A Passport without its Article home, form tag or changed/refused line is incomplete.

L1 Master Matrix (one view, real table): rows for the eleven sources with columns Source; What was taken; Indian home by Article; Form.
L2 Eleven Passport Tile diagrams, one per constitution, five clusters, fixed fields (Took; Indian form; India changed or refused; exam line):
- Cluster A, Government of India Act 1935: federal scheme and lists, Governors, judiciary, Public Service Commissions, emergencies (Seventh Schedule; Articles 153 to 167; 315 to 323; 352 to 360). Changed: 1935 principle refused; adult franchise, justiciable rights and sovereign Preamble placed over the machinery.
- Cluster B, United Kingdom: parliamentary cabinet system, rule of law, legislative procedure, single citizenship, writs, privileges, bicameralism (Articles 74 and 75; 14; 5 to 11; 32 and 226; 105). Refused: parliamentary sovereignty and monarchy; the Constitution is supreme (Article 13), the President is elected.
- Cluster C, United States: fundamental rights, judicial review, independent judiciary, impeachment, removal of judges, Vice President (Part III; Articles 13, 32, 226; 61; 124(4); 63 to 66). Changed: rights carry stated reasonable restrictions. Refused: presidential executive and due process. Japan: the phrase procedure established by law into Article 21; chosen narrower in 1948; fairness read back by Maneka Gandhi (1978).
- Cluster D, Ireland 1937: Directive Principles (Part IV, non justiciable by Article 37), twelve nominated Rajya Sabha members (Article 80(3)), presidential election method (Articles 54 and 55). Canada 1867: strong Centre, residuary powers to the Centre (Article 248, Entry 97), Governors appointed by the Centre (Article 155), advisory jurisdiction (Article 143); transformed into an indestructible Union of destructible States (Articles 1 to 3). Australia 1900: Concurrent List (Union prevails, Article 254), trade freedom with restrictions (Articles 301 to 307), joint sitting (Article 108, barred for Money Bills and amendments).
- Cluster E, Weimar Germany 1919: suspension of rights in emergency (Articles 358 and 359), locked by the 44th Amendment 1978 so Articles 20 and 21 can never be suspended. USSR: justice ideal in the Preamble (1950) and Fundamental Duties in Article 51A (1976, 42nd Amendment, Swaran Singh Committee): the two origin tags must be visually different. France: Republic and liberty, equality, fraternity (Preamble, made enforceable in Articles 14 to 19; integrity added 1976). South Africa: amendment procedure (Article 368) and Rajya Sabha elections (Article 80(4)); transformed by the basic structure limit of Kesavananda Bharati (1973).
L3 Transformation Flow (SVG, five boxes, one refusal): American due process; Rau tour and Justice Frankfurter warning in 1947; Karimuddin amendment moved 6 December 1948 and every form negatived 13 December 1948 (CAD Vol. VII); Japanese phrase adopted in Article 21; Maneka Gandhi (1978) requires the procedure to be fair, just and reasonable.
L4 Verdict Ledger with HALF TRUE stamp, preserving the station verdict in substance: borrowed in machinery, original in principle.
Station ceiling: the whole s3b-4 set plus verdict prose stays at or below 900 total words. Passports run about 45 words each. This set answers Charge Four only; do not grow it into a salient features chapter.

## Chapter 02 · Making of the Constitution: verification after every station, file and tranche

Run from the repository root on your branch:

    python3 tools/check_polity.py
    python3 /tmp/ch02-harness/ch02_clarity_scan.py . --csv /tmp/ch02-clarity.csv
    python3 /tmp/ch02-harness/ch02_missed_facts.py . --register /tmp/ch02-specs/polity/work/02/29-missed-facts.csv --detail
    python3 tools/nodash.py 02-making-of-constitution.html 03a-the-assembly.html 03b-the-charges.html 03c-the-legacy.html
    python3 tools/byhand_check.py

Notes: your branch `tools/nodash.py` resolves its arguments inside `polity/`, so pass bare file names as shown. `tools/byhand_check.py` alone only guards Chapter 01 pages; additionally import it and run `check_page` on each of the four Chapter 02 files to validate any byhand section you add. Never run the register builder and never edit the CSV register or map: status refresh is auditor work in Round 02. If a probe pattern looks wrong, report the probe id; do not work around it with keyword stuffing.

Visual verification is mandatory, not optional: serve the repository locally bound to 0.0.0.0 with relative URLs only (never write localhost into production code), and inspect every changed station at desktop width, at a narrow mobile width, and in print preview at A4. Check figure text fit, label collisions, table wrapping, stamp placement, spine alignment, sidebar anchors and figure links, and figure numbering order after every insertion. A station that passes scripts but reads badly on screen is not complete.

Commit discipline: before each commit run `git status --porcelain` and `git diff --stat` and confirm the diff touches only intended production files (plus the one scoped CSS block if used). One station per commit. Subject format is mandatory:
`Chapter 02 · Making of the Constitution | <subchapter label> | <station id> <short work>`
Push only with: `git push origin arena/fee670f7-mp`

## Chapter 02 · Making of the Constitution: returns and stop conditions

After each file, and at the end, return a report titled exactly:
`Chapter 02 · Making of the Constitution: Implementation Return for arena/fee670f7-mp`
with three sections. MEASURE: raw outputs of the five verification commands (actual numbers, never paraphrased). EVIDENCE: one line per station in the mandatory line format, naming panel built, scene placed if any, probe ids expected to move, sentences split, glosses added. DELTA: numbers against your saved baseline, the no fact lost mapping for every fully deleted paragraph (old fact, new panel cell or sentence), every duplicate removed under the single home rule with its surviving home, and what remains open.

Stop and report instead of improvising if: the branch is not `arena/fee670f7-mp`; the specification import fails; auditor documents conflict with each other or with your branch production reality in a way the authority order cannot settle; `tools/check_polity.py` is not clean before you start; any Worked probe regresses; a station cannot fit its budget without deleting facts or padding; or a required fact has no canonical source. In a stop report, name the station in the mandatory format, quote the conflicting lines, and state the smallest decision needed. Then continue with unaffected stations only if the editor has told you to.

Begin now: import the specification, measure the baseline on Chapter 02 · Making of the Constitution as it stands on `arena/fee670f7-mp`, execute Tranche 0, then the gold checkpoint, then the files in order. Reference for every question, auditor branch `arena/861081c9-mp`: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
```

## PROMPT ENDS HERE

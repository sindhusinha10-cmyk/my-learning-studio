# H21 Blueprint: Revolutionary Movements and Their Ideas, 1897 to 1934

Blueprint ID: H21-B3-001. Author: Blueprint Architect B3, DeepAI Legion Stream B.
Status: DRAFT_FOR_INDEPENDENT_REVIEW. Governing inputs: `P0-CHARTER.md` (H21-P0-001),
`dossiers/E1-REVOLUTIONARY-NARRATIVE.md` (149 national claims, H21-N-001 to H21-N-149),
`H21-CLAIM-COVERAGE.tsv` (161 rows at final read: 149 national with 102 HIGH, 42 MED and 5 LOW,
plus 12 Madhya Pradesh rows H21-M-001 to H21-M-012), `staging-h20/H20-BLUEPRINT-R2.md`
(rules inherited), `staging-h20/CONTROLLER-DECISIONS.md` (CD-01 to CD-06),
`staging-h20/H20-CHAPTER-REVIEW-R2.md`, `staging-h20/H20-REPAIR-LOG-R2.md`,
`staging-h20/H20-REPAIR-LOG-R3.md`, and the live draft
`history/book/src/21-revolutionary-movements.html` (28,760 bytes, six h2 headings).
`dossiers/E2-MP-AND-SOURCE-CHECK.md` (79,231 bytes) landed during this lane, and the ledger grew
from 149 to 161 rows while the blueprint was being written: 149 national rows plus twelve Madhya
Pradesh rows, H21-M-001 to H21-M-012. Both states were read. The first draft of this blueprint was
written when E2 was pending and treated section 11 as a gated placeholder; the delivered text
designs section 11 against the returned rows and marks every place where the gate's earlier answer
is now superseded. The gate itself is not deleted, because E2 returned three conditions with its
rows: a clause-level confidence split, a corpus conflict about who fired at Saunders, and a
gazetteer locator gap on the birthplace. Those three are recorded as G-MP-02, G-MP-03 and G-MP-04.
Files written by this lane: this file only. Nothing else was created, edited or deleted.

---------------------------------------------------------------------------

## 0. Machine-readable control block

| Field | Value | Authority |
|---|---|---|
| BP-ID | H21-B3-001 | this file |
| Chapter ID | H21 | charter section 1 |
| Canonical target (not written by this lane) | `history/book/src/21-revolutionary-movements.html` | charter header |
| Chapter title to print | Revolutionary Movements and Their Ideas, 1897 to 1934 | charter title |
| Section count | 12 | section 3.1 |
| Lane count | 4 | section 11 |
| Reader tables (LIVE) | 6 | section 9 |
| Reader tables (GATED) | 1 (T-07) | section 9.4 |
| Figures | 2 | section 8 |
| Recorded no-visual decisions | 7 (NV-01 to NV-07) | section 8.4 |
| Claim rows in the ledger at final read | 161 (149 national, 12 Madhya Pradesh) | `H21-CLAIM-COVERAGE.tsv` |
| Claim rows owned by sections | 161 of 161 | Appendix A |
| Open gates | 4 (G-LAW-01, G-MP-02, G-MP-03, G-MP-04) | sections 7, 6, 9.4 |
| Closed gates | 2 (G-MP-01 by E2's return; G-KAKORI-01 by M-002) | sections 7.1, 9.4 |
| LOW and split-LOW rows barred clause by clause | 5 national plus 4 Madhya Pradesh | section 10.2 |
| Body word range | roughly 3,850 to 4,750 | section 3.3 |
| Dash invariant | zero U+2014, U+2013, U+2012, U+2015, U+2212, U+2010, U+2011, U+00AD | section 1.3 |
| ASCII invariant (adds to the dash rule) | zero U+00B7 and zero U+FFFD in reader copy | section 6, CF-04 |

Three tests in `tests/t_harness.py` read the built file mechanically. Two design consequences are
stated here so that nobody satisfies them by string insertion: the chapter's boundary paragraph
names the 1907 handover from H19 in a real sentence, and the same paragraph cross-references H20,
H22, H23 and H26 because the chapter genuinely stops at four sibling boundaries. No test is
satisfied by a string that is not also a true sentence.

---------------------------------------------------------------------------

## 1. Format resolution (owner-governed, inherited from H20 and restated once)

### 1.1 The five rejections

These are refusals, not preferences. A reviewer who finds any of them returns the file.

| ID | Refused | What that means in this chapter |
|---|---|---|
| FR-01 | Compulsory Trigger / Mechanism / Outcome / Exam Trap boxes | No `div` in the reader surface may be labelled Trigger, Mechanism, Outcome, Exam trap, or any synonym. The live draft ships 24 such divs across six stations and all 24 are deleted (CF-01). |
| FR-02 | Word caps and fixed per-section word quotas | The ranges in 3.1 are planning ranges for a lane. They are not printed limits, not validator counts, and not a reason to pad or to cut a fact. |
| FR-03 | Answer bands (3-marker, 5-marker, 11-marker) as printed templates | No model answer, no structure blueprint, no mark band, no "answer engineering" block. The live draft's `.mains` block is deleted whole (CF-02). Exam utility is carried by each section's closing nuance and by section 12's method, not by pre-written answers. |
| FR-04 | Fixed visual quotas, callout counts, or a rule that a section must carry a visual | Section 8 records seven decisions that no visual is right for a given section. A section with no table and no figure is a valid outcome. |
| FR-05 | Mandatory subheading sets | No section carries a required h3 list. Headings are written by the author to 1.2. |

### 1.2 What replaces them

1. Each section carries exactly one `h2`, numbered, assertive, readable as a table-of-contents
   line. The twelve final headings are fixed in 3.1 and are the only headings this blueprint fixes.
2. Below the `h2` the author uses as many tiers as the material needs and no more. Two h3s, four
   h3s, or none are all acceptable. There is no `h5`.
3. An `h3` states something about this section's material: a claim, a contrast, or a question
   specific to the content. A stock phrase such as Introduction, Overview, Background, or any of
   the four refused phase labels is refused at review.
4. No two sections may share a heading or a heading sequence.
5. The four-phase reasoning (catalyst, machinery, output, exam nuance) is a **drafting
   discipline**: the author tests the paragraph against it while writing and deletes the scaffold
   before returning the fragment. It never appears as a label, a box, or an icon.
6. Prose paragraphs run three to six sentences and break at each change of actor, arena or date
   function. A structured region (numbered list, table, stepper) is used where enumeration or
   lookup genuinely helps, and nowhere else.
7. Every number prints with its function attached ("four hanged, as the ledger's own list gives
   them" is acceptable; a bare 4 is not).
8. Where two readings exist, one crisp sentence names both and the author with each, then states
   what the chapter teaches. The sentence is written once, at first mention, and never repeated.
9. Every section closes with the one nuance MPPSC tests, in the section's own words. Not a
   labelled trap box.

### 1.3 Dash invariant, and the ASCII addition

Zero em-dashes (U+2014) and zero en-dashes (U+2013) anywhere in reader copy, in headings, in
tables, in figure labels, in twin text, in captions, and in code spans. Also zero U+2012, U+2015,
U+2212, U+2010, U+2011 and U+00AD. Use a hyphen, a colon, parentheses, or a restructured sentence.

H21 adds one clause to the inherited rule because the live draft violates it: reader copy is pure
ASCII. The draft carries eight U+00B7 middle dots as station separators (CF-04); a separator glyph
that has no print guarantee and no semantic function is replaced by a colon. The scan is run on
every lane fragment and on the assembled file.

### 1.4 Claim markers are build metadata

A marker is a row reference (`[N-091]`), never a citation format. Markers are attached to the
sentence or the list item at drafting time and are stripped at assembly. Consequences:

1. No parenthetical source citation, no page number and no edition string appears in reader copy.
2. The printed source strip names canonical works only, once, at the foot of the chapter.
3. A marker is authoritative only if the row exists in `H21-CLAIM-COVERAGE.tsv`. A sentence that
   needs a fact with no row is rewritten without the fact, and the gap goes to the lane's claims
   footer and then to BUILD-NOTES.md (section 10).
4. No reader table carries a claim column. The claim basis for every column lives in this
   blueprint's table register (section 9) and in the lane's claims footer. H20 shipped tables whose
   fourth column was headed "Claim" and empty in every row because markers were stripped at
   assembly. H21 cannot reproduce that defect because the column does not exist.

---------------------------------------------------------------------------

## 2. Date tie-break meta-rule (one rule, stated once, applied everywhere)

### 2.1 The rule

Every date, every single-source number and every table cell follows this rule, in this order.

| Clause | Content |
|---|---|
| R-A | **Primary institutional record first.** Teach the date that the primary institutional record supports, where a ledger row carries such a record: a statute's text, a court record, a session or committee record, an official publication, an instrument. A secondary printed history does not by itself settle a contested date. |
| R-B | **Otherwise both readings, one sentence, named attribution.** Where no decisive record exists and the readings conflict, the chapter prints both readings in one sentence, each named to the work that carries it, and teaches neither as the answer. |
| R-C | **Never a contested value alone in a table, figure, twin, node or list.** A cell carries the month or the year, or carries both readings with their tags. A contested day is never a cell value. |
| R-D | **A single MED or LOW row with no conflict prints attributed.** The basis and the confidence print in the same sentence or the same table row: "on the source read here", "on the standard chronology, not printed in the readable copy". |
| R-E | **Function before date.** Formation, announcement, plan, occurrence, sentence, execution and closure are separate objects. A date prints with the function it belongs to. Where a "conflict" is really two functions, R-E governs and no contested single date exists. |
| R-F | **An open gate means unprintable.** A fact whose resolving gate has not closed prints no settled value: the section prints the agreed part, or the month or year, or writes around the fact. |

No per-item exceptions exist. There is no "examination answer" instruction anywhere in this
blueprint, and no bare-date carve-out. A clause that contradicts another clause is deleted, not
harmonised.

### 2.2 Divergence register (twelve live divergences, one handling each)

| ID | Fact | Reading A, named | Reading B, named | Clause | Handling |
|---|---|---|---|---|---|
| div-H21-01 | Kakori day | August 1925 only, Spectrum copy read by E1 [N-096, MED] | 9 August 1925, standard chronology, and now a HIGH ledger row from two independent Spectrum editions [M-002] | A, E | **CLOSED by M-002.** Two editions agree on the day and the gap note says so, which is the case R-A was written for. The day prints from M-002, with the action named as a robbery and a prosecution. E1's month-level caution is recorded, not obeyed, and N-096 is not used for the day. |
| div-H21-13 | Who fired at Saunders | Bhagat Singh, Azad and Rajguru, in one Spectrum sentence [N-104, HIGH, 2020 print p. 350] | The standard narrative has Bhagat Singh and Rajguru firing while Azad covered the escape, and the corpus itself conflicts [M-006, HIGH for the events, LOW for the firing roles] | B, C, D | Print the killing, the month and the place. Do not print Azad as a shooter on N-104's wording alone. Either name the three as participants with both readings in one sentence, or name only the two the standard narrative gives and disclose the conflict. No figure node and no table cell carries a shooter role for Azad. |
| div-H21-14 | Leadership of the 1928 reorganisation | Six named participants and collective leadership adopted [N-099, HIGH] | Under Azad's leadership, with the same six listed [M-004, HIGH] | R-E | The two are compatible and are printed together: six named men carried out the reorganisation under Azad's overall leadership, and collective leadership was adopted as the working form. No disclosure sentence is needed, and the section must not imply Azad was absent from Kotla. |
| div-H21-15 | The HRA manifesto and the organ | A 1925 manifesto and an organ named Revolutionary [N-092, MED, N-093, HIGH] | The manifesto is titled The Revolutionary and was produced in evidence in the Kakori case [M-001, MED-HIGH] | B, D | Print the manifesto with E2's title and the case-evidence fact, and do not equate the organ with the manifesto in one sentence. Where both are named, the sentence distinguishes them. |
| div-H21-02 | Saunders killing day | December 1928, Spectrum [N-104, HIGH] | 17 December 1928, standard chronology, not printed in the readable copy [N-107, MED] | B, C, D | One sentence naming both. T-05's cell reads "December 1928". |
| div-H21-03 | Chittagong raid day | April 1930, Spectrum [N-126, MED] | 18 April 1930, standard chronology and the brief [N-127, MED] | B, C, D | One sentence naming both. T-03 and FIG nodes carry "April 1930". |
| div-H21-04 | Jatin Das fast | died on the 64th day, Spectrum [N-111, MED] | 13 September 1929, generally counted the 63rd day [N-111, MED] | B, C, D | Print the date and drop the count, as E1 section 9.2 rules. The draft prints both the date and 63 and is corrected (C-18). |
| div-H21-05 | Komagata Maru passengers | 370, Spectrum [N-063, HIGH] | 376, existing draft and standard accounts [N-064, MED] | B, D | Print an approximate figure with the attributed exact one in the same sentence. No table cell carries either numeral alone. |
| div-H21-06 | Budge Budge deaths | 22, Spectrum [N-063, HIGH] | 20, existing draft [N-066, MED] | B, C, D | Print the range with Spectrum's figure attributed. Never the average, never the larger number for effect. |
| div-H21-07 | Komagata Maru departure port | Singapore, Spectrum, source defect D7 [N-065, MED] | Hong Kong, standard accounts [N-065, MED] | B, F | Write around the port entirely, or print both with names. The port is not needed to teach the event; T-03 carries no port column. |
| div-H21-08 | February 1915 rising date and third cantonment town | corrupted in the OCR of SRC-01, unreadable [N-075, HIGH] | 21 February 1915, Ferozepur, Lahore and Rawalpindi, in the 2019 print [N-076, HIGH, second hand] | A, B, E | Print the 2019 reading with the edition named in the same sentence, and never quote the corrupted sentence. Stated as a plan, never as an occurrence. |
| div-H21-09 | Singapore mutiny sentences | 37 executed and 41 transported, single source [N-078, MED] | other totals in other accounts [N-078] | D | Attribute in the same sentence, or generalise to "dozens executed". No cell value. |
| div-H21-10 | Anushilan Samiti founder, 1902 | Promotha Mitter, Spectrum [N-030, HIGH] | Satish Chandra Basu, standard monographs, no locator here [N-031, LOW] | B, D | Print "founded in 1902 in Calcutta" and name the figures the source names, or disclose both. The LOW row may not carry an assertion. |
| div-H21-11 | Alipore accused | Aurobindo Ghosh and 37 others, Spectrum trials table [N-038, LOW] | other counts in other accounts [N-038] | D, F | Print "Aurobindo and others". The numeral 37 does not print. C.R. Das as defence counsel prints only as a standard-account attribution, never as a chapter assertion (C-06). |
| div-H21-12 | Kabul Provisional Government | the function is verified, the name is standard reference [N-060, HIGH; N-061, MED] | December 1915 with three portfolios, standard chronology, verification pending [N-061] | R-D, R-E | Print the function and the name as the standard designation. The founding month and the three portfolios do not print until a row carries them. |

### 2.3 Barred dates (no reading exists that may print)

| Bar ID | Item | Why barred | Row |
|---|---|---|---|
| BAR-01 | Chapekar execution date, and the death in custody of the fourth brother | standard reference only, no locator, LOW | N-005 |
| BAR-02 | Khudiram Bose hanging day (11 August 1908) and his age at death (18) | not printed in the readable source; absence established | N-036 |
| BAR-03 | Dhingra killing day, month, place, trial court and execution date | year only is printed | N-050 |
| BAR-04 | Cama's Stuttgart flag unfurling, August 1907 | absence established, LEAD-UNVERIFIED | N-056 |
| BAR-05 | Ghadar founding day (1 November 1913) and the name Pacific Coast Hindustan Association | not printed in the readable source | N-069 |
| BAR-06 | Bengal provincial statute names and years, 1924 to 1934 | LOW, no locator; see gate G-LAW-01 | N-135 |
| BAR-07 | Surya Sen arrest and execution days | month and year only are printed | N-129 |
| BAR-08 | Azad's death narrative in detail: the informer's identity, the casualty counts, the superintendent's personal presence, the duration of the gunfight, and the last-bullet temple detail | the consensus core is rowed, the cluster is LOW or LEAD and varies between the police account and the memoir tradition | M-008, BAR-08 |

### 2.4 Number discipline

1. Every contested casualty set prints as a range or as an attributed figure, never as an average.
2. The three Komagata Maru numbers (passengers, deaths, sentences of the Singapore mutineers)
   belong to three different events and share no table column, no figure, no comparison sentence.
3. A row that merged several ledger entries keeps every clause: the merged rows are N-036, N-038,
   N-039, N-041, N-043, N-047, N-051, N-052, N-054, N-055, N-061, N-062, N-069, N-073, N-074,
   N-078, N-079, N-081, N-084, N-088, N-090, N-091, N-092, N-094, N-095, N-098, N-100, N-110,
   N-111, N-121, N-123, N-126, N-128, N-130, N-135, N-137, N-138. A lane that prints one clause of
   a merged row and silently drops the rest is in breach, because the dropped clause is usually the
   one that makes the printed clause true.

---------------------------------------------------------------------------

## 3. Section register

### 3.1 The twelve sections

Word ranges are planning ranges. HTML ids do not encode section numbers, so a deep link survives
any later renumbering.

| # | Section ID | HTML id | Legacy anchor | Final h2 heading | Lane | Word range | Owner question |
|---|---|---|---|---|---|---|---|
| 1 | H21-FORM | `h21-form` | none | 1. Three Forms in Thirty-Seven Years: What Each Bought and What Each Cost | L1 | 240 to 300 | Why did the form change, and what did each change buy |
| 2 | H21-OPEN | `h21-before-bomb` | `h21-s1` | 2. Before the Bomb: The Doctrine Arrives, 1879 to 1905 | L1 | 300 to 370 | How did armed action become thinkable before there was any group to do it |
| 3 | H21-BENGAL | `h21-bengal` | none | 3. Partition as Supply and the Secret Society as Buyer: Bengal, 1902 to 1912 | L1 | 420 to 510 | Why did the most educated province produce the smallest organisations |
| 4 | H21-ABROAD | `h21-abroad` | `h21-s2` | 4. Forum Shopping: London, Paris, Berlin and a Government on Paper, 1905 to 1915 | L2 | 260 to 320 | What could be bought abroad that India could not supply |
| 5 | H21-GHADAR | `h21-ghadar` | none | 5. A Party of Migrant Soldiers: Ghadar, Komagata Maru and the Rising That Did Not Happen, 1913 to 1915 | L2 | 370 to 450 | Why did the one formation with a mass base fail without firing a shot |
| 6 | H21-LAW | `h21-repression` | none | 6. The Answer Is Always a Statute: Repression as the Mechanism, 1907 to 1934 | L2 | 340 to 410 | How did the state's reply shape the next organisational form |
| 7 | H21-HRA | `h21-hra-kakori` | `h21-s3` | 7. From Deed to Party: The HRA, the Written Programme and Kakori, 1922 to 1925 | L3 | 350 to 430 | What changed when a deed became a party with a written programme |
| 8 | H21-HSRA | `h21-hsra` | `h21-s4` | 8. Doctrine Moves Faster Than Practice: The HSRA, Saunders and the Assembly Bomb, 1926 to 1929 | L3 | 350 to 430 | Why did a group that had rejected assassination commit one |
| 9 | H21-IDEA | `h21-argument` | none | 9. What They Argued About: Violence, Religion and Socialism | L3 | 300 to 370 | What did they disagree about among themselves |
| 10 | H21-CHITTAGONG | `h21-chittagong` | `h21-s5` | 10. Organs of the State, Not Persons: Chittagong, 1930 to 1934 | L4 | 350 to 430 | What is the difference in kind between 1930 and 1908 |
| 11 | H21-MP | `h21-mp` | `h21-s6` | 11. An Agency Birth and a United Provinces Career: Madhya Pradesh in This Record | L4 | 300 to 390 | Exactly how does Madhya Pradesh appear, and how is that known |
| 12 | H21-METHOD | `h21-method` | none | 12. What They Did, What They Meant, What Memory Made of Them | L4 | 280 to 350 | Which sentence belongs to which of the three registers |

### 3.2 Span statement (one statement, used by every artifact)

The chapter opens in 1879 with the Ramosi Peasant Force, because armed doctrine has a prehistory
that the Bengal bomb of 1908 does not explain [N-001]. It closes at the 1930s organisations and
trials, with the Chittagong aftermath running to January 1934 [N-129]. It carries one aftermath
note to 1947 only where a named row supports it, and it narrates nothing after 1934 beyond that
note. Three sibling boundaries are stated in reader copy: H20 owns the Gandhian mass movements
1915 to 1942, so the 1920 to 1922 arc appears here as one back-reference clause and never as
narrative [N-147]; H22 owns extended peasant and labour analysis, so the Punjab political dacoities
of 1915 are named as evidence of social content and are not analysed as agrarian history [N-149];
H23 owns Bose, the INA and wartime mobilisation, so Subhas Bose appears here only as a consequence
of the 1924 ordinance [N-148]; H26 owns detailed regional and tribal biography, so the Madhya
Pradesh record is cross-referenced and not duplicated [N-146]. H19 ends at 1907, and section 2
states in one sentence that this chapter is the bridge from that close.

No heading may promise a range its content does not teach. This is the H20 repair F-10 lesson and
the live draft breaks it: its section 1 is headed 1902 to 1917 and its content stops at 1909
(C-01, C-24).

### 3.3 Word budget, derived

1. The live draft carries about 2,622 visible words across six stations and one answer block.
2. Siblings H16 and H17 carry about 3,480 and about 3,637 words each, per the H20 measurement
   carried in `H20-BLUEPRINT-R2.md` 3.4.
3. H21 spans 37 years against H20's 27 and needs twelve sections against the draft's six, because
   it must carry a repression mechanism section, an argument section, a method section and a real
   Madhya Pradesh section, none of which the draft has a home for.
4. 2,622 plus 43 per cent is 3,750. 2,622 plus 82 per cent is 4,770.
5. The twelve ranges sum to 3,860 to 4,760, stated in round terms as roughly 3,850 to 4,750. That
   is above the siblings, which the extra sections justify, and below the 3.5-times blowout that
   H20 rejected.

A section that exceeds its range records why in the lane's claims footer. A section that cannot
reach its range records the reason, and thinness is a review defect, not a rounding error. The
section 11 range was 200 to 260 while E2 was pending and is now 300 to 390, because four moves with
a confidence-bearing table need the room. The chapter total above already carries that change; it is
not restated anywhere else without a note in the handoff manifest.

### 3.4 Legacy anchor register

The live draft carries six anchors. Charter and CD-01 rule: a legacy anchor survives as an empty
span, placed as the first child of the nearest surviving section element, so an old deep link lands
at the top of the section that now carries its content. The six are registered here and nowhere
else. No anchor beyond the six is created.

| Legacy anchor | Old station content | New section | Why this is the nearest section |
|---|---|---|---|
| `h21-s1` | First phase in Bengal and Maharashtra, 1902 to 1917 | section 2, H21-OPEN | The old station opens with the Chapekar killing of 1897, which is section 2's material. Its Bengal bulk sits in section 3, one section later, and section 3 opens with a clause naming Savarkar and Abhinav Bharat so a reader landing one section late is one clause from the old opening. |
| `h21-s2` | Activities abroad, Ghadar and Komagata Maru | section 4, H21-ABROAD | Same content, now split from Ghadar, which becomes its own section 5. Section 4 closes with a forward clause to section 5. |
| `h21-s3` | HRA and Kakori | section 7, H21-HRA | Same content. |
| `h21-s4` | HSRA and Bhagat Singh | section 8, H21-HSRA | Same content. |
| `h21-s5` | Surya Sen and Chittagong | section 10, H21-CHITTAGONG | Same content. |
| `h21-s6` | Central India and Azad | section 11, H21-MP | Same content, now corrected and narrowed. The anchor is emitted so that an old link lands on the section that carries the name. |

---------------------------------------------------------------------------

## 4. Section plan

Fields per section, in this order: purpose, learner question, content obligations (obligations,
not headings), claims owned, claims conditional or interpretive, unresolved items to write around,
date rule for this section, cross-chapter ownership, visuals, boundary. Any heading below the `h2`
is written by the author to 1.2 and is not specified here.

### 4.1 Section 1: H21-FORM (L1)

- **Purpose:** the chapter's argument, stated before the narrative, so that the chapter is not a
  list. Individual assassination gave way to organised robbery and party building, and that gave
  way to a mass-linked organisation with a socialist programme. Each form bought something the
  previous form could not, and paid for it in a currency the previous form had not spent.
- **Learner question:** why did the form change, and what did each change buy and cost?
- **Content obligations:**
  1. The founding doctrinal fact: the first generation considered and rejected both a countrywide
     violent mass rising and an attempt to subvert the army, and chose individual heroic action on
     Russian and Irish lines [N-020]. This is the sentence the whole chapter explains.
  2. The recurring shape, stated once: a political aim, an armed method, a finance problem solved
     by robbery, and a communications target [N-021]. The novelty after 1897 is not the aim but the
     decision to start with a named official.
  3. The three forms named, with one clause each and no numbers: the single deed; the party with a
     written programme; the open front with a declared socialist goal. Transition claims are cited
     in citation-only mode here (section 5).
  4. The counterweight, placed before the narrative so the reader does not expect a triumph: no
     group in this chapter mobilised a mass base, and the organisations were repeatedly broken
     while the idea was not [N-044 at clause level; N-139 belongs to section 6].
  5. The one thing the chapter will not do: measure these groups by whether they could have won.
- **Claims owned:** N-020, N-021.
- **Conditional or interpretive:** none. The transition citations are citation-only.
- **Unresolved items to write around:** the source's term "propaganda by deed" is applied by
  Spectrum to the later phase, and the chapter must say so when it uses the term (section 2 owns
  N-018). The spine therefore describes the doctrine without borrowing that label.
- **Date rule:** no date except the 1897 opening, which is a year [N-003].
- **Cross-chapter ownership:** the 1922 withdrawal belongs to H20; the peasant question belongs to
  H22; the socialist vocabulary's afterlife belongs to H22 and H23. One clause each at most.
- **Visuals:** FIG H21.1 (section 8.1).
- **Boundary:** no narrative. If a paragraph here tells the reader what happened, it belongs in a
  later section and is cut.

### 4.2 Section 2: H21-OPEN (L1)

- **Purpose:** armed action did not begin with a bomb in 1908. It began as a doctrine with a
  European pedigree, a financing problem and a very small number of people, in two provinces, over
  about eight years.
- **Learner question:** how did armed action become thinkable before there was an organisation to
  carry it?
- **Content obligations:**
  1. The Indian precedent: the Ramosi Peasant Force of 1879, its aim, its plan to cut
     communications, its finance by dacoity, and its premature suppression [N-001].
  2. The cultural preparation: Tilak's propagation of militant nationalism through the Ganapati and
     Shivaji festivals and through Kesari and Maratta [N-002].
  3. The killing of 1897: Rand the Plague Commissioner of Poona and Lieutenant Ayerst, by Damodar
     and Balkrishna Chapekar [N-003]. Both dead men are named; the adjective is not supplied.
  4. The first legal answer: Tilak tried in 1897 for provocative articles in Kesari, eighteen
     months [N-004, MED]. State the year and the sentence, and stop at the row: whether that
     article was the ground of the prosecution is not printed.
  5. Mitra Mela 1899 and its merger into Abhinav Bharat in 1904 [N-006], with the doctrinal
     parentage named: Mazzini's Young Italy [N-007]. The borrowing is doctrinal, not stylistic, and
     that is why it is taught rather than footnoted.
  6. The material prerequisite: Nasik, Poona and Bombay as centres of bomb manufacture [N-008],
     and the Nasik killing of 1909 [N-009].
  7. The 1857 book as a work of preparation, not of history: 1857 re-read as a planned war of
     national independence, set against Seeley, K. Datta, S.N. Sen and R.C. Majumdar [N-012]. The
     book's evidentiary weakness is stated in the same breath as its argument.
  8. What the early groups believed about method: the deed as argument [N-018, with the source's own
     phase caveat], and the intention to remove the fear of authority rather than to remove a
     policy [N-019].
- **Claims owned:** N-001, N-002, N-003, N-004, N-005 (barred, gap register only), N-006, N-007,
  N-008, N-009, N-012, N-018, N-019.
- **Conditional or interpretive:** N-004 MED, prints with its basis in the sentence. N-014 MED is
  not used here (section 3 owns it). N-005 LOW is barred from reader copy: the chapter ends the
  Chapekar episode at the trial and prints no execution (BAR-01).
- **Unresolved items to write around:** the Chapekar execution and the fourth brother's death in
  custody; Savarkar's book title as printed in this copy varies from the standard title, so the
  chapter names the argument and flags the title variance in one clause rather than asserting the
  standard title; the publication year and the ban order are not printed.
- **Date rule:** years only in this section. 1879, 1897, 1899, 1904, 1909 [N-001, N-003, N-006,
  N-009]. The 1857 book prints as "at the beginning of the twentieth century" [N-012] because no
  year is rowed.
- **Cross-chapter ownership:** H19 owns 1857 and the Swadeshi movement as such; the 1857
  historiography paragraph here is about Savarkar's argument, not about 1857 [N-012].
- **Visuals:** T-01. No figure (NV-02 records the Ghadar map decision; the OPEN section needs none).
- **Boundary:** nothing after 1909. The Maniktala premises and the Anushilan founding open section 3.

### 4.3 Section 3: H21-BENGAL (L1)

- **Purpose:** the largest and best organised revolutionary theatre, taught as a supply and demand
  problem plus a policing problem. This is the section where the approver mechanism is taught,
  because it explains organisational form better than any raid does.
- **Learner question:** why did the most educated province produce organisations that could not
  survive a single trial?
- **Content obligations:**
  1. Partition as trigger: known in 1903, announced July 1905, in force October 1905, with the
     stated reason and the actual motive [N-022].
  2. The supply and demand statement: after the decline of the open movement, younger nationalists
     could not withdraw, looked for outlets, and were disillusioned by the leadership's failure to
     find new forms [N-023]. Swadeshi produced a supply of committed young men; constitutional
     politics had no demand for them; the secret society was the only buyer.
  3. The first groups: Midnapore under Jnanendranath Basu and the Calcutta Anushilan Samiti in 1902
     [N-024], with the founder contest disclosed in one sentence or the founder claim generalised
     (div-H21-10) [N-030, N-031].
  4. Function before drama: physical and moral training, insignificant until 1907 to 1908 [N-016],
     the bomb factory and religious school set up after Kanungo's return from Paris [N-013], and the
     premises' function verified while the Maniktala name is not [N-014, MED].
  5. The press: Yugantar from April 1906, the inner circle, the abortive actions [N-015]; the
     newspapers carrying the argument by 1905 to 1906 [N-028]; the Barisal Conference rhetoric,
     thirty crore people and sixty crore hands, force to be stopped by force [N-032].
  6. Reach and base: the narrow upper caste social base and its consequence [N-025]; the secret
     society covering Punjab, Delhi and the United Provinces [N-029].
  7. Finance: swadeshi dacoities as programme [N-026], the Barrah dacoity of 1908 [N-027], and the
     moral cost, which is that a dacoity is loud and recruits the group into ordinary criminality.
  8. Muzaffarpur 1908: the carriage, the wrong target, two women killed, Chaki's suicide, Bose's
     trial and hanging [N-035]; the 30 April date as the reference table gives it [N-036, MED]; the
     place trap, act in Muzaffarpur and trial at Alipore [N-037]. The act failed on its own terms
     and that failure is the core of the argument that followed.
  9. The approver mechanism: Gosain turned approver and was shot dead in jail, two members were
     hanged for it, and the demand for political prisoner status becomes central in 1929 [N-039,
     MED]; the approver as the cheapest route to a conspiracy conviction, and its reuse at Kakori
     and Lahore [N-041, MED]. Four consequences for organisation: trust collapses to the smallest
     unit, recruitment becomes a vetting problem, loyalty becomes the central virtue, and the state
     gains a low-cost method.
  10. The sequel violence of 1909 and 1910 [N-040], the abortive attempt on Fuller in 1907 [N-033],
      the naming defect on Pulin Das's group [N-034], and the Alipore case at row level: the whole
      gang arrested including the Ghosh brothers [N-017].
  11. The Delhi bomb of December 1912 and the Delhi to Punjab axis it establishes [N-043, MED].
  12. The verdict, printed as the source's own: revolutionary terrorism as the most substantial
      legacy of Swadeshi Bengal, holding educated youth for a generation, but religion kept Muslims
      aloof, heroism was quixotic, there was no mass involvement, and the upper caste base was
      narrow, so it could not withstand repression [N-044], with the three criticisms named
      together [N-045].
- **Claims owned:** N-013, N-014, N-015, N-016, N-017, N-022, N-023, N-024, N-025, N-026, N-027,
  N-028, N-029, N-030, N-031, N-032, N-033, N-034, N-035, N-036, N-037, N-038, N-039, N-040, N-041,
  N-043, N-044, N-045.
- **Conditional or interpretive:** N-036 MED, N-039 MED, N-041 MED, N-043 MED, N-014 MED. N-031 and
  N-038 are LOW: no assertion. N-041 is an inference and prints attributed as an inference.
- **Unresolved items to write around:** the killers of the approver are not named in the source;
  Aurobindo's accused count; the day of the Barrah dacoity; the Khudiram hanging day and age; the
  Maniktala name; whether the reference table's 30 April is the act or the filing.
- **Date rule:** 1903, July 1905 and October 1905 as three functions of one decision [N-022]; 1902
  for the founding [N-024]; April 1906 for the paper [N-015]; 1907 and 1908 for the training phase
  [N-016]; 30 April 1908 as the reference table prints it, attributed [N-036]; December 1912 for
  Delhi at month level [N-043].
- **Cross-chapter ownership:** H19 owns the Swadeshi movement and the partition agitation; the
  partition appears here only as the trigger. H22 owns the agrarian analysis of the dacoity
  doctrine; here it is a finance method.
- **Visuals:** T-01 is section 2's. This section carries no table and no figure: NV-01 records why.
- **Boundary:** nothing after December 1912 except the one forward clause to the London circle,
  which is section 4's opening.

### 4.4 Section 4: H21-ABROAD (L2)

- **Purpose:** going abroad was not romance. It was forum shopping, then publishing, then
  procurement, and it produced the first Indian claim to sovereign status abroad.
- **Learner question:** what could be bought abroad that India could not supply?
- **Content obligations:**
  1. Three institutional reasons, stated as problems the Indian jurisdiction could not solve:
     shelter, a press immune from the Press Acts, and arms [N-046].
  2. India House 1905: the Indian Home Rule Society, the student centre, the scholarship scheme and
     the journal [N-047, MED]. The scholarship is the mechanism worth teaching: it selected people
     in India and delivered them to a political environment abroad.
  3. Membership and title: Savarkar and Hardayal as members [N-048]; the journal title defect,
     The Sociologist in one passage and Indian Sociologist in the table, and the correct title is
     the second [N-049, MED].
  4. Dhingra 1909 and the self-sacrifice doctrine in his own printed words [N-050, N-051 MED].
     Year only (BAR-03).
  5. The consequences: London became too dangerous, the state answered the book with a ban and the
     killing with an extradition [N-052, MED]; the centre moved to Paris and Geneva [N-053]; the
     Hague arbitration held him guilty [N-054, MED]; two consecutive life transportations and ten
     years in the Andamans [N-011, MED]; the Nasik conspiracy case and the 1910 extradition [N-010].
  6. Paris and Geneva: Cama's operation and Bande Mataram, Ajit Singh on the continent [N-055, MED],
     and the Stuttgart claim barred with the reason stated in the gap register only (BAR-04)
     [N-056].
  7. Berlin 1915: the committee, its three founders, the German foreign office arrangement [N-057],
     its aims [N-058], and the dated choice of Berlin after 1909 [N-059].
  8. The Kabul mission and the provisional government: the missions to Baghdad, Persia, Turkey and
     Kabul, the three named envoys [N-060], the designation as the standard reference, and the
     month and portfolios withheld (div-H21-12) [N-061, MED].
  9. The assessment: what the foreign centres bought and what they cost, in one paragraph [N-062,
     MED].
- **Claims owned:** N-010, N-011, N-046, N-047, N-048, N-049, N-050, N-051, N-052, N-053, N-054,
  N-055, N-056, N-057, N-058, N-059, N-060, N-061, N-062.
- **Conditional or interpretive:** nine MED rows in this section. Each prints with its basis in the
  same sentence. N-056 is an absence finding and is used only to justify not printing the Stuttgart
  claim; it never reads as a positive statement about 1907.
- **Unresolved items to write around:** the Dhingra chronology; the Cama flag; the Kabul month and
  portfolios; whether the book's ban order has a locator; Savarkar's fifty years as a total.
- **Date rule:** 1905 [N-047], 1909 [N-050], 1910 [N-010], 1915 [N-057], after 1909 [N-059]. No day
  in the section. The Hague arbitration prints as an event without a date [N-054].
- **Cross-chapter ownership:** H23 owns Bose and the wartime mobilisation, so the Berlin Committee's
  German financing is taught as an Indian initiative with a foreign patron and is not narrated as
  the prehistory of the INA.
- **Visuals:** T-02.
- **Boundary:** nothing after 1915. The Ghadar plan is section 5 and is not previewed here beyond
  one clause naming that the same war produced it.

### 4.5 Section 5: H21-GHADAR (L2)

- **Purpose:** the one formation in this chapter with a mass base, composed of migrant wage labour
  and ex-soldiers, which failed militarily without firing a shot in India. Its achievement was
  ideological: a completely secular militancy [N-072].
- **Learner question:** why did the formation with a mass base fail where small cells survived?
- **Content obligations:**
  1. Komagata Maru: the ship, the passengers, the two months, the return to Calcutta in September
     1914, and the clash at Budge Budge [N-063]. Passenger count and deaths under div-H21-05 and
     div-H21-06; the port is not printed (div-H21-07).
  2. The party: the weekly paper, the San Francisco headquarters, the coast and Far East branches
     [N-067]; the base of ex-soldiers and peasants [N-068]; the pre-1913 work and the 1913 founding
     with the day withheld (BAR-05) [N-069]; the moving spirits [N-070]; the four-item programme
     [N-071]; the secular achievement [N-072].
  3. The 1914 conversion: the two events that turned propaganda into a plan [N-073], the call to
     India, the contact with Bengal, and the Punjab political dacoities of January to February 1915
     that targeted moneylenders and debt records in at least three of five cases [N-074]. The
     ledgers are the single best evidence of a social programme and get their own sentence.
  4. The plan of 21 February 1915 as a plan and never as an occurrence, with the 2019 print named
     for the date and the three towns (div-H21-08) [N-075, N-076].
  5. The betrayal and the cost: regiments disbanded, leaders arrested and deported, 45 hanged,
     Rashbehari Bose to Japan, Sanyal transported for life [N-077]. No shot fired in India, because
     the state's intelligence was better than the conspiracy's security.
  6. The Singapore mutiny of 15 February 1915 as a separate occurrence with its own units, its own
     leaders and its own grievances, never merged with the plan or with Komagata Maru [N-078, MED,
     div-H21-09].
  7. The Defence of India Act of March 1915 as the state's answer, in one clause here because
     section 6 owns the analysis [N-079, MED].
  8. The Bengal war plan: the Rodda purchase, the Bagha Jatin plans, the failure by poor
     coordination, and the death near Balasore in September 1915 [N-082, N-083, N-084 MED]. Three
     things had to happen at once in three places with no secure communications.
  9. Why it failed, as a list: no organised and sustained leadership, preparation underestimated at
     every level, an organiser unsuited to the job [N-081, MED], plus the two structural reasons the
     source implies and the chapter attributes as inference.
  10. The internments of the pan-Islamists under the same powers, in one clause [N-080].
  11. The postwar respite as a three-factor explanation, never as "the movement died down" [N-085].
- **Claims owned:** N-063, N-064, N-065, N-066, N-067, N-068, N-069, N-070, N-071, N-072, N-073,
  N-074, N-075, N-076, N-077, N-078, N-080, N-081, N-082, N-083, N-084, N-085.
- **Conditional or interpretive:** N-064, N-065, N-066, N-078, N-081, N-084 are MED. N-076 is HIGH
  but second hand from the H20 intake register and prints with the edition named. N-081's second
  clause is inference and is attributed.
- **Unresolved items to write around:** the departure port; the exact passenger count and death
  count; the founding day and the association's name; the third cantonment town from SRC-01; the
  Singapore sentences; the day of Bagha Jatin's death.
- **Date rule:** September 1914 [N-063]; 1913 [N-069]; 1914 [N-073]; January to February 1915
  [N-074]; 15 February 1915 [N-078]; 21 February 1915 as a plan with the 2019 print named [N-076];
  March 1915 [N-079]; September 1915 [N-084].
- **Cross-chapter ownership:** H22 owns the agrarian reading of the moneylender dacoities [N-149];
  H20 owns the wartime repression sequence and the Rowlatt extension, so the Defence of India Act
  appears here as this movement's answer and in H20 as the prehistory of 1919. H23 owns Bose, so
  Rashbehari Bose's flight to Japan is a clause and not a biography.
- **Visuals:** T-03. No map (NV-02).
- **Boundary:** nothing after the postwar respite except one bridge clause to section 7. The 1920
  to 1922 arc is H20's.

### 4.6 Section 6: H21-LAW (L2)

- **Purpose:** the colonial legal and policing response taught as a mechanism, not as background.
  Each phase of small-group violence was answered by a general statute, the general statute caught
  the wider political public, and the wider public then supplied the recruits and the sympathy the
  group could not generate alone.
- **Learner question:** how did the state's reply shape the next organisational form?
- **Content obligations:**
  1. The 1907 to 1910 set, read as one instrument per capability: the Seditious Meetings Act 1907,
     the Criminal Law Amendment Act 1908, the Indian Newspapers (Incitement to Offences) Act 1908,
     the Explosive Substances Act 1908 and the Indian Press Act 1910 [N-134]. Assembly, conspiracy,
     the newspaper, the explosive, the press: the state is learning its target list.
  2. The Defence of India Act of March 1915 and its three features, detention without trial,
     special courts with severe sentencing powers, and courts martial, with the observation that two
     of the three are administrative rather than judicial, which is what makes them portable to
     peacetime [N-079, MED].
  3. The 1924 ordinance after the Saha attempt, the arrests that followed including Subhas Bose's,
     and Saha's hanging [N-136]. The ordinance's name and date are not printed, and the section says
     so in one clause rather than guessing.
  4. The arsenal by 1930: twenty repressive Acts, in one clause here because section 10 owns the
     Chittagong aftermath [N-128].
  5. The provincial instrument list under gate G-LAW-01. What may print now: that the instruments
     were provincial, that they followed the pattern of administrative detention and special
     tribunals, and that the verified ledger does not carry their short titles. What may not print:
     the Bengal Criminal Law Amendment Act years, the Suppression of Terrorist Outrages Act, and
     Regulation III as settled facts, all of which rest on one LOW row [N-135] (BAR-06).
  6. The immediate occasion of the Assembly bomb: the Public Safety Bill and the Trade Disputes
     Bill, and the bill's defeat in the legislature in 1928 [N-137, MED, section 8 owns the bomb].
  7. The feedback loop in four steps, each with its evidence: a small group acts, a general statute
     follows, the statute catches the wider public, and the group changes form [N-138, MED]. This is
     the section's analytical centre and the chapter's causal spine. It is attributed as an
     interpretation, not printed as a rowed fact.
  8. What repression did not do: it did not destroy the tradition; the organisations were broken
     repeatedly and the idea was not [N-139].
  9. One clause on H23's boundary: Subhas Bose appears here only because the same ordinance reached
     him [N-148].
- **Claims owned:** N-079, N-134, N-135, N-136, N-138, N-139, N-148.
- **Conditional or interpretive:** N-079 MED, N-137 MED (cited, owned by section 8), N-138 MED and
  interpretive, N-135 LOW.
- **Unresolved items to write around:** the provincial statute short titles and years; the 1924
  ordinance's name and date; the list of the twenty Acts; whether Regulation III was used against
  these groups in these years. All of these go to BUILD-NOTES.md as gate items, none to reader copy.
- **Date rule:** 1907, 1908 and 1910 for the five Acts [N-134]; March 1915 [N-079]; 1924 [N-136];
  by 1930 [N-128]. No day in the section.
- **Cross-chapter ownership:** H20 owns the Rowlatt Act and the 1919 extension, so the chapter says
  once that the 1919 Act extended the 1915 logic into peacetime and points to H20 rather than
  narrating 1919.
- **Visuals:** T-04 and FIG H21.2.
- **Boundary:** the legal answer to the 1929 bomb is section 8's; this section supplies the pattern
  and does not re-narrate the trial.

### 4.7 Section 7: H21-HRA (L3)

- **Purpose:** the transition from the deed to the party. A written programme, a named state form, a
  treasury, a chain of command, and an open front alongside the secret one.
- **Learner question:** what changed when a deed became a party with a written programme?
- **Content obligations:**
  1. The 1922 hinge in one back-reference clause, never as narrative: the amnesty, the suspension of
     activity under Gandhi and C.R. Das, and the disillusionment after the withdrawal [N-086]. H20
     owns the withdrawal [N-147].
  2. The choice set: not the Swarajist councils, not the No-Changer constructive work, therefore
     violent methods alone [N-087].
  3. The cadre fact, which is the section's most important sentence: nearly all the major leaders of
     the 1920s revolutionary line had been Non-Cooperation participants, and the 1920s cadre is
     therefore a product of the Gandhian mass movement, not a survival from 1908 [N-088, MED].
  4. Two strands and two geographies, never narrated as one movement with one centre [N-089].
  5. Five named influences: trade unionism, the Russian Revolution, communist groups, the journals,
     and the memoirs and novels [N-090, MED, with the OCR title defects D5 named in the gap register
     and never copied].
  6. The founding: October 1924 at Kanpur, the three founders, the aim of armed revolution, the
     Federal Republic of the United States of India, and adult franchise [N-091, MED]. Adult
     franchise in 1924 is more radical than anything the Congress had then adopted, and that
     comparison is attributed.
  7. The written programme read in three steps: diagnosis, exploitation of man by man [N-092, MED];
     programme, nationalisation of transport and heavy industry plus labour and peasant
     organisation [N-093]; method, an organised and armed revolution, which is a rejection of the
     solitary deed, datable to 1925, four years before the Assembly bomb.
  8. Kakori: the 8-Down train at Kakori near Lucknow, official railway cash, the motive as inference
     and the robbery as verified [N-094, MED]; the day from the row that carries it, 9 August 1925,
     closed under div-H21-01 [M-002, HIGH]; the crackdown and its arithmetic, four hanged, four
     transported, seventeen jailed, with the four names printed from the same row [M-002]; and the
     two elements that survive from the older low-confidence row and still do not print, the
     passenger death and the sum taken [N-095].
  9. The continuity of finance: 1908 and 1925 used the same method, which is why the HRA inherits the
     first phase's problem and not only its courage [N-042].
  10. The audience change: youth, peasants and workers organised in unions and sabhas, not only the
      reader of a trial report [N-097].
  11. The organisational innovation stated plainly: the HRA and then the HSRA were the first bodies
      in this chapter to build an open organisation alongside the secret one [N-098, MED].
- **Claims owned:** N-042, N-086, N-087, N-088, N-089, N-090, N-091, N-092, N-093, N-094, N-095,
  N-096, N-097, N-098, N-149. Corroboration only, under the Appendix A.2 permission: M-001 for the
  founding and the manifesto title, M-002 for the Kakori day and the arithmetic.
- **Conditional or interpretive:** N-088, N-090, N-091, N-092, N-094, N-096, N-098 MED. N-095 LOW
  under Rule D, with every contested clause withheld. N-149 is a boundary row, one clause.
- **Unresolved items to write around:** the Kakori day and totals; the sum taken; the passenger
  death; the Hindi title of the manifesto; whether the founding meeting was in October and where;
  the two titles corrupted by OCR.
- **Date rule:** October 1924 [N-091]; 1925 for the manifesto and the organ [N-092, N-093]; August
  1925 in T-05 and 9 August 1925 in the prose sentence with both named [N-096].
- **Cross-chapter ownership:** H20 owns 1922. H22 owns the labour and peasant organisations the HRA
  decided to start, so the decision prints here and the analysis does not.
- **Visuals:** none. NV-03 records why Kakori gets no chart. T-05 is section 8's.
- **Boundary:** the HSRA renaming is section 8's first sentence, not this section's last.

### 4.8 Section 8: H21-HSRA (L3)

- **Purpose:** the socialist turn, and the contradiction that the group's first act after adopting a
  doctrine against individual terrorism was an individual assassination. Doctrine and practice ran
  on different clocks.
- **Learner question:** why did a group that had just rejected assassination commit one?
- **Content obligations:**
  1. The open front first, because it is the real innovation and it is dated 1926: the Punjab
     Naujawan Bharat Sabha, its work among youth, peasants and workers, its village branches, and
     the Lahore Students' Union [N-100, MED]. Two of its six rules: nothing to do with communal
     bodies, and religion as personal belief [N-101]. The open front solves recruitment, funding and
     survivability at the price of legal visibility.
  2. The Simon boycott context, where the Sabha appears alongside the Workers' and Peasants' Parties
     and the Hindustani Sewa Dal, compatible with a 1926 founding if founding and expansion are
     separated [N-102].
  3. The reorganisation: Ferozshah Kotla, September 1928, the six named participants, collective
     leadership, socialism as the official goal [N-099].
  4. Lajpat Rai: the lathi charge in October 1928 and the death on 17 November 1928 [N-103].
  5. Saunders: the killing in Lahore in December 1928 [N-104], handled under div-H21-13 because the
     corpus conflicts on who fired: the events print and no shooter role is attached to Azad; the
     printed justification [N-105], the contradiction named by the source itself [N-106], and the
     day under div-H21-02 [N-107, MED], which stays at month level in the table.
  6. The Assembly bomb of 8 April 1929: the Public Safety and Trade Disputes Bills as occasion
     [N-108], harmless bombs, the aim of making the deaf hear, and the object of arrest and a trial
     as a forum [N-109], with the legal setting from section 6 in one clause [N-137, MED]. This is
     the first action in the chapter whose primary intended product was publicity, and the bomb in
     the chamber is a rejection of the bomb as a weapon.
  7. Trial, fast and executions: the two proceedings [N-110, MED]; the fast for political prisoner
     status, with the date printed and the day count dropped (div-H21-04) [N-111, MED]; the
     Congress-organised defence and the household name [N-112]; the Irwin train bid of December 1929
     and the 26 incidents in Punjab in 1930 [N-113]; the hanging of the three on 23 March 1931
     [N-114].
  8. The consequence: a prison disciplinary dispute became a national question about the legal
     status of a political prisoner, and the executions landed during the Gandhi-Irwin negotiations.
     Both are consequences of the movement on politics, and the second clause depends on H20's
     verified timeline [N-111].
- **Claims owned:** N-099, N-100, N-101, N-102, N-103, N-104, N-105, N-106, N-107, N-108, N-109,
  N-110, N-111, N-112, N-113, N-114, N-137. Corroboration only, under the Appendix A.2 permission:
  M-004 for the leadership of the reorganisation, M-005 for the open wing and the secular rules, and
  M-006 for the events of December 1928 and April 1929 and for the shooter conflict.
- **Conditional or interpretive:** N-100, N-107, N-110, N-111, N-137 MED. N-111's second clause is
  interpretive and attributed.
- **Unresolved items to write around:** the Saunders day; the fast day count; the two case names as
  inferential; the founding month of the Sabha; the other four rules; the punctuation of the two
  quoted passages (re-check before quoting, N-105 and N-115).
- **Date rule:** 1926 [N-100]; September 1928 [N-099]; October and 17 November 1928 [N-103];
  December 1928 [N-104]; 8 April 1929 [N-109]; the fast date with no count [N-111]; 23 March 1931
  [N-114].
- **Cross-chapter ownership:** H20 owns the Gandhi-Irwin negotiations, so the negotiations appear in
  one clause as context and are not narrated. H26 owns Bhagat Singh's biography, so the section
  teaches the organisation and the argument, not the life.
- **Visuals:** T-05.
- **Boundary:** the ideas are section 9's. This section states what was done and what was declared;
  it does not analyse the doctrine.

### 4.9 Section 9: H21-IDEA (L3)

- **Purpose:** what the revolutionaries disagreed about among themselves, taught from documents
  rather than from attitudes. Three axes, three sets of evidence, no resolution.
- **Learner question:** what did they argue about, and who took which side?
- **Content obligations:**
  1. The violence axis: Bismil's death-cell appeal to give up pistols and revolvers and work in an
     open movement [N-119]; Bhagat Singh's court statement that revolution is not the cult of bomb
     and pistol and has no place for personal vendetta [N-115]; Vohra's published defence of the
     bomb [N-118]; and the persistence of assassination, which is the evidence that the argument was
     never settled [N-120].
  2. The class and method statements as doctrine: peasants must free themselves from landlords and
     capitalists as well as the foreign yoke, and it matters little whether the exploiters are
     British, allied, or purely Indian [N-116]; revolution by the masses and for the masses, with
     real revolutionary armies in villages and factories [N-117].
  3. The religion axis: oath and ritual in the early societies, the overemphasis that kept Muslims
     aloof, the later dropping of oath taking, and the Muslim members of Surya Sen's group [N-121].
  4. The dependence axis: a class analysis alongside dependence on Congress leaders for defence and
     legitimacy, a dependence never resolved [N-122, MED].
  5. Why Vohra's title matters: it is a written answer to the Gandhian critique of violence, by a
     bomb maker, and presenting the argument as a document is what turns the section from hagiography
     into political thought [N-118].
- **Claims owned:** N-115, N-116, N-117, N-118, N-119, N-120, N-121, N-122.
- **Conditional or interpretive:** N-122 MED. N-120 is a synthesis of verified rows and is
  attributed as a synthesis.
- **Unresolved items to write around:** the publication year of Vohra's book; the wording of the two
  OCR-read passages, which must be re-checked against print before quotation; whether the six rules
  beyond the two printed exist in the source at all.
- **Date rule:** this section carries almost no dates by design, because it is about argument. Any
  date it needs is a cross-reference to sections 7 and 8, cited, not restated.
- **Cross-chapter ownership:** H22 owns the socialist and labour argument's development after 1934;
  H23 owns Bose's own ideological line. This section stops at 1931.
- **Visuals:** none. NV-04 records why the three disagreements are not a grid.

### 4.10 Section 10: H21-CHITTAGONG (L4)

- **Purpose:** the difference in kind between 1930 and 1908, and the limit of the achievement. A
  group action against organs of the state, a declared government, women in combat roles, an open
  political base, and no socio-economic programme.
- **Learner question:** what is different in kind here, and what did it not achieve?
- **Content obligations:**
  1. The planner's own profile as analysis, not decoration: a Non-Cooperation participant, a
     national school teacher, imprisoned 1926 to 1928, secretary of the district Congress committee,
     a reader of Tagore and Nazrul Islam [N-123, MED]. This is the evidence against the marginal
     fanatic picture and it explains how 65 people could be recruited in one district.
  2. The plan: two armouries, telephone and telegraph lines, the railway link, with the three named
     associates [N-125]. The target list is military, against organs of the state.
  3. The raid in April 1930 under the banner of the Indian Republican Army, Chittagong Branch, the
     flag, the salute, the provisional revolutionary government, the dispersal into villages [N-126,
     MED], the day under div-H21-03 [N-127, MED].
  4. The name as a model borrowing that completes a chain: Young Italy in 1904, Irish republicanism
     by 1930 [N-126, second clause, attributed as inference from the name].
  5. The aftermath: panic becoming severe repression, twenty repressive Acts, villages burned and
     punitive fines [N-128]; the arrest in February 1933 and the hanging in January 1934 at month
     level; recruits pouring in afterwards [N-129].
  6. The women: shelter, messages, and combat, with the four named cases and the December 1931 and
     February 1932 months, and no day for any of them [N-130].
  7. The difference in kind as a list: group action against organs of the state rather than
     individuals [N-131]; a declared government rather than a gesture [N-132]; women in combat
     [N-130]; ritual dropped, which widened participation [N-121, cited]; a Congress district base
     rather than a secret samiti [N-123, cited].
  8. The limit, printed with the achievement: conservative elements retained, no broader
     socio-economic goals evolved, and those working with the Swarajists failed to support the Muslim
     peasantry against the zamindars in Bengal [N-133]. This is the sentence that keeps the section
     from becoming a legend.
- **Claims owned:** N-123, N-125, N-126, N-127, N-128, N-129, N-130, N-131, N-132, N-133.
- **Conditional or interpretive:** N-123, N-126, N-127 MED. N-121 is cited, owned by section 9.
- **Unresolved items to write around:** the raid day; the spelling of Lokenath Baul or Bhola; the
  arrest and execution days; the day of each of the four women's actions; the exact count of the
  group, which is MED inside N-126; the name defect D6 for Suniti Choudhury.
- **Date rule:** April 1930 [N-126]; December 1931 and February 1932 at month level [N-130];
  February 1933 and January 1934 at month level [N-129]. No day anywhere in this section.
- **Cross-chapter ownership:** H23 owns Bose and wartime Bengal; H26 owns the biographies of the
  four women. H22 owns the peasant question, so the zamindar clause is stated as the movement's
  failure and is not analysed.
- **Visuals:** none. NV-05 records why no five-axis comparison.

### 4.11 Section 11: H21-MP (L4), gate G-MP-01 CLOSED, gates G-MP-02 to G-MP-04 in force

- **Purpose:** state exactly how Madhya Pradesh appears in this record, correct the geography that
  the earlier draft got wrong, and name what the sources do not carry. The section's subject is not
  a regional narrative. It is one man's regional anchor and the discipline that keeps the anchor
  from growing into a legend.
- **Learner question:** why does Madhya Pradesh appear here at all, and how is that known?
- **Status:** E2 returned twelve rows and a per-item ownership table, so reader copy may be drafted.
  Three conditions travel with the rows and are gates, not suggestions: G-MP-02, the clause-level
  confidence split; G-MP-03, the Saunders shooter conflict shared with section 8; G-MP-04, the
  gazetteer locator gap on the birthplace.
- **Content obligations:**
  1. **The geography correction first, because it is the exam point.** The Bhavra and Alirajpur
     tracts were feudatory territory under the Central India Agency and were not part of the
     Central Provinces, so the defensible formula is an agency birth and a United Provinces career
     [M-009]. The phrase "Central Provinces connection" does not print, and no heading uses it.
  2. **The one anchor line on the birth, at the strength the row allows.** Azad is associated by
     regionally established convention with Bhavra in Alirajpur, and the birthplace rests on
     gazetteers and state commemoration rather than on the corpus read here, which the sentence
     says in the same breath [M-007, MED-HIGH as received convention with a stated corpus gap]. The
     careful formulation is a birth at Bhavra and a childhood elsewhere, because several tellings
     move the family to Alipura in Jhabua. The birth date prints as the commemorative standard with
     its printed variants disclosed, never as a bare day.
  3. **The organisational record, cited and not re-taught.** Azad's place in the HRA and at Kakori
     is established [M-003], and the founding, the Kakori arithmetic, the Kotla reorganisation and
     the open wing are taught in sections 7 and 8 from their own rows [M-001, M-002, M-004, M-005].
     This section cites them in one sentence as the reason a Madhya Pradesh anchor exists at all,
     and it re-teaches none of them.
  4. **The death in the one permitted formulation.** Azad died at Alfred Park, Allahabad, on
     27 February 1931 in a confrontation with police after years underground; the lone gunfight and
     the refusal to be captured are the consensus core; the informer's identity, the casualty
     counts, the superintendent's presence and the last-bullet detail vary between the police
     account and the memoir tradition, and the sentence says so [M-008, MED-HIGH for date, place and
     confrontation, LOW for the detail cluster]. No count of policemen, no officer's name, no
     duration and no temple detail prints.
  5. **What is not taught here, stated positively as ownership rather than as absence.** The
     Bundelkhand hideout tradition, the alias and the Satar ravines are regional commemorative
     memory, HIGH as memory and LEAD as history, and they belong to H26 if they are taught at all
     [M-010]. The Khandwa mail case and its three named figures belong to H26, and this chapter
     does not narrate them [M-011, LEAD]. No Central Provinces cell, no Nagpur thread and no
     Jabalpur revolutionary link is asserted [E2 A2 items 2 to 5, all LEAD-UNVERIFIED]. The earlier
     draft's sentence about contacts across Bhopal, Gwalior and Jabalpur is cut as inflation
     [M-009].
  6. **The rebuild after Kakori, in one cautious clause.** The organisation was rebuilt at Allahabad
     after the Kakori arrests, on standard histories, with no meeting name and no page claim until
     the record is opened [M-012, LEAD-MED].
  7. **The forward hand-off to H26**, in one clause, naming it as the owner of the regional and
     tribal biography.
- **Claims owned:** M-007, M-008, M-009. Citation-only: M-001, M-002, M-003, M-004, M-005, M-006,
  M-012, N-146, and the narrow national permission of 7.4.
- **Conditional or interpretive:** M-007 and M-008 are split-confidence rows and are used clause by
  clause under G-MP-02. M-012 is LEAD-MED and prints one clause with no name and no page claim.
- **Unresolved items to write around:** the birth date variants; the village's present-day name and
  the 2003 district reorganisation, which the chapter does not need and therefore does not print;
  the informer, the counts, the officer and the last bullet; the Khandwa case; the Nine Knights
  meeting name; whether any Central Provinces cell existed.
- **Date rule:** the birth prints as a commemorative standard at day level only with its variants in
  the same sentence, or at month and year level; the death prints as 27 February 1931 from M-008;
  nothing else in the section carries a date.
- **Cross-chapter ownership:** H26 owns the regional and tribal biography, the hideout memory and
  the Khandwa case. H20 hands the record to H21. This section hands the detail forward in a printed
  clause and does not absorb it.
- **Visuals:** T-07. No map and no portrait (NV-06).
- **Boundary:** the section may name Bhavra, Alirajpur and Allahabad, and may not name Orchha, the
  Satar, Tikamgarh, Khandwa, Bhopal, Gwalior or Jabalpur in any role.

### 4.12 Section 12: H21-METHOD (L4)

- **Purpose:** the historiographical discipline the charter requires. Three registers that must not
  be mixed, taught with the chapter's own examples, and the difference between what the groups did,
  what they intended, and what later memory made of them.
- **Learner question:** which sentence belongs to which register, and why does it matter for an
  answer?
- **Content obligations:**
  1. Register one, what was done, and how small it is: a failed carriage bombing, a train robbery, a
     bomb in a chamber, a raid on two armouries [N-140]. Datable and locatable, and in several cases
     it did not work.
  2. Register two, what was intended, in their own documents: remove fear of authority, arouse the
     people, a federal republic, end exploitation of man by man, demonstrate that the empire could be
     challenged [N-141].
  3. Register three, what memory made of them: pantheon, song, commemoration and later claims on
     legitimacy. Real, and not evidence about 1897 to 1934 [N-142, MED].
  4. The measurable effect, stated as three things only: the political mood of the educated young,
     the state's legal and policing apparatus, and the political vocabulary of the left [N-143, MED].
  5. The hagiography trap and its three counterweights, all of which print: the source's own three
     criticisms [N-044, N-045 cited from section 3], the Chittagong limit [N-133 cited from section
     10], and the Kakori arithmetic [N-095 cited from section 7 without reprinting the totals].
  6. The contested list made reader-facing: T-06, which prints both readings of each contested item
     with its named attribution and states what the chapter prints. The rule it teaches: where a
     figure is contested, print the range or the attributed figure, never the average and never the
     larger number for effect.
  7. The source base stated honestly: nine defects D1 to D9 are defects of the copy read and not of
     the printed edition [N-144]; no Chapekar, Dhingra, Cama or Kakori day may be asserted without
     verification [N-145]; and the school-text frame for this subject does not exist, because the
     NCERT volume carries no dedicated theme on revolutionary nationalism [N-124, MED]. The chapter
     says so rather than borrowing an authority it does not have.
  8. The three sibling boundaries, stated once each: H20 [N-147], H22 [N-149], H23 [N-148], H26
     [N-146].
- **Claims owned:** N-124, N-140, N-141, N-142, N-143, N-144, N-145, N-147.
- **Conditional or interpretive:** N-124, N-142, N-143 MED. N-140 and N-141 are syntheses of verified
  rows and are attributed as syntheses.
- **Unresolved items to write around:** the provenance count discrepancy, 141 rows naming SRC-01 in
  the ledger against 142 stated in E1 (R-18); the NCERT theme list, which must be checked against a
  print copy; whether any of D1 to D9 is a printing error rather than an OCR fault, which no row
  settles.
- **Date rule:** no new dates. Every date in this section is a citation of a date printed in an
  earlier section, with the section named in the sentence.
- **Cross-chapter ownership:** H20, H22, H23 and H26 as above. This section is where the four
  hand-offs are printed, and it is the only section that prints all four.
- **Visuals:** T-06.
- **Boundary:** no new fact. A sentence in this section that asserts something no earlier section
  printed is deleted.

---------------------------------------------------------------------------

## 5. The organisational-form argument as the spine

This is what makes the chapter more than a list. It is stated in section 1, taught in the sections,
and made explicit in the transitions below. Each transition names the claims that support it, so a
validator can check the argument sentence by sentence.

### 5.1 Transition one: the single deed becomes a party

| Field | Content |
|---|---|
| From | One or two men, a named official, no treasury, no successor |
| To | A party with a written programme, a named state form, a treasury, a chain of command and an open front |
| Why the first form failed | The act was not resourced by an organisation; there was no society behind it, no escape plan survived, and no cadre replaced the arrested men [N-003, N-009] |
| Mechanism of change, part one: trust | The approver made a conspiracy case cheap to prove, so trust collapsed to the smallest unit and recruitment became a vetting problem [N-039, N-041] |
| Mechanism of change, part two: supply | Swadeshi produced committed young men and constitutional politics had no demand for them, so the secret society was the only buyer [N-023] |
| Mechanism of change, part three: refusal of the alternatives | The Swarajist council route and the No-Changer constructive route were both rejected, which left violent method as the only remaining argument [N-087] |
| Mechanism of change, part four: personnel | The 1920s cadre came out of the Gandhian mass movement, which is why it wanted an organisation and not only a gesture [N-088, MED] |
| The formal break, dated | October 1924, Kanpur, three founders, armed revolution, a federal republic, adult franchise [N-091, MED] |
| The doctrinal break, dated | 1925: exploitation of man by man, nationalisation, labour and peasant organisation, and an explicitly organised armed revolution [N-092, MED, N-093] |
| What the form still could not do | It robbed a train to fund itself and paid with four hangings, four transportations and seventeen jailings [N-094, MED, N-095, LOW under Rule D] |

### 5.2 Transition two: the party becomes a mass-linked organisation with a socialist programme

| Field | Content |
|---|---|
| From | A secret party with a programme |
| To | A secret core plus an open front, a declared socialist goal, and an audience of youth, peasants and workers rather than readers of a trial report |
| The open front, dated | The Punjab Naujawan Bharat Sabha, 1926, with village branches, and two of its six rules against communalism and for religion as personal belief [N-100, MED, N-101] |
| The goal, dated and located | Ferozshah Kotla, September 1928: collective leadership and socialism as the official goal [N-099] |
| The audience shift | Youth, peasants and workers organised in unions and sabhas, not only the trial-report reader [N-097] |
| The organisational claim | The HRA and then the HSRA were the first bodies in this chapter to build an open organisation alongside the secret one [N-098, MED] |
| The doctrinal claim | Revolution by the masses and for the masses, with the real revolutionary armies in villages and factories [N-117] |
| The target shift | Group action aimed at organs of the colonial state rather than at individuals, to set an example and demoralise the bureaucracy [N-131] |
| The public method | A harmless bomb in a legislative chamber, with arrest and a trial as the intended product [N-109] |
| The limit of the transition | Mass-linked in intent and open in form, never mass in membership: no group here built a membership comparable to the Congress [N-143, MED] |

### 5.3 The counter-lock: three facts that stop this being a progress narrative

A chapter built on the two transitions above becomes a Whig story unless these three print.

1. **The contradiction.** The HSRA acted by individual assassination immediately after adopting a
   doctrine that rejected it, and the source names the contradiction [N-106]. Doctrine and practice
   ran on different clocks.
2. **The limit.** Chittagong retained conservative elements, evolved no broader socio-economic
   goals, and its Swarajist-linked members failed to support the Muslim peasantry against the
   zamindars [N-133].
3. **The verdict.** The source's own three criticisms are quixotic heroism, overemphasis on
   religion and a narrow upper caste base, and its own conclusion is that without a mass base the
   movement could not withstand repression [N-044, N-045].

### 5.4 What the argument obliges each section to do

1. Section 1 states the argument and cites the transitions.
2. Sections 2 to 5 supply the first form's evidence and its failure.
3. Section 6 supplies the external mechanism that forces the change: the state's general statutes.
4. Sections 7 and 8 supply the two transitions and their dates.
5. Section 9 supplies the internal argument, including the parts that were never resolved.
6. Section 10 supplies the last form's strongest example and its limit.
7. Sections 11 and 12 supply the regional boundary and the register discipline.

A section that narrates events without saying which form is being described, and what that form
bought or cost, has not done its job, whatever else it contains.

---------------------------------------------------------------------------

## 6. Corrections to the live draft

The draft is 28,760 bytes, about 2,622 visible words, six h2 headings, 24 phase divs, 24 phase
labels, six station wrappers, one inline SVG, zero tables, zero claim markers and zero sibling
cross-references. Each instruction below is binding on the lane that owns the section. A correction
may not be softened into a suggestion.

### 6.1 Content corrections (C-01 to C-24)

| ID | Draft says | Evidence supports | Governing claim |
|---|---|---|---|
| C-01 | "The disillusionment caused by the collapse of the Swadeshi Movement following the Surat Split (1907)" as the trigger of the whole chapter | The source's causal statement is the decline of the open movement, the inability of younger nationalists to withdraw, and the leadership's failure to find new forms. The Surat Split is not the rowed cause. Replace with the row's own mechanism. Also: the chapter must open at 1879, not 1897, or it has no prehistory. | N-023, N-001 |
| C-02 | "assassinated Walter Charles Rand, the tyrannical Plague Commissioner of Pune" | Two officials were killed, Rand and Lieutenant Ayerst. "Tyrannical" is an adjective no row carries. Name both dead men and drop the epithet. | N-003 |
| C-03 | "Mitra Mela in Nashik, which expanded into the secret revolutionary society Abhinav Bharat in 1904" | Mitra Mela was organised by Savarkar and his brother in 1899 and merged with Abhinav Bharat in 1904; Abhinav Bharat was formed after Mazzini's Young Italy. Say "merged into", not "expanded into", and add the Mazzini parentage, which is the load-bearing point. Nashik belongs to the bomb-manufacture row, not to the Mitra Mela sentence. | N-006, N-007, N-008 |
| C-04 | "In 1909, Anant Laxman Kanhere shot dead Nashik District Magistrate A.M.T. Jackson" | The row carries the killing of Jackson, the district magistrate of Nasik, in 1909. The assassin's name is in no row. Delete the name or open a row before print. | N-009 |
| C-05 | "Khudiram Bose (aged 18) ... hanged on 11 August 1908" | Neither the hanging day nor the age is printed in the readable source; both are standard reference with no locator here. Delete both, or print the year of the trial and hanging and put the day and the age in the gap register. | N-036, BAR-02 |
| C-06 | "Aurobindo Ghosh was brilliantly defended and acquitted by Chittaranjan Das" | The row that carries this is LOW, was asserted in this same draft, and is not in the readable source. Print "Aurobindo and others were tried and the case did not convict him of the charge", or attribute the defence to standard accounts in the same sentence, with no adverb. | N-038, N-017 |
| C-07 | "unfurled the first design of the Indian national flag at the International Socialist Congress in Stuttgart, Germany in August 1907" | The absence of this claim in the readable source is itself established. It is LEAD-UNVERIFIED and barred. Replace with the supported claim: Cama worked from Paris and Geneva and brought out Bande Mataram. | N-056, N-055 |
| C-08 | "Founded on 1 November 1913 at San Francisco as the Pacific Coast Hindustan Association" | The source prints "in 1913, the Ghadr was established". The founding day and the association name are not printed. Print 1913. | N-069, BAR-05 |
| C-09 | "Sohan Singh Bhakna (President)" and the trap naming him founding President with Hardayal as General Secretary and ideological chief | No row carries either office. The rows name the moving spirits. Delete the offices and keep the names the rows give. | N-070 |
| C-10 | "A Japanese steamship chartered by Gurdit Singh carrying 376 Indian passengers" and "killing 20 passengers" | Passenger count and deaths are contested: 370 or 376, and 22 or 20 with the source giving 22. The charterer's name is in no row. Print an approximate count with the source's figure attributed, print the deaths as a range with Spectrum's 22 named, and drop the charterer. | N-063, N-064, N-066 |
| C-11 | "triggering widespread armed revolts organized by Rash Behari Bose and Sachin Sanyal" | The 1915 plan was foiled at the last moment; there was no rising. Function rule: the plan is not an occurrence. Recast as "converted into a plan for February 1915", and state the plan's failure with the 45 hanged. | N-073, N-075, N-076, N-077 |
| C-12 | "The abrupt withdrawal of the Non-Cooperation Movement in February 1922" as the section's trigger | H20 owns the withdrawal and narrates it once. Reduce to one back-reference clause, then teach the revolutionaries' choice set from the 1920s rows. | N-147, N-086, N-087 |
| C-13 | "On 9 August 1925, ten revolutionaries ..." and "four leaders were hanged in December 1927: Bismil (Gorakhpur Jail), Ashfaqulla (Faizabad Jail), Roshan Singh (Naini Jail, Allahabad), and Rajendra Lahiri (Gonda Jail)" | M-002 gives the day, the four names and the totals from two independent editions, so the day now prints. The number ten, the December 1927 date and the four jail names are in no row. Keep the day from M-002, drop the count, keep the four names, drop the jails and the execution date. | M-002, N-094, N-096 |
| C-14 | "Ashfaqulla Khan was the first Muslim revolutionary to be hanged for conspiracy against British rule" | A superlative with no row, in the exact class the H20 review struck down. Delete. If a defensible first is available it must come from a row, and none is. | none, delete |
| C-15 | "lathi-charge in Lahore on 30 October 1928 led by British Police Superintendent J.A. Scott" | The row carries the lathi charge in October 1928 and Lajpat Rai's death on 17 November 1928. The day and the officer's name are unrowed. Month only, no officer. | N-103 |
| C-16 | "Chandrashekhar Azad covered their escape, shooting Head Constable Chanan Singh" | The constable, his rank and the covering story are unrowed. But the row's own attribution is also contested: Spectrum names Bhagat Singh, Azad and Rajguru, while E2 records an intra-corpus conflict and rules that Azad must not print as a shooter on that wording alone. Use div-H21-13: print the killing and the month, name Azad as a participant only inside a sentence that carries both readings, and print no constable. | N-104, M-006, div-H21-13 |
| C-17 | "two low-intensity, non-lethal smoke bombs into the empty benches", "quoting French anarchist Valliant", "raised the historic slogan Inquilab Zindabad" | The row carries bombs deliberately made harmless, the aim of making the deaf hear, and the object of arrest and a trial as a forum. Smoke, empty benches, the Valliant attribution, the leaflet detail and the slogan are all unrowed. Keep the row's three elements and delete the rest. | N-109 |
| C-18 | "Jatin Das attained martyrdom on 13 September 1929 after an epic 63-day hunger strike" | The source prints the 64th day; standard chronology gives 13 September 1929 and counts the 63rd. The instruction is to print the date and drop the count. The draft prints both and picks one silently. | N-111, div-H21-04 |
| C-19 | "secretly hanged on the evening of 23 March 1931 ... bodies surreptitiously cremated on the banks of the Sutlej at Hussainiwala" | The row carries the date 23 March 1931 and nothing about the hour, the secrecy or the cremation. Print the date; put the rest in the gap register. | N-114 |
| C-20 | "derailed the railway line", "Jalalabad Hills ... 22 April 1930 ... 12 revolutionaries attained martyrdom" | The row carries occupying two armouries, destroying telephone and telegraph lines and dislocating the railway link, and says the raid was successful and then dispersed. The derailment, the hills, the battle date and the twelve dead are unrowed. Use the row; the twelve go to BUILD-NOTES.md as a lead. | N-125, N-126 |
| C-21 | "Pritilata Waddedar led an armed attack on the European Club at Pahartali on 23 September 1932; wounded, she consumed potassium cyanide" | The row carries Pritilata Waddedar killed on a raid, with no date, no club, no cause of death. Row level only. | N-130 |
| C-22 | "shot dead Comilla District Magistrate C.G.B. Stevens", "Bengal Governor Stanley Jackson", "hanged on 12 January 1934", "subjected to brutal torture", "betrayed" | The rows carry the Comilla magistrate in December 1931, the governor at a convocation in February 1932, the arrest in February 1933 and the hanging in January 1934. No officer's name, no day, no torture and no betrayal is rowed. Strip to row level, month and year only. | N-130, N-129 |
| C-23 | Section 6 in full: birth on 23 July 1906 at Bhavra, Alirajpur district, the Satar river camp near Orchha, the alias, the Bhopal Gwalior Jabalpur contacts, 27 February 1931, Superintendent Nott-Bower, thirty minutes, three policemen killed, the self-inflicted temple wound | Now that E2 has returned rows, this is corrected rather than withdrawn, item by item. **Keep**, at the confidence the rows allow: the birth at Bhavra in Alirajpur as received convention with its corpus-gap flag [M-007]; the death at Alfred Park on 27 February 1931 as the consensus core with a disclosure of what varies [M-008]; "formerly Jhabua district" only if the 2003 reorganisation is rowed, which it is not. **Cut outright**: the Satar river camp and the alias [M-010, memory only, H26]; the Bhopal Gwalior Jabalpur contacts [M-009, inflation with no basis]; Nott-Bower by name; the thirty minutes; the three policemen; the right temple [M-008, detail cluster]; and the framing of the section as a biography. **Correct**: the district is Alirajpur in the Central India Agency and not a Central Provinces district, so the phrase "Central Provinces connection" does not print and the heading changes to an agency birth and a United Provinces career [M-009]. | M-007, M-008, M-009, M-010, G-MP-02, G-MP-04 |
| C-24 | The answer block: "Russian Narodniks, Italian Carbonari, and Irish Sinn Fein", "Kali oaths", "Durga Bhabhi", "Purna Swaraj (1929) and Karachi Economic Resolutions (1931)", and the claim that the revolutionaries radicalised the Congress toward them | The whole block is a refused answer band. Its content is also largely unrowed: the row names Russian and Irish models only, oath and religious ritual generally, and the political vocabulary of the left as an effect. Delete the block. Any surviving sentence must be rebuilt from rows in sections 3, 9 and 12. | N-020, N-121, N-143 |

### 6.2 Content the draft omits and the chapter must carry

These are not stylistic. Each is a required teaching element with rows behind it, and each is
absent from the draft. A reviewer should treat a missing item here as a defect of the fragment.

| ID | Missing element | Claims | Section |
|---|---|---|---|
| M-01 | The approver mechanism and its four consequences for organisation | N-039, N-041 | 3 |
| M-02 | The 1915 February plan, its betrayal, the 45 hanged, and the Singapore mutiny as a separate occurrence | N-074 to N-078 | 5 |
| M-03 | The Defence of India Act 1915 and its three features | N-079 | 6 |
| M-04 | The 1907 to 1910 statute set read one instrument per capability | N-134 | 6 |
| M-05 | The feedback loop, the chapter's causal spine | N-138 | 6 |
| M-06 | The Naujawan Bharat Sabha, its six rules and the Lahore Students' Union | N-100, N-101, N-102 | 8 |
| M-07 | The contradiction between the socialist doctrine and the Saunders killing | N-106 | 8 |
| M-08 | The three disagreements: violence, religion, Congress dependence | N-115 to N-122 | 9 |
| M-09 | The Congress-organised defence, the household name, the Irwin train bid and the 26 incidents of 1930 | N-112, N-113 | 8 |
| M-10 | The Chittagong limit sentence | N-133 | 10 |
| M-11 | The three registers of did, intended and remembered | N-140, N-141, N-142 | 12 |
| M-12 | The NCERT gap, stated honestly | N-124 | 12 |
| M-13 | The four sibling boundary sentences | N-146 to N-149 | 12, plus one clause each where used |

### 6.3 Format corrections (CF-01 to CF-10)

| ID | Draft form | Correction |
|---|---|---|
| CF-01 | 24 `div.phase` blocks and 24 phase labels across six stations, with Trigger, Mechanism, Outcome and Exam Trap as printed labels | Delete every phase div, every `p.phase-label`, the four phase classes and the five phase colour rules from the stylesheet. This is the H20 C-08 repair and its rejection list FR-01. A reviewer finding one phase div returns the file. |
| CF-02 | A `.mains` block carrying a 3-marker, a 5-marker and an 11-marker with a structure blueprint | Delete the block and its styles. No answer band, no model answer, no mark band (FR-03). |
| CF-03 | `<b>` and `<i>` throughout, 65 and 18 occurrences | Replace with `<strong>` and `<em>` (H20 C-07). |
| CF-04 | Eight U+00B7 middle dots as station separators | Replace each with a colon. Reader copy is ASCII (1.3). |
| CF-05 | `<section class="station">` with a `p.station-id` that repeats the h2 verbatim | Drop the station wrapper and the station-id paragraph, which duplicates the heading. Keep the `id` on the section element and keep `.station` styling only if it is applied to a plain section without the duplicate label. |
| CF-06 | `<h1>` "Revolutionary Movements for Indian Independence"; section 1 headed 1902 to 1917 with content to 1909; single h3 only inside the answer block | h1 becomes "Revolutionary Movements and Their Ideas, 1897 to 1934". Headings take 3.1's twelve texts. No heading promises a range its content does not teach (3.2). |
| CF-07 | Kicker only, no boundary statement, no source strip | Add the meta strip with the span statement of 3.2 and the one-line boundary, and a `footer.source-strip` before the container closes, naming canonical works only and carrying no page numbers. |
| CF-08 | One inline SVG titled as a two-phase matrix, with "PHASE I ... (1902-1917)" and "PHASE II ... (1922-1935)", and with node text carrying 18 April 1930, 27 Feb 1931 and the 63-day fast as settled values; hardcoded hex fills; 11px labels; a prose `sr-only` twin that describes a different figure | Replace with FIG H21.1 and FIG H21.2 as specified in section 8. Contested values may not appear in a node (Rule C). Every twin is a semantic table, not a prose description that disagrees with the drawing. |
| CF-09 | `page-break-inside: avoid` only; no `scope` on header cells; no captions; no `break-after` on headings | Use `break-inside: avoid` on tables, figures, twins and notes; `break-after: avoid` on h2, h3 and h4; `scope="col"` on every header cell; a real `<caption>` on every table in the "Table H21.n" form, written by the lane, never invented by the builder (CD-04 inherits). |
| CF-10 | No claim marker anywhere: zero occurrences of the row pattern, so no sentence can be mapped to a ledger row | Every sentence carries its marker at drafting time per 1.4. The builder strips markers at assembly; the lane's claims footer retains them. |

---------------------------------------------------------------------------

## 7. Madhya Pradesh section design, and the gates on it

### 7.1 Gate ledger

| Gate | State | Closed by | What it controls |
|---|---|---|---|
| G-MP-01, E2 rows exist | **CLOSED** | E2's return: twelve rows H21-M-001 to H21-M-012, with source identifiers, editions, locators and clause-level confidence | whether section 11 may be drafted at all |
| G-MP-02, clause-level confidence | **OPEN** | the lane reading each split row clause by clause and recording the split in its claims footer | how a row like "HIGH for the events, LOW for the firing roles" is used |
| G-MP-03, the Saunders shooter conflict | **OPEN** | sections 8 and 11 agreeing on one disclosed formulation (div-H21-13) | whether Azad can be printed as a shooter |
| G-MP-04, the birthplace locator | **OPEN** | the Alirajpur or Jhabua District Gazetteer, or a state commemoration volume, read and rowed | whether the birthplace claim can ever print without its corpus-gap flag |

The earlier version of this blueprint said that no Madhya Pradesh reader copy could be drafted until
E2 returned rows. E2 has returned them, so that prohibition is superseded here, in one place, and
nowhere else. What survives is a narrower prohibition set, in 7.4, which is strict about clauses
rather than about sections.

### 7.2 What E2 answered, and what it did not

The four questions this blueprint posed before E2 returned, and the answer each received:

| # | Question | Answer, and its effect |
|---|---|---|
| E2-Q1 | What exactly do the sources print about Azad's birth at Bhavra: spelling, jurisdiction at the time, present-day district, date? | **Answered, with a gap.** The birthplace is regionally established convention resting on gazetteers and commemoration, not on the corpus: Bhavra, Alirajpur and Jhabua all return zero in-repo hits. The date 23 July 1906 is the commemorative standard with printed variants. Alirajpur was carved from Jhabua in 2003. Effect: one anchor line at MED-HIGH with the corpus-gap flag and the variant disclosure, and no present-day-renaming sentence, so G-MP-04 stays open [M-007]. |
| E2-Q2 | What is established about the Central India and Central Provinces operational links: Orchha and the Satar camp, the alias, the Bhopal Gwalior Jabalpur contacts, arms or funding trails? | **Answered, and it is a correction.** Bhavra and Alirajpur were Central India Agency feudatory territory, not the Central Provinces. The hideout and alias tradition is HIGH as memory and LEAD as history. The Bhopal Gwalior Jabalpur sentence has no basis and is cut. No Central Provinces cell, no Nagpur and no Jabalpur revolutionary thread is established. Effect: the section opens with the geography correction, and the hideout goes to H26 [M-009, M-010, E2 A2]. |
| E2-Q3 | What are the competing accounts of the Alfred Park death, and which carries a locator? | **Answered, as a map rather than a winner.** Date, place and confrontation are the consensus core at MED-HIGH; the informer's identity, the casualty counts, the superintendent's personal presence, the duration and the last-bullet detail vary between the police account and the memoir tradition, and none is in the in-repo corpus. Effect: one sentence that discloses the variation instead of choosing, and no count, officer or temple detail in print [M-008]. |
| E2-Q4 | For every other figure, arms trail or funding trail, teach in H21, cross-reference, or leave to H26? | **Answered as a table.** Teach: the HRA founding, Kakori and its arithmetic, the Kotla reorganisation, the open wing, the birth anchor and the death core. Cross-reference only: the Khandwa mail case, after archival sourcing. Leave to H26: the hideout and alias memory, the Khandwa case and its three named figures, and any Central Provinces, Nagpur or Jabalpur thread. Effect: section 11's boundary clause and the cut list in 7.4 [E2 A3]. |

E2 also returned two findings that are not Madhya Pradesh findings at all, and both matter to the
whole chapter. First, the corpus contains no searchable handout coverage of the revolutionary
movements: the four relevant handout files are image-only, so the repository's handout series cannot
verify anything until it is OCRed. Second, three different Spectrum printings are in play (the
external 287-page copy E1 read, the 805-page Ahir edition and the 879-page 2020 edition), and a
printed page number may never be transferred between them. Both are recorded in the risk register as
R-20 and R-21.

### 7.3 The section's shape

The section is 300 to 390 words and carries four moves, in this order: the geography correction; the
birth anchor with its gap flag; the death in the one permitted formulation; and the ownership
boundary, including the rebuild-after-Kakori clause and the forward pointer to H26. It carries one
table, T-07. It narrates no event and tells no life story. If a paragraph begins to read like a
biography it has crossed into H26 and is cut.

### 7.4 The allow-list, and the clause-level bar

| Rule | Content |
|---|---|
| MP-AL-01 | **The allow-list is exhaustive and is exactly this: teaching rows M-007, M-008, M-009; citation-only rows M-001, M-002, M-003, M-004, M-005, M-006, M-012 and N-146; and the narrow national permission in MP-AL-05.** No other row may appear in section 11 in any role. |
| MP-AL-02 | **Confidence decomposes to the clause.** A split row prints only the clauses whose own confidence carries them: M-006 prints the events and not the firing roles; M-007 prints the received convention and not a settled date; M-008 prints the date, place and confrontation and not the detail cluster; M-009 prints the geography correction and not a contact network; M-010 prints memory and not history, and therefore does not print in H21 at all. |
| MP-AL-03 | **No LOW clause, no LEAD clause and no zero-hit finding may enter reader copy**, in any grammatical role, including as a correction, a distractor, or a "commonly said but wrong" warning. M-011 and M-010 are excluded by this rule even though they are in the ledger. |
| MP-AL-04 | **No claim rests on a zero-hit row.** A zero-hit result records that a search of named files found nothing. It cannot support "there was none". The chapter does not say that Madhya Pradesh had no revolutionary cell, because no row supports that either; it says what is established and stops. |
| MP-AL-05 | **Narrow national permission.** Section 11 may cite N-146 (the boundary row), and may cite N-088, N-104 and N-113 only as placements of facts already printed in sections 7 and 8, with no numbers and no re-teaching. It may not cite any other national row. |
| MP-AL-06 | **Every Madhya Pradesh date prints with its basis and its confidence in the same sentence or the same table row.** There is no carve-out and no day-level exception. |
| MP-AL-07 | **The cut list, which is absolute.** None of the following may appear in section 11 in any role: the Orchha and Satar hideout and the Pandit Harishankar alias; the Khandwa mail case and its three names; any Bhopal, Gwalior or Jabalpur contact sentence; any Central Provinces ownership of the birth districts; the 2003 district reorganisation; the informer; the superintendent; any casualty count; the duration of the gunfight; the last-bullet temple detail; and any epithet attached to the death. |

### 7.5 What H26 owns and this chapter must not absorb

Azad's biography in full, including the childhood after the family moved; the hideout and alias
tradition, taught if at all as labelled regional memory; the Khandwa mail case and its three named
figures; the district-level and princely-state itinerary; the named tribal and regional fighters;
the memorial and commemoration record; the gazetteer material; and every Madhya Pradesh place name
outside the allow-list. H21 prints one anchor, one death frame and a boundary. If H26's own sourcing
is thin for an item, that exposure is H26's and the validator raises it there; it is not a reason for
H21 to fill the gap.

---------------------------------------------------------------------------

## 8. Visual specification

Two figures. No count is mandated, and the seven decisions in 8.4 are as authoritative as the two
figures.

### 8.1 FIG H21.1, the organisational-form spine

| Field | Content |
|---|---|
| Owner | section 1, H21-FORM, lane L1 |
| Kind | inline SVG, three stations in a left-to-right band with two labelled transition arrows and one counter-lock strip beneath |
| Learner question | what did each form buy, and what did each cost? |
| Relationship shown | form changes are choices with a price, and the prices are different in kind: the first form spent lives and bought a template; the second spent cadre and bought a programme; the third spent legal invisibility and bought reach |
| Claims in node A, the single deed | N-003, N-009, N-033, N-035, with N-020 as the doctrine label |
| Claims on arrow A to B | N-023, N-039, N-041, N-086, N-087, N-088 |
| Claims in node B, the party with a programme | N-091, N-092, N-093, N-094 |
| Claims on arrow B to C | N-098, N-100, N-106, N-109, N-117 |
| Claims in node C, open front and mass appeal | N-099, N-101, N-126, N-131 |
| Claims in the counter-lock strip | N-044, N-095, N-106, N-133, N-143 |
| Why this representation, not an alternative | A timeline was the obvious alternative and it is the wrong instrument: a timeline teaches sequence, and the chapter's question is about form and price, which are properties of a period rather than of a date. A table was the second alternative and it cannot show a direction of change with a named cost on the arrow. The three-station band is the smallest drawing that shows both. |
| Why not a phase wheel or a summary card | Those are the rejected Trigger, Mechanism, Outcome template returning through the visual door (H20 NV-06). This figure has no input, process and output boxes; it has three forms and two priced transitions. |
| Semantic text twin | a `table` with class `svg-twin`, four columns: Form, What it bought, What it cost, What ended it. One row per station. Placed inside the `<figure>`, after the `<svg>` and before the `<figcaption>`, so a page break cannot separate them. The twin does not restate the section's prose: the prose describes the forms, the twin states the trade. |
| Greyscale and print | no colour-only encoding: node A is a light solid fill with a 1pt stroke, node B a 45 degree hatch with a 2pt stroke, node C a dot pattern with a 3pt stroke. Differences survive a monochrome laser print and a photocopy. Text is 11px minimum at a 739px container width, node labels wrap at 34 characters, and no label is below 11px in the rendered SVG. `break-inside: avoid` on the figure and on the twin. |
| Contested values | none may appear. The figure carries no day, no passenger count, no casualty figure and no percentage. The only numerals are years. |
| Insertion point | section 1, after the second paragraph and before the counterweight paragraph, so the reader meets the argument, then the picture of the argument, then its limit. |

### 8.2 FIG H21.2, the repression loop

| Field | Content |
|---|---|
| Owner | section 6, H21-LAW, lane L2 |
| Kind | inline SVG, four steps in a closed cycle with numbered nodes, one exit arrow labelled as what the loop did not do |
| Learner question | how did the state's reply shape the next organisational form? |
| Relationship shown | a return path, which is why a table cannot carry it: the fourth step feeds the first step of the next phase |
| Claims per node | step 1, a small group acts [N-134, N-136]; step 2, a general statute follows [N-134, N-079, N-136]; step 3, the statute catches the wider political public [N-138]; step 4, the group changes form [N-091, N-099, N-100]; exit arrow, what the loop did not do [N-139] |
| Why this representation | the content is a cycle with a feedback edge and one dead end, and an SVG is the only static form that shows both a cycle and an exit without inventing magnitudes. A numbered list would lose the return edge; the stepper alternative is refused because a stepper implies a sequence with a start and an end, and this loop has neither. |
| Attribution requirement | N-138 is MED and interpretive. The caption must state, in one line, that the loop as a single mechanism is the ledger's interpretation and not a rowed fact, and that each step rests on the rows named. An unlabelled causal diagram would be the chapter's biggest over-claim. |
| Semantic text twin | a `table` with class `svg-twin`, three columns: Step, What happens, What the evidence is. Four rows plus one row for the exit. Same placement rule as 8.1. |
| Greyscale and print | numbered circles differ by stroke weight and fill, not by hue; the return arrow is dashed and the exit arrow is solid, so the two are distinguishable without colour. Minimum label 11px. `break-inside: avoid`. |
| Contested values | the "twenty Acts by 1930" numeral does not appear in a node. The node reads "twenty repressive Acts, in the source's phrase" only if the phrase fits in 34 characters, otherwise "the statute count had grown". No provincial statute name appears in any node while G-LAW-01 is closed. |
| Insertion point | section 6, after the four-step paragraph and before the paragraph on what repression did not do. |

### 8.3 Shared rules for both figures

1. A figure that is not registered in this section may not be built. A lane that believes a new
   figure is needed requests an ID from the blueprint owner before drafting.
2. Every figure carries `role="img"`, an `aria-labelledby` pointing at a `title` and a `desc`, and a
   `svg-twin` table. A prose twin that describes something other than the drawing is a defect
   (the live draft's twin describes a figure that is not drawn: CF-08).
3. No figure carries a teaching fact that is not also in the section's prose. The figure is a second
   view of the argument, never the only place a fact lives.
4. No SVG text below 11px, no text converted to paths, no bitmap, no external reference, no
   `<script>`, no inline event handler.
5. Print behaviour: each figure plus its twin plus its caption is one unbreakable unit; if the unit
   exceeds a page the engine may break it, and the caption repeats the figure number on the next
   page as a running line. A figure never lands on a page without its caption and never before the
   paragraph that introduces it.

### 8.4 No-visual decisions (recorded, not quotas)

| ID | Section | Decision | Reason |
|---|---|---|---|
| NV-01 | 3, H21-BENGAL | no organisation chart of Anushilan and Jugantar | The relationship between the two is contested in the sources and the naming is defective in one of them. A chart would freeze a contested structure into a picture, which is the same error as putting an interpretive row into a table cell. T-01 carries the year, body and function lookup instead. |
| NV-02 | 5, H21-GHADAR | no map of the Pacific coast, the Komagata Maru route or the three cantonments | The ledger cannot settle the departure port and cannot read the third town from the primary copy. A map would draw contested lines as if they were geography. T-03's function column teaches the same relations. |
| NV-03 | 7, H21-HRA | no bar chart of Kakori's cost | A chart would put a cash box and four lives on one scale. The totals are also LOW. The arithmetic is a sentence, and it is a better sentence than a chart. |
| NV-04 | 9, H21-IDEA | no grid, quadrant or table of the three disagreements | The positions are attributed interpretation. A grid converts an argument into cell values and then into marks, which is exactly what the H20 review struck down when an interpretive row rode inside a numbers table. Prose with named positions is the honest carrier. |
| NV-05 | 10, H21-CHITTAGONG | no radar or five-axis comparison against 1908 | A five-axis graphic invents magnitudes for qualitative differences. The five differences are a numbered list in prose. |
| NV-06 | 11, H21-MP | no map of Madhya Pradesh, no district list, no portrait plate, no regional timeline | The rows carry one anchor, one death frame and one geography correction, not a geography. A map would imply a district coverage the chapter does not have, and it would put the cut-list cluster (the hideout, the ravines, the Khandwa line) into the one form a reader trusts most. A four-row table is the honest instrument. |
| NV-07 | whole chapter | no phase wheel, no three-form summary card repeating FIG H21.1, no second copy of the loop in section 12 | The rejected template returning through the visual door, and duplication of what sections 1 and 6 already carry. Section 12 cites the loop; it does not draw it again. |

---------------------------------------------------------------------------

## 9. Table register

### 9.1 Rules

1. One ID, one owner section, one owner lane. The register is the only authority. A lane may not
   invent, rename, repurpose or split an ID.
2. Every ID is in one of three states: LIVE (may be built), GATED (defined here, must not be
   emitted until the named gate closes), DELETED (does not exist and may not be revived without a
   fresh assignment). A GATED ID that is still gated when assembly runs is deleted from the build,
   not emitted empty.
3. No reader table carries a claim column. The claim basis for each column is documented here. This
   is the structural fix for the H20 defect where a "Claim" column printed empty in every row.
4. A cell may not assert more than its row's text, and a cell may not carry a contested value alone.
5. Every table carries a `<caption>` in the "Table H21.n" form, written by the lane, plus
   `scope="col"` on every header cell and `break-inside: avoid`.
6. Table numbers follow document order, because that is the order the learner meets them. No table
   number is assigned to a section that does not carry a table.

### 9.2 LIVE tables

| ID | Owner | Columns | Claim basis, column by column | Cell rules |
|---|---|---|---|---|
| T-01 | 2, H21-OPEN | Year | Body or event | Place, only where the row prints one | What it was for | Year and body: N-001, N-002, N-003, N-006, N-007, N-008, N-009, N-012. Place: printed only where the row prints it, so the 1899 row carries no place because N-006 does not; Nasik, Poona and Bombay appear only in the N-008 row. Function: N-001 for the rising, N-006 and N-007 for the society, N-008 for supply, N-012 for the book. | No cell carries a day. The 1857 book's cell reads "beginning of the twentieth century", not a year, because no year is rowed. |
| T-02 | 4, H21-ABROAD | Centre | Years | What it was for | What it produced | What ended it | Centre and years: N-047, N-053, N-057, N-059. Function: N-046, N-047, N-057, N-060. Product: N-048, N-051, N-055, N-058, N-060. End: N-052, N-062. | No cell names the Stuttgart flag. The Kabul row's "produced" cell reads "a government on paper", not a month or a portfolio list. |
| T-03 | 5, H21-GHADAR | Date | Event | Function: plan, occurrence or sentence | What it produced | Date and event: N-063, N-067, N-069, N-073, N-074, N-076, N-078, N-082. Function: N-075 and N-076 for plan, N-077 and N-078 for sentence, N-063 for occurrence. Product: N-072, N-077, N-084. | No port column. The 1915 row reads "21 February 1915, as the 2019 print gives it" and the function cell reads "plan". The Singapore row is a separate row and never shares a cell with the plan. |
| T-04 | 6, H21-LAW | Statute | Year | Capability it answered | What it licensed | Statute and year: N-134 for the five, N-079 for 1915, N-136 for the 1924 ordinance at "ordinance, 1924" because the name is not printed. Capability: N-134 read one instrument per capability. What it licensed: N-079 for detention, special courts and courts martial, N-136 for arrests, N-128 for the count reaching twenty. | While G-LAW-01 is closed, no cell carries a provincial Act name or a Regulation number. The 1924 cell reads "a new ordinance, 1924". |
| T-05 | 8, H21-HSRA | Action | Date | Declared purpose | What it produced | Action and date: N-103, N-104, N-107, N-108, N-109, N-114. Declared purpose: N-105, N-109, N-108. Product: N-110, N-111, N-112, N-114. | Dates at month level in the cell. No day. The Assembly row's purpose cell reads "publicity and a trial", not "protest". The Kakori arithmetic does not appear here; section 7 owns it. |
| T-06 | 12, H21-METHOD | Item | Reading A, named | Reading B, named | What this chapter prints | Both readings: the twelve divergences of 2.2, restricted to those that touch a number or a date the chapter prints. This table is the only reader-facing surface on which a contested value appears twice, and it appears twice on purpose. | No cell carries a single contested value. Every row states a print rule, never an answer. No item appears here that is not also disclosed in prose at first mention. |

T-07 is the seventh LIVE table and is defined in 9.4 rather than in this table, because its columns
are confidence-bearing and its claim basis is the Madhya Pradesh allow-list rather than a national
row set.

### 9.3 Section-to-table map

| Section | Table | Figure |
|---|---|---|
| 1, H21-FORM | none | FIG H21.1 |
| 2, H21-OPEN | T-01 | none |
| 3, H21-BENGAL | none (NV-01) | none |
| 4, H21-ABROAD | T-02 | none |
| 5, H21-GHADAR | T-03 | none (NV-02) |
| 6, H21-LAW | T-04 | FIG H21.2 |
| 7, H21-HRA | none (NV-03) | none |
| 8, H21-HSRA | T-05 | none |
| 9, H21-IDEA | none (NV-04) | none |
| 10, H21-CHITTAGONG | none (NV-05) | none |
| 11, H21-MP | T-07 | none (NV-06) |
| 12, H21-METHOD | T-06 | none |

### 9.4 GATED and DELETED IDs

| ID | State | Gate | Definition | Effect |
|---|---|---|---|---|
| T-07 | **LIVE** | G-MP-02 and G-MP-04 control the cells, not the table | a Madhya Pradesh matrix with four columns: Item | What the row says | Confidence, as the row splits it | What it licenses. Claim basis: Item and What the row says from M-007, M-008 and M-009 as teaching rows, and from M-001, M-002, M-004 and M-005 as citation-only rows; Confidence from each row's own confidence string, printed as the row states it, including a split such as "HIGH for the events, LOW for the firing roles"; What it licenses is the allow-list rule that governs the row, cited as the section 7 rule number and never as a row. | Built in section 11 only. A row with a LOW clause appears with that clause marked and its LOW content omitted from the cell. No row from MP-AL-03 or MP-AL-07 appears in any cell. |
| G-LAW-01 | GATE, not an ID | closes when the provincial statute set is verified against a printed locator | The Bengal instruments of 1924 to 1934, their short titles, years and tribunal provisions rest on N-135, which is LOW. | T-04 carries no provincial statute name, and section 6 states in one clause that its verified ledger does not carry them. A new row request is recorded in BUILD-NOTES.md. |
| G-KAKORI-01 | **CLOSED** | closed by M-002, which gives the four names and the totals from two independent editions | N-095 was LOW because the totals were contested. M-002 supplies the same totals at HIGH from two printings, so section 7 prints them from M-002 and records N-095 as corroborated rather than relied on. | The four names and the 17, 4 and 4 arithmetic print from M-002. The passenger death and the cash sum remain outside every row and stay in BUILD-NOTES.md. |
| T-05b, T-08, T-09 and later | DELETED | not applicable | This chapter has seven LIVE tables and no gated table. | No ID beyond T-07 exists. A lane that needs an eighth table requests an assignment. |

---------------------------------------------------------------------------

## 10. Gap register design

### 10.1 Where unverified material lives

One artifact, one destination, one rule.

| Layer | Artifact | Audience | Assembled into HTML |
|---|---|---|---|
| Drafting | the lane fragment's claims footer, `Build-time gap block` | the blueprint owner and the next researcher | never |
| Staging | `staging-h21/BUILD-NOTES.md` | researchers and the validator | never |
| Reader | nothing | the learner | not applicable |

The rule, stated as an obligation: **an unverified, LOW, LEAD-UNVERIFIED, barred or gated item is
diverted by the builder to `staging-h21/BUILD-NOTES.md` and appears in no reader copy, no table, no
figure, no label, no caption, no twin and no note.** A lane that meets such an item records it in
the gap block of its claims footer; assembly moves every gap block into BUILD-NOTES.md and strips
the block from the fragment before it enters the DOM. H20 shipped its gap blocks in the reader file
and printed prose labelled "never printed", which is the defect this section exists to prevent.

### 10.2 The LOW and split-LOW quarantine

Five national rows and four Madhya Pradesh rows carry a LOW element. Each has a named home and a
named bar. The bar applies to the clause, not to the row.

| Row | Item | Home | Bar |
|---|---|---|---|
| N-005 | Chapekar executions and the fourth brother's death in custody | BUILD-NOTES.md | no execution date, no hanging, no death in custody in reader copy (BAR-01) |
| N-031 | Satish Chandra Basu as founder of the Calcutta Anushilan Samiti | BUILD-NOTES.md; the founder contest is disclosed under div-H21-10 | no assertion; the rigid form prints the founder contest or generalises |
| N-038 | Aurobindo and 37 others in the Alipore case; C.R. Das as defence counsel | BUILD-NOTES.md | the numeral 37 does not print; counsel prints only as a standard-account attribution or not at all |
| N-095 | Kakori totals, the passenger death and the cash sum | section 7 prose, from M-002 for the names and the totals | the passenger death and the sum do not print; the totals and the four names print from M-002, not from N-095 |
| N-135 | Bengal provincial statute set, 1924 to 1934 | BUILD-NOTES.md, gate G-LAW-01 | no statute name, no year, no Regulation number in reader copy |
| M-006 | The Saunders firing roles | section 8 and section 11, under div-H21-13 | the events print, the roles do not; Azad is never printed as a shooter |
| M-007 | The birth date as a settled day, and the corpus gap | section 11, one anchor line | the received convention and the gap flag print together; the date prints as the commemorative standard with its variants, never as a bare day |
| M-008 | The death detail cluster | section 11, one sentence | date, place and confrontation print; the informer, the counts, the officer, the duration and the last bullet do not |
| M-010 | The hideout and alias as history | H26 only | does not print in H21 in any role, including as labelled memory |

### 10.3 The gap register categories

BUILD-NOTES.md carries these categories, grouped, each item with its row, its status, the section
that would print it, and the source that would settle it.

| Cat | Category | Contents |
|---|---|---|
| G-01 | Barred dates | BAR-01 to BAR-08, each with its row and its settling source |
| G-02 | Contested numbers | the Komagata Maru set, the Singapore sentences, the Kakori totals, the Alipore count, the Chittagong group size, the Jatin Das count |
| G-03 | Contested attributions | founder of the Anushilan; journal titles; Dacca or Deccan; Muzaffarpur; Kingsford or Kennedy; the Maniktala name |
| G-04 | OCR and copy defects | D1 to D9, each reported as a defect of the copy read, never as a printing error |
| G-05 | Statutory gap | G-LAW-01, the provincial instrument set, with the settling works named |
| G-06 | Madhya Pradesh | G-MP-02 to G-MP-04 live; M-010 and M-011 excluded from H21; the birth date variants; the 2003 district reorganisation; the informer, the officer, the counts, the duration and the last bullet; the Nine Knights meeting name; the Khandwa case; whether any Central Provinces cell existed |
| G-07 | Draft-sourced leads | items the live draft asserts that no row carries and that are plausible enough to verify rather than discard: the Jalalabad hills engagement and its twelve dead, the cremation at Hussainiwala, the Comilla officer's name, the governor's name at the convocation, the Pritilata club and cyanide detail, the police officer's rank and initials, the Bhopal Gwalior Jabalpur contact sentence and the Orchha base as history |
| G-08 | Row requests | a row for the Kakori passenger death and the cash sum; a row for the Ghadar founding day and the association name; a row for the Dhingra chronology; a row for the Cama Stuttgart claim; a row for the provincial statutes; a row that disambiguates the token Azad, since the corpus conflates Chandrashekhar Azad with Maulana Azad and Azad Hind |
| G-09 | Provenance discrepancies | the 141 against 142 count of rows naming SRC-01 (R-18); the two SRC-02 second-hand rows (N-076, N-137); the nine-row non-Spectrum provenance noted in E1 section 13 item 13; the three Spectrum printings and the rule against transferring a printed page between them |
| G-10 | Search cautions for future researchers | the token Azad conflates three different referents in every searchable file, so a bare-token count is not a person count; Chittagong hits include the 1757 cession; Naujawan hits include essay titles; four handout files are image-only and verify nothing until OCRed |

### 10.4 Review gates on the gap register

1. The reviewer greps the assembled file for every barred item's distinctive string (Orchha, Satar,
   Tikamgarh, Harishankar, Khandwa, Nott-Bower, Stuttgart, Hussainiwala, Jalalabad, Kanhere,
   Chanan Singh, Gurdit Singh, Pahartali, and the four jail names of C-13). One hit outside
   BUILD-NOTES.md returns the file. Bhavra, Alirajpur and Allahabad are deliberately absent from
   this list because section 11 is allowed to name them.
2. The reviewer greps for the LOW and split-LOW numerals that must not print (37 others, 376 as an
   assertion, 20 deaths as an assertion, 17 jailed as a bare number, the 63rd day as an assertion,
   any count of policemen at Alfred Park, and any duration in minutes for the gunfight).
3. The reviewer checks that every split row used in section 11 or section 8 prints only its
   HIGH-bearing clauses, and that the LOW-bearing clause is absent rather than softened.
4. Assembly logs every block it strips. A stripped block that is not present in BUILD-NOTES.md is a
   lost item and the build fails.

---------------------------------------------------------------------------

## 11. Lane assignment plan

Four free lanes. Every claim ID from N-001 to N-149 is assigned exactly once. The partition is
stated as explicit sets because three rows cross the numeric ranges for subject reasons, and a lane
that works from a range alone would either miss those three or take a row it does not own.

### 11.1 Common rules for every lane

1. One deliverable file, markdown fragment only, at the path given. No HTML, no CSS, no JSON, no
   SVG source file.
2. The fragment starts with `## [SECTION-ID] heading text` for each owned section, in blueprint
   order, followed by prose. No preamble, no meta-commentary, no explanation of method.
3. The fragment ends with two blocks: a `Claims footer` listing every row used as plain,
   conditional with its clause, interpretive with its attribution, cited-only, or not used with the
   reason; and a `Build-time gap block` for researchers, which is never assembled.
4. Zero em-dash, zero en-dash, ASCII only in reader copy. The lane scans its own file with python
   before returning it.
5. No `<b>`, `<i>`, `<script>`, inline handler, style attribute, `div.phase`, `p.phase-label`, or any
   box labelled with a refused phase name.
6. No new fact outside the lane's permitted set. If a needed fact has no row, write the sentence
   without the fact, record the gap, and do not approximate.
7. No third-party channel, handle, coaching product or watermark string named in copy. Local
   coaching material may be named only as "a local compilation" in a confidence column.
8. No mandatory heading set. The lane writes its own headings under 1.2.
9. No canonical file write, no branch operation, no assembly, no edit to another lane's file, no
   edit to this blueprint.
10. A lane that believes the blueprint is wrong records the objection in its claims footer and
    writes to the blueprint, not around it.

### 11.2 The four lanes

| Lane | File owned | Sections owned | Permitted claim IDs | Visuals | Prohibitions beyond 11.1 |
|---|---|---|---|---|---|
| L1 | `staging-h21/drafts/lane-1-founding-and-bengal.md` | 1 H21-FORM, 2 H21-OPEN, 3 H21-BENGAL | N-001 to N-009, N-012 to N-041, N-043 to N-045 (N-010, N-011 and N-042 are not L1's) | FIG H21.1, T-01 | no Bengal material after December 1912; no approver analysis outside section 3; no Madhya Pradesh name; no re-teaching of the doctrine that section 1 owns |
| L2 | `staging-h21/drafts/lane-2-abroad-ghadar-and-law.md` | 4 H21-ABROAD, 5 H21-GHADAR, 6 H21-LAW | N-010, N-011, N-046 to N-085, N-134 to N-136, N-138, N-139, N-148 | T-02, T-03, T-04, FIG H21.2 | no provincial statute name while G-LAW-01 is closed; no Rowlatt narrative; no Assam or Bengal aftermath; no trial narrative that section 8 owns |
| L3 | `staging-h21/drafts/lane-3-party-and-doctrine.md` | 7 H21-HRA, 8 H21-HSRA, 9 H21-IDEA | N-042, N-086 to N-122, N-137, N-149; plus the narrow corroboration permission on M-001, M-002, M-004, M-005 and M-006 stated in Appendix A.2, which permits no new fact | T-05 | no 1922 narrative beyond one back-reference clause; no Bhagat Singh biography; no Kakori chart; no re-teaching of the loop that section 6 owns; no shooter role for Azad in the Saunders sentence |
| L4 | `staging-h21/drafts/lane-4-chittagong-mp-and-method.md` | 10 H21-CHITTAGONG, 11 H21-MP, 12 H21-METHOD | N-123 to N-133, N-140 to N-147, and M-001 to M-012 subject to the allow-list of 7.4; plus the citation-only permission of MP-AL-05 | T-06, T-07 | no Madhya Pradesh row outside the 7.4 allow-list; no LOW or LEAD clause in reader copy; no shooter role for Azad; no Madhya Pradesh place name from the MP-AL-07 cut list; no new fact in section 12; no portrait or biography material that H26 owns; no quotation of a passage E1 flags for punctuation re-check without re-checking it |

### 11.3 Why the partition is shaped this way

L1 carries the first form and its setting, which is the least contested block and the one that must
be settled before the argument can be stated. L2 carries the external mechanism, because the
statutes and the foreign centres are the same problem seen from two sides: what the state could
reach at home, and what the group could reach abroad. L3 carries the two transitions and the
argument, which is one continuous piece of reasoning and should not be split between two authors.
L4 carries the last form, the gated region and the method, because those three are all boundary
work: where the movement stops, where the chapter stops, and where the evidence stops.

### 11.4 Assembly (not a lane)

Merge order L1, L2, L3, L4. Assembly owns `head`, the meta strip, the source strip, figure and
table numbering, captions, twins, page break rules, legacy anchor spans, and the gap register
strip. Assembly edits a lane's sentences only for mechanical sweeps and logs every change. If
assembly finds a missing row it returns the fragment rather than writing the fact. Assembly fails
the build on: a phase div, a phase label, a refused heading form, an empty table column, a table
number out of document order, a figure without a twin, a twin that disagrees with its figure, a
non-ASCII character in reader copy, a barred string from 10.4, a Madhya Pradesh row outside the 7.4
allow-list, a LOW or LEAD clause printed as an assertion, a shooter role attached to Azad, a
Madhya Pradesh place name from the MP-AL-07 cut list, or a section 11 date without its basis and
its confidence in the same sentence or table row.

---------------------------------------------------------------------------

## 12. Risk register

| ID | Risk | Why it is real here | Action before any canonical write |
|---|---|---|---|
| R-01 | Single-source concentration | 141 of 149 rows name SRC-01 and 134 name it as the sole source. Eight rows name anything else, and two of those are charter rows. The chapter is close to one book in table form. | Sample-verify one claim per section against a second source, and verify every MED and LOW row against a printed locator before print. State the concentration in the chapter's own source note. |
| R-02 | HIGH flags are the dossier author's own | E1 section 0.1 says every claim is either read or flagged, and every locator is edition-pending. No independent verification exists. | Independent re-read of one HIGH row per section, chosen by the validator, not by the lane. |
| R-03 | A MED row used in an assertive sentence | 42 MED rows, concentrated in sections 4, 5, 7 and 8. The live draft already does this in at least six places (C-06, C-10, C-13, C-18, C-21, C-22). | Rule D applies to every MED row: basis and confidence in the same sentence. The validator reads every MED print and checks the sentence, not the marker. |
| R-04 | A LOW row printed as an assertion | Five LOW rows, and one of them, N-095, carries the most examinable fact in the chapter. | The quarantine of 10.2 is exhaustive. N-095 prints under Rule D with every contested clause withheld. The other four are barred from assertion. |
| R-05 | Contested casualty figures | The Komagata Maru deaths (22 or 20), the Singapore sentences (37 and 41, single source), the Kakori totals, the Alipore accused count, the Chittagong group size, and the Jatin Das day count all appear in the material a student wants to quote. | Print ranges or attributed figures only. No comparison graphic (NV-03, NV-05). Every casualty set carries its event name in the same sentence. |
| R-06 | Contested death narratives | Azad's death is the worst case: the consensus core is rowed and the detail cluster is not, and the cluster is what popular tellings repeat. Khudiram's day and age, Chapekar's execution, Dhingra's execution, Jatin Das's day count and Surya Sen's day are barred or month-level. | BAR-01 to BAR-08 plus G-MP-02. Nothing reopens without a row. The reviewer's grep list in 10.4 covers the distinctive strings. |
| R-07 | The Cama Stuttgart claim returns | It is the most attractive unverified fact in the subject, it is in the live draft, and it will be re-suggested by any author who has seen a school book. | Grep for Stuttgart. The claim is barred (BAR-04). If a row is ever opened, it prints with its locator and its named attribution, and the chapter's assessment of the Paris channel does not depend on it. |
| R-08 | The Bengal statute names return | The law section cannot do its job without naming the instruments, and the names are LOW. Authors will fill the gap from memory. | G-LAW-01. The section states in one clause that its verified ledger does not carry the short titles. A new row request is recorded. |
| R-09 | OCR defects copied into print | Nine defects, four of which would produce a false exam fact: Muzaffarnagar, Kennedy, Deccan Anushilan, and the Singapore departure port. The live draft avoids the first three by luck and inherits the fourth's cousin by printing no port at all. | Each defect is named in BUILD-NOTES.md as a defect of the copy read. The reviewer checks the four false-fact forms by name. No correction is called a printing error without a print check. |
| R-10 | Hagiography relapse | The subject invites it and the draft is full of it: "brilliantly", "glorious precedent", "immortal symbol", "first Muslim revolutionary", "epic". | The three counterweights of 5.3 are mandatory. Every superlative and every epithet is deleted at review unless a row carries it, and none does. |
| R-11 | Unrowed connective tissue | This was the H20 review's dominant failure and it is the live draft's dominant failure: motives, ranks, initials, jail names, epithets, causes and counterfactuals, all smuggled between otherwise well-rowed sentences. | Every sentence carries a marker. A sentence whose marker does not support its load-bearing clause is rewritten or deleted. The reviewer samples the load-bearing clause of every paragraph, not the first sentence. |
| R-12 | Format regression | Phase boxes, answer bands, caps, quotas and mandatory heading sets keep re-entering from older packs, and the live draft is built entirely from them. | The assembly failure list in 11.4 is mechanical. A reviewer finding any refused form returns the file. |
| R-13 | Zero-dash and ASCII regression | Ranges, quoted scans and station separators reintroduce non-ASCII characters. The draft already carries eight middle dots. | Python scan on every fragment and on the assembled file for the nine dash codepoints plus U+00B7 and U+FFFD. |
| R-14 | Gate violation because the fact is true | A true fact behind a closed gate is the hardest thing to hold back, and H20 lost a flagship sentence to exactly this. Khudiram's date, the provincial statutes and the Azad record are all true and all gated. | A gate is a print decision, not a doubt about the fact. Assembly fails on any barred string. The blueprint owner records each gate and its reopening condition, and no lane may reopen one. |
| R-15 | Print failure | Six tables at 739px, one table with four text columns, two SVGs with 11px labels and hatch fills, and a `.station` card style that fights page breaks. | A4 proof pass: every table on one page or with a repeated header, every figure with its caption and twin, hatch fills legible at 300dpi, `th` fill preserved, no heading orphaned at a page foot. |
| R-16 | A heading promises a range its content does not teach | The draft's section 1 says 1902 to 1917 and teaches to 1909. The H20 repair log records the same defect twice. | Every h2 carries a range that matches its own claim set. The validator checks the last date taught per section against the heading. |
| R-17 | Duplication between section 1 and the later sections | A spine section that teaches the argument can pre-empt the sections that have to earn it. | The named-ownership rule: section 1 cites the transition rows in citation-only mode and owns only N-020 and N-021. A second full statement of any transition in section 1 is a defect. |
| R-18 | Provenance counts that do not reconcile | The national rows show 141 naming SRC-01 and 134 sole; E1 section 13 item 11 says 142 of 149. One of the two is wrong, and the arrival of twelve M rows from a different source stream makes a blended count meaningless. | Recompute from the TSV before the source note prints, state the national count and the Madhya Pradesh count separately, and record the method. The chapter does not print a count it cannot reproduce. |
| R-19 | The token Azad is a false friend | E2's survey records that bare Azad hits are overwhelmingly Maulana Abul Kalam Azad or Azad Hind, that full-name searches return two pages per Spectrum edition, and that Udaan's nine bare hits are all the Maulana or Bose's sphere. | No lane works from a bare-token hit. Any future row on Azad must name the full person in the row text. The conflation is recorded in BUILD-NOTES.md as a search caution, and a disambiguation row is requested under G-08. |
| R-20 | Three Spectrum printings, one citation habit | E1 read a 287-page external copy, E2 read the 805-page Ahir edition, and the 2020 edition runs to 879 pages. M-002 cites two editions that agree, which works only because each was read separately. | No printed page is transferred between printings. Every locator names its edition. M-002's two-edition agreement is recorded as the method, not as a single citation. |
| R-21 | The handout corpus verifies nothing | E2 found the four relevant handout files image-only, so the repository has no searchable handout coverage of the revolutionary movements at all. | No claim is sourced to a handout until OCR. The chapter's source note names printed works only, and the handout gap is stated in BUILD-NOTES.md. |
| R-22 | A split-confidence row is used as one rating | Nine of the twelve Madhya Pradesh rows carry composite confidence strings, and two national rows were already merged from several ledger entries. A lane reading only the first word of the string will print a LOW clause as if it were HIGH. | Clause-by-clause use under G-MP-02 and MP-AL-02. The reviewer checks each split row in section 11 and in the Saunders sentence against the clause it licenses. |
| R-23 | The geography correction is lost in revision | The chapter's most defensible Madhya Pradesh sentence is a correction, and a later editor who wants a smoother paragraph may delete it as a technicality, restoring the earlier draft's error by default. | The correction is the section's opening sentence and its heading anchor. A section 11 that does not open with the agency birth and the United Provinces career is returned. |

### 12.1 What must be re-verified against print before any canonical write

1. All 42 MED rows and all 5 LOW rows, in the order the sections use them.
2. The two rows that rest on SRC-02 second hand, N-076 and N-137, re-read in the 2019 print.
3. The provincial statute set, N-135, against a printed locator, before G-LAW-01 closes.
4. The Kakori day, the Khudiram hanging day and age, the Jatin Das day count, and the Saunders day.
5. The Anushilan founder contest, and the four naming defects D1, D2, D3 and D4.
6. The whole Madhya Pradesh record, item by item, because E2's rows are new to the ledger and four of
   them carry composite confidence: M-006, M-007, M-008 and M-009 are each verified or narrowed
   before print, and M-010, M-011 and M-012 are confirmed as not-for-H21.
7. The nine defect records D1 to D9 against print, so that no OCR fault is published as a printing
   error.
8. The NCERT theme list behind N-124.
9. The provenance count of R-18, recomputed from the TSV.
10. The edition identity of SRC-01, which has no imprint page: no edition year and no ISBN may be
    cited from it, and any "2019 print" statement must cite SRC-02.

---------------------------------------------------------------------------

## 13. Open decisions escalated (not resolved by this lane)

1. **G-MP-01 is closed and superseded.** E2 returned twelve rows. The question that replaces it:
   does the owner accept the narrower prohibition set of 7.4, which is stricter about clauses than
   the old section-level bar was?
2. **G-MP-02, clause-level confidence.** The ledger now carries confidence strings that are maps
   rather than ratings, for example "HIGH for the events, LOW for the firing roles". This blueprint
   rules that confidence decomposes to the clause. Does the ledger owner accept that reading, and
   will later rows be written at clause level rather than as one composite string?
3. **G-MP-03, the Saunders shooters.** Spectrum's sentence names Azad as one of the three who shot
   Saunders, and E2's row says the corpus conflicts and that Azad must not be printed as a shooter
   on that wording alone. Does the owner accept the disclosed bilateral form of div-H21-13, or is
   the stronger course preferred, naming only the two the standard narrative gives?
4. **G-MP-04, the birthplace locator.** Will the Alirajpur or Jhabua District Gazetteer be read and
   rowed, so that the birthplace can print without its corpus-gap flag? Until then the flag is part
   of the sentence, not a footnote.
5. **G-LAW-01.** Who verifies the Bengal provincial instrument set against a printed locator? Until
   then section 6 teaches the mechanism and withholds the short titles, which weakens the section
   the charter specifically requires.
6. **The Cama claim.** Does the owner want a row opened for the Stuttgart flag, or does the chapter
   drop it permanently? The paragraph is written so that either answer leaves the section sound.
7. **The 141 against 142 provenance count.** Who recomputes it, and from which artifact? The count
   changed character when twelve rows from a different source stream arrived, so the source note
   must state the national count and the Madhya Pradesh count separately rather than blending them.
8. **The 1922 back-reference.** H20 must confirm that its own printed account of the withdrawal is
   the one H21 points to, so that the two chapters do not diverge in public. This is the same class
   of question as CD-02's meta-strip wording.
9. **H26's Madhya Pradesh detail.** Does H26 carry the Bhavra, the hideout and the Alfred Park
   material with locators? If it does not, the validator should raise it there, and H21 must still
   not absorb it. The hideout tradition and the Khandwa case are the two items most likely to
   drift between the chapters.
10. **The companion surface.** This blueprint refuses an answer band, and the charter does not ask
    for a revision companion. Does the owner want a companion section, which would make thirteen
    sections and would need its own range and its own visual register entry?
11. **The `.station` card style.** CD-01 and CD-04 preserve H20's presentation choices. If the
    series' shared stylesheet requires the station card, CF-05 is relaxed to removing only the
    duplicated station-id label, and the wrapper stays.

---------------------------------------------------------------------------

## Appendix A: Claim to section and lane matrix

Every row is assigned exactly once. `S` is the owning section, `L` the owning lane. Confidence as
the ledger records it. A row marked `G` is gated and appears through a gate, not as an assertion.

| Claim | C | S | L | Claim | C | S | L | Claim | C | S | L |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N-001 | H | 2 | L1 | N-051 | M | 4 | L2 | N-101 | H | 8 | L3 |
| N-002 | H | 2 | L1 | N-052 | M | 4 | L2 | N-102 | H | 8 | L3 |
| N-003 | H | 2 | L1 | N-053 | H | 4 | L2 | N-103 | H | 8 | L3 |
| N-004 | M | 2 | L1 | N-054 | M | 4 | L2 | N-104 | H | 8 | L3 |
| N-005 | L | 2 | L1 | N-055 | M | 4 | L2 | N-105 | H | 8 | L3 |
| N-006 | H | 2 | L1 | N-056 | H | 4 | L2 | N-106 | H | 8 | L3 |
| N-007 | H | 2 | L1 | N-057 | H | 4 | L2 | N-107 | M | 8 | L3 |
| N-008 | H | 2 | L1 | N-058 | H | 4 | L2 | N-108 | H | 8 | L3 |
| N-009 | H | 2 | L1 | N-059 | H | 4 | L2 | N-109 | H | 8 | L3 |
| N-010 | H | 4 | L2 | N-060 | H | 4 | L2 | N-110 | M | 8 | L3 |
| N-011 | M | 4 | L2 | N-061 | M | 4 | L2 | N-111 | M | 8 | L3 |
| N-012 | H | 2 | L1 | N-062 | M | 4 | L2 | N-112 | H | 8 | L3 |
| N-013 | H | 3 | L1 | N-063 | H | 5 | L2 | N-113 | H | 8 | L3 |
| N-014 | M | 3 | L1 | N-064 | M | 5 | L2 | N-114 | H | 8 | L3 |
| N-015 | H | 3 | L1 | N-065 | M | 5 | L2 | N-115 | H | 9 | L3 |
| N-016 | H | 3 | L1 | N-066 | M | 5 | L2 | N-116 | H | 9 | L3 |
| N-017 | H | 3 | L1 | N-067 | H | 5 | L2 | N-117 | H | 9 | L3 |
| N-018 | H | 2 | L1 | N-068 | H | 5 | L2 | N-118 | H | 9 | L3 |
| N-019 | H | 2 | L1 | N-069 | H | 5 | L2 | N-119 | H | 9 | L3 |
| N-020 | H | 1 | L1 | N-070 | H | 5 | L2 | N-120 | H | 9 | L3 |
| N-021 | H | 1 | L1 | N-071 | H | 5 | L2 | N-121 | H | 9 | L3 |
| N-022 | H | 3 | L1 | N-072 | H | 5 | L2 | N-122 | M | 9 | L3 |
| N-023 | H | 3 | L1 | N-073 | H | 5 | L2 | N-123 | M | 10 | L4 |
| N-024 | H | 3 | L1 | N-074 | H | 5 | L2 | N-124 | M | 12 | L4 |
| N-025 | H | 3 | L1 | N-075 | H | 5 | L2 | N-125 | H | 10 | L4 |
| N-026 | H | 3 | L1 | N-076 | H | 5 | L2 | N-126 | M | 10 | L4 |
| N-027 | H | 3 | L1 | N-077 | H | 5 | L2 | N-127 | M | 10 | L4 |
| N-028 | H | 3 | L1 | N-078 | M | 5 | L2 | N-128 | H | 10 | L4 |
| N-029 | H | 3 | L1 | N-079 | M | 6 | L2 | N-129 | H | 10 | L4 |
| N-030 | H | 3 | L1 | N-080 | H | 5 | L2 | N-130 | H | 10 | L4 |
| N-031 | L | 3 | L1 | N-081 | M | 5 | L2 | N-131 | H | 10 | L4 |
| N-032 | H | 3 | L1 | N-082 | H | 5 | L2 | N-132 | H | 10 | L4 |
| N-033 | H | 3 | L1 | N-083 | H | 5 | L2 | N-133 | H | 10 | L4 |
| N-034 | H | 3 | L1 | N-084 | M | 5 | L2 | N-134 | H | 6 | L2 |
| N-035 | H | 3 | L1 | N-085 | H | 5 | L2 | N-135 | L | 6 | L2 |
| N-036 | M | 3 | L1 | N-086 | H | 7 | L3 | N-136 | H | 6 | L2 |
| N-037 | H | 3 | L1 | N-087 | H | 7 | L3 | N-137 | M | 8 | L3 |
| N-038 | L | 3 | L1 | N-088 | M | 7 | L3 | N-138 | M | 6 | L2 |
| N-039 | M | 3 | L1 | N-089 | H | 7 | L3 | N-139 | H | 6 | L2 |
| N-040 | H | 3 | L1 | N-090 | M | 7 | L3 | N-140 | H | 12 | L4 |
| N-041 | M | 3 | L1 | N-091 | M | 7 | L3 | N-141 | H | 12 | L4 |
| N-042 | H | 7 | L3 | N-092 | M | 7 | L3 | N-142 | M | 12 | L4 |
| N-043 | M | 3 | L1 | N-093 | H | 7 | L3 | N-143 | M | 12 | L4 |
| N-044 | H | 3 | L1 | N-094 | M | 7 | L3 | N-144 | H | 12 | L4 |
| N-045 | H | 3 | L1 | N-095 | L | 7 | L3 | N-145 | H | 12 | L4 |
| N-046 | H | 4 | L2 | N-096 | M | 7 | L3 | N-146 | H | 11 | L4 |
| N-047 | M | 4 | L2 | N-097 | H | 7 | L3 | N-147 | H | 12 | L4 |
| N-048 | H | 4 | L2 | N-098 | M | 7 | L3 | N-148 | H | 6 | L2 |
| N-049 | M | 4 | L2 | N-099 | H | 8 | L3 | N-149 | H | 7 | L3 |
| N-050 | H | 4 | L2 | N-100 | M | 8 | L3 | | | | |

Rows by confidence in this matrix: 102 H, 42 M, 5 L, which matches the ledger exactly.
Every row from N-001 to N-149 appears once. No row is unassigned, and no row is assigned twice.

### Appendix A.2: The twelve Madhya Pradesh rows (H21-M-001 to H21-M-012)

These rows arrived after the national matrix was drafted. They are assigned to section 11 and lane
L4, with one narrow exception: L3 may cite M-001, M-002, M-004, M-005 and M-006 in sections 7 and 8
as second-source corroboration of facts those sections already teach, and may add no fact from them.
The exception is stated here, in one place, and is not a general permission to cross lanes.

| Claim | Confidence as the ledger states it | Decomposed use | S | L |
|---|---|---|---|---|
| M-001 | MED-HIGH | the HRA founding and the manifesto title, as corroboration in section 7 and citation in section 11 | 11 | L4 (L3 may cite) |
| M-002 | HIGH | the Kakori day and the 17, 4 and 4 arithmetic, taught in section 7 from this row; citation in section 11 | 11 | L4 (L3 may cite) |
| M-003 | HIGH | Azad as an HRA member who evaded conviction at Kakori, taught in section 11 | 11 | L4 |
| M-004 | HIGH | the Kotla reorganisation and Azad's leadership of it, corrobated in section 8; citation in section 11 | 11 | L4 (L3 may cite) |
| M-005 | HIGH | the open wing and the secular rules, corroborated in section 8; citation in section 11 | 11 | L4 (L3 may cite) |
| M-006 | HIGH for the events, LOW for the firing roles | the events print in section 8 under div-H21-13; the roles do not; citation in section 11 | 11 | L4 (L3 may cite) |
| M-007 | MED-HIGH as received convention, corpus gap | one anchor line in section 11 with the gap flag and the variant disclosure | 11 | L4 |
| M-008 | MED-HIGH for date, place and confrontation, LOW for the detail cluster | the core prints in section 11; the cluster does not | 11 | L4 |
| M-009 | HIGH for the geography correction, LEAD for any contact network | the correction is section 11's opening; the network is cut | 11 | L4 |
| M-010 | HIGH as memory, LEAD as history | not used in H21; H26 owns it | 11 | L4, recorded as not used |
| M-011 | LEAD | not used in H21; H26 owns the case and its three names | 11 | L4, recorded as not used |
| M-012 | LEAD-MED | one clause in section 11 with no meeting name and no page claim | 11 | L4 |

Totals for the Madhya Pradesh set: 4 rows are HIGH as stated (M-002, M-003, M-004, M-005), and 8
are composite. Every composite row is decomposed clause by clause above, and the decomposition,
not the row's first word, governs what prints.

---------------------------------------------------------------------------

## Appendix B: Verification performed on this blueprint

| Check | Method | Result |
|---|---|---|
| Zero em-dash and en-dash | python scan for U+2014, U+2013, U+2012, U+2015, U+2212, U+2010, U+2011, U+00AD | 0 hits |
| ASCII in this document | full non-ASCII inventory | see the scan recorded with the handoff |
| Claim matrix completeness | python comparison of Appendix A against `H21-CLAIM-COVERAGE.tsv` | 161 of 161 rows present exactly once: 149 national and 12 Madhya Pradesh |
| Confidence totals | python count of the C column in Appendix A and of Appendix A.2 | national 102 H, 42 M, 5 L; Madhya Pradesh 4 HIGH as stated and 8 composite, each decomposed clause by clause |
| Lane partition totals | python count of Appendix A's L column | L1 42, L2 48, L3 40, L4 31, total 161 |
| World word ranges | arithmetic sum of the twelve ranges in 3.1 | 3,860 to 4,760 |
| Table and figure IDs | scan for duplicate or undefined IDs | 7 LIVE tables, 0 gated tables, 2 figures, 7 no-visual decisions, no duplicate ID |
| Third-party attribution | grep for channel, handle and coaching strings | 0 hits; local coaching material is described as a local compilation only |
| Files touched | directory comparison before and after | this file only |
| No fact invented | every sentence in sections 4, 5 and 6 either cites a row, gates a fact, or is a format or assembly instruction | no historical fact was introduced outside the ledger; the three blockers are gated rather than closed by inference |

End of H21-BLUEPRINT (H21-B3-001). Zero-dash rule observed in this document: no em-dash and no
en-dash character appears. No third-party channel, handle or coaching product is named. No fact is
asserted beyond the claim ledger, the E1 dossier, the charter and the H20 governing rules, except
where a correction is attributed to the H20 review or repair record that supplied it and is gated
on a coverage row before print.

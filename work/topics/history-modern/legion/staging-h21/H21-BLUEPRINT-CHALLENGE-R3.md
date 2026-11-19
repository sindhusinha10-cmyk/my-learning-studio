# H21 Blueprint Challenge R3 (Independent Blueprint Challenger R3, DeepAI Legion Stream B)

Target under review: `staging-h21/H21-BLUEPRINT.md` (Blueprint ID H21-B3-001), with
`staging-h21/P0-CHARTER.md` (H21-P0-001), `staging-h21/H21-CLAIM-COVERAGE.tsv` (161 rows),
`staging-h21/dossiers/E1-REVOLUTIONARY-NARRATIVE.md`,
`staging-h21/dossiers/E2-MP-AND-SOURCE-CHECK.md`, and the three delivered lane drafts
`staging-h21/drafts/lane-1-founding-and-bengal.md`,
`staging-h21/drafts/lane-2-abroad-ghadar-and-law.md`,
`staging-h21/drafts/lane-3-party-and-doctrine.md`.
Comparison baseline: `staging-h20/H20-CHAPTER-REVIEW-R2.md`.

Reviewer did not write the blueprint, the lane drafts, the ledger or the dossiers, and modified
no file other than this one. Mechanical checks quoted here were run by python over the actual
files: dash and non-ASCII scan, permitted-ID extraction from the three drafts, prose and table
word counts per section, ledger row and gap-note lookups, and a substring scan of the drafts for
the gate-relevant strings.

VERDICT: CHANGES_REQUESTED. The blueprint's method is strong and its refusals are real, but the
spine is partly asserted ahead of its evidence, the charter is not mapped coverage by coverage,
the delivered drafts already break the blueprint's own word ceiling by roughly two thirds, and
the reader-facing MP design contains three mutually contradictory instructions. Sixteen numbered
changes are listed in section 8.

---------------------------------------------------------------------------

## 1. ARGUMENT TEST

The spine is stated in blueprint 3.1 section 1 and blueprint 5.1 to 5.2: the single deed, then the
party with a written programme, then the mass-linked organisation with a socialist goal, each
transition priced. Test: does the claim set carry each transition, or is the argument announced
before the evidence and then illustrated by dates?

### 1.1 Transition one, deed to party

Blueprint 5.1 gives four mechanisms (trust, supply, refusal of alternatives, personnel) plus a
formal break (October 1924) and a doctrinal break (1925). Two of the mechanisms do carry weight:
N-023 (HIGH, the supply of committed young men with no constitutional buyer) and N-087 (HIGH, the
Swarajist and No-Changer alternatives refused) are real evidence for why a party rather than a
deed became the next form. N-039 and N-041 (both MED) carry the trust mechanism, and N-088 (MED)
carries the personnel mechanism. The mechanism chain is therefore honest about being partly
interpretive.

The failure is in the row named for the first cell of the table, "Why the first form failed":
"there was no society behind it, no escape plan survived, and no cadre replaced the arrested
men [N-003, N-009]". N-003 reads only "Two of Tilak's disciples, the Chapekar brothers Damodar and
Balkrishna, murdered the Plague Commissioner of Poona Rand and Lieutenant Ayerst in 1897" and N-009
reads only "In 1909 Jackson, the district magistrate of Nasik, was killed". Neither row mentions a
society, an escape plan, a cadre, or an arrest. The statement that explains why the deed form ran
out of steam is asserted on two rows that carry two killings. This is the load-bearing cell of
transition one and it is unsupported.

The same defect appears in the lane. Lane 1, section 1, line 5: "The novelty after 1897 was the
starting point, a named official instead of a rising." No row carries it. It is the invented hinge
of the whole chapter's first section and it is published without a marker.

### 1.2 Transition two, party to mass-linked organisation

Blueprint 5.2 rests on two rows for its "organisational claim": N-098 (MED) and, in the figure
register, N-117 (HIGH). N-098 reads in full: "The HRA and HSRA were the first bodies in this
chapter to build an open organisation alongside the secret one". E1 line 1344 files it as MED and
"interpretive". A row whose text says "in this chapter" is the dossier's own chapter-framing
restated, not source evidence, so using it as the proof of the chapter's central spine is
circular. The only non-circular support for "mass-linked" is N-097 (HIGH, "The later audience was
youth, peasants and workers, organised in unions and sabhas, not only the reader of a trial
report"), which describes an audience, not a membership, and the blueprint's own counterweight
N-143 says the opposite: "never mass in membership".

The charter's version of this transition is a different transition. Charter section 5 asks why
the form moved "from individual assassination to organised robbery to a mass-linked party". The
blueprint inserts a stage instead: "individual heroic action" to "the party with a written
programme" to "the open front". Organised robbery is demoted to a finance method (N-042, N-026,
N-094), and the charter's middle stage therefore has no home. Section 3 teaches dacoity as
"programme", section 7 teaches Kakori as "the treasury raised by robbery", and no section teaches
robbery as a stage of organisational form, which is what the learner question asks for.

### 1.3 The third form is never dated as a form

The blueprint's own counter-lock (5.3) is good: N-106 on the contradiction, N-133 on the
Chittagong limit, N-044 and N-045 on the verdict. But the spine's three forms are not three
periods, and nothing says so. Section 1's heading, "Three Forms in Thirty-Seven Years", counts
1897 to 1934, while the chapter body opens in 1879 with N-001. That is the R-16 defect inside the
blueprint's own first heading, and section 2's heading "1879 to 1905" teaches to 1909 (lane 1
objected in good faith). Two of the twelve fixed headings misdescribe their own content.

### 1.4 Conclusion on the argument

The spine is a thesis asserted in 5.1 with a mechanism table whose first cell is unrowed, whose
second transition leans on a circular MED row, and whose "mass-linked" third form is denied by
the blueprint's own limit. It is not a Whig story because 5.3 polices it. But it is not yet an
argument carried by evidence either: it is an argument carried by dates.

---------------------------------------------------------------------------

## 2. COVERAGE TEST

The blueprint contains no coverage map. Nothing in `H21-BLUEPRINT.md` sets the charter's ten
coverage items or five learner questions against the twelve sections, so no coverage failure
below was caught by the author. I built the map.

### 2.1 Charter coverage items

| Charter item | Where it lands | Verdict |
|---|---|---|
| 1. Pre-1905 stirrings: Chapekar brothers and Rand, Damodar Chapekar, Savarkar circle, Abhinav Bharat, Maniktala garden group | section 2 | Covered except the Maniktala garden group, which prints only as an absence (N-014, MED). The blueprint calls the nil return a printing success. It is not: the chapter will affirm that the Anushilan bomb factory and religious school existed at a fixed site while declining to name it. That is the same defect the blueprint bars in C-06, where a LOW row without a printed locator becomes "Aurobindo and others were tried". A name gap and a locator gap are different things, and only one of them is a rule. |
| 2. Bengal after 1905: Anushilan, Jugantar, Alipore and Barisal, Khudiram and Chaki, the approver | section 3 | Covered. But "Jugantar" enters only as the weekly of April 1906 (N-015) and as "the Yugantar group" in N-033; the party that ran Muzaffarpur is never named as an organisation. Given that N-034 records the group naming defect and R-09 names "Deccan Anushilan" as one of four OCR facts that would produce a false exam answer, a chapter that never teaches the name Jugantar will fail the standard question "who ran the Muzaffarpur action". Flag as a teaching gap, not a ledger gap. |
| 3. Maharashtra and Madras threads; India House; Paris and Berlin; Cama; the Indian Sociologist | section 4 | Maharashtra covered (N-008, N-028 "Kal"). The Madras thread does not exist anywhere: the string "Madras" occurs zero times in the ledger, zero times in E1 and zero times in the blueprint. A charter-required thread was dropped with no gap-register entry and no coverage decision. |
| 4. Ghadar and the 1915 plan: Komagata Maru, Singapore mutiny, Kabul mission and PGI, the Defence of India Act trials | sections 4, 5, 6 | Komagata Maru, Singapore and Kabul covered. "The Defence of India Act trials" is covered only as the Act (N-079) and as sentences (N-077). No row records the Ghadr prosecutions themselves, so the trials the charter names are taught by their sentences and not as trials. This should be an explicit, recorded gap. |
| 5. Interwar turn: Kakori, the HRA, the 1925 "Revolutionary" manifesto, individual to organised action | section 7 | Covered, and the manifesto title is now sourced through M-001. |
| 6. The HSRA: name change, Naujawan Bharat Sabha, Saunders, Assembly bomb, trial, hunger strike, executions, the shift to socialism shown in the writings | section 8 | Covered except the last clause. The writings shown are N-115, N-116 and N-117, all Bhagat Singh statements on violence, class and method. No row carries a writing that shows the turn to socialism. N-099 and M-004 give socialism as a collective decision; N-090 gives the influences (trade unionism, the Russian Revolution, communist groups, journals, books). "The ideological shift to socialism that the writings show" is onlyhalf covered, and the blueprint does not say so. |
| 7. Chittagong 1930, Surya Sen, the IRA, the aftermath, the fate of the group | section 10 (undelivered) | Planned. |
| 8. Central India and Madhya Pradesh: Bhavra and Central Provinces links, Allahabad and Kanpur connections, the 1931 Alfred Park death | section 11 (undelivered) | Planned once, with the Central Provinces framing corrected to agency birth (M-009). The charter's "Kanpur connections" is taught in section 7 (N-091) and cited in section 11; that hand-off is registered only in 4.11 obligation 3 and is not visible in the charter map. |
| 9. Colonial response as mechanism: Defence of India Act, the Bengal Criminal Law Amendment Acts, the tribunals, why repression shaped the next form | section 6 | Partly uncovered by the blueprint's own gate. N-135 is LOW and "Every statutory provision listed in this row must be verified against Grover or Sarkar before print" is inside the row text. G-LAW-01 is open and unassigned to anybody: blueprint 13 item 5 asks "Who verifies the Bengal provincial instrument set against a printed locator?" and leaves it open with no owner and no date. A charter-required item has been given to nobody. |
| 10. Historiographical honesty: did, intended, remembered, plus casualty and numbers discipline | section 12, with T-06 | Covered. |

### 2.2 Charter learner questions

1. "Why did the organisational form move from individual assassination to organised robbery to a
mass-linked party, and what did each form buy and cost." Section 1 answers a different question,
because the middle stage is replaced (see 1.2). Partly uncovered.
2. "What did the revolutionaries disagree about among themselves, especially on violence, on
religion, and later on socialism." Section 9 is titled "What They Argued About: Violence,
Religion and Socialism" and teaches violence, class and method, religion and religious ritual,
and Congress dependence. Socialism as an axis of disagreement is not taught in section 9 at all.
The heading promises a third axis the section does not deliver. That is the R-16 defect inside a
fixed heading.
3. "What did these small groups actually change." Section 12, N-143 (MED), covered.
4. "How did colonial law and policing adapt, and how did that adaptation shape the next group."
Section 6, covered, and the loop (N-138, MED, interpretive) is honestly labelled.
5. "Why does Madhya Pradesh appear in this story, and exactly how, without inflating it."
Section 11, planned, and gated.

### 2.3 What is double-covered

- The verdict of Bengal (N-044, N-045) is printed twice inside section 1 of lane 1: once in the
FIG H21.1 twin row ("Repression, which a movement without a mass base could not withstand") and
again in the counterweight paragraph, and a third time in section 3. Blueprint 8.1 assigns the
counter-lock strip to section 1, and R-17 forbids a second full statement in section 1.
- The repression loop is stated three times in section 6 of lane 2: in the FIG H21.2 twin table,
in a prose paragraph that describes the drawing ("this subsection carries the same content as
text"), and again in "The loop, stated as interpretation". Blueprint NV-07 forbids a second copy
of the loop; the lane put three in one section.
- The N-139 clause appears in lane 1 section 1 (as a mis-cited N-044) and again in lane 2 section
6. N-139 is Appendix-A assigned to section 6 and lane L2 only.
- The N-094 and N-042 statements sit in the same paragraph of lane 3 section 7 ("Money was the
standing problem and the inherited answer was the political dacoity" and "Kakori and the swadeshi
dacoities of 1908 are the same solution to the same problem"), one fact with two markers and one
sentence carrying both.

### 2.4 Sections whose range cannot hold what is planned

Measured on the delivered drafts, prose only, claim markers and headings stripped:

| Section | Planned range | Delivered | Ratio |
|---|---|---|---|
| 1 H21-FORM | 240 to 300 | 366 prose + 177 table | 1.2x to 1.8x |
| 2 H21-OPEN | 300 to 370 | 572 + 217 | 1.5x to 2.6x |
| 3 H21-BENGAL | 420 to 510 | 928 | 1.8x to 2.2x |
| 4 H21-ABROAD | 260 to 320 | 659 + 242 | 2.1x to 2.9x |
| 5 H21-GHADAR | 370 to 450 | 935 + 282 | 2.1x to 3.3x |
| 6 H21-LAW | 340 to 410 | 656 + 351 | 1.6x to 3.0x |
| 7 H21-HRA | 350 to 430 | 689 | 1.6x to 2.0x |
| 8 H21-HSRA | 350 to 430 | 767 + 180 | 1.8x to 2.7x |
| 9 H21-IDEA | 300 to 370 | 519 | 1.4x to 1.7x |

Nine delivered sections already total about 7,540 reader words against a twelve-section ceiling
of 4,760. The remaining three sections cannot be written inside their ranges without cutting
facts, so the chapter lands near 9,000 words, which is roughly 2.6 times the H16 and H17 sibling
average the blueprint itself cites at 3.3 and above the 3.5-times line the blueprint claims to
reject (2,622 times 3.5 is 9,177). Blueprint 3.3 calls the ranges "planning ranges" and 3.3 says a
section that exceeds its range "records why in the lane's claims footer". All three lanes did
record, so the blueprint's own control produced three recorded breaches and no consequence. A
range that every lane breaches by 40 to 130 per cent is not a planning range; it is decoration.

---------------------------------------------------------------------------

## 3. CLAIM DISCIPLINE TEST

Sampled 34 claim IDs assigned to sections, checked the row exists in
`H21-CLAIM-COVERAGE.tsv`, checked the row text against the sentence that carries the marker, and
checked confidence against the strength of the written sentence. Row existence is not a problem:
every ID used in the three drafts exists.

| ID | Section | Confidence | Row supports the use? | Verdict |
|---|---|---|---|---|
| N-003 | 2 | HIGH | Yes | Clean |
| N-004 | 2 | MED | Yes, and the illegible-page basis prints in the sentence | Clean, best MED handling in the set |
| N-012 | 2 | HIGH | Partly. The lane prints "much of the country did not move, which is the objection the source attributes to Majumdar [N-012]". E1 line 180 carries that clause, but the TSV row text does not: it ends at "sets Savarkar against Seeley, K. Datta, S.N. Sen and R.C. Majumdar". The lane is right and the ledger was compressed. Rebuild the row or lose the clause. |
| N-020 | 1 | HIGH | Yes | Clean |
| N-022 | 3 | HIGH | Yes, three functions of one decision handled correctly | Clean |
| N-027 | 3 | HIGH | Yes, but the lane adds "and Dacca is right" on N-034 | See 4.3 |
| N-034 | 3 | HIGH | No. The row records the Dacca/Deccan conflict; the lane adjudicates it. Blueprint 4.3 lists the naming defect as unresolved and gap category G-03 lists "Dacca or Deccan" as contested. R-09, in the same blueprint, treats "Deccan Anushilan" as one of the four facts that would produce a false exam answer. The blueprint is internally split and the lane picked a side. | FAIL, unrowed adjudication |
| N-036 | 3 | MED | Yes, with the misnaming disclosed and the day and age withheld | Clean |
| N-038 | 3 | LOW | Partly. The numeral 37 is withheld and C.R. Das omitted, correctly. But the undertrial clause prints bare: "the trials table lists Aurobindo and others with a year in jail as an undertrial". A LOW row's clause enters reader copy with no confidence or basis word, and Rule D governs LOW rows as well as MED. | FAIL, LOW in reader copy without Rule D |
| N-039 | 3 | MED | Yes as text, no as confidence. Print: "Narendra Gosain turned approver and was shot dead in jail, two members were hanged for that killing, and the demand for treatment as political prisoners becomes central from 1929." No basis or confidence word. Barred by blueprint 3.3 risk R-03 and by Rule D. | FAIL, MED used assertively |
| N-041 | 3 | MED | Yes, attributed as inference | Clean |
| N-043 | 3 | MED | Yes as text. The factual half prints bare: "In December 1912 Rashbehari Bose and Sachin Sanyal bombed Viceroy Hardinge's procession in Chandni Chowk in Delhi". Only the second clause is tagged as a synthesis. | FAIL, MED used assertively |
| N-044 | 1 | HIGH | No, for the sentence that carries it. "the organisations were broken repeatedly while the idea was not. [N-044]" is N-139's sentence. N-044 is the Bengal verdict. N-139 is N-139's sentence. N-139 is Appendix-A assigned to section 6 and lane L2 and is outside L1's permitted set. | FAIL, marker mis-mapped to a clause it does not carry |
| N-047 | 4 | MED | Yes as text, no as confidence. The India House sentence ("Shyamji Krishnavarma started an Indian Home Rule Society in London in 1905, known as India House, a centre for Indian students with a scholarship scheme and a journal") prints bare on a MED row. | FAIL, MED used assertively |
| N-049 | 4 | MED | Yes, the title defect is disclosed and the correct title prints | Clean |
| N-055 | 4 | MED | Yes as text, no as confidence. "Madame Bhikaji Cama, a Parsi revolutionary with contacts among French socialists, brought out Bande Mataram" prints bare. | FAIL, MED used assertively |
| N-062 | 4 | MED | Yes, "the ledger's assessment, printed as its synthesis" | Clean |
| N-078 | 5 | MED | Yes as text. The unit names and leaders print bare and the totals are attributed in the same sentence. Acceptable if the whole sentence is treated as one MED unit, but "Jamadar Chisti Khan, Jamadar Abdul Gani and Subedar Daud Khan" goes to print with no basis word. | PARTIAL, MED used assertively on the leaders |
| N-079 | 6 | MED | The three features print bare: "Its three features were detention without trial, special courts with severe sentencing powers, and courts martial." The portability clause is properly tagged "on the ledger's reading". | FAIL, MED used assertively on a HIGH-stakes statute description |
| N-082 | 5 | HIGH | Yes | Clean |
| N-087 | 7 | HIGH | Yes | Clean |
| N-090 | 7 | MED | Yes, five influences and the standard readings, defects held back | Clean |
| N-091 | 7 | MED | Partly. The founding clause prints bare, and the comparison prints as fact: "a demand more radical then than anything the Congress had then adopted [N-091]". The lane footer says the comparison is "attributed to this chapter's reading", but the prose attributes it to nobody. The row does carry the comparison, so the fault is the missing attribution and a typo ("more radical then than"). | FAIL, MED used assertively and attribution claimed in footer but absent in prose |
| N-092 | 7 | MED | Yes as text, no as confidence. Also a clause-conservation breach: N-092's first clause, "The HRA Founding Council decided to preach revolutionary and communist principles", is not printed and is not recorded in the gap block. Blueprint 2.4.3 forbids this. | FAIL, MED used assertively and merged-row clause dropped |
| N-094 | 7 | MED | Yes, but the row's second clause is carried by N-042's neighbouring sentence, so two markers point at one fact | PARTIAL |
| N-098 | 7 | MED | The row is circular ("in this chapter") and E1 files it "interpretive". Lane 3 prints it bare: "the HRA and then the HSRA were the first bodies here to build an open organisation alongside the secret one [N-098]". | FAIL, an interpretive, self-referential row used as evidence for the spine |
| N-099 | 8 | HIGH | Yes, with M-004 for Azad's leadership, as div-H21-14 requires | Clean, best handled MED/HIGH pair in the set |
| N-100 | 8 | MED | Yes, and the trade of the open front is labelled the chapter's reading | Clean |
| N-104 | 8 | HIGH | Yes, the events print and no firing role is printed; M-006 is used for the conflict | Clean |
| N-107 | 8 | MED | Yes, the absence finding is in the sentence | Clean |
| N-110 | 8 | MED | Partly. "the trials table records Bhagat Singh in June 1929 and again in July 1929" prints bare on a MED row. | PARTIAL |
| N-111 | 8 | MED | Partly. The date prints and the count does not, correct. But the sentence "Jatin Das died on 13 September 1929; the sources count the days differently" gives the conflict without naming which source gives which, which Rule B requires. And N-111's third clause, the fast turned into a national question about political prisoner status, is not printed, while the lane footer claims it is. | FAIL, clause dropped and footer mis-states what was printed |
| N-137 | 8 | MED | Yes as text, no as confidence, and it is second-hand from SRC-02, which blueprint 12.1 item 2 requires to be re-read. "the Public Safety Bill had already been defeated in the legislature in 1928, which is why the instrument returned as a bill and then as an ordinance [N-108][N-137]" prints bare. | FAIL, MED used assertively on a second-hand row |
| N-122 | 9 | MED | Yes, "on the record read here" | Clean |
| N-134 | 6 | HIGH | No, for the sentence that carries it: "It is also why the next generation needed an open front alongside the secret one. Once every private capability is legislated away, only a public one remains to build on. [N-134]". N-134 is a list of five statute names. It supports neither the causal claim nor the organisational conclusion. This is R-11 in the section that owns the mechanism. | FAIL, unrowed causal and organisational claim on a HIGH row |
| N-135 | 6 | LOW | Partly. The lane prints "built on administrative detention and on special tribunals sitting in place of juries" and "enactments of the same family". Blueprint 4.6 obligation 5 permits a general characterisation, but the row's own text ends "Every statutory provision listed in this row must be verified against Grover or Sarkar before print", and this is a description of those provisions. G-LAW-01 stays open. | FAIL, LOW row content in reader copy while its own instruction forbids it |
| N-138 | 6 | MED | Yes, labelled as interpretation in prose, in the twin, and in the caption rule | Clean |
| M-001 | 7 | MED-HIGH | Partly. "a written constitution and a manifesto titled The Revolutionary were produced as evidence in the Kakori conspiracy case of 1925 [M-001]" prints bare, and the row's gap note "running head to be verified before print" is ignored. | FAIL, MED-HIGH used assertively with an unmet row note |
| M-002 | 7 | HIGH | Yes, with the two-edition method named | Clean, best handled row in the set |
| M-006 | 8 | HIGH/LOW split | Yes, the roles do not print and the conflict is disclosed in one sentence | Clean |
| M-007, M-008, M-009 | 11 | composites | Not testable: lane L4 has not been delivered. See section 5. | Note |

MED or LOW rows used assertively, named: N-038, N-039, N-043, N-047, N-055, N-078, N-079, N-091,
N-092, N-098, N-110, N-111, N-137, M-001 (sections 3, 4, 5, 6, 7, 8) plus N-134 and N-135, which
are used for sentences their rows do not carry at all (sections 1 and 6).

---------------------------------------------------------------------------

## 4. LANE FEASIBILITY TEST

### 4.1 Compliance with the rules that were given

Checked mechanically and by reading.

- Permitted ID sets: clean. A python extraction of every `[N-xxx]` and `[M-xxx]` marker in the
  three drafts against the sets in blueprint 11.2 finds no out-of-set marker in any lane. The two
  cross-lane problems the lanes themselves recorded (N-128 and N-137 named in section 6's
  obligations but owned elsewhere; the FIG H21.1 and FIG H21.2 twin cells that need rows from
  other lanes) are blueprint defects, not lane violations, and the lanes recorded them properly
  instead of helping themselves.
- Free-form surface rule: respected in tone, broken in form. Both L1 and L2 invented a fixed
  heading plus a fixed prose description of the drawing in reader copy: L1 line 9, "#### Figure
  H21.1 twin text: three forms, and what each one bought at what price", followed by "The
  drawing is a band of three forms read left to right, with two labelled transitions and a
  counterweight strip beneath; this subsection carries the same content as text, for print and for
  screen readers." L2 line 93 does the same for FIG H21.2. Blueprint 8.3 rule 2 requires the twin
  to be a semantic table and CF-08 names a prose twin describing a figure as a defect; and a
  reader-facing paragraph that says "this subsection carries the same content as text, for print
  and for screen readers" is process talk in the book. Neither lane was told to write these
  paragraphs, and blueprint 8.3 does not ask for them. This is a template the lanes invented, and
  it is a template: a fixed "Figure H21.N twin text" heading in every figure section.
- Dash and ASCII: clean. A python scan of the three drafts for U+2014, U+2013, U+2012, U+2015,
  U+2212, U+2010, U+2011, U+00AD, and for any non-ASCII character returns zero hits in all
  three files. This is the rule the lanes were most likely to lose and they did not lose it.
- Footer format: clean. Claims footer and build-time gap block are present in all three, and the
  gap blocks carry real settling sources, not gestures.
- Forbidden content: no phase boxes, no answer band, no third-party channel or coaching handle,
  no script or inline handler, in any of the three. Confirmed by reading and by scanning for the
  refused class names.

Conclusion on rules: the lanes obeyed the letter of 11.1 and 11.2. The failures below are in
teaching, not in permissions.

### 4.2 Does the voice teach or narrate

Mixed, with a clear pattern. Where the row carries a mechanism, the lane teaches: L1 on the
approver ("The answer did not stop at the jail: the public prosecutor was shot dead in Calcutta
in February 1909, and a deputy superintendent of police in February 1910 as he left the Calcutta
High Court"), L2 on the open front ("A secret society cannot recruit, fund or lose members openly;
an open front can, at the price of legal visibility"), L3 on the contradiction ("Doctrine and
practice ran on different clocks"), and M-002's arithmetic printed as a sentence rather than a
chart, which is exactly right.

Where the row carries only a fact, the lane narrates and adds a gloss that is not flagged. Ten
instances, quoted:

1. L1 section 1: "The novelty after 1897 was the starting point, a named official instead of a rising." (unrowed)
2. L1 section 1: "That prepared a reading public rather than an organisation, which is why a
   killing was thinkable before any durable group existed to plan one." (N-002 carries only
   Tilak's propagation of militant nationalism)
3. L1 section 2: "That shape, an armed method financed by robbery and aimed at communications, is
   the shape every later group repeated." (a thesis claim carrying no marker, in the section that
   opens the chapter)
4. L1 section 3: "For five years the Samiti gave physical and moral training" (a count derived by
   subtraction from N-016, printed without a marker)
5. L1 section 3: "and Dacca is right" (adjudication not in N-034)
6. L2 section 5: "Because the membership was Punjabi and mixed in religion, the appeal had to be
   secular" (N-068 carries ex-soldiers and peasants from the Punjab; the religion clause and the
   causality are not in N-068, and N-072 carries the secular achievement without the reason)
7. L2 section 5: "a rising requiring hundreds of men across three cantonments cannot stay secret
   among men already watched at the docks" (the "hundreds" is in no row, and the claim is N-081's
   inference wearing no attribution)
8. L2 section 6: "Once every private capability is legislated away, only a public one remains to
   build on. [N-134]" (see 3, N-134)
9. L3 section 7: "Money was the standing problem and the inherited answer was the political
   dacoity" (fine) but L3 section 8: "The three were hanged on 23 March 1931, as the
   Gandhi-Irwin negotiations were trying to confine politics to constitutional bargaining"
   (N-111 supports that the executions landed during the negotiations; the purpose attributed to
   the negotiations is in no row)
10. L3 section 9: "What widened who could join was the shedding of ritual and not a change of
    belief, which is why the open wing's two rules belong in an account of doctrine and not only
    of organisation. [N-121][N-101]" (an interpretive causal chain, printed with two rows that do
    not carry it, and not labelled as reading)

### 4.3 A lane handling that should be preserved

L3's div-H21-13 sentence is the best piece of prose in the three drafts and the model the other
sections need: "The record read here names Bhagat Singh, Azad and Rajguru, the standard narrative
has Bhagat Singh and Rajguru firing while Azad covered the escape, and since the corpus conflicts
about who fired this chapter settles no firing role for any of the three." One sentence, both
readings, a named non-answer, no role attached to anyone. The blueprint should be rewritten
towards that pattern, not away from it.

### 4.4 Lane objection handling

All three lanes recorded blueprint objections instead of working around them, which is what
blueprint 11.1 rule 10 requires, and they were right to. L1's objection 1 (the FIG H21.1 twin
needs rows outside L1's set), L2's objections 1 and 2 (N-128 and N-137 belong to other lanes),
L3's objection 1 (the "Satar" grep collides with N-121's person name) are all genuine defects in
the blueprint, and all three are confirmed by me. That is a good outcome for the pipeline and it
is also an indictment of the blueprint: three of three lanes found structural defects in the
assignment they were given.

---------------------------------------------------------------------------

## 5. MP GATE TEST

### 5.1 Is the 7.4 allow-list internally consistent

No. Three contradictions, each fatal to a deterministic build.

1. MP-AL-01 against MP-AL-02 and against 4.11 obligation 2 and 10.2. MP-AL-03 says "No LOW
   clause, no LEAD clause and no zero-hit finding may enter reader copy, in any grammatical role,
   including as a correction, a distractor, or a 'commonly said but wrong' warning". But 4.11
   obligation 2 requires the birth anchor to say the birthplace "rests on gazetteers and state
   commemoration rather than on the corpus read here, which the sentence says in the same
   breath", and MP-AL-06 and 10.2 require the gap flag in the same sentence as the date. The gap
   flag is precisely a zero-hit finding stated in reader copy. M-007's own text is "no searchable
   file in this repository contains Bhavra, Alirajpur or Jhabua". The three instructions cannot
   all stand. Actively, a lane obeying MP-AL-03 must drop the flag and print a bare birthplace
   with no locator; a lane obeying 4.11 must print a zero-hit finding that MP-AL-03 bans.
2. MP-AL-02 against 4.11 obligation 2 and 10.2 on the birth date. MP-AL-02: "M-007 prints the
   received convention and not a settled date". 4.11: "The birth date prints as the commemorative
   standard with its printed variants disclosed, never as a bare day", and the date rule allows
   "day level only with its variants in the same sentence". 10.2 says the same. One instruction
   forbids the day, two require it.
3. MP-AL-01 against Appendix A.2 on M-003. MP-AL-01 lists M-003 as citation-only. Appendix A.2
   assigns M-003 to section 11 with the decomposed use "Azad as an HRA member who evaded
   conviction at Kakori, taught in section 11". Teaching and citation-only are different print
   permissions.

Two further consistency faults in the surrounding machinery:

4. The gate vocabulary. Blueprint 7.1 lists G-LAW-01 among the open gates and the control block
   at 0 lists it under "Open gates". Blueprint 9.2 T-04 then says "While G-LAW-01 is closed, no
   cell carries a provincial Act name", 8.2 says "No provincial statute name appears in any node
   while G-LAW-01 is closed", and lane 2's gap block item 4 reads "BAR-06, G-LAW-01 closed". In
   this blueprint "closed" is used in two opposite senses, open and shut. Any builder or reviewer
   keying on the word will act on the wrong state.
5. The table register contradicts itself. The control block at 0 says "Reader tables (LIVE) 6" and
   "Reader tables (GATED) 1 (T-07)". Section 9.2 says "T-07 is the seventh LIVE table". The 9.4
   row for T-07 says "State: LIVE". The same 9.4 table's last row says "This chapter has seven
   LIVE tables and no gated table". T-07 is simultaneously live, gated, and the seventh of seven
   live tables.

### 5.2 Do the gated items appear in any delivered draft

Checked by python over the three drafts for: hideout, Orchha, Satar, Tikamgarh, Harishankar,
Khandwa, Punjab Mail, informer (Yaduvir), Nott, superintendent, casualty counts, 30 minutes,
three policemen, last bullet, 2003, Bhopal, Gwalior, Jabalpur, Central Provinces, Alfred Park,
Bhavra, Alirajpur, Jhabua, Alipura.

Results: none of the gated items appears in reader copy in any delivered draft. M-010 (hideout),
M-011 (Khandwa), the informer, the superintendent, the counts, the last bullet, the 2003
reorganisation and the Bhopal-Gwalior-Jabalpur sentence are all absent, because lane L4 has not
been delivered. This is the one gate test the delivered material passes cleanly, and it is a
pass by absence of the lane that would have breached it.

Two near-misses that a mechanical build must survive:

- "superintendent" appears once in lane 1, in "a deputy superintendent of police in February 1910"
  (N-040). The reviewer must be able to distinguish that from Nott-Bower. The blueprint's grep
  list is substring-based and would flag it.
- "Satar" appears five times in lane 3, all as the name of a Muslim member of Surya Sen's group
  inside N-121, a HIGH row that the clause-conservation rule of 2.4.3 forces to print. The
  blueprint's grep list at 10.4 treats "Satar" as a barred Madhya Pradesh place string. As
  written, the build fails on a legitimate sentence. L3 flagged this; it must be fixed in the
  blueprint before L4 is written, and the fix is to grep for the place forms ("the Satar river",
  "the Satar camp", "Satar ravines"), not for the bare token.
- The same list has the reverse fault: "Central Provinces" is not greppable anywhere in 10.4, yet
  MP-AL-07 bans "any Central Provinces ownership of the birth districts" and N-146's text
  itself reads "Azad's Bhavra and Central Provinces record is agent E2's and H26's". "Alipura",
  "Jhabua", "Yaduvir" and "Pandit Harishankar Brahmachari" are also ungreppable under the current
  list.

### 5.3 Are the birthplace and death formulations honest given a zero-hit corpus

The design is honest in intent and the intent is the right one: an agency birth and a United
Provinces career, one anchor line with the gap flag, the death's consensus core with the varying
cluster named as varying, and an ownership boundary. E2's three conditions are recorded as gates
rather than waved through, and the map rather than a winner is the right call for the death.

Two honesty gaps remain.

First, the birth sentence cannot satisfy both MP-AL-03 and 4.11 obligation 2 (5.1 item 1). If the
lane resolves the contradiction by printing the flag, it publishes a zero-hit finding as reader
copy; if by dropping the flag, it publishes an unsourced birthplace. The blueprint must choose
and say so in one line. The honest resolution is to state the convergence of gazetteer and
commemoration as the basis, without restating the search result in reader copy, and to keep the
search result in the gap register.

Second, 4.11 obligation 2 tells the lane to use "a birth at Bhavra and a childhood elsewhere,
because several tellings move the family to Alipura in Jhabua". That sentence names Jhabua and
Alipura in reader copy, and neither name is in the allow-list (MP-AL-01 names Bhavra, Alirajpur
and Allahabad only, and the section 11 boundary lists exactly those three). It also reintroduces
the district confusion the geography correction exists to remove, in the sentence that carries
the anchor. The formulation should be "a birth at Bhavra and a childhood elsewhere", with the
Moving-the-family variants held in the gap register, and the 2003 reorganisation not making any
appearance.

Third, the death wording is safe but thin. "the lone gunfight and his refusal to be captured are
the consensus core" is E2's own formulation, but note that 4.11 obligation 4 also requires the
sentence to disclose "that the informer's identity, the casualty counts, the superintendent's
presence and the last-bullet detail vary between the police account and the memoir tradition".
That disclosure names the four variations in reader copy. It is a disclosure about what varies,
not an assertion of any of them, so MP-AL-03 is not breached on its letter. But it is close
enough to the refused form that a reviewer should decide it explicitly rather than let a lane
decide it. Nothing barred actually printed; only the shape of the disclosure is at issue.

---------------------------------------------------------------------------

## 6. TEMPLATE CREEP TEST

The blueprint refuses five templates: phase boxes (FR-01), word caps and fixed quotas (FR-02),
answer bands (FR-03), fixed visual quotas (FR-04) and mandatory subheading sets (FR-05). Four
instructions would push the refused template back in, none of them by name.

1. A fixed table shape for each figure, with prescribed analytical columns. 8.1 specifies the
   twin for FIG H21.1 as a table with columns "Form, What it bought, What it cost, What ended
   it", one row per station, and says "The twin does not restate the section's prose: the prose
   describes the forms, the twin states the trade." 8.2 specifies the twin for FIG H21.2 as "Step,
   What happens, What the evidence is" plus a row for the exit. These are the refused "one
   instrument per capability" logic and the refused "Mechanism" box, rebuilt as a table with a
   caption. The column names "What it bought / What it cost" are the blueprint's argument
   pre-written into reader copy, in the reader's lap, before the prose has earned it. FR-04
   refused a visual quota; what remains is a compulsory analytical grid per figure.
2. A mandatory caption that carries a methodological disclaimer. 8.2: "The caption must state, in
   one line, that the loop as a single mechanism is the ledger's interpretation and not a rowed
   fact, and that each step rests on the rows named." A caption on every figure that states the
   chapter's epistemic status is an answer band at figure scale: a fixed epinomic slot in the
   reading order.
3. A mandatory closing move in every section. 1.2 rule 9: "Every section closes with the one
   nuance MPPSC tests, in the section's own words. Not a labelled trap box." The label is gone
   but the slot is mandatory, and it is the Exam Trap box with the label removed. Rule 6 is the
   same kind of move: "Prose paragraphs run three to six sentences and break at each change of
   actor, arena or date function." A paragraph-length rule for reader copy is a template.
4. A hierarchy and file-shape template that the lanes then mirrored into reader copy. 11.1 rules 2
   and 3 fix the fragment shape, which is correct for build metadata, and 8.3 plus the lane
   practice then produced the "#### Figure H21.N twin text" heading and its prose description in
   reader copy (see 4.1). Nothing in the blueprint asked for that heading; two lanes produced it
   because the blueprint's twin rules push toward it.

Two lesser items. 9.1 rule 5 and CF-09 fix the caption form "Table H21.n" for every table, which
is a naming convention, acceptable, but it does bake a table number into every caption for a
chapter whose other sections carry no table at all. And 5.4 imposes on every section the duty to
name which form it describes and what that form bought or cost: "A section that narrates events
without saying which form is being described, and what that form bought or cost, has not done its
job". As a drafting discipline this is defensible. As a rule applied to section 12 (the method
section) and section 11 (the MP section), where there is no form to name, it is incoherent, and it
pushes the spine into sections where it does not belong. That push is visible in the drafts: L1's
section 1 twin and L2's section 6 twin both carry the trade vocabulary whether or not the prose
does.

The floors question specifically: FR-02 refuses word caps, and 3.3 declares the ranges planning
ranges. But 3.3 also says "A section that cannot reach its range records the reason, and thinness
is a review defect, not a rounding error." A floor that produces a review defect when unmet is a
word floor. Every lane exceeded its ceiling, which the same section permits, so the ranges are
simultaneously floors that fail the build and ceilings that do not. That is not a free-form
surface.

---------------------------------------------------------------------------

## 7. RISK TEST

### 7.1 Sections resting on a single source

R-01 states the concentration. The ledger's source column gives SRC-01 for 134 rows, SRC-01 alone
or jointly for 141, and SRC-07 for a handful; the national set is close to one book. Section by
section, the practical single-source dependence is:

- Section 3 (Bengal): every content obligation runs on SRC-01, and the approver mechanism, the
  central teaching of the section, runs on N-039 and N-041, both MED, both from SRC-01 pp. 94 to
  145, with N-041 explicitly marked "inferred from the Gosain case".
- Section 4: nine MED rows including the Whole assessment of the foreign centres (N-062) on which
  the section's verdict rests.
- Section 5: the whole Ghadar narrative, plus the 21 February 1915 date on N-076, which is HIGH
  but second-hand from SRC-02 and is the only date-section the section owns.
- Section 6: the statute set (N-134) is SRC-01 printed p. 112, and the loop (N-138) is SRC-01
  pages 144 to 148 recombined and marked interpretive.
- Section 7: N-088, N-090, N-091, N-092, N-094, N-098 are all SRC-01 pages 144 to 148; the only
  second-source row in the section is M-001 and M-002.
- Section 8: N-100, N-107, N-110, N-111, N-137 are SRC-02 or SRC-01 page 148; N-137 is SRC-02.
- Sections 10 and 11: E1 and E2 respectively.

Must be re-verified before a canonical write: every MED row in the order the sections use them
(blueprint 12.1 item 1, agreed), plus one HIGH row per section independently re-read (R-02), plus
the four named, unrovied, second-hand rows N-076, N-137, N-048/N-049's title split, and the nine
OCR defects D1 to D9 which must be checked against print before any of them is published as an
error.

### 7.2 Sections resting on coaching material

None. The ledger carries no coaching source, no channel, no handle, and the three drafts name
none. The one place local material appears is E2's A3 table and the blueprint's 11.1 rule 7,
which allows "a local compilation" only in a confidence column, and E2 does not use it for any
teaching row. This is clean and should stay clean: the H20 review found coaching strings in the
H20 tree, so the guard needs keeping, not relaxing.

### 7.3 Contested casualty figures printed

- Komagata Maru passengers: 370 (HIGH, N-063) against 376 (MED, N-064). Lane 2 prints "roughly
  three hundred and seventy would-be immigrants, the copy read here printing 370 and the
  standard count of 376 named as the other reading" in one sentence: three numerals for one
  figure, in a sentence. div-H21-05 asks for an approximate figure with the attributed exact one.
  Three numerals is not that.
- Budge Budge deaths: "between 20 and 22 persons, 22 on the source read here". Correct per
  div-H21-06.
- Singapore sentences: "37 executed and 41 transported for life" appears in prose and in the T-03
  table cell. div-H21-09 says "Attribute in the same sentence, or generalise to 'dozens executed'.
  No cell value." A cell value is what the lane built, and the lane's own footer then asserts
  "No contested value sits alone in any cell".
- Kakori arithmetic: 17, 4, 4 from M-002 (HIGH, two editions). Correct and well handled. The
  passenger death and the sum are withheld (N-095, LOW).
- Alipore accused count: 37 withheld (N-038, LOW). Correct.
- Chittagong group size: 65 sits inside N-126 (MED) with the whole row, so the section 10 lane must
  decide whether 65 prints with a basis. Not yet drafted.
- Jatin Das day count: neither 63 nor 64 prints in the delivered draft. Correct.
- Croft: the Alfred Park casualty counts are unprinted, because lane L4 does not exist. The
  disclosure sentence is still required by 4.11 and is the remaining risk.

### 7.4 Contested death narratives printed

None in reader copy. Barred or withheld: Khudiram's day and age, Chapekar's execution and the
fourth brother's custody death, Dhingra's chronology, Cama's Stuttgart flag, Surya Sen's day and
Chittagong's arrest and hanging days. Azad's death cluster is entirely unprinted. The narrative
risk lives in the blueprint's own sentence, "the informer's identity, the casualty counts, the
superintendent's presence and the last-bullet detail vary between the police account and the
memoir tradition", which names the four items in reader copy (see 5.3).

### 7.5 The risks the risk register does not carry

1. The ledger compression risk. N-012 demonstrates it: E1's text carries a clause the TSV row
   dropped, and the lane published the clause. Any lane that reads only the TSV to check a
   sentence will flag correct prose, and any lane that reads only E1 will publish sentences the
   ledger cannot support at assembly. The ledger and the dossier must be reconciled sentence by
   sentence before assembly, not row by row.
2. The marker namespace risk. The ledger's identifiers are H21-N-001 to H21-N-149 and H21-M-001
   to H21-M-012, while every marker in the blueprint and the three drafts is N-001 to N-149 and
   M-001 to M-012. Blueprint 1.4 rule 3 says a marker is authoritative only if the row exists in
   `H21-CLAIM-COVERAGE.tsv`, and CF-10 says every sentence must carry "the row pattern", but no
   pattern with a prefix is ever defined. A literal lookup of "[N-091]" in the TSV returns
   nothing.
3. The test harness risk. Appendix B and the paragraph above the control block claim that "Three
   tests in tests/t_harness.py read the built file mechanically" and that "the chapter's boundary
   paragraph names the 1907 handover from H19 in a real sentence, and the same paragraph
   cross-references H20, H22, H23 and H26" and that "No test is satisfied by a string that is not
   also a true sentence". T6 does not test that. T6 passes if the string "1907" appears anywhere
   in the file, the string "bridge" appears anywhere in the file, and the file contains at least
   two matches of the regex "H21|H23|H24". A chapter that cross-references H20, H22 and H26 and
   never mentions H23 or H24 fails T6; a chapter that mentions H24 twice and H22 not at all passes
   it. The harness's own docstring says "staging H20" and its T4 comment says "H20-MP fact row",
   so the harness was copied from H20 and not retargeted. T4 requires the literal string "H21-MP"
   in the built HTML, but section 11's HTML id is "h21-mp" and its heading does not contain
   "H21-MP", so T4 cannot pass without inserting a machine string into the reader file. Charter
   test T4 is "every assertion maps to a ledger row or is flagged"; the harness implements "the
   TSV has at least 25 rows and the string H21-MP is present". Neither is the charter's test.
4. The gate-state risk. G-LAW-01 has no owner and no date (13 item 5), and it gates charter
   coverage item 9. An unowned open gate on charter-required content is the failure mode R-14
   describes, waiting to happen.

---------------------------------------------------------------------------

## 8. VERDICT AND NUMBERED CHANGES

VERDICT: CHANGES_REQUESTED.

Ordered by severity. Each names the section or the IDs affected.

1. Recover the evidence for transition one. Section 5.1's "Why the first form failed" cell and
   lane 1's section 1 sentence "The novelty after 1897 was the starting point, a named official
   instead of a rising" assert a mechanism no row carries (N-003, N-009 carry two killings).
   Either open rows for the absence of society, escape plan and cadre, or restate the cell as the
   chapter's own argument with no marker and mark it as interpretation. Affects blueprint 5.1,
   4.1 obligation 2, lane 1 section 1.
2. Rebuild the chapter's word design. The nine delivered sections total about 7,540 words against
   a 4,760 ceiling, every lane exceeded its range by 40 to 130 per cent, and 3.3 would call the
   shortfall a review defect. Either raise the budget to the measured reality and re-derive 3.3
   and 3.5, or cut obligations. Affects blueprint 3.1, 3.3, 5.4, and all three drafts.
3. Replace N-098 as the proof of transition two, and label it. N-098 is a chapter-referential
   interpretive row ("first bodies in this chapter"), so it cannot be the evidence for the
   chapter's spine. N-097 and N-143 are the honest pair, and the reader-facing form should be
   "mass-linked in intent, never mass in membership". Affects blueprint 5.2, 8.1, lane 3
   section 7.
4. Reconcile the charter item by item and add the coverage map the blueprint lacks. Three
   concrete gaps: the Madras thread (charter item 3, zero rows, zero mentions, no gap entry),
   the "Defence of India Act trials" (charter item 4,-versus N-077 sentences only), and the
   HSRA's socialism "shown in the writings" (charter item 6, no writing row). Affects blueprint
   3.1 and 3.2; add a coverage table after 3.1.
5. Resolve the three MP contradictions before lane L4 starts: MP-AL-03 against 4.11 obligation 2
   and MP-AL-06 and 10.2 on the zero-hit gap flag; MP-AL-02 against 4.11 and 10.2 on the birth
   day; MP-AL-01 against Appendix A.2 on whether M-003 teaches or only cites. Affects blueprint
   7.4, 4.11, 10.2, Appendix A.2.
6. Fix the gate vocabulary and the T-07 state. G-LAW-01 is open in 7.1 and the control block but
   "closed" in 8.2, 9.2 and lane 2's gap block; T-07 is LIVE in 9.4 and GATED in the control
   block while 9.4's last row says "seven LIVE tables and no gated table". Pick one word for
   "shut for printing" and one for "resolved", and make the control block, 7.1, 9.2 and 9.4 agree.
7. Move the four sibling boundary sentences to one owner and repair their count. 4.12 obligation 8
   says "The three sibling boundaries" and then lists four (H20, H22, H23, H26); 3.2 says "Three
   sibling boundaries" and lists four; N-146 is assigned to section 11 and N-149 to section 7 in
   Appendix A while section 12 is told to print them; N-148 is owned by section 6, and lane 2 has
   already printed the H23 hand-off there. Either the boundary sentences live in section 12 or they
   live in their owning sections, and the count must be four, not three.
8. Strip the four template-creep instructions: the mandated twin column sets with "What it bought /
   What it cost" (8.1) and "What happens / What the evidence is" (8.2); the mandated method
   disclaimer in every figure caption (8.2); the mandatory closing nuance in every section (1.2
   rule 9) together with the three-to-six-sentence paragraph rule (1.2 rule 6); and the
   form-naming duty of 5.4 as applied to sections 11 and 12, which have no form.
9. Repair the section 9 heading or the section. The heading teaches "Violence, Religion and
   Socialism" and the content teaches violence, class and method, religion, and Congress
   dependence. Socialism is not an axis in the section. This is R-16 inside a fixed heading.
   Affects blueprint 3.1 and 4.9.
10. Fix the two headings that misdescribe their content: section 1, "Three Forms in
    Thirty-Seven Years", against a chapter that opens in 1879, and section 2, "1879 to 1905",
    against content that reaches 1909 (N-009). Affects blueprint 3.1, and lane 1 already recorded
    the second.
11. Fix the claim-discipline failures in the delivered drafts. MED or LOW rows used assertively:
    N-038, N-039, N-043, N-047, N-055, N-078, N-079, N-091, N-092, N-098, N-110, N-111, N-137 and
    M-001. Rows used for sentences they do not carry: N-134 in lane 2 section 6 ("Once every
    private capability is legislated away, only a public one remains to build on") and N-044 in
    lane 1 section 1 for a clause that is N-139's. Rule D requires the basis and the confidence in
    the same sentence for every MED and LOW print.
12. Fix the merged-row clause losses in lane 3 section 7 and 8. N-092's first clause (the Founding
    Council's decision to preach revolutionary and communist principles) and N-111's third clause
    (the fast turned into a national question about political prisoner status) are not printed,
    and the lane footer claims the second was. Blueprint 2.4.3 makes this a breach.
13. Repair the blueprint's own grep and clash lists before lane L4 is written. 10.4 must not
    grep the bare token "Satar" (it collides with N-121's person name, printed legitimately in
    lane 3); it must add "Central Provinces", "Alipura", "Jhabua", "Yaduvir" and "Pandit
    Harishankar"; and it must scope "superintendent" so that lane 1's N-040 "deputy
    superintendent of police" is not a false positive. Affects blueprint 10.4, lane 1, lane 3.
14. Fix the lane 3 Singapore cell. "37 executed, 41 transported for life [N-078]" is a cell value
    that div-H21-09 forbids, and the lane's own footer claims no contested value sits alone in a
    cell. Either generalise to "dozens executed" in the cell or drop the cell. Affects lane 2
    section 5, T-03, blueprint 2.2 div-H21-09.
15. Retarget the test harness and define the marker pattern. T6 does not test the boundary
    paragraph it is said to test ("H21|H23|H24") and T4 requires the literal "H21-MP" while the
    html id is "h21-mp"; the harness docstring still says "staging H20". Charter T4 is not
    implemented. Also define the marker pattern as H21-N-xxx or state the mapping, because the
    TSV ids carry the H21- prefix and every marker does not. Affects
    `staging-h21/tests/t_harness.py`, blueprint 1.4 rule 3, CF-10, Appendix B.
16. Assign G-LAW-01 to an owner with a date, and record the charter items that are barred rather
    than merely noted: the Maniktala name, the Central Provinces framing, the Ghadar
    prosecutions, and the widening of "Jugantar" from a weekly to the organization that ran
    Muzaffarpur. Affects blueprint 13 item 5, 10.3, 4.3, 3.1.

---------------------------------------------------------------------------

## Appendix: what the three drafts did well, kept as the pattern

Recorded so the repair does not lose it: the div-H21-13 one-sentence disclosure in lane 3; M-002's
arithmetic as a sentence rather than a chart; the honest absence sentences in lane 1 for
Maniktala, the Barrah dacoity's day and the approver's killers; lane 2's refusal to print a
departure port, a Kabul month and a passed ordinance name; the zero-dash compliance in all three
files; and the gap blocks, which name real settling sources rather than gestures. The repair
should preserve these and change the confidence handling, the claim-to-row mapping, the boundary
ownership and the budget.

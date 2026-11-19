# H21 Repair Log R5 (Repair Author R5, DeepAI Legion Stream B)

Target: `H21-CHAPTER-REVIEW-R2.md` (independent reviewer), findings 2 to 12, against the four lane
drafts and the claim ledger `H21-CLAIM-COVERAGE.tsv`.
Files edited: `drafts/lane-1-founding-and-bengal.md`, `drafts/lane-2-abroad-ghadar-and-law.md`,
`drafts/lane-3-party-and-doctrine.md`, `drafts/lane-4-chittagong-mp-and-method.md`.
Files written: this log. Nothing else was touched: not `figures/figures.html` (reassigned to the
figure worker), not `build/build_staging.py`, not the ledger, not the blueprint, not the harness.

The job was not a fact audit. The reviewer's central finding is that the reader copy reads as an
audit report, so the work was to take the machinery out of the prose and keep the meaning. No
heading was renumbered, no section was dropped, no teaching content was reduced, and no voice was
changed beyond the removal of apparatus.

Statuses used below: FIXED, PARTLY FIXED, DISPUTED.

One scope decision is declared at the outset because the verification block depends on it. Each
draft ends with a claims footer and a build-time gap block. The builder does not print them: at
`build/build_staging.py` line 187 the constant `META_BLOCK_TITLES` lists "claims footer",
"build-time gap block", "gap register" and "build-time notes", and `convert_section` diverts any
heading that starts with one of those titles out of the section body and into `BUILD-NOTES.md`
(lines 245 and 271), whose own header says those blocks are "kept out of reader copy and out of the
printed chapter". They are the claim manifest, and they are where the confidence values, claim ids
and allow-list rule numbers must stay for a reviewer to audit this chapter against the ledger. They
were therefore not rewritten in reader language, and the ban scan below is scoped to reader copy,
meaning everything from the first section heading to the claims footer, which is the text that
reaches the page. For completeness the metadata scope still carries 280 hits of the same tokens
across the four files, and none of them can reach a reader.

---

## FINDING 2. Reader copy carries the build machinery. FIXED.

Counts are of reader copy only, measured with python on the four drafts as they stood at commit
`07911128` and as they stand now, in the same script, with the same patterns.

| Pattern | L1 before | L2 before | L3 before | L4 before | All before | All after |
|---|---|---|---|---|---|---|
| the ledger | 1 | 13 | 4 | 0 | 18 | 0 |
| the row | 4 | 5 | 4 | 8 | 21 | 0 |
| row or rows | 7 | 9 | 10 | 13 | 39 | 0 |
| marker | 1 | 0 | 0 | 0 | 1 | 0 |
| this run | 2 | 0 | 2 | 0 | 4 | 0 |
| print read | 0 | 0 | 0 | 6 | 6 | 0 |
| register | 1 | 3 | 2 | 11 | 17 | 0 |
| MP-AL codes | 0 | 0 | 0 | 8 | 8 | 0 |
| BAR codes | 0 | 0 | 0 | 1 | 1 | 0 |
| T-0x codes | 1 | 3 | 1 | 2 | 7 | 0 |
| MED | 0 | 0 | 0 | 5 | 5 | 0 |
| LEAD | 0 | 0 | 0 | 1 | 1 | 0 |
| LOW | 1 | 1 | 1 | 2 | 5 | 0 |
| HIGH | 0 | 0 | 0 | 10 | 10 | 0 |
| corpus gap | 0 | 0 | 0 | 1 | 1 | 0 |
| Total | 18 | 34 | 24 | 68 | 144 | 0 |

Anchor repairs, one per pattern family, since the whole list would run to a hundred entries.

1. Section 1, lane 1.
   Before: "That the novelty after 1897 was the starting point, a named official instead of a
   rising, is this chapter's own argument and is printed without a marker because no row carries
   it."
   After: "That the novelty after 1897 was the starting point, a named official instead of a
   rising, is this chapter's own reading, offered as an argument and not as a documented claim."
   Status FIXED. The sentence's payload is now the argument, not the printing.
2. Section 3, lane 1.
   Before: "the trials table in the copy read here, an entry this run could not locate to a legible
   page, lists Aurobindo and others with a year in jail as an undertrial; the row is LOW, so the
   count of co-accused is contested and does not print."
   After: "the case's own trial record is not legible in the copy used here: it lists Aurobindo and
   others with a year in jail as an undertrial, and the number of those charged is contested
   between accounts, so it is not given."
   Status FIXED. Forty words of apparatus for a fact the reader never had became a plain statement
   of what the record does and does not carry.
3. Section 6, lane 2.
   Before: "The readable source prints the effect and not the ordinance's name, so this chapter
   describes the instrument without guessing at the title" and "the row that could name them and
   describe their machinery is LOW and instructs its own verification, so this book prints no short
   title, no regulation number and no description of provincial tribunals."
   After: "The readable source gives the effect and not the ordinance's name, so this chapter
   describes the instrument without guessing at the title" and "the only account available here
   instructs that each of its provisions be verified against a printed history before it is relied
   on, so this chapter gives no short title, no regulation number and no description of provincial
   tribunals."
   Status FIXED. The withholding is kept because BAR-06 and gate G-LAW-01 require it, and it is now
   stated as a fact about the source rather than as build policy.
4. Section 7, lane 3.
   Before: "on the standard-history row read here, whose running head this run has not verified
   against print".
   After: "on the standard histories used here, whose running head could not be checked against a
   printed copy".
   Status FIXED.
5. Section 10, lane 4.
   Before: "on the row's own count" and "The cases the row names are" and "The row says twenty and
   does not list them, so the number prints as the source's count".
   After: "on the source's own count" and "The cases the source names are" and "The source gives the
   number twenty and does not list the statutes, so the number stands as the source's count".
   Status FIXED.
6. Section 12, lane 4.
   Before: "The first register is what was done" and "is register one", "is register two", "puts all
   three in one register".
   After: "The first kind states what was done" and "is the first kind", "is the second kind", "mixes
   all three kinds in one breath".
   Status FIXED. The word register did double duty here, for a linguistic register and for the build
   register, and the teaching survives the change intact.
7. Every table caption, four lanes.
   Before: "Table H21.1 (register T-01)." and the six like it.
   After: "Table H21.1." and the six like it.
   Status FIXED. The builder strips this tag anyway, but a printed caption must not carry it, and the
   R2 review asks for its removal at the source.
8. Section 6, lane 2, subsection heading.
   Before: "The wider net after 1924, and the names the ledger does not carry".
   After: "The wider net after 1924, and the instrument whose name is not given".
   Status FIXED. Same heading position, no renumbering.
9. Section 11, lane 4, subsection heading.
   Before: "What this section cites, what it leaves low, and who owns the rest".
   After: "What this section cites, and who owns the rest".
   Status FIXED. "What it leaves low" referred to a confidence grade the reader never saw.
10. Sections where a sentence existed only to explain the chapter's own method, and the method is
    already taught in section 1 or section 12: the sentence in section 1 about the missing marker
    (deleted, item 1 above) and the sentence in section 9 of lane 3 that defended a repetition by
    asserting that it was the section's finding. Both are replaced by the underlying claim, stated
    once. Nothing else met the test; the remaining method sentences carry history.
    Status FIXED.

---

## FINDING 3. False attributions to the ledger, including the N-134 aphorism. FIXED.

1. Section 6, lane 2, the named sentence.
   Before: "That sequence is, on the ledger's reading, a state learning its target list. [N-134]"
   After: "Read in order, the sequence looks like a state learning its target list; that is this
   chapter's reading of the list, and the source records the statutes without drawing the lesson.
   [N-134]"
   Status FIXED. N-134 carries five statute names and no analysis, so the sentence is now this
   chapter's reading with the source's limit stated beside it.
2. Section 6, lane 2, the second false attribution in the same section.
   Before: "The ledger reads the same sequence as the reason the next generation wanted an open
   front alongside the secret one; that reading is the ledger's and not a statute's".
   After: "This chapter reads the same sequence as the reason the next generation wanted an open
   front alongside the secret one; that reading is this chapter's and not a statute's".
   Status FIXED.
3. Section 6, lane 2, portability clause.
   Before: "which on the ledger's reading is exactly what makes them portable to peacetime,
   recurring in 1919 and in the provincial measures of the 1920s".
   After: "which is what makes them portable to peacetime, and they recur in 1919 and in the
   provincial criminal law amendment acts of the 1920s".
   Status FIXED, and stronger than the review asked. The clause is not the chapter's reading at all:
   N-079's own second and third clauses carry the administrative character, the portability and the
   recurrence. The reader copy had been crediting a row's own sentence to the ledger.
4. Section 6, lane 2, the loop paragraph.
   Before: "The loop is an interpretation the ledger draws from these rows rather than any one row's
   fact, and it prints as interpretation ... and that public, on the ledger's interpretation,
   supplies the wider ring".
   After: "The loop is an interpretation this chapter draws from the evidence rather than any single
   source's statement, and it is offered as interpretation ... and that public, on this reading,
   supplies the wider ring".
   Status FIXED. N-138 is MED and interpretive, so the loop stays labelled as interpretation; what
   changed is who is said to have drawn it.
5. Section 4, lane 2, two attributions.
   Before: "The ledger's assessment, printed as its synthesis: these centres bought an immune
   press..." and "It was a government on paper, the ledger's own phrase".
   After: "What these centres bought, and what they lost, is the source's own summing up: they
   bought an immune press..." and "It was a government in exile on paper, the source's own phrase".
   Status FIXED. The second is also the reviewer's F12 misquotation: N-062's phrase is "a government
   in exile on paper", and the reader copy had both misquoted it and attributed it to the ledger.
6. Section 3, lane 1.
   Before: "a conflict the ledger records as unresolved".
   After: "a conflict the source itself leaves unresolved".
   Status FIXED. N-034 records both spellings and settles nothing, which is a fact about the source.
7. Section 7, lane 3.
   Before: "is the ledger's own framing of its chapter, an interpretive summary of the rows just
   printed".
   After: "is a summary read from the evidence given just above".
   Status FIXED. N-098 is one MED interpretive row and cannot be a ledger's framing of anything.
8. Sweep: every remaining "the ledger" in reader copy, 18 occurrences in all, is gone, and a grep
   for the string over the four drafts now returns hits only inside the claims footer and the gap
   block, which are never assembled.

---

## FINDING 4. Two contested values printed as settled with no row. FIXED, by cutting both.

1. Section 5, lane 2, the Komagata Maru sentence.
   Before: "It was turned back by the Canadian authorities after two months of privation, they being
   generally believed influenced by the British government, and it anchored at Calcutta in
   September 1914."
   After: "It was turned back from Vancouver after two months and anchored at Calcutta in September
   1914, and when the passengers refused the Punjab-bound train the clash at Budge Budge killed
   between 20 and 22 persons, 22 on the source read here."
   Status FIXED. N-063 carries "turned back from Vancouver after two months", the September 1914
   anchoring and the 22 deaths. It carries no privation, no Canadian reluctance and no British
   influence, and the historian's judgement was the one thing in the paragraph that was printed
   without a basis. Cut rather than attributed, because no row can be cited for it and inventing an
   attribution would be worse than the defect.
2. Section 3, lane 1, the partition sentence.
   Before: "The stated reason was administrative size; the motive was to weaken the nerve centre of
   nationalist activity. [N-022]"
   After: "The motive the source gives is the weakening of the nerve centre of nationalist activity.
   [N-022]"
   Status FIXED. N-022 carries the motive only. The standard textbook answer that administrative
   size was the stated reason is true and unrowed, and it comes out until a row exists, which is
   recorded in lane 1's gap block as an existing row request.

---

## FINDING 5. Three statements stronger than their rows, and one man's position turned into a group's. FIXED.

1. Section 10, lane 4, Kalpana Dutt.
   Before: "Kalpana Dutt, arrested and tried along with Sen and given a life sentence".
   After: "Kalpana Dutt, given a life sentence".
   Status FIXED. N-130 carries the life sentence and nothing about an arrest or a joint trial.
2. Section 10, lane 4, Bina Das.
   Before: "Bina Das, who fired point blank at the governor at a convocation in February 1932".
   After: "Bina Das, who fired at the governor at a convocation in February 1932".
   Status FIXED. N-130 carries the firing, the office, the occasion and the month, and no range.
3. Section 10, lane 4, the Comilla case, a fourth statement of the same kind found while fixing the
   other two.
   Before: "Santi Ghosh and Suniti Choudhury, schoolgirls of Comilla, who shot dead the district
   magistrate in December 1931".
   After: "Santi Ghosh and Suniti Choudhury, schoolgirls of Comilla, who shot the district magistrate
   in December 1931".
   Status FIXED. N-130 carries the shooting and not the death. The row's own clause conservation is
   otherwise untouched: all four names, all four cases, the months and the absence of any day stay.
4. Section 7, lane 3, the journals.
   Before: "journals such as Atmasakti, Sarathi and Bijoli printing memoirs extolling revolutionary
   self sacrifice".
   After: "journals such as Atmasakti, Sarathi and Bijoli".
   Status FIXED. N-090 lists the journals as one of five influences and says nothing about what they
   printed. The clause came from general reading, not from the row.
5. Section 9, lane 3, one man's position.
   Before: "On class the group was, on the documents this section prints, closer to agreement than
   on method. Bhagat Singh's position was that peasants must free themselves..."
   After: "On class, Bhagat Singh's stated position was closer to agreement with the others than on
   method, and it is the only class position this section can show from the record. His position was
   that peasants must free themselves..."
   Status FIXED. N-116 and N-117 are Bhagat Singh's own statements. N-122 is about dependence on
   Congress, not about class agreement among the group, so the generalisation is withdrawn and the
   section's verdict no longer rests on it.

---

## FINDING 6. Section 11 names the barred categories in a disclosure sentence. FIXED.

Section 11, lane 4, second paragraph of the Alfred Park subsection.
Before: "The police account and the memoir tradition differ over who was present, over how many
fell, and over how the last minutes of the affair went, and those clauses are LOW on the row
itself, so no reading of them is adopted here."
After: "The police account and the memoir tradition do not agree about what happened there, and
where they differ this chapter adopts no reading and sets no value."
Status FIXED. The obligation to disclose that the accounts differ survives; the casualty question,
the duration and the closing seconds of the affair are named nowhere in any grammatical role, which
is the width of the MP-AL-07 bar. Blueprint objection 5 in the same file is updated to record the
new resolution, because it previously recorded the categories as the reconciliation.

---

## FINDING 7. The M-012 sentence, and the LEAD line in the MP table. FIXED.

1. Section 11, lane 4, the rebuild clause.
   Before: "One further point is carried at low definition, and it is worth printing at exactly that
   definition. The organisation was rebuilt at Allahabad after the Kakori arrests, on standard
   histories, and this chapter says that much at that level of definition, with no meeting name
   attached and no page locator claimed. [M-012]"
   After: "One further point is carried only in outline, and it is worth giving at exactly that
   level. The organisation was rebuilt at Allahabad after the Kakori arrests, on standard histories
   and at a provisional level of certainty, and this chapter says that much and no more, with no
   meeting name given and no page locator claimed. [M-012]"
   Status FIXED. M-012 is the one row in this chapter that maps a LEAD-MED pair, and MP-AL-06 wants
   basis and standing in one sentence. Both are now in reader words: the basis is the standard
   histories rather than any document read here, and the standing is provisional. No grade name
   appears.
2. Table H21.6, lane 4, first row, third column.
   Before: "HIGH for the geography correction, LEAD for any contact network".
   After: "Firm, resting on the structure of the jurisdictions rather than on a single page".
   Status FIXED. With the LEAD clause gone, the reader is no longer told that a contact-network claim
   exists, which MP-AL-03 and MP-AL-04 forbid. The fourth column of the same row now reads "The
   correction is given; no contact network is claimed", so the negative is stated once, plainly,
   without a status word.

---

## FINDING 8. Allow-list codes in reader copy, including eight in the MP table. FIXED.

Table H21.6, lane 4, fourth column, all seven cells, plus the column heading.
Before: heading "What it licenses"; cells "MP-AL-02: the correction prints; a contact network does
not", "MP-AL-06 and MP-AL-02: convention and gap print in one sentence, and no bare day", "MP-AL-02
and BAR-08: the core prints, the cluster does not", and four cells reading "MP-AL-01: citation only"
with variations.
After: heading "What this chapter does with it"; cells "The correction is given; no contact network
is claimed", "The convention and the gap are given together, and no bare day is given", "The core is
given; the disputed details are not", and four cells reading "Cited only" with the local variation
("Cited only; not re-taught here", "Cited only; no numbers repeated here").
Status FIXED. The third column was rewritten at the same time in reader words, so the table now
reads as a table about Madhya Pradesh evidence rather than as a coverage report. The rule that
governs each row is still recorded in lane 4's claims footer, and blueprint 9.2 remains the place
where the allow-list rule number lives.

---

## FINDING 9. Three self-contradictions. FIXED.

1. The Singapore totals, table against section 5.
   Before, Table H21.7: "A generalised figure for the executions, section 5, and no cell value".
   After: "Those two figures, attributed to the single source read here, section 5, and no cell
   value".
   Status FIXED. Section 5 gives 37 executed and 41 transported for life from N-078, and the table
   now describes what the section does. The separate result the review asked for, namely that the
   reader sees the numbers, is achieved by the reading column of the same row, which now reads "37
   executed and 41 transported for life, a single source".
2. Section 12, the exclusivity claim about its own table.
   Before: "The table below is the only surface in this chapter on which a contested value appears
   twice, and it appears twice on purpose, so that the reader sees both readings, both attributions,
   and the print rule that follows from them."
   After: "The table below gathers this chapter's contested values, each with both readings and both
   attributions, so that the reader sees which reading is given and why."
   Status FIXED. The false exclusivity is dropped rather than defended, since three contested values
   are printed as pairs inside single sentences in section 3 and a fourth appears twice in section
   10. The subsection's job, which is to state the rule, is now done by the rule sentence that
   precedes the table.
3. The Ghadar dacoities placed in opposite chapters, sections 7 and 12.
   Before, section 7: "The analysis of that work belongs to H22, where the Punjab political
   dacoities of 1915 are read as evidence of social content rather than as agrarian history.
   [N-149]"
   After: "The extended analysis of the peasantry belongs to H22; here the Punjab political
   dacoities of 1915 are named as evidence of social content and are not analysed as agrarian
   history. [N-149]"
   Status FIXED. This matches section 12, and it matches N-149's wording. The chapter no longer
   claims that H22 reads the dacoities the way section 7 reads them.

---

## FINDING 10. The banner promises an aftermath the chapter does not contain. PARTLY FIXED.

1. The string itself.
   Before, page meta strip: "Staging build, Stream B (Legion) | Movement boundary 1897 to 1934 |
   Aftermath to 1947 in named rows | Print safe, no scripts".
   After: not changed, and it cannot be changed from any lane. The four spans are hardcoded in
   `build/build_staging.py` at line 375, in the document template, not read from a draft. The
   builder was outside this repair's file scope, so the exact replacement is recorded here for the
   builder owner: delete the "Aftermath to 1947 in named rows" span and the other two build spans,
   leaving "Movement boundary 1897 to 1934". No row in the chapter postdates the January 1934
   hanging, and the aftermath claim is false.
   Status PARTLY FIXED, and the reason is stated in the file: the defect is a hardcoded builder
   string outside the four drafts.
2. What the chapter actually covers, now stated in the chapter.
   Before: nothing. The chapter had no scope sentence of its own.
   After, section 12, lane 4: "This chapter runs from the 1879 Ramosi attempt, taught as the
   precedent for what came after, to Surya Sen's hanging in January 1934; the 1897 to 1934 span in
   its title is the movement's own range, and nothing after the 1930s organisations and trials is
   narrated here. [N-129]"
   Status FIXED. N-129 carries the February 1933 arrest and the January 1934 hanging, so the last
   date in the chapter is now a stated date rather than an omission.
3. The forward reference to H24.
   Before: no H24 reference anywhere in the chapter.
   After, section 12, lane 4, at the hand-off paragraph: "H24 owns partition, independence and
   integration, which begin after this record ends, so the forward line is drawn at 1934 and the
   next chapter's ground is left to it."
   Status FIXED. This is the natural hand-over point, it is accurate against the charter's boundary
   statement, and it claims nothing for H21.
4. The same paragraph's other false claim, found while fixing this finding.
   Before: "Four hand-offs are printed once, here."
   After: "The four hand-offs are gathered here, though each is also flagged in the section where it
   arises, and one more points forward beyond them."
   Status FIXED. H20, H22, H23 and H26 are each flagged in the sections that raise them as well as
   in section 12, which the review caught, so "once" was false.

---

## FINDING 11. Section 5, the weakest section: no price, a five-name list, a deferred argument. FIXED.

1. The closing deferral.
   Before: "What that machinery meant for the next organisational form is the next section's
   question. [N-079][N-080]"
   After, a new closing paragraph after the source's failure list: "Read as an organisational form,
   the party of migrant soldiers bought reach that no secret circle inside India could buy: a weekly
   paper printed at San Francisco and read in branches along the United States coast and in the Far
   East, a programme aimed partly at Indian troops serving abroad, and a doctrine that needed no
   treasury in India, since the achievement of Ghadr lay in ideology. [N-067][N-068][N-071][N-072]
   What it cost was the one thing reach cannot buy back, which is secrecy. The leadership was
   scattered and deportable, preparation was underestimated at every level, and the rising depended
   on a war fought by others on their own timetable, so the plan was given away by treachery before
   the date fixed for it. [N-081][N-075][N-077] The formation with the widest following in this
   chapter therefore lost its plan before the plan became an event. What it left was not a base but
   an idea, which is the source's own judgement of its achievement: Ghadr enriched militant
   nationalism with a completely secular approach. [N-072] The state's reply came within weeks and in
   the form this chapter keeps meeting: a statute, in March 1915, which is the next section's
   subject."
   Status FIXED. The section now buys, costs and closes on its own evidence, in the vocabulary
   section 1 set up, and it hands over with a fact rather than with a promise.
2. The five-name list.
   Before: "Work preceded the party: Ramdas Puri, G.D. Kumar, Taraknath Das, Sohan Singh Bhakna and
   Lala Hardayal were active before 1913, in a Swadesh Sevak Home at Vancouver and a United India
   House in Seattle; the Ghadr was established in 1913, the readable source printing the year and no
   founding day."
   After: "Work preceded the paper: a Swadesh Sevak Home at Vancouver and a United India House in
   Seattle were carrying on the work before it, and the Ghadr was established in 1913, the source
   read here giving the year and no founding day. [N-069] The moving spirits include Lala Hardayal,
   Kartar Singh Saraba, Barkatullah and Bhai Parmanand. [N-070]"
   Status FIXED. The five names go, the two institutional facts they were attached to stay, and the
   named leadership stays because those men have a function in the section.
3. The argument the review asked for and the row that does not exist.
   The review asks why a formation with a mass base failed without firing a shot. No row carries an
   absence of firing. "No shot was fired in India" was already deleted in an earlier pass for that
   reason, and gap item 16 in lane 2 records that the formulation is unrowed and that the rowed
   version is that the plan was given away by treachery before the date set for it (N-077), with
   N-075 and N-076 keeping the plan separate from the occurrence. Reader copy therefore states the
   rowed version and does not assert that no shot was fired. A row for the intelligence failure
   would license the stronger sentence; that request is open in the same gap item.
   Status FIXED as far as the rows allow, with the gap recorded rather than filled by invention.

---

## FINDING 12. Marker-stripping punctuation faults. FIXED.

The faults are created at build time: a claim marker that the builder strips sits between a word
and its punctuation, leaving a space before the comma, the full stop or the semicolon. The fix is at
the source, so each marker was moved off the punctuation. The reviewer's seven sites, plus every
site of the same pattern found by a scan of all four drafts:

1. Section 2, lane 1: "Young Italy [N-007], and" became "Young Italy, and the borrowing is doctrinal
   parentage rather than style. [N-007]". The marker now closes the sentence.
2. Section 2, lane 1: "bomb manufacture [N-008], and in 1909 Jackson" became "bomb manufacture, and
   in 1909 Jackson, the district magistrate of Nasik, was killed. [N-008][N-009]".
3. Section 8, lane 3: "a household name [N-112], while" became "a household name, while Azad was
   involved ... [N-112][N-113]".
4. Section 8, lane 3: "in Punjab alone [N-113]. The three were hanged" became "in Punjab alone.
   [N-112][N-113] The three were hanged".
5. Table H21.3, lane 2: "Sachin Sanyal transported for life [N-077]; a completely secular ideology"
   became "Sachin Sanyal transported for life; and a completely secular ideology that survived the
   defeat [N-077][N-072]".
6. Section 11, lane 4: "at Kakori is established [M-003]; the founding" became "at Kakori is
   established. [M-003] The founding".
7. Table H21.2 twin cell in the figure file: "Exit , the solid arrow leaving the cycle". This site is
   in `figures/figures.html`, which was reassigned to the figure worker and is outside this repair's
   file scope. The file as committed at `8b24ef7c` reads "Exit, the solid arrow leaving the cycle"
   with no stray space, so the site is clean in the artifact that will be built.
8. Two further sites of the same pattern that the review did not list, both in build-time blocks and
   therefore never printed, were corrected at the same time in lane 1 so that a future assembly
   cannot reintroduce the artifact.
9. Captions, lane 4, tables H21.6 and H21.7, found while checking the punctuation sites because
   finding 12 and finding 21 of the review both concern text that reaches the page.
   Before: the label sat above the table as a bare paragraph, "Table H21.6 (register T-07). Madhya
   Pradesh in this record: what each row says, how the row splits its confidence, and what it
   licenses." and the same pattern for H21.7.
   After: the label is the table's own caption line, with no register tag, "Table H21.7. Contested
   numbers and dates in this chapter: both readings, both attributions, and what this chapter
   gives."
   Status FIXED. Both tables now build with a real caption element, which is what CF-09 asks for and
   what stops a table losing its identity across an A4 page break. No builder change was needed: the
   builder reads a single-cell first row as the caption, which is how lanes 1 to 3 already did it.

Verification: python scan of all four drafts with the builder's own marker regular expression
applied and each marker removed, then a search for one or more spaces before a comma, a full stop,
a semicolon or a colon. Result: zero. Caption text was left alone, because the builder strips the
register tag from captions itself and because no caption carried a punctuation fault.

---

## WHAT THIS REPAIR DID NOT CHANGE

1. No heading was renumbered and no section was added or deleted. Heading counts before and after:
   twelve h2 across the four lanes, and fifty-two h3, unchanged.
2. No teaching content was cut to make a sentence read better. The only content removed is
   apparatus, plus four clauses that no row carries: the British-government influence and the
   privation at Komagata Maru, the administrative-size reason for the partition, what the journals
   printed, the arrest and joint trial of Kalpana Dutt, the range at which Bina Das fired, the death
   at Comilla, and the five-name pre-Ghadr list. Each is recorded above with its row.
3. The claims footers and the gap blocks were not rewritten in reader language, for the reason given
   at the top of this log. Two footer entries were corrected where they described sentences this
   pass changed, and lane 2 and lane 4 each gained a gap item recording a limit of the repair.

## EDIT COUNTS PER LANE

Counted as distinct paragraph, table cell, caption or heading blocks changed, measured with a
sequence diff against commit `07911128`, reader copy and build metadata counted separately.

| Lane | Reader blocks changed | Metadata blocks changed | Total |
|---|---|---|---|
| Lane 1, sections 1 to 3 | 21 | 3 | 24 |
| Lane 2, sections 4 to 6 | 25 | 5 | 30 |
| Lane 3, sections 7 to 9 | 13 | 4 | 17 |
| Lane 4, sections 10 to 12 | 66 | 7 | 73 |
| Total | 125 | 19 | 144 |

## VERIFICATION

1. Dashes and ASCII. Python scan of all four drafts and of this log for U+2014, U+2013, U+2012,
   U+2015, U+2212, U+2010, U+2011, U+00AD and every codepoint above U+007F: zero hits in all five
   files.
2. Banned reader-copy vocabulary. The table under finding 2 is that scan. Reader copy, meaning
   everything from the first section heading to the claims footer, contains zero occurrences of the
   ledger, the row, row or rows, marker, this run, print read, register, allow-list, gate, confidence
   grade, MED, LEAD, LOW, HIGH, MED-HIGH, corpus gap, MP-AL codes, BAR codes, T-0x codes, "does not
   print" and "not printed". The claims footer and the gap block, which are never assembled, still
   carry the row ids, the confidence values and the rule numbers, as they must for the ledger audit.
3. Claim markers. Every bracketed marker in all four drafts, 157 unique ids, resolves to a row in
   `H21-CLAIM-COVERAGE.tsv`: zero unknown. No marker present before this pass is missing after it,
   checked by set difference against commit `07911128`; one marker was added and then withdrawn when
   it proved to sit outside lane 4's permitted set.
4. Sentence strength against rows. Every sentence this pass rewrote was re-read against its row
   text. The seven places where the review found the copy stronger than its row are all now at or
   below row strength, and the same was checked for three further clauses found during the pass
   (the portability sentence, the Comilla death and the five-name list). Two places where a row
   exists but is compressed relative to the dossier are unchanged from R4 and still carry their row
   rebuild requests: N-012 in lane 1 and N-116 and N-117 in lane 3.
5. Not touched by this pass: `figures/figures.html`, `build/build_staging.py`, `H21-CLAIM-COVERAGE.tsv`,
   `H21-BLUEPRINT.md`, `H21-BLUEPRINT-CHALLENGE-R3.md`, `BUILD-NOTES.md`, `h21-staging.html`, the
   harness and the test log.

End of H21-REPAIR-LOG-R5. Zero em-dash and en-dash characters in this document.

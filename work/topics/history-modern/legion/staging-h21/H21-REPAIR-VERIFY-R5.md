# H21 Repair Verify R5 (Repair Verifier, Legion Stream B)

Target artifact: `staging-h21/h21-staging.html`, sha256 `46609035c9aa1bf326e047cf6b8d1d1117aa0027bf87673adbac3878aae0b157`, 114,248 bytes on disk, 113,546 bytes with line endings normalised (the figure the dispatch quotes). The hash matches `TEST-LOG.json`, so the audited artifact and the tested artifact are the same object. All verdicts below are taken from the built HTML with text nodes extracted, comments and CSS excluded, SVG text included. Line numbers cite `h21-staging.html`. Repair-log claims were checked, not trusted; the ledger rows quoted here are from `H21-CLAIM-COVERAGE.tsv`.

Numbering follows the repair log's FINDING 2 to FINDING 12 blocks, which is how the repair worker answered the reviewer.

## 1. Build-vocabulary scan of the built HTML (word-boundary matches, visible text only)

| Token | Count | Where |
|---|---|---|
| ledger | 1 | Page footer, line 698 |
| row / rows | 1 | Meta strip, line 56 ("named rows") |
| register | 1 | Page footer, line 698 ("gap register") |
| confidence | 1 | Page footer, line 698 ("confidence flags") |
| marker | 0 | none |
| allow-list | 0 | none |
| gate | 0 | none |
| MED, LOW, HIGH, MED-HIGH (grade words) | 0 | none; lowercase "lead" (1) and "High Court" (1) are ordinary English, case-sensitive LEAD is 0 |
| corpus gap | 0 | none; "corpus" alone appears once, section 8: "since the corpus conflicts about who fired this chapter settles no firing role for any of the three" |
| T-01 style codes | 0 | none |
| MP-AL- codes | 0 | none |
| BAR- codes | 0 | none |
| N-/M- claim codes in brackets | 0 | none reach the page |
| "this run", "print read", "does not print", "not printed", "Rule D", "G-LAW" | 0 | none |

The four surviving hits are all in template chrome, not in section prose:

- Line 56 (meta strip): "Staging build, Stream B (Legion) | Movement boundary 1897 to 1934 | Aftermath to 1947 in named rows | Print safe, no scripts".
- Line 698 (footer): "Staged chapter for review. Sources, locators and confidence flags are held in the claim ledger, not in reader copy. Coverage lines and unverified leads are recorded in the gap register. This build carries no scripts and no interaction."

Two further build artifacts reach the page and were not on the reviewer's token list: twelve `section-id` chips ("H21-FORM", "H21-OPEN", "H21-GHADAR", "H21-METHOD" and so on, one per section, line 59 and companions) and the title suffix "(staging)". The document is pure ASCII; python confirms zero U+2014, U+2013 and zero non-ASCII codepoints anywhere in the file.

## 2. Per-finding verdicts

### FINDING 2 (reader copy carries the build machinery): PARTLY_FIXED

Every in-section anchor the reviewer named is genuinely reworded, and the prose scan is clean: zero hits for ledger, marker, register, grades, codes, "this run", "does not print". The section 1 anchor now reads (line 62): "That the novelty after 1897 was the starting point, a named official instead of a rising, is this chapter's own reading, offered as an argument and not as a documented claim." The section 3 anchor now reads (line 297): "the case's own trial record is not legible in the copy used here: it lists Aurobindo and others with a year in jail as an undertrial, and the number of those charged is contested between accounts, so it is not given."

The finding is not fully fixed because the defect survives in the artifact that matters. The shipped page still prints "confidence flags are held in the claim ledger", "recorded in the gap register" and "named rows" (quotes above), and the chapter title itself carries "(staging)". The repair worker's zero count is true of the drafts and false of the built page; the builder's footer and meta strip were inside nobody's file scope, but they are inside the chapter a reader receives.

### FINDING 3 (false attributions to the ledger): FIXED

All six named sites verified in place, and one misquotation repaired against its row:

- Line 363, section 6: "Read in order, the sequence looks like a state learning its target list; that is this chapter's reading of the list, and the source records the statutes without drawing the lesson." Correct: N-134 carries five statute names and no analysis.
- Line 364, section 6: "This chapter reads the same sequence as the reason the next generation wanted an open front alongside the secret one; that reading is this chapter's and not a statute's."
- Portability clause, section 6: "which is what makes them portable to peacetime, and they recur in 1919 and in the provincial criminal law amendment acts of the 1920s." The log's stronger claim checks out: row N-079 verbatim carries the administrative character, the portability and the 1919 and 1920s recurrence, so the clause is now at row strength, not above it.
- Line 315, section 4: "It was a government in exile on paper, the source's own phrase." This is the F12 repair: N-062's phrase is exactly "a government in exile on paper", so both the misquotation and the false attribution are gone.
- Line 294, section 3: "a conflict the source itself leaves unresolved." Row N-034 records both spellings and settles nothing, so this is a fact about the source.
- Line 563, section 7: "is a summary read from the evidence given just above." N-098 is one MED interpretive row and is no longer asked to frame a chapter.
- Loop paragraph, line 532: "The loop is an interpretation this chapter draws from the evidence rather than any single source's statement." N-138 is MED and interpretive; the label is honest and correctly owned.

### FINDING 4 (contested values printed as settled): FIXED

Both clauses are cut, not papered over. Line 332, section 5 now reads: "It was turned back from Vancouver after two months and anchored at Calcutta in September 1914, and when the passengers refused the Punjab-bound train the clash at Budge Budge killed between 20 and 22 persons, 22 on the source read here." Every clause maps to N-063 (HIGH: turned back from Vancouver after two months, September 1914 anchoring, 22 deaths). "Privation" and "influenced by the British government" have zero hits in the file. Line 288, section 3 now reads: "The motive the source gives is the weakening of the nerve centre of nationalist activity." N-022 carries exactly the motive; "administrative size" has zero hits.

### FINDING 5 (statements stronger than their rows): FIXED

All five verified against the rows:

- Line 623, section 10: "Kalpana Dutt, given a life sentence" and "Bina Das, who fired at the governor at a convocation in February 1932". N-130 carries the life sentence, the firing, the office, the occasion and the month; "point blank" and "arrested and tried" have zero hits.
- Same line, the extra catch: "Santi Ghosh and Suniti Choudhury, schoolgirls of Comilla, who shot the district magistrate in December 1931." N-130 says shooting, not death. Correct, and the four names, the months and the no-day rule survive intact.
- Line 556, section 7: "journals such as Atmasakti, Sarathi and Bijoli". N-090 lists the journals and nothing about what they printed; "extolling" has zero hits.
- Line 599, section 9: "On class, Bhagat Singh's stated position was closer to agreement with the others than on method, and it is the only class position this section can show from the record." One man's position is no longer the group's agreement; N-116 and N-117 are his statements.
- Also checked though not in this block: section 2 now reads "The act is the argument: the deed itself is the propaganda", which is N-018's label at row strength.

### FINDING 6 (barred-category disclosure): FIXED

Line 641, section 11 now reads: "The police account and the memoir tradition do not agree about what happened there, and where they differ this chapter adopts no reading and sets no value." The disclosure that the accounts differ survives; none of MP-AL-07's barred categories is named in any grammatical role. Word scans confirm zero hits for "how many fell", "who was present", "last minutes", "casualt", "temple", "last bullet", "duration". The core sentence above it keeps only the M-008 consensus core (date, place, confrontation, lone gunfight, refusal to be captured), which the row licenses.

### FINDING 7 (M-012 confidence, LEAD clause): FIXED

Line 644: "The organisation was rebuilt at Allahabad after the Kakori arrests, on standard histories and at a provisional level of certainty, and this chapter says that much and no more, with no meeting name given and no page locator claimed." Basis and standing sit in one sentence without a grade word, which satisfies MP-AL-06 in reader language; M-012 is LEAD-MED and says the claim must print without any page claim, which it now does.
Table H21.6, line 650: "Firm, resting on the structure of the jurisdictions rather than on a single page" and "The correction is given; no contact network is claimed." The LEAD status is gone. The contact network survives only as a bare negative, which is precisely the form the reviewer's own replacement prescribed ("a contact network is not claimed here"), so this is inside the instruction, not a leak.

### FINDING 8 (allow-list codes in reader copy): FIXED

Table H21.6 carries zero MP-AL and zero BAR strings. The fourth column heading is now "What this chapter does with it" (line 648) and the cells read "The correction is given; no contact network is claimed", "The convention and the gap are given together, and no bare day is given", "The core is given; the disputed details are not", "Cited only; not re-taught here", "Cited only; no numbers repeated here", "Cited only". The table now reads as a table about Madhya Pradesh evidence. Bonus verified: the labels of Tables H21.6 and H21.7 are now real `<caption>` elements (the file has nine `<caption>` tags and zero `<p>` table labels), and zero "(register T-0x)" strings remain in any caption.

### FINDING 9 (three self-contradictions): FIXED

1. Singapore, Table H21.7 line 685: the give cell now reads "Those two figures, attributed to the single source read here, section 5, and no cell value", and the reading cell names "37 executed and 41 transported for life, a single source". Section 5 (line 339) prints exactly those figures attributed to the single source, so the table now describes the section it governs. The trailing "no cell value" survives from the old cell and is at best ambiguous (it is true of section 5's own Table H21.3 row, which prints no numbers); it is a wording wart, not a restored contradiction.
2. Exclusivity, line 673: "The table below gathers this chapter's contested values, each with both readings and both attributions, so that the reader sees which reading is given and why." The false "only surface" claim has zero hits.
3. Dacoity placement: section 7, line 563: "The extended analysis of the peasantry belongs to H22; here the Punjab political dacoities of 1915 are named as evidence of social content and are not analysed as agrarian history." Section 12, line 694 states the same allocation, and both match N-149 verbatim. The two sections no longer contradict each other.

### FINDING 10 (banner promises an aftermath): PARTLY_FIXED

The chapter side is done. Line 690 adds the scope sentence: "This chapter runs from the 1879 Ramosi attempt, taught as the precedent for what came after, to Surya Sen's hanging in January 1934; the 1897 to 1934 span in its title is the movement's own range, and nothing after the 1930s organisations and trials is narrated here", which N-129 supports; line 694 adds "H24 owns partition, independence and integration, which begin after this record ends, so the forward line is drawn at 1934"; and line 694's hand-off sentence is corrected to "The four hand-offs are gathered here, though each is also flagged in the section where it arises, and one more points forward beyond them."
The banner itself is untouched in the artifact: line 56 still prints "Aftermath to 1947 in named rows". The repair log's account is honest about this (a hardcoded builder string), but the reviewer's instruction was to delete or support the phrase, and in the built page it is neither. The chapter now contradicts its own banner two sentences from the bottom of section 12, which makes the false claim more visible than before, not less. This is one-line builder fix; it must be done before ship.

### FINDING 11 (section 5 has its argument back): FIXED

Line 344, the new closing paragraph: "Read as an organisational form, the party of migrant soldiers bought reach that no secret circle inside India could buy: a weekly paper printed at San Francisco and read in branches along the United States coast and in the Far East, a programme aimed partly at Indian troops serving abroad, and a doctrine that needed no treasury in India, since the achievement of Ghadr lay in ideology. What it cost was the one thing reach cannot buy back, which is secrecy. The leadership was scattered and deportable, preparation was underestimated at every level, and the rising depended on a war fought by others on their own timetable, so the plan was given away by treachery before the date fixed for it. The formation with the widest following in this chapter therefore lost its plan before the plan became an event." This is buy, cost and close in section 1's vocabulary, and every clause sits at or below its row: N-067, N-068, N-071, N-072 (the ideology and secular-approach sentences), N-081 (deportable dispersed membership, underestimated preparation), N-077 (treachery), N-075 (plan kept from becoming an occurrence). The deferral sentence is gone; the section now hands over with a fact ("a statute, in March 1915, which is the next section's subject").
The five-name list is gone: line 334 reads "Work preceded the paper: a Swadesh Sevak Home at Vancouver and a United India House in Seattle were carrying on the work before it, and the Ghadr was established in 1913", and the roster that follows names four moving spirits, all of whom do work later in the section; N-069 and N-070 carry both sentences. The disputed refusal to say "no shot was fired in India" checks out: N-075 carries the corruption and the plan, N-077 carries the treachery, and no row carries an absence of firing. The refusal is correct.
One blemish: the betrayal is now told twice, "The plan was foiled at the last moment by treachery" at line 341 and again inside the closing paragraph at line 344, within three paragraphs. It reads as emphasis, barely, but the first instance could take a small cut.

### FINDING 12 (marker-stripping punctuation): FIXED

Text-node scan of the built HTML, SVG text and table cells included: zero occurrences of a space before a comma, full stop, semicolon or colon. All seven reviewer sites verified clean, including the one the log handed to the figure worker: line 522 reads "<td><strong>Exit</strong>, the solid arrow leaving the cycle</td>", no stray space. (An earlier extraction that padded tags with spaces produced a false "Exit ," hit; the raw markup confirms it is an artifact of extraction, not of the build.)

## 3. The systemic test: does any sentence exist only to describe the chapter's method?

The R2 charge was one sentence in five. The rebuilt page carries three genuine survivors and a fringe:

1. Section 9, line 597: "The argument was never won, and the survival of the practice is the evidence: the record runs from Bismil's appeal and Bhagat Singh's statement through Vohra's defence of the bomb to assassinations such as the one in Lahore in December 1928, and the point is the section's finding rather than a claim that either source argues twice." The repair log (finding 2, item 10) states this sentence was cut to the underlying claim. The final clause survived the cut in new dress, and it is still the chapter defending its own procedure to the student. Delete "and the point is the section's finding rather than a claim that either source argues twice" and the paragraph is clean.
2. Section 12, line 691: "Nine defects in the copies used for this chapter are recorded, and each is a defect of the copy read rather than a fault in the printed book, which is the only honest way to label a page that could not be read cleanly." Section 12 is titled as a method section and may carry method, but "are recorded" is ledger voice for "the copies used here have nine places where a page could not be read".
3. Table H21.7, line 679: "December 1928 wherever a table or a sentence needs a value, section 8, and the day named once in prose." A cell about the chapter's own printing logistics.
Fringe, acceptable as scholarly voice rather than apparatus: "This chapter therefore works at month level throughout" (section 10), "This section's whole contribution is one correction, one anchor, one death frame and one boundary" (section 11), and the fifty-one "this chapter" self-references, most of which do honest attribution work ("this chapter's reading", "the source's own phrase") that a printed historiographical book routinely carries.

## 4. Damage introduced by the repair

- Minor: Table H21.3's last row, line 356, now ends "Sachin Sanyal transported for life; and a completely secular ideology that survived the defeat" under a row headed "Sentences on the conspiracy". The semicolon splice was the reviewer's punctuation site 5 and the fix removed the space but left an ideologically off-key fourth item in a sentencing cell. The clause is rowed (N-072) but belongs in the section prose, which already carries it.
- Minor: the surviving "and no cell value" in the Singapore cell (finding 9 above).
- Minor: the treachery repetition in section 5 (finding 11 above).
- None otherwise. No fact disappeared beyond the deliberate unrowed cuts (privation, British-government influence, administrative size, the journals' contents, Kalpana Dutt's trial, Bina Das's range, the Comilla death, the five names), each of which the ledger confirms is absent from its row, so the cuts are the correct direction of repair. No dangling references: every "which", "it" and "the paper" introduced by the rewrites resolves locally; all nine tables are well formed with real captions; both figures, both twins and the counter-lock strip are intact; 12 h2, 52 h3, zero scripts, content complete without JavaScript.

## 5. Out-of-scope carryovers (reviewer items 13 to 23, not claimed by findings 2 to 12)

Recorded for completeness, not counted against the repair: the Majumdar clause at section 2 still prints though N-012 does not carry it (item 13); the Kakori day basis still reads "two independent printings" in section 7 against "two independent editions of that print" in Table H21.7 (item 15, D3); section 2's heading still says "1879 to 1905" while the section teaches the 1909 Nasik killing (item 17); section heading count is still 52 h3 (item 17 second half). None of these was claimed as fixed, so none is disputed here.

## 6. Verdict

Book or audit report: the prose is now a book. Sections 1 to 11 read as a historiographical chapter with an unusually visible but legitimate scholarly voice; the argument of section 1 is carried through section 5 and answered by section 6; the false attributions, the settled-as-contested values, the barred categories and all three self-contradictions are genuinely resolved, checked against rows and not against the log. What still reads as an audit report is the page furniture the builder adds and the repair could not reach: the meta strip, the footer, the twelve section-id chips and the "(staging)" title suffix. The chapter is one builder commit away from shipping.

Three worst remaining sentences:

1. Footer, line 698: "Staged chapter for review. Sources, locators and confidence flags are held in the claim ledger, not in reader copy. Coverage lines and unverified leads are recorded in the gap register."
2. Meta strip, line 56: "Staging build, Stream B (Legion) | Movement boundary 1897 to 1934 | Aftermath to 1947 in named rows | Print safe, no scripts". The aftermath span is false against the artifact and now contradicted by the chapter's own scope sentence.
3. Section 9, line 597, closing clause: "and the point is the section's finding rather than a claim that either source argues twice."

Status counts, findings 2 to 12: FIXED 9 (findings 3, 4, 5, 6, 7, 8, 9, 11, 12). PARTLY_FIXED 2 (finding 2, machinery out of the prose but still on the built page in footer and meta strip; finding 10, scope corrected in prose but the false banner still prints). NOT_FIXED 0. DISPUTED_ACCEPTABLY 2 claims checked and upheld (the refusal to attribute the British-government clause rather than invent an attribution, finding 4; the refusal to print "no shot was fired in India", finding 11 item 3; both verified against N-063 and N-075/N-077).

Gate for R6: delete the "Aftermath to 1947 in named rows", "Staging build" and "Print safe" spans and the footer, or rewrite them as a colophon in book language; cut the section 9 clause; fix the Singapore cell tail. Nothing else blocks acceptance.

End of H21-REPAIR-VERIFY-R5. Zero em-dash and en-dash characters in this document.

# Polity Forensic Fact and Gap Audit 01

**Audit date:** 7 November 2026  
**Auditor scope:** repository-visible Polity HTML, prioritising `polity/book/src/` and checking relevant assembled pages under `polity/book/`.  
**Status:** targeted forensic audit, not certification of a 42-chapter book.

## Executive finding

The repository does not contain a verifiable 42-chapter source set. `polity/book/src/` contains 24 HTML files, while the book root contains 25 HTML files, including assembled or navigation files. These are not 49 independent chapters. The source directory covers historical chapters 01a through chapter 19 with gaps and lettered divisions; it does not provide a complete 42-chapter sequence. The visible book root has some chapters absent from `src/`, but its inventory is also not a 42-chapter set. This audit therefore reports exact findings in files inspected and explicit coverage gaps. It does not certify uninspected or absent chapters, nor treat a built `read.html` as a distinct chapter.

The highest-priority confirmed update is the treatment of the Governor's assent to state Bills. The April 2025 Tamil Nadu Governor judgment was followed by the Supreme Court's unanimous advisory opinion in Special Reference No. 1 of 2025 on 20 November 2025. The book's current text still states that the April judgment's deemed assent and judicially fixed deadlines create the controlling rule. That is materially misleading after the reference opinion. The primary source is the Supreme Court opinion, 2025 INSC 1333, at [official PDF](https://api.sci.gov.in/supremecourt/2025/39157/39157_2025_1_1501_66169_Judgement_20-Nov-2025.pdf).

Several sections make source-sensitive claims about recent cases, MP institutions, Finance Commission awards, and current affairs, but the source markers do not consistently let a reader trace each proposition to a primary document. Some prose that sounds exam-oriented is not automatically fluff: much of it contains a specific distinction or state example. The report flags unsupported generalisations and dated claims rather than recommending indiscriminate conversion to a repetitive four-part template.

## Coverage method and limits

1. Enumerated source HTML under `polity/book/src/`, then checked the corresponding `polity/book/` page where available. File paths in the ledger refer to the source copy unless explicitly stated.
2. Used line-numbered inspection of the constitutional history, amendments/basic structure, equality, State Executive, State Legislature, Supreme Court, High Courts, emergency, and Centre-State Relations material. Also searched for selected MP-specific institutions and current-affairs terms.
3. Checked selected recent case status against Supreme Court primary material, especially the November 2025 Article 143 opinion. The audit is not a complete verification of every statutory section, every historical claim, or every cited judgment in every file.
4. A chapter absent from `src/` is an inventory gap, not evidence that its topic is absent from every generated or legacy artifact. Conversely, an assembled page or duplicate is not counted as independent source coverage.
5. The repository's `‡` markers identify externally sourced or qualified claims in some chapters, but a marker alone is not a reader-usable citation. Pair factual claims with the primary document, case citation, pinpoint paragraph/article/section, and relevant date.

## Finding ledger

| ID | Exact locator | Finding and status | Implementor action |
|---|---|---|---|
| F01 | `polity/book/src/14-state-executive.html:112-131` | **Confirmed material update required.** The account of *State of Tamil Nadu v Governor of Tamil Nadu* (decision dated 8 April 2025) says ten Bills were deemed assented to and treats the prescribed timelines as a judicially enforceable route. The later five-judge advisory opinion rejects judicially prescribed timelines and deemed assent under Article 142. The opinion also says a Governor cannot withhold a Bill simpliciter or sit on it indefinitely, and permits limited judicial intervention for prolonged, unexplained inaction. Do not describe the opinion as simply reversing every aspect of the Tamil Nadu judgment: distinguish the case judgment from the answers to the Article 143 reference. | Replace/update the 2025 account using patch P1. Cite *In re: Assent, Withholding or Reservation of Bills by the Governor and the President of India*, Special Reference No. 1 of 2025, 2025 INSC 1333, 20 November 2025, especially conclusions at paragraph 165. Add a dated note and do not state that the reference retrospectively vacated the April decree unless a primary order expressly says so. |
| F02 | `polity/book/src/15-state-legislature.html:362-370` | **Confirmed stale and overbroad.** The passage says the April 2025 decision gives Bills a "judicially enforceable route to assent" and that inaction has been narrowed "to nothing". This collapses a disputed, case-specific order into a general current rule and omits the November 2025 opinion. | Replace the sentences on lines 365-369 with the narrower post-reference position in P1. Keep the April judgment as a dated case and distinguish its specific disposition from general constitutional law. |
| F03 | `polity/book/src/16-supreme-court.html:325-345, 365-370` | **Partly verified, high temporal risk.** The chapter's current-affairs window includes the Article 143 reference as pending and tells readers to read its answer later, although the opinion was delivered on 20 November 2025. The chapter also states multiple 2026 events and the CJI timeline as fact. This pass did not independently validate each 2026 event against its primary record. | Close the completed Article 143 item and add the holding with P1. For every 2026 event in lines 338-345, add an official judgment/order or official Court notice with case number/date and pinpoint. Remove or label any item that cannot be substantiated from primary material. Update line 369's instruction. |
| F04 | `polity/book/src/10-amendment-basic-structure.html:76-116` | **Substantive case-summary verification required.** This section gives the sequence from *Shankari Prasad* and *Sajjan Singh* through *Golaknath*, the 24th Amendment, *Kesavananda Bharati*, *Indira Nehru Gandhi*, *Minerva Mills*, and *I.R. Coelho*. Several ratios, bench compositions, and the scope of holdings are compressed. The headline arithmetic for *Golaknath* (11 judges, 6:5) and *Kesavananda* (13 judges, 7:6) should be checked directly against the judgments. This audit did not certify every proposition in this sequence. | Add precise case citations and identify the exact holding, vote, and constitutional provision for each case. Do not infer that every opinion in a split judgment adopted the same reasoning. Keep the basic-structure formulation attributable to the relevant opinions and later authoritative summaries. |
| F05 | `polity/book/src/01b-crown-rule.html:599-625` | **MP-specific gap, not a proved falsehood.** The text identifies MP as a Fifth Schedule state and says the State amended its panchayat law to comply with PESA, but gives no title/date or rule-level account of the Madhya Pradesh PESA rules, Gram Sabha powers, or implementation caveats. The broad statement that all ten Fifth Schedule states amended panchayat laws also needs a date and a documentary basis. | Add an MP subsection identifying the current state enactment and rules by official title, notification date and relevant rule numbers. Separate the central PESA Act's requirements from MP's implementation choices, and verify each against the state Gazette and the official Panchayat/Rural Development department. Avoid claiming uniform or complete implementation merely because an amendment exists. |
| F06 | `polity/book/src/17-high-courts.html:260-268` | **Primary-source citation gap.** The Nagpur establishment, transfer to Jabalpur, temporary benches and 1968 permanence are precise statutory/notification claims. They are marked with `‡`, but the visible paragraph does not identify the Letters Patent, reorganisation provision, or notification. | Attach the 1936 Letters Patent, the relevant provision of the States Reorganisation Act 1956, and the 28 November 1968 presidential notification, each with pinpoint. Recheck whether "temporary benches" and "made permanent" accurately describe the instrument's terminology. |
| F07 | `polity/book/src/16-supreme-court.html:297-320` | **Unverified high-risk factual narrative.** Bhopal gas compensation amounts and dates, the scope of Supreme Court monitoring of the MP recruitment scandal, and the 19 March 2020 floor-test order are specific claims. The first two especially need the exact case/order rather than an unsourced summary. The phrase "clearest case of judicial activism" is editorial judgement, not a neutral fact. | Cite the 1989 settlement, 2010 curative judgment and orders; identify the recruitment matter by case number, orders and exact monitoring period; cite the floor-test order and date. Replace the superlative with a neutral description or explicitly attribute it as an editorial characterisation. Do not imply a final trial result if proceedings remain pending. |
| F08 | `polity/book/src/19-centre-state-relations.html:366-373` | **Terminology and attribution.** Article 280 establishes a Finance Commission; describing it categorically as "quasi judicial" is not the constitutional text and may mislead about its function. Article 281 assigns the reporting/laying duty to the President. The current wording compresses the constitutional actor into "the government lays them". | Prefer "constitutional body" unless a cited authority supports the quasi-judicial label in this context. State the Article 281 duty precisely: the President causes each recommendation, with an explanatory memorandum as to action taken, to be laid before each House of Parliament. Distinguish recommendation from binding law. |
| F09 | `polity/book/src/19-centre-state-relations.html:403-410, 631-640, 718-719` | **Current data requires source-by-source verification.** Claims include the 16th Finance Commission's 2026-31 horizontal formula, MP's 7.35 per cent share, grants, 2026-27 Union Budget figures and the 56th GST Council rate/cess changes. The lines carry only a general external-source marker. These fast-changing numbers must be tied to the report, award table, Explanatory Memorandum, Budget document, Council recommendation and effective notification as applicable. | Cite the official 16th Finance Commission report and state-wise table, Union Budget 2026-27 documents, and the relevant GST Council release plus Central Tax notifications. Mark report recommendations separately from enacted or notified changes. Preserve the base period and effective dates beside every percentage or amount. |
| F10 | `polity/book/src/08b-equality-and-freedom.html:312-323` | **Overstatement and interpretive framing.** *State of Punjab v Davinder Singh* permits sub-classification subject to constitutional constraints; the sentence that a state may decide one group is "more backward" and give it a share can sound like unreviewable discretion. Lines 320-323 generalise the Court's approach to Articles 21 and 14 as a settled directional thesis. | State the holding with the judgment's safeguards, evidentiary requirement and reviewability. Label the broad comparison as editorial analysis, or remove it from a factual case summary. Cite the seven-judge judgment, case title and date. |
| F11 | `polity/book/src/10-amendment-basic-structure.html:196-224` | **Mostly correct, needs precision and date discipline.** The 106th Amendment provision is linked to a future census and delimitation, but the implementation condition should track the constitutional text exactly. "The delay is the live institutional question" is unsourced commentary. The passage should state the 105th Amendment's restoration of state power in the context of *Jaishri Laxmanrao Patil* and the amended constitutional text. | Quote or closely paraphrase Articles 334A and 342A as amended, including which census and delimitation trigger is prescribed. Add the official Act and judgment citations. Remove the unexplained "delay" inference or identify it as editorial comment. |
| F12 | `polity/book/src/19-centre-state-relations.html:631-640` | **Editorial claim requiring qualification.** "The Inter-State Council has still not met at the frequency the Sarkaria and Punchhi Commissions recommended" needs a defined observation period, meeting count and exact recommendation. "The Punchhi report is still before the states for comment" is time-sensitive and source-dependent. | Give the report chapter/paragraph and a dated official meeting chronology, or remove these claims. Do not leave "still" or "today" unanchored in a printed/static edition. |
| F13 | `polity/book/src/12-union-executive.html:149` and `polity/book/src/16-supreme-court.html:327-345` | **Major topic coverage gap in available source set.** Search found no substantive source chapter for the Election Commission and the 2023 Chief Election Commissioner and Other Election Commissioners Act, nor a proper source chapter for constitutional commissions/elections in the current 24-file `src/` inventory. A passing list of office-holders is not a treatment of appointment safeguards or the post-*Anoop Baranwal* legal framework. | Locate the intended elections/constitutional bodies chapters before claiming topic coverage. If they are absent, add them as separate source chapters in the project plan. Address the 2023 Act, its commencement, appointment committee, *Anoop Baranwal* judgment and subsequent challenges using current primary sources. Do not treat `polity/book/16-supreme-court.html` as a substitute. |
| F14 | `polity/book/src/` inventory; `polity/book/` root inventory | **Confirmed scope gap.** Twenty-four source HTML files and twenty-five root HTML files do not substantiate a 42-chapter audit. The source files include discontinuous numbering and do not comprise the claimed full sequence. | Publish a manifest mapping all intended 42 chapter IDs to canonical source paths, assembled paths and status: present, missing, duplicate, or not in scope. Audit remaining files only after that manifest exists. |
| F15 | `polity/book/src/12-union-executive.html:347`, `13-union-legislature.html:197`, `14-state-executive.html:242`, `16-supreme-court.html:318-320`, `17-high-courts.html:303-305`, `18-emergency.html:303-305` | **Generic exam-coaching formula, weakly evidenced.** Repeated constructions such as "What the exam asks" followed by a blanket statement about what MPPSC papers ask are pedagogical assertions, not constitutional facts. Their validity depends on identifiable past papers. Other phrases such as "all are answered in this chapter" provide no new constitutional information. | Retain only where the relevant MPPSC paper/year/question is cited or where the passage gives a genuinely useful question-specific distinction. Otherwise replace the blanket exam claim with the underlying fact, or delete the self-referential sentence. Do not classify substantive case examples or explanatory contrasts as fluff merely because they use accessible prose. |
| F16 | `polity/book/src/01a-historical-background.html:192` and `:802`; `polity/book/src/03a-the-assembly.html:115`; `polity/book/src/03c-the-legacy.html:134` | **Potentially useful self-reference, not automatically fluff.** Phrases like "every number in this chapter has a source" and a discussion of the 208/211 member-count discrepancy make explicit source/uncertainty claims. They should be checked against actual citations and kept only if they accurately disclose evidence limits. | Cross-check every count against Constituent Assembly Debates and the official Assembly record. Cite the record and explain the counting convention. Remove blanket assurance language if even one statistic lacks a traceable source. |
| F17 | `polity/book/src/10-amendment-basic-structure.html:200-204` | **Legal proposition needs a pinpoint authority.** The broad claim that a State lacks standing to challenge an amendment unless its own powers are affected is not supported in the paragraph by a named holding and may collapse standing, federalism/basic-structure review and the facts of specific cases. | Identify the precise decision and distinguish a State's standing from the merits of a federalism challenge. Avoid a categorical rule unless it is directly supported by the cited judgment. |

## Generic or fluffy prose review

No evidence in the targeted scan justifies deleting whole chapters as generic coaching material. The files inspected contain substantial constitutional text, case discussion and MP applications. The defensible cleanup list is narrower:

1. Remove or source the recurring blanket claims about what "MPPSC papers ask" at the F15 locators. These statements imply analysis of past papers but do not name a paper or question.
2. Remove self-referential closure such as "All ... are answered in this chapter" when it merely advertises the chapter. Keep a cross-reference only when it directs a reader to a precise section.
3. Keep explicit uncertainty and source-method paragraphs only when the chapter's citations actually support the promise. In particular, the 208/211 discussion and the claim that every number is sourced are testable audit commitments, not decorative framing.
4. Mark evaluative language such as "clearest case of judicial activism" as interpretation, or replace it with a factual description. Do not erase useful narrative transitions, comparative tables, or case-based examples simply to make every subsection follow a rigid template.

This is a locator-level flag, not a claim that every repeated phrase is useless. The same wording in assembled pages may be generated from `src/`; fix the canonical source and rebuild rather than editing duplicate output alone.

## Missing fact and case inventory for the next audit pass

These are coverage tasks, not claims that every topic is absent from every legacy file.

### A. Constitutional institutions and elections

- Find or create the intended source chapter for the Election Commission of India, State Election Commissions under Articles 243K and 243ZA, and the 2023 Chief Election Commissioner and Other Election Commissioners Act. Verify appointment procedure, tenure/service conditions, removal protection, commencement, and subsequent case status against the Constitution, Gazette and Supreme Court records.
- Add source chapters or manifest entries for UPSC/MPPSC, Finance Commission, CAG, Attorney General/Advocate General, commissions for SC/ST/OBC, and statutory accountability institutions. The present search only located scattered mentions, not a complete chapter coverage map.
- For MP-specific institutional coverage, verify the current MP State Election Commission, MPPSC, Lokayukta and Lok Sewa Guarantee law from official state statutes, notifications and departmental records. No claim that MP was the first state to create any such institution should be printed without a dated primary source establishing the comparison.

### B. Madhya Pradesh governance and local government

- Add a sourced account of the MP PESA rules and actual statutory allocation of Gram Sabha, Gram Panchayat and higher-tier powers. State the gap between law on paper and verified implementation rather than assuming either full compliance or failure.
- Add state-specific material on local elections, reservation, State Finance Commission, district administration, municipal government and the State Election Commission where the intended syllabus requires it. A 50 percent reservation claim must identify the relevant local-body category, statute/rule, date, and whether the proposition concerns women, SC/ST/OBC or total reservation.
- Add MP Public Services Guarantee Act coverage by official short title, year, notified services, appeal/revision structure and current service list. Distinguish an enacted right to time-bound delivery from actual performance statistics.
- Audit MP cabinet/governor/assembly examples for current dates, including the 2020 floor test, current Governor tenure litigation and any later orders. Do not use a case pending in a lower court as a Supreme Court holding.

### C. Constitutional amendments, cases, and Assembly record

- Build a source-to-text matrix for every amendment discussed: official Act number/year, affected article/schedule, commencement, any later amendment or sunset, and the chapter locator. The current scan cannot certify all 106 amendments.
- Create a case register with case title, neutral citation, decision date, bench strength, majority/dissent, precise holding, later treatment and the book's exact sentence. Prioritise the basic-structure sequence in F04, *Davinder Singh*, *Anoop Baranwal*, *Punjab Governor*, *Tamil Nadu Governor* and the Article 143 reference.
- Audit Constituent Assembly numbers and quotations against the official Debates, recording volume/date/page and whether a figure is a membership total, attendance, vote or later scholarly estimate. Mark contested numbers as contested, not as settled official totals.

### D. Current-law and public-finance maintenance

- Establish a dated update cutoff for all "today", "current", "still" and "to date" claims. The 16th Finance Commission and 2026-27 Budget material should cite official report tables and budget documents, not merely a chapter-level marker.
- Separate constitutional text, judicial interpretation, enacted statute, executive policy, commission recommendation, official data, estimate and editorial inference in the prose and notes.
- Add a release checklist for statutory commencement, rules and amendments. A Code receiving assent is not by itself proof that all provisions are in force or operational.

## Implementor-ready patch blocks

These blocks are safe replacement text for the identified stale wording. Preserve surrounding HTML markup and update any duplicated assembled page by rebuilding from the canonical source. Insert citations in the project's established citation syntax.

### P1. Replace the stale general rule on assent

**Targets:** `polity/book/src/14-state-executive.html:112-131`; `polity/book/src/15-state-legislature.html:365-369`; `polity/book/src/16-supreme-court.html:334-370`.

```text
In State of Tamil Nadu v Governor of Tamil Nadu (8 April 2025), the Supreme Court addressed the particular Bills before it, prescribed timelines and treated ten Bills as assented to. On 20 November 2025, a five-judge Bench answered the Presidential Reference in In re: Assent, Withholding or Reservation of Bills by the Governor and the President of India, 2025 INSC 1333. The opinion held that courts cannot prescribe a fixed timeline for the Governor or President under Articles 200 and 201, or substitute assent through deemed assent under Article 142. It also held that the Governor has no option to withhold a Bill simpliciter or frustrate the legislative process indefinitely. Prolonged, unexplained inaction may attract limited judicial scrutiny, including a direction to decide within a reasonable period, without the court deciding the Bill's merits. State the April judgment and the November opinion separately; do not present the April timelines or deemed assent as a general rule for all Bills.
```

**Required note:** cite Special Reference No. 1 of 2025, 2025 INSC 1333, 20 November 2025, paragraph 165 and relevant preceding paragraphs. Cite the April 2025 Tamil Nadu judgment separately and explain that the later opinion is an advisory opinion, not an assumed blanket order vacating the case-specific decree.

### P2. Replace unsubstantiated MPPSC blanket claims

**Targets:** `polity/book/src/12-union-executive.html:347`; `13-union-legislature.html:197`; `14-state-executive.html:242`; `16-supreme-court.html:318-320`; `17-high-courts.html:303-305`; `18-emergency.html:303-305`.

```text
Exam connection: [state the specific constitutional distinction or article tested]. In the MPPSC [year, examination and paper], question [number] tested [short description]. The answer turns on [one-sentence rule], not on [common confusion].
```

If the past-paper locator is unavailable, delete the sentence asserting what MPPSC papers "ask" and retain only the constitutional distinction.

### P3. Add a source-safe MP PESA paragraph

**Target:** `polity/book/src/01b-crown-rule.html:621-625`.

```text
Madhya Pradesh is a Fifth Schedule state, and the central PESA Act, 1996 extends Part IX to Scheduled Areas subject to its statutory modifications. For Madhya Pradesh, identify the state amendment and the applicable PESA rules by their official titles, Gazette dates and rule numbers. Describe Gram Sabha powers from the enacted text, and distinguish those legal powers from implementation outcomes. Do not infer full compliance from the existence of an amendment or rules.
```

Do not publish the bracketed instruction as final chapter prose. The Implementor must fill in the verified state Act/rules and pinpoint provisions from the official MP Gazette before release.

### P4. Correct Finance Commission constitutional description

**Target:** `polity/book/src/19-centre-state-relations.html:366-373`.

```text
Article 280 provides for a Finance Commission constituted by the President every fifth year or earlier. It consists of a chairman and four other members, with qualifications prescribed by Parliament. Its recommendations cover the distribution of the net proceeds of divisible taxes between the Union and the States and among the States, grants-in-aid under Article 275, measures to augment State Consolidated Funds for Panchayats and Municipalities, and any other matter referred by the President in the interests of sound finance. Under Article 281, the President causes the recommendations, together with an explanatory memorandum as to action taken, to be laid before each House of Parliament. The recommendations are not themselves binding law.
```

### P5. Constrain the *Davinder Singh* summary

**Target:** `polity/book/src/08b-equality-and-freedom.html:312-323`.

```text
In State of Punjab v Davinder Singh (1 August 2024), a seven-judge Bench, by six votes to one, held that Scheduled Castes are not a homogeneous class for every reservation purpose and that States may sub-classify Scheduled Castes for reservation, subject to constitutional limits and a demonstrable evidentiary basis. The decision does not create an unreviewable power to allocate shares. Any State measure must be tested against the judgment's requirements and ordinary constitutional review. [Add neutral citation and pinpoint paragraphs for the holding and safeguards.]
```

Treat the final bracketed citation instruction as an editing note, not publication text. Verify the exact scope and safeguards against the judgment before replacing the existing prose.

## Verification sources consulted and source priorities

### Primary sources used for this report

- Constitution of India, official India Code PDF: <https://www.indiacode.nic.in/bitstream/123456789/19150/1/constitution_of_india.pdf>.
- Supreme Court, *In re: Assent, Withholding or Reservation of Bills by the Governor and the President of India*, Special Reference No. 1 of 2025, 2025 INSC 1333, 20 November 2025: <https://api.sci.gov.in/supremecourt/2025/39157/39157_2025_1_1501_66169_Judgement_20-Nov-2025.pdf>.
- Supreme Court, *State of Punjab v Davinder Singh*, 2024 INSC 562, 1 August 2024: use the official Supreme Court judgment and pinpoint paragraphs in the final chapter note.
- Madhya Pradesh official PESA document index, Dhar District: <https://dhar.nic.in/en/document-category/pesa-act/>. This is an official index, not a substitute for the Gazette text of the State rules.
- MP Public Services Guarantee portal: <https://mpedistrict.gov.in/MPL/Adhiniyam.aspx>. Confirm current law against the Gazette before quoting sections or service counts.
- MP High Court official portal: <https://portal.mphc.gov.in/>.
- Madhya Pradesh Vidhan Sabha: <https://mpvidhansabha.nic.in/>.

### Source hierarchy for completion

1. Constitution and amendments as published by India Code or the Gazette of India.
2. Full Supreme Court judgments/orders and official cause lists or notifications, with neutral citation, date and paragraph/page pinpoint.
3. Madhya Pradesh Gazette, Acts, rules, departmental orders, budget documents and Assembly records.
4. Official Finance Commission reports, Union Budget documents and GST Council releases/notifications.
5. Secondary commentary only to locate issues or explain disagreement, never as the sole authority for a legal holding or official statistic.

## Audit completion gate

This report is ready for an Implementor to make the narrowly scoped corrections in P1 and to plan the additional verification. It is **not** a sign-off that all 42 chapters, every amendment, every statute, every case, or every Constituent Assembly reference has been audited. Before a final comprehensive audit is claimed, the Project Lead should provide a 42-row chapter manifest and the Implementor should reconcile each row to a canonical source file and assembled output.

### ACTIONABLE HANDOFF NOTES FOR AUDITOR 2 & PROJECT LEAD

1. **Project Lead:** produce the 42-chapter manifest, identifying canonical source, assembled output, duplicate/legacy status and missing files. Until that exists, label this work a targeted audit of available material.
2. **Implementor:** apply P1 first to the three listed source files, preserve the April 2025 case as historical context, and update generated HTML through the normal build path.
3. **Auditor 2:** obtain the official MP Gazette text for PESA rules and public service guarantee law, plus exact Supreme Court primary records for Bhopal gas compensation, Vyapam/recruitment monitoring, the 2020 floor test and each 2026 Supreme Court item in chapter 16.
4. **Auditor 2:** build a case-and-amendment ledger for `10-amendment-basic-structure.html`, `08b-equality-and-freedom.html`, `14-state-executive.html`, `15-state-legislature.html` and `16-supreme-court.html`, including bench/vote, holding, later treatment and pinpoint citation.
5. **Quality gate:** check all changed source and generated files for stale "today/still" language, citation completeness, accurate legal status, and zero em dash or en dash characters. Do not broaden the 4-phase pattern where a precise fact, case distinction or evidence caveat already does the job.

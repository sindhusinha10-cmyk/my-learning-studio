# Polity forensic fact and gap report 01

**Status: PARTIAL, NOT A 42 CHAPTER CERTIFICATION.**

Audit baseline: `9d2bb90` on `arena/861081c9-mp`. Inspection date: 2026-10-25. Line numbers below refer to that exact tree. Auditor: independent preliminary research return for Implementor 1 and Auditor 1. No production HTML was edited.

## 1. Scope and evidence limits

The tree has 23 topical HTML files directly under `polity/book/`, plus `index.html` and `read.html`. It also has 23 HTML files under `polity/book/src/`. The index links to `03-preamble.html` and `04-mains-answer.html`, neither of which exists at the referenced path. These counts are file counts, not a claim about the number of conceptual chapters or their completeness. A 42 chapter identity and file map has not been established. The reviewed root files are not byte-identical to their `src` counterparts. Determine the actual source and generated reader pipeline before applying patches. Do not overwrite either tree or hand-edit a generated aggregate without tracing its builder.

This is a targeted line-level first-failure review, not a claim that every claim, amendment, case, CAD attribution, schedule or line has been checked. The remaining chapters and claims are **unreviewed**. Individual facts described as verified below do not constitute chapter acceptance. CAD speaker, date and volume checks have not yet been performed. All case ratios, benches, subsequent treatment and the effect of any recent litigation must be verified from opened judgments, not inferred from this report.

Primary sources actually opened:

- S1: Ministry of Law and Justice, [Constitution of India as on 1 May 2026](https://www.legislative.gov.in/static/uploads/2025/07/88cca69e868e50b217f855be2fb8bdba.pdf), preface and contents opened. This is a consolidated text, not a substitute for judicial interpretation.
- S2: [Constitution (106th Amendment) Act, 2023](https://www.legislative.gov.in/static/uploads/2025/08/415c4ac11019eeed37d4e87e4e8a6831.pdf), sections 2 to 6, including Articles 330A, 332A and 334A.
- S3: Supreme Court, [Anuradha Bhasin v Union of India, 10 January 2020](https://api.sci.gov.in/supremecourt/2019/28817/28817_2019_2_1501_19350_Judgement_10-Jan-2020.pdf), paragraphs 25 to 28.
- S4: Ministry of Tribal Affairs, [PESA Act, 1996](https://tribal.nic.in/actRules/PESA.pdf), sections 2 to 4.
- S5: MP High Court, [museum background](https://mphc.gov.in/museum/background), principal seat and bench headings. Its historical dates elsewhere should not be adopted without reconciling the underlying orders.
- S6: Supreme Court, [Union of India v Parashotam Dass, 21 March 2023](https://api.sci.gov.in/supremecourt/2014/17311/17311_2014_2_1501_42904_Judgement_21-Mar-2023.pdf), paragraph 5 quoting L. Chandra Kumar paragraph 62 on Kesavananda. This is a later judicial summary, not an opened full original Kesavananda judgment.
- S7: Supreme Court, [Haji Abdul Gani Khan v Union of India, 13 February 2023](https://api.sci.gov.in/supremecourt/2022/9598/9598_2022_16_1501_41932_Judgement_13-Feb-2023.pdf), paragraphs 18 to 20. See the specific caution in F04.

The India Code PDF of the 2023 Election Commissioners Act did not open in this research session. The full 11 December 2023 Article 370 judgment conclusion was not opened because the PDF reader truncates long documents. Do not replace either with an unexamined search snippet. The MP PESA 2022 rules, MP Lokayukta Act, and MP State Election Commission establishment claim also remain to be opened and version-checked.

## 2. Line-level fact and legal ledger

| ID | Exact baseline location | Finding | Status and action |
| --- | --- | --- | --- |
| F01 | `polity/book/08b-equality-and-freedom.html:517-521` | Says Anuradha Bhasin held that access to the internet is itself part of Article 19(1)(a). S3 paragraphs 26 to 28 protect speech and trade through the internet, but expressly leave the standalone access-right question undecided. | **Contradicted by opened judgment.** Use patch P1 and also correct any SVG, summary, source mirror and reader repetition. |
| F02 | `polity/book/10-amendment-basic-structure.html:540-544` | The unqualified past-tense formulation may imply that one third of existing seats are already reserved. It omits Delhi and the constitutional timing mechanism. | **Material qualification required.** S2 sections 2 to 5. Use P2, then reconcile the separately qualified current-affairs passage at lines 623 to 632. |
| F03 | `polity/book/08b-equality-and-freedom.html:729-733` | Correctly mentions census and delimitation, but predicts roughly 76 seats using an existing 230-seat assembly. Future seats and allocation are not established by this arithmetic. | **Unsupported forecast.** S2 requires delimitation and parliamentary allocation; remove prediction. Use P3. |
| F04 | `polity/book/07-union-and-territories.html:578-588, 668-670` | Attributes a general holding that a state may be converted into a union territory to the December Article 370 judgment and says it upheld the reorganisation. The scope must be checked against the judgment's actual conclusion, including its treatment of Ladakh and the question left for consideration. Separately, S7 paragraph 19(a), in the February delimitation case, stated that Parliament can convert an existing state into one or more union territories. | **Urgent jurisprudential reconciliation, not a completed holding.** Open the full December Constitution Bench conclusion and assess S7's paragraph in context. Do not assert that either judgment resolved more than its actual holding. Update all repeats, figures and answer keys. |
| F05 | `polity/book/01b-crown-rule.html:1536` | Attributes both the scheduled-area exclusion and Parliament's extension power to Article 243M(4)(b). S4 section 3 extends Part IX subject to section 4. The exact constitutional clauses must be compared in full before patching. | **Clause pinpoint review.** Article 243M(1) is the exclusion; verify exact official text and relevant exceptions, then distinguish 243M(4)(b) and PESA section 3. Check the statement that all states complied against dated state laws. |
| F06 | `polity/book/01b-crown-rule.html:5942-5944` | Calls the 1885 Telegraph Act a Company-era statute, despite the same chapter's treatment of the 1858 transfer to Crown rule. The row presents 2023 as replacement timing without distinguishing enactment from phased commencement and repeal. | **Chronological contradiction and commencement check.** Confirm 1858 transfer and each operative provision/date from opened historical and gazette records. Do not simply change the date to 2024 without the relevant commencement notifications. |
| F07 | `polity/book/10-amendment-basic-structure.html:433-438` | Describes the 1973 Kesavananda bench as thirteen judges and basic-structure majority as seven to six. S6 paragraph 5 quotes this description. | **Verified narrowly by a later Supreme Court summary.** Full case name, original judgment, distinct holdings and individual votes still require direct case audit. |
| F08 | `polity/book/17-high-courts.html:778-782` | Principal seat Jabalpur and benches Indore and Gwalior agree with S5. Claim about Bhopal litigants and district jurisdiction needs the applicable current court rules and orders. | **Seat names verified; filing jurisdiction pending.** Do not declare MP High Court absent from the volume. |
| F09 | `polity/book/17-high-courts.html:783-789` and `16-supreme-court.html:839-848` | Current strength, office holder and recent judicial developments are time-sensitive. | **Not verified.** Open current government appointment notifications, court rosters, order and judgment before publication; retain an explicit as-of date. |
| F10 | `polity/book/01b-crown-rule.html:1549-1553` | Fifth Schedule scope and Sixth Schedule councils are stated as categorical rules. | **Unreviewed, not cleared.** Open the precise Schedule paragraphs and amendments, including exceptions to numbers and procedures, before treating the table as a complete legal rule. |

## 3. Generic and attribution scrub, first-pass findings

Do not delete legally useful facts merely to remove a coaching reference. Replace the presentation, preserve and verify the mechanism, and remove specific noncanonical served references.

| Location | What to remove or replace | Action |
| --- | --- | --- |
| `polity/book/05-preamble.html:975-978` | Shelf statistics and named coaching-source comparison are production metadata, not constitutional explanation. | Remove that paragraph from served prose after preserving the evidence inventory in internal work files. Use canonical authorities and primary passages for any retained claims. |
| `polity/book/01a-historical-background.html:2026-2029` | Opening clause about coaching notes adds no legal mechanism. | Remove the opening sentence only, retain the legal claim pending a pinpoint source, and reframe as an exam trap. |
| `polity/book/01b-crown-rule.html:5037-5044` | The coaching-material attribution is not needed; subsequent legal distinctions have educational content. | Remove only the attribution and independently verify the two distinctions. |
| `polity/book/01b-crown-rule.html:1562` | The prediction of what an examiner wants and broad claim that discretion disappeared require a precise legal basis. | Replace the generic sentence with a sourced distinction between a specific colonial discretion and a specified Fifth Schedule power. Do not remove the list of relevant laws without mapping it elsewhere. |
| `polity/book/10-amendment-basic-structure.html:428-431` | Unsupported superlatives and an exam narrative obscure the legal issue. | Preserve the timeline and explain the actual amendment, judgment and review rule in a complete text twin. |

These are examples, not a full scrub. Each concept should be reviewed for trigger, mechanism, outcome and exam trap as requested, without forcing unrelated facts into a story or deleting necessary depth. A table, diagram or short exposition may carry those functions; labels alone do not prove legal completeness.

## 4. Gap and source queue

- **106th Amendment:** integrate Articles 239AA(2)(ba) to (bc), 330A, 332A and 334A, SC/ST sub-reservation, Delhi, first post-commencement census figures and subsequent delimitation, duration, rotation and transition. S2 supports these statutory details. Distinguish an enacted constitutional provision from the date on which seats are actually allocated.
- **103rd, 104th and 105th:** the volume already mentions portions of these amendments. Do not mark them globally absent. Check all clauses, years, EWS exclusions and ceilings, extension of SC/ST representation, Anglo-Indian nomination, and state lists against opened amendment Acts and the applicable judgments.
- **Local government and MP:** audit Articles 243I and 243K and the State Finance and State Election Commissions; check MP's actual rules, current personnel and institutional dates. Do not repeat the claim that MP was first in India without a primary comparative record establishing what was first and when. Open MP's 2022 PESA rules before describing their legal text or implementation.
- **MP institutions:** MP High Court seat locations are present and partly verified in F08. Verify Article 315 and MPPSC against official text and the commission, and the exact title and current provisions of the MP Lokayukta Act from the state or India Code. Presence of a name is not evidence of adequate coverage.
- **Election Commissioners Act:** obtain Act 49 of 2023, sections 4 to 8, commencement notification and subsequent orders. Compare the appointment committee and search committee without confusing the statutory scheme with an earlier judicial interim arrangement. A search-result extract is not a completed legal audit.
- **Cases and CAD:** create a separately sourced matrix for Shankari Prasad, Sajjan Singh, Golaknath, Kesavananda, Minerva Mills, Bommai, I.R. Coelho and Puttaswamy. Record case identifiers, judgment date, bench, issue-specific ratio, exact paragraphs, later treatment and links. Open original CAD volumes for each quotation and attribution. No unverified bench split or quote is approved here.
- **Official exam evidence:** only call a question an official PYQ after the paper and reliable key have been opened and identified. Otherwise label original practice. Do not invent a mark scheme.

## 5. Ready-to-apply text blocks for Implementor 1

These are proposed source-level replacements, not edits already made. Locate the corresponding canonical authoring file and regenerate derived copies according to the repository pipeline. Check exact match, adjacent prose, SVG text twins, links, legal sources and print output before applying. Do not apply to a stale or concurrently modified file.

### P1. Bhasin holding, replace the sentence at 08B lines 520 to 521

Old:
```html
<i>Anuradha Bhasin</i> (2020) held that access to the internet is part of 19(1)(a), that a shutdown
must be ordered under a law and must be proportionate, and that orders must be published.
```

New:
```html
<i>Anuradha Bhasin</i> (2020) protected speech and expression through the internet under Article 19(1)(a), and trade through it under Article 19(1)(g), subject to the applicable restrictions. The Court did not decide whether internet access is itself a fundamental right. It required applicable orders to be published and restrictions to satisfy law and proportionality.
```

Authority: S3 paragraphs 25 to 28. Check the precise publication and proportionality directions in the full judgment before retaining or expanding the final sentence.

### P2. 106th Amendment qualification, replace the end of the paragraph at chapter 10 lines 542 to 544

Old:
```html
hundred and third</b> (2019) added the economically weaker section quota. And the <b>One hundred and
sixth</b> (2023) reserved one third of the seats in the Lok Sabha and the state assemblies for
women.</p>
```

New:
```html
hundred and third</b> (2019) added the economically weaker section quota. The <b>One hundred and
sixth</b> (2023) provides for reservation of approximately one third of directly elected seats for
women in the Lok Sabha, state assemblies and the Delhi assembly. Article 334A ties its effect to
delimitation after publication of the relevant figures of the first census taken after commencement.</p>
```

Authority: S2 sections 2 to 5. Add SC/ST sub-reservation, duration and rotation nearby, with a separate accessible text twin if a figure is changed.

### P3. MP assembly forecast, replace the paragraph at 08B lines 729 to 733

Old:
```html
<p><b>MP 2 · Women in the assembly.</b> After the One hundred and sixth Amendment of 2023, one third
of the seats in the Lok Sabha and in every state assembly are to be reserved for women, to take
effect after a census and a delimitation. For an assembly of 230 seats the reservation will cover
roughly 76 seats, and the state is one of the places where the effect will be largest because its
assembly is among the bigger ones.</p>
```

New:
```html
<p><b>MP 2 · Women in the assembly.</b> The One hundred and sixth Amendment provides for
reservation of as nearly as may be one third of the directly elected seats of each state assembly
for women, including seats for women within SC and ST reserved seats. Article 334A links the
provisions taking effect to delimitation after publication of relevant figures from the first census
taken after commencement. The eventual allocation for Madhya Pradesh must follow the applicable
law and delimitation; it should not be inferred from the present assembly size.</p>
```

Authority: S2 sections 4 and 5. This is a constitutional description, not an assertion that new reserved seats have already been allocated.

## 6. Reproducible checks and handover

At `9d2bb90`, `python3 polity/audit/check_copy.py` exits 2 because the file is absent. There is no 12/12 result to report. `python3 history/work/tests/test_history_acceptance.py` exits 0 while explicitly finding zero History chapter modules; this is an empty-input notice, not acceptance. Economy narrow scanner exits 0, Economy unit tests pass 37 tests, and the English mechanical checker exits 0 for 7 pages and 16 stations. These mechanical results do not establish factual, reader, print or accessibility quality.

A scoped literal scan of root and `src` HTML finds zero U+2013 and U+2014 characters. It does not prove the entire project meets the zero-dash rule. `polity/book/read.html` contains a script tag; its behavior and static-reader dependency have not been audited. The root index has two broken relative chapter links noted above.

History `history/resource/` contains 46 PDFs and one register, including textbooks, coaching notes and question books. The register's label of all 46 as primary authorities is not independently established. No H01 to H28 source extraction or source identity verification has been completed in this return. Continue research without inventing page citations, source coverage, historical claims or a PYQ key.

Implementor 1 should repair the verified issues after checking exact current files. Auditor 1 should independently reopen authorities and review the resulting commits. Remaining fact, CAD, visual, static scope, A4, accessibility and human proof reviews remain open. No chapter or volume is signed off by this report.

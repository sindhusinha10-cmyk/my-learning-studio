# Arena Agent: 01B blueprint gap analysis and improvement proposal

**Date:** 2026-10-22. **Input:** commit `46786a2` on `arena/fee670f7-mp`. **Status:** author analysis and prototype, not an independent audit or publication clearance. Request Auditor 1 disposition for new content findings. Protected blueprints have not been edited.

## Scope and where to start

This is a detailed pilot of `subjects/polity/01-blueprints/part-01/ch-01b/`: the master and all four atom files, read against their keymap, cross-book analysis, the older `polity-New` 01B master and atom drafts, and the evidence ledger. The existing `polity-New` atom numbering differs: its 01B.3 combines what the subjects tree calls 01B.3 and 01B.4. Do not infer one-to-one coverage from matching suffixes.

- [Fact and evidence matrix](fact-evidence-matrix.md): all 63 keymap IDs grouped by subject and verification level, plus genuinely missing source units.
- [Static comparison prototype](charter-acts-prototype.html): a printable two-track teaching visual with a complete text equivalent, source notes and a practice question. This is an isolated proposal, not a served book page.
- The recommendations below identify repairs to make only through the appropriate owner and review process.

This is not an exhaustive review of every blueprint in the repository or of any other subject. As a routing map, there are 5 Markdown files under the subjects Polity blueprint tree, 21 under `polity-New/01-blueprints/parts` excluding temp, 43 under `polity/work/IMPLEMENTOR-1-42-CHAPTER-BLUEPRINTS`, and 30 under `polity/blueprints/chapters` at the input commit. Counts are file inventories, not counts of completed chapters. `polity-New` has 01A, 01B, 01C, 02, 03A and 03B chapter drafts plus atoms and pilot notes; selected master headers inspected show varying claimed states, not verified status. `LEDGER.json` and `.gsd/STATE.md` report workflow states, not independent evidence of completion. Economy and English remain outside Implementor 1's ownership.

## Executive findings

1. **Coverage is not the same as an ID count.** The subjects master line 7 calls F-01B-001 to 063 fully comprehensive, while the cross-book file even calls each atom gap-free. Several source pins do not support the entire assertion, multiple primary sources and old-book units remain unopened, and source-backed 1793 provisions are missing from the fact inventory. Preserve IDs, add new gap IDs, and replace the completeness claim in a future owner-approved revision with the coverage states in the matrix.
2. **01B.1 makes a complex famine and political response into a single-cause chain.** Lines 26 and 34 claim dual government caused famine and bankruptcy. Its line 62 diagram and answer sketch further say the Company had zero duties and the Nawab zero funds. No examined source establishes these absolutes or the mortality number. Teach the verified 1765 revenue and civil justice grant first; research the instrument, other roles, famine estimates and multiple causal explanations separately. Do not present an unverified alternative as fact.
3. **01B.2 is the stronger evidence-aware starting point but still has open issues.** It already corrects keymap page numbers and separates the 1775 trial from the 1781 measure. It notes that the Constitution, exact statutes, historical cases, Council voting, official exam papers and broader sources still need checking. Bring its updated caution into the chapter master, comparison card, visual captions and answers; do not reintroduce an asserted conspiracy or a universal court exemption.
4. **01B.3 overstates executive powers.** Its line 97 calls the 1786 exceptional override absolute authority; Laxmikanth pp. 26 to 27 instead describes override in special cases and combining posts. The three-person council, six-person Board, Board composition, secret dispatch path and appointments require a better pinpoint than those pages. Its modern constitutional claims are analogies until a specific documented historical link is established.
5. **01B.4 needs a genuine coverage repair and better distinctions.** The 1793 account misses two provisions present in the opened reference: greater Governor-General control over Bombay and Madras, and that the Commander-in-Chief was not a council member unless appointed. It adds municipal specificity to the 1813 tax point where the reference says local governments. Its large statutory and motive claims need separate original sources. The master calls 1833 section 87 an attempted open competition, but the text quoted in the official 1893 parliamentary debate is about listed grounds of disqualification, not examination mechanics. Investigate recruitment separately rather than equating the two. See G-ARENA-01B-01 to 05.
6. **Replace a single rising staircase with different questions.** The proposed ladder visually implies that each reform advanced the same thing and ends in a modern parliament. Trade, lawmaking and recruitment have different changes and constraints. The prototype compares only two functions and labels non-comparison cells explicitly; it avoids treating political inclusion or equal practical access as established by a legal provision.
7. **Exercise and media completeness are not measured.** Many proposed SVGs are XML comments and prose rather than buildable graphics; their text twins reproduce disputed claims. Previous book questions, captions and figures are not reconciled item by item. Official MPPSC year claims in 01B.1, 01B.3 and 01B.4 have no opened paper, page or question number. Mark as authored practice until genuine papers are located.

## Evidence used and not used

| Source | What was opened and what it can establish | Limit |
|---|---|---|
| LAX-01B | M. Laxmikanth, *Indian Polity*, 8th ed., local `polity/resource/Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, printed and one-based PDF pages 25 to 28. Text extracted with pypdf and read in this slice. SHA-256 `b399e02193b787c06125c66f81a9498bb3c32d9c3f787351b00b40efa948a510`. | Secondary summary, not a substitute for the enacted texts, practice or a full book synthesis. Page 29 was not used here. |
| HANSARD-1893 | Official UK Parliament, Commons debate, 2 June 1893, vol. 13, columns 103 to 105: [examination resolution](https://api.parliament.uk/historic-hansard/commons/1893/jun/02/civil-service-of-india-examination#column_104). Herbert Paul reads a committee's quotation of section 87, and reports a criticism of practical barriers to an English examination. | A parliamentary speech and quotation from a report, not the enrolled 1833 Act or proof of how every recruitment rule operated. The speaker and report express perspectives, not a judicial finding. |
| PRIOR-01B | `polity-New/02-research-and-data/statutory-acts/CHAPTER-01B-SOURCE-AND-COVERAGE-01.md` and all four older 01B blueprints in `polity-New/01-blueprints/parts/part-01-constitutional-history/`. | Earlier mapping and drafts are leads, not independent evidence; existing books and assessments remain incompletely reconciled. |
| TRIAL-1776 | 1776 court-authorised trial report opened in the earlier 01B.2 slice: [transcription](https://archive.org/stream/pli.kerala.rare.11775/pli.kerala.rare.11775_djvu.txt), verdict p. 119. | A contemporary report of one trial, not proof of political manipulation, all judicial crises, or causation of 1781. Transcript reliability and translated testimony are disputed. |
| Not yet opened for this pilot | The 1765 instruments; original 1773, 1781, 1784, 1786 and Charter Acts; official Constitution and CAD; relevant judgments; Austin, Ambedkar, Basu and an identified Pandey edition; official MPPSC papers; full prior-book contents and media. | No claim of cross-book or primary-source completeness. A filename or inherited source label is not verification. Determine applicability before making a source mandatory for a particular historical point. |

The older `subjects/polity/00-source-vault/chapter-01b-cross-book-gap-analysis.md` relies in part on coaching material and unsupported broad assertions. It is inspected as a document to be assessed, not used as evidence. Its quantitative completeness and comparisons with books not opened here must not be carried forward.

## Prioritized, actionable findings

| ID | Priority | Location and issue | Proposed correction or exact next evidence |
|---|---|---|---|
| G-ARENA-01B-01 | P0 | 01B.1 lines 26, 32 to 34, 62 to 85 and answer models: absolute allocation and famine chain. | Remove absolutes and monocausal claims from proposed teaching. Open 1765 instruments, an authoritative history with famine estimates and Company financial record; separate evidence for grant, administration, famine and intervention. Explain disputed estimates and causes proportionately. |
| G-ARENA-01B-02 | P0 | Master lines 70, 75, 91; 01B.4 lines 53 to 54 and 121 conflate section 87 with competition. | HANSARD-1893 col. 104 quotes section 87 as a restriction on disqualification for named grounds. LAX-01B p. 28 separately reports attempted competition and 1853 reform. Obtain enacted sections and recruitment rules; distinguish eligibility, competition proposal, enactment and practical access. Do not infer a repeal or implementation date from either source. |
| G-ARENA-01B-03 | P1 | 01B.4 fact list F-037 to 039 omits two provisions in LAX-01B p. 27. | Propose two separate coverage units: 1793 increased Governor-General control over subordinate presidencies; Commander-in-Chief is not automatically a council member unless appointed. Add source pins and statutory sections after verification, allocate to 01B.4. Do not amend the frozen inventory silently. |
| G-ARENA-01B-04 | P1 | 01B.4 F-045 adds `municipal`; LAX-01B p. 27 says local governments. | Use the source's broader term provisionally. Verify scope and definition in 1813 Act before naming a local municipal institution. |
| G-ARENA-01B-05 | P1 | 01B.3 lines 33, 97 and master timeline: 1786 override becomes `absolute`; 01B.4 equates legislative procedure with birth of Parliament. | Replace with a limited, source-attributed institutional description and separate a conceptual comparison from historical descent. Verify the legal conditions and actual procedure from the statutes and official parliamentary history. |
| G-ARENA-01B-06 | P1 | Master lines 70, 75 and 116, keymap F-013 to 017, F-031 to 032 and F-045. | Distinguish Governor-General's own vote, members, tie-break and quorum once primary text opened. Correct source page targets: F-013 to 017 p. 25, F-031 to 032 p. 26, F-045 p. 27. Replace machine-specific `file:///F:/...` in any future master revision with a repository-relative link. |
| G-ARENA-01B-07 | P1 | 01B.4 F-060 and master: six extra members and 12 total versus master comparison `4 Executive Members + 6 Legislative Councilors`. | These formulations do not by themselves reconcile the head, executive, judicial and additional members. Open 1853 Act and identify each membership category, time and voting role before giving a total or seat picture. |
| G-ARENA-01B-08 | P1 | 01B.2 F-020 and keymap wording. | Keymap names the Governor-General and Council only; LAX-01B p. 26 also names Company servants for official actions. Preserve the 01B.2 inclusion, and verify statutory scope and exceptions. |
| G-ARENA-01B-09 | P1 | 01B.1, .3 and .4 PYQ lines; inherited exam-frequency claims. | Obtain official paper, year, paper name, question number and wording. Until then remove attribution or label a newly written question as practice. Do not present a plausible question as an official previous-year question. |
| G-ARENA-01B-10 | P2 | 01B.4 catalysts, law member, 1834 commission, section numbers and IPC; 01B.3 Board numbers and dispatch routes. | Seek exact Acts, proceedings and reliable historical evidence for each claim, dates of appointment and roles; do not convert broad citations into proof. Reconcile Sindh and Punjab chronology before attributing annexations to one governor. |
| G-ARENA-01B-11 | P2 | Master article bridges and 01B.1 to .4 modern links. | For each, cite the official constitutional provision and any credible documented historical connection. Where only an instructional comparison is possible, label it analogy and identify limits, not direct statutory ancestry. |
| G-ARENA-01B-12 | P2 | Source and coverage ledger C01B-04 and C01B-05. | Inventory old rendered and source pages section by section, with exercise, image, caption and accessibility units; map each to a destination or reviewed correction. Record any additional gaps. Do not equate the newer `polity-New/06-production-src/` proposal with the served `polity/book/` page. |

## Visual and image decisions

All outputs for the book should be static semantic HTML, inline SVG or tables, and print CSS, without script, canvas, external fonts or dynamic DOM. Text must be readable in grayscale, with labels in addition to colour. Provide a visible full text equivalent outside each visual and a concise SVG title and description. Sources and explanatory context belong outside the SVG. The proposed historical scene is optional only after applicable requirements and evidence are reviewed, not dismissed as irrelevant merely because research is incomplete.

### 01B.1: who held which function?

- A. A two-actor responsibility matrix works for a cautious comparison and can identify an unknown role without inventing it.
- B. A revenue-flow swimlane shows direction but risks implying a measured financial flow that is not sourced.
- C. A geographical map locates territory but does not explain administrative responsibility and needs evidence for historic boundaries.
- **Recommend A**, populated first only with the reference-backed revenue and civil-justice grant. Add dated actor/function cells after documentary checking. ViewBox around 900 by 450; columns function, actor, evidence/date. Text twin must enumerate every populated row and say that other functions need verification. Do not draw coins, starving people or precise arrows as if they were a primary record.

### 01B.2: a court's jurisdiction is not all or nothing

- A. Before/after jurisdiction table makes scope and exceptions explicit.
- B. A fictionalised courtroom storyboard engages but risks inventing speech or imputing causation.
- C. An institutional network shows relationships but can obscure which activities are exempt.
- **Recommend A** with dated 1773 and 1781 columns and separately labelled rows for official acts, revenue, inhabitants and appeals. State what the opened reference actually says; verify statutory limits before final use. Twin spells out each row. If a real trial is depicted later, label it as a reconstruction, cite the opened report and separately check clothing, bench, courtroom and observations; no invented quotations or unsupported flags.

### 01B.3: distinguish political supervision from commerce

- A. Two labeled London institutional cards with arrows to the function each supervises.
- B. Fully detailed dispatch swimlanes can teach process but need original dispatch provisions and actual practice.
- C. A single hierarchy tree is compact but hides coexistence of Company and government bodies.
- **Recommend A** initially: Court of Directors and commercial management; Board of Control and political supervision, with civil, military and revenue as in LAX-01B p. 26. No direct arrows to India or composition counts until checked. The 1786 special-case override belongs in a separate dated callout, not a hammer implying absolute power. Twin enumerates both bodies and callout.

### 01B.4: changes are not a single ladder

- A. Four dated cards with a single institution each are compact but mix trade and lawmaking.
- B. An upward stepper is memorable but falsely suggests uniform progress toward parliamentary democracy.
- C. A two-track chronological matrix separates trade from executive and legislative structure, preserving 1813 exceptions and 1853's continuing Company rule.
- **Recommend C**, implemented as the attached HTML prototype. SVG viewBox 1000 by 610, four equally spaced date columns and two horizontal labeled tracks, text inside cells, source and context outside. Text twin follows the same reading order. Unaddressed cells indicate this comparison does not make a claim, not that the statute was silent. No icons or archival scenes that imply an unverified event. Larger or more detailed charts should be split by function rather than shrink text.

**Visual test plan:** Parse XML, ensure internal title and description exist, ensure no scripts or external assets, compare each cell against its text twin and source, run a no-dash scan, then visually inspect browser at phone and desktop widths, with keyboard and screen reader, and print in grayscale at 100% scale. The automated checks in this slice do not replace the last render and accessibility checks. Avoid putting an anachronistic flag in a scene.

## Build sequence and handoff

1. Auditor 1 receives G-ARENA-01B-01 through 12 and chooses disposition; no external review is implied by this file. Implementor 1 checks sources independently.
2. Open relevant original instruments and statutes section by section; acquire exact official exam questions and selected canonical book ranges. Register edition, physical page, PDF page, access, quotations if needed and claim-level confidence. Triangulate without copying source prose in bulk.
3. Reconcile all prior-book body, exercise, caption and visual units and each keymap ID into a versioned coverage table; add the two missing 1793 units as proposals. Distinguish not checked from not applicable.
4. Prepare owner-approved blueprint corrections with traceable fact IDs, citations and uncertainty; rewrite all answer models and text twins that reuse unsafe statements. Include official exam citations only when actually checked.
5. Build validated static book visuals for each concept, with alternatives and source-based scenes where supported. Inspect responsive and print renders, text twins and historical details; then request independent chapter-level review and repeat. The prototype is not a publication gate or a replacement for the served book.

## Workspace preservation

The initial checkout contained unrelated dirty `README.md`, untracked `polity/` and `tools/`. They are preserved in stash `preserve initial workspace before Arena blueprint gap analysis`; paths overlap files introduced by the fast-forward, so the stash was not blindly applied. Restore or reconcile it separately with care.

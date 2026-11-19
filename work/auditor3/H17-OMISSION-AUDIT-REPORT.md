# H17 Great Revolt of 1857: independent omission and design audit

Status: submitted for architect consideration, not final approval. Audit is bounded by available revisions and source access. No canonical HTML was edited.

## 1. Task identity, inputs and scope

Execution branch: `arena/74dbb66f-mp`.

Observed assigned-branch input commit: `b84b28c6ef8daf8efb01dcac1fe42f42627eae64`.

Researcher2 ref fetched without branch switching: `arena/0bc8aeb1-mp` at `d7414aa8ce7a21c72085c686ab8ad2354454e28f`.

The `AGENTS.md` rules were read first. Relevant limits include no canonical HTML edits, source attribution, zero em/en dash, no claims of acceptance from self-review, and static accessible book content. The dispatch and exact requested blueprint were not in the assigned-branch checkout or fetched Researcher2 tree. The Chief launch review and continuity protocol were found in the fetched Researcher2 commit and read. The protocol says the review does not itself dispatch Auditor3. The launch review identifies a six-group H17 proposal, but the exact proposal file it discusses is absent from that tree. I did not treat that absent artifact as inspected.

| Artifact | Exact identity and state | How used |
|---|---|---|
| Existing HTML on assigned branch | `history/book/src/17-great-revolt-1857.html`, SHA-256 `25c7b9adee3c8505f687cd7c4a3d119509200e02ffedc0cc4ed4bdb08badeac70`, blob `f7583712f1b796068e2306b218f45af3073da5c0`, at `b84b28c6...` | Main old-content review, all six sections, inline SVG and practice material read. |
| Same HTML at fetched Researcher2 ref | Same path, SHA-256 `3df6de86310cf6715877633298aa5a8fbab46096f1b63631326b5af7812e6f0d`, blob `0a569b44f476390ba9db6cdb9db2af7fa54ef4b4`, at `d7414aa8...` | Compared with assigned-branch version. It removes an internal date error and source caveat/table, rewrites some claims, and deletes the partial text alternative. |
| Requested teaching blueprint | `work/topics/history-modern/blueprints/H17-TEACHING-BLUEPRINT-PROPOSAL.md` | Absent in both checked trees. Verdict on this exact design is NOT ASSESSABLE until supplied. |
| Adjacent untracked draft | `history/work/modern-history-blueprint-proposal/H17-H24-BLUEPRINT-DRAFTS-01.md`, SHA-256 `b7d5af77610a73ff6c2fa8e879a361ad9f638e73a350f57db585956fc610f51a`, untracked in this workspace | Read only its H20 Revolt section as a clearly labelled proxy design. It is not H17, not part of either identified commit, and not an approved replacement. |
| H17 specification at fetched ref | `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md`, SHA-256 `20f5a86d85eb0a0c1201423a8451f2566b5c4743d5da9e7b0b059a90e22aa230` | Shows taxonomy conflict: labels H17 as British expansion and colonial machinery while naming the Revolt HTML as H17. |
| Other H20 proposal at fetched ref | `work/researcher-2/design/H20-TEACHING-BLUEPRINT-PROPOSAL.md`, SHA-256 `469b3c4f66e5cb2a2be96c105d3d1df7c769c397edca529455e6a54db77d8586` | Read enough to confirm it concerns 1915-1942 Gandhian mass movements, not 1857, so it is not a substitute for the missing proposal. |
| Syllabus candidate | `economy/resource/exam/State_Service_Syllabus_2020.pdf`, SHA-256 `58d3eb67bc7d74e13a725fdba62394cb98bb5fe61ed4d7b3f764713aa12e67d1`, 37 pages, scan, PDF metadata created 2020-12-30 | Visually checked title page and printed p.7. File is untracked and its official provenance is not authenticated. |
| Secondary reference | Rajiv Ahir, *A Brief History of Modern India*, Spectrum 2020 local PDF, SHA-256 `c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416` | Opened Chapter 7 physical PDF pp.198-218, printed pp.167-187, especially printed pp.171-184. Secondary cross-check only, not primary evidence. |

The prior audit text in `work/mailboxes/auditor3/REPLY.md` is my own acknowledgment and checkpoint, not a Chief, mailbox service, or other-agent acknowledgment. No Chief response was observed.

## 2. Syllabus baseline and limitation

The 2020 local scan is headed State Service Examination 2020. Printed p.7, Preliminary Examination Paper I General Studies, lists (1) History, Culture and Literature of Madhya Pradesh, including the contribution of Madhya Pradesh in the freedom movement, and (2) History of India, including the independence struggle and Indian National Movement. It does not identify a specific 1857 unit or require the exact current chapter taxonomy. The PDF has no embedded text; p.7 was visually inspected. Because it is an untracked scanned file without a verified issuing notice or source chain, this is a dated syllabus candidate, not an authenticated official baseline.

An official MPPSC upload titled `Syllabus_State_Service_Examination_2022.pdf` was surfaced by search at [2](https://mppsc.mp.gov.in/uploads/syllabus/Syllabus_State_Service_Examination_2022.pdf). The indexed excerpt identifies State Service Mains, First Paper Part A, History Unit II, including reactions to British colonial rule, peasant and tribal revolts, and the First Struggle of Independence. Direct PDF retrieval failed in this session. A second official MPPSC locator, [1](https://mppsc.mp.gov.in/uploads/syllabus/History.pdf), has an indexed National Movement clause for the Revolt of 1857 and different social classes, plus tribal and peasant movements; its exam type/version relationship is unclear and direct fetch also failed. These search-index excerpts are leads, not full-document inspection. No current-through-2026 official state-service syllabus was authenticated. Therefore syllabus completeness is NOT VERIFIED. The candidate baseline supports checking both Indian national coverage and MP contributions, but does not settle exact unit labels or syllabus edition.

## 3. Coverage matrix for the entire existing HTML

Depth labels: meaningful means the page attempts explanation; named means a name/topic appears without enough sourced teaching; absent means no substantive treatment. Present-day MP is not assumed to have existed as a 1857 political unit. Historical Central India included multiple political territories whose boundaries and alignments require date-specific treatment.

| Requested topic | Existing HTML coverage | Audit disposition |
|---|---|---|
| Annexation methods, adoption and succession | S1 lists Doctrine of Lapse, Jhansi/Satara/Nagpur, Nana Saheb pension, and separately says Awadh was annexed in 1856. | Partial. It names Awadh separately but does not explain its distinct stated basis or compare mechanisms. The rhetoric of an "unjust" annexation is evaluative and uncited. Primary treaty, succession and Awadh annexation records not inspected. |
| Sepoy grievances and 1856 recruitment rule | S1 lists pay, bhatta, racial discrimination, overseas service and General Service Enlistment Act. | Partly explained, but scope appears overstated: text says high-caste recruits were required to serve overseas. Spectrum 2020, printed p.171, describes the rule as applying to all future Bengal Army recruits. Check the Act/order text before final wording. |
| Meerut refusal, punishment and outbreak | S2 gives 24 April refusal by 85, 9 May punishment, 10 May outbreak, 11 May Delhi. | Core sequence is present and consistent within the section; the graphic omits this chronology. Verify counts and exact punishments against a primary military record before publishing. |
| Regional participation, leadership and social bases | S2-S5 lists North Indian centers and selected Central Indian figures; S5 discusses limited geographic/social base. | Partial and uneven. Opening says a cross-class coalition united, while S5 says the base was limited. Neither describes regional variation in enough depth; southern India, Punjab, Bengal, Bundelkhand, Sagar-Narmada and local communities are compressed or absent. |
| Shankar Shah and Raghunath Shah | S4 table and narrative place them in Garha-Mandla/Jabalpur and mention arrest/execution. | Named with useful distinction between regional association and Jabalpur arrest/execution location, but unsourced. Assigned-branch S4 exam trap says 18 September 1858, contradicting its own paragraph/table (1857). The fetched d741 version deletes the trap but changes a qualified gazetteer summary into an assertive claim that they composed patriotic verses and were cannon-executed by Clarke, without a source locator. |
| Rani Avantibai | S4 names Ramgarh, Mandla, Kheri, Waddington, 4,000 forces, 20 March 1858 and Devharigarh. | Named with a thin chronology, not meaningfully sourced. Exact event dates, place sequence, participants, force count and death account are unsupported here; source disagreement was not independently resolved. |
| Saadat Khan and Indore | S4 names Saadat Khan and Bakshi Waris Mohammad at Mhow/Indore and Residency attack. | Named but no source or clear identity/role distinction; actor and action need a dated primary source. |
| Bakhtavali, Mardan Singh, Sagar-Narmada, Rahatgarh | Not covered in the body or practice answer. | Absent. These are material regional coverage gaps against the task's explicit audit list. |
| Fazil and Adil | Not covered. | Absent. Identities, roles and distinct fates remain unverified. Do not collapse or infer from coaching-question pages. |
| Jhansi, Kalpi, Gwalior, Scindia, resources | S3-S4 names Jhansi, Gwalior, Scindia's flight, Laxmibai and Tatya Tope. Kalpi is absent. No treasury or artillery access discussion. | Partial. Timeline jumps from Jhansi to Gwalior; Kalpi and the Gwalior resource claim are absent. Scindia position and rebel resource assertions need precise dated sourcing. |
| Tatya Tope after Gwalior | S4 says mobile/guerrilla operations, betrayal by Man Singh, capture and Shivpuri execution on 18 April 1859. | Core endpoint is named, but later campaign sequence, capture circumstances and trial record are not explained or cited. The 18-month description and route language are unsupported. |
| 1858 settlement and military change | S6 covers Act, Secretary of State/Council, proclamation, promised policies and later army reorganization. | Meaningful but unsourced and compressed. Statute, proclamation and later army implementation are conflated. Ratios, Peel Commission claims and broad martial-race/segregation claims need dated primary support and qualifications. The proclamation promise must be separated from actual implementation. |
| Social and historiographical interpretations | S5 labels imperial, nationalist, Majumdar, Sen and modern/subaltern positions. | Named but oversimplified attribution. Exact quotations and labels lack edition/page references; interpretations are presented as a short binary-like list without showing each historian's evidence, context or disagreement. |

## 4. Prioritized findings

### F-H17-01: Contradictory Shankar Shah execution year

Severity: High, direct factual contradiction.

Affected artifact/revision: Assigned-branch HTML at `b84b28c6...`, SHA-256 `25c7b9...`; section H17-S4, final Exam Trap paragraph. It says execution on 18 September 1858, while the same section's row and narrative and the 3-marker say 18 September 1857. The fetched Researcher2 version `d7414aa8...` removed the bad trap, but rewrote the factual paragraph without its local source qualification. The revisions must not be conflated.

Learner consequence: Students receive contradictory dates in a high-salience exam note and may retain the wrong year.

Evidence inspected: page-internal cross-check; Spectrum 2020 printed pp.171-184 provides general chronology but is not a primary source for this local execution. The Jubbulpore Gazetteer and the cited McEldowney work were not available/opened. Confidence high that the HTML is internally inconsistent; local historical details remain incompletely independently verified.

Repair: remove the 1858 trap typo; cite an exact primary or critically evaluated local source for arrest, trial, execution location/date, and distinguish political realm from physical event location. Review the d741 replacement separately, not as proof of correctness.

Resolution test: page-level source review confirms the date and locality; run an automated within-page check for inconsistent year strings only as a supplement.

### F-H17-02: Recruitment rule scope overstated

Severity: High, factual qualification.

Affected artifact/revision: Both HTML revisions, S1 military grievances paragraph and 11-marker outline. Wording says the 1856 rule required high-caste recruits to serve overseas. This risks implying the law was limited to high-caste recruits rather than describing the scope by recruitment class/service.

Learner consequence: Confuses a general service obligation for future Bengal Army recruits with a group-specific statutory rule and misstates the mechanism behind sepoy anxiety.

Evidence inspected: Spectrum 2020 printed p.171 says the 1856 Act required all future recruits to the Bengal Army to undertake service where required. It is secondary evidence; primary Act/order not located or inspected. Confidence medium-high for the discrepancy against this reference; final legal phrasing needs the primary text.

Repair: state the exact legal scope, date, affected recruitment, and distinction between formal obligation and actual deployment/sepoy perception. Attribute anxieties rather than present rumour as law.

Resolution test: independent source reviewer checks Act/order text and confirms the edited sentence matches its precise scope.

### F-H17-03: Historic Central India is labelled as present-day Madhya Pradesh

Severity: High, geographic framing and coverage.

Affected artifact/revision: Both revisions, H17-S4 title and statements such as "Madhya Pradesh served as a primary theater" and "Madhya Pradesh was distinguished"; visual row labels use present-day MP for historical places.

Learner consequence: Projects a later state boundary and singular political identity onto 1857 actors, obscuring princely states, colonial districts and distinct alignments. It can make the modern state appear to be one organized rebel actor.

Evidence inspected: the HTML itself and the H17 spec at d741, which also treats H17 as a different topic. No date-specific historical boundary map or gazetteer pages were inspected. Confidence high on anachronistic wording; detailed territorial corrections remain open.

Repair: use formulations such as "1857 Central India locations now within Madhya Pradesh" where appropriate, and label each 1857 political unit/district, with an as-of map legend. Do not use present-day boundaries as the only historical frame.

Resolution test: a map reviewer checks every plotted boundary and polity for the stated year, and source reviewer checks region/leader links; an accessible table states the same limits.

### F-H17-04: Unsupported regional claims and material omissions

Severity: High, evidence and coverage.

Affected artifact/revision: Both versions, H17-S4 plus 5-marker; missing Fazil/Adil, Bakhtavali, Mardan Singh, Sagar-Narmada and Rahatgarh, and no Kalpi. Shankar/Raghunath, Avantibai, Saadat Khan and tribal participation are stated without claim-specific citations. The d741 revision deleted a useful caveat that described a district-gazetteer account as a summary and noted it said plans were found before action, replacing it with categorical claims. Neither version establishes the new assertion's evidence.

Learner consequence: A selective list can be mistaken for exhaustive MP participation; omissions distort regional coverage and unsupported claims acquire false authority. The text combines different decades/locations and present-day state geography.

Evidence inspected: HTML all six sections and the Spectrum chapter pages. Spectrum supplies general national narrative but not sufficient local evidence for these MP names. The local 1968 Jabalpur Gazetteer was located as a catalog record through search but its pages were not opened. No primary local record, 1909 Jubbulpore Gazetteer page, or verified scholarly local dossier was reviewed. Confidence high on absence from the HTML and lack of citations; confidence low on disputed local factual claims until those sources are examined.

Repair: build a claim ledger before adding reader copy. For each named person/event capture source title/edition, page/record, exact claim, scope, names/variants, uncertainty and contrary evidence. Decide which syllabus-relevant events merit teaching and which should be cross-referenced, not simply expand a name list. Include Fazil and Adil separately only after identity/fate evidence is independently reconciled.

Resolution test: a regional specialist reviews each ledger item against primary records and reliable scholarship; a second reviewer checks the final coverage matrix for omitted events and entity conflation.

### F-H17-05: Revolt framing overstates unity and causal certainty

Severity: Medium-high, explanatory interpretation.

Affected artifact/revision: Opening deck and H17-S1 outcome say sepoys, dispossessed nobility and rural peasantries united in a broad cross-class consensus; H17-S5 calls the movement's geographic/social base limited and says regions/classes supported the British.

Learner consequence: Students may mistake a varied, locally contingent uprising for a nationally coordinated coalition, then memorize contradiction rather than understand difference between sites and interpretations.

Evidence inspected: internal comparison plus Spectrum 2020 printed pp.173-181, which separately describes spread, civilian participation, regional centers, limitations and competing interpretations. These are secondary textbook claims, not a substitute for primary region studies. Confidence high that the HTML's own framing needs qualification.

Repair: open with an evidence question about how military mutiny, local political grievances and civilian participation varied. Avoid "united" as a national consensus claim. Separate participation evidence, symbolic claims and later historiography.

Resolution test: readers can compare two named regions and identify what is shared, what differs, and which source supports each claim.

### F-H17-06: Constitutional transfer and military reform are compressed into a single settled story

Severity: Medium-high, unsupported precision and temporal conflation.

Affected artifact/revision: H17-S6. Act, proclamation, viceroy title, Peel Commission, ratios, artillery, martial classes and outcome appear in a single mechanism block. The proposition that the proclamation ended annexations is stated as policy fulfilled rather than promise. Ratios and institutional changes lack sources/dates.

Learner consequence: Readers can conflate statute with proclamation, formal promise with practice, and recommendations with implemented army structure. They may treat contingent policy shifts as immediate and complete.

Evidence inspected: Spectrum 2020 printed pp.182-184 distinguishes Act/proclamation and discusses later military change, including the 1861 amalgamation. It is a secondary reference. The official Act, proclamation and Peel records were not inspected. Confidence high that the presentation needs chronology and source support; precise ratio accuracy unresolved.

Repair: separate a statutory transfer block, proclamation commitments, and dated later military change. Cite relevant clauses and record series; label each as provision, promise, recommendation or practice. Remove or qualify ratios until sourced.

Resolution test: a legal/history reviewer traces each statement to its dated source and confirms a learner can correctly sort statute, proclamation and later implementation.

### F-H17-07: SVG is neither a map nor a complete accessible equivalent

Severity: Medium, representation/accessibility.

Affected artifact/revision: inline SVG after S2, viewBox 1000 by 580, titled as centers/leaders/MP battlegrounds. It is a matrix, not a spatial map; no date-specific boundaries, event locators or source fields are encoded. At assigned-branch revision, `aria-labelledby` title/desc exist, but the `.sr-only` text list stops after partial Delhi/Kanpur content and the CSS does not define an `.sr-only` hiding style. At d741, that incomplete text list was removed, leaving no parallel text twin. The 11px cell text may be difficult at print scale; no rendering/AT test was run.

Learner consequence: The title invites geographic inference unsupported by a non-spatial matrix; screen-reader users lose rows and relationships; print legibility and visual equivalence are untested.

Evidence inspected: SVG DOM and CSS at both revision identities. No finite approved image asset list or actual rendered print/browser review was provided, so no other image in `image repo/` was audited. Confidence high for missing complete text equivalent and non-spatial matrix labeling; visual legibility is a risk, not an observed browser failure.

Repair: either rename it as a dated relationship matrix or create a map from verified historical locations with scope/locators; add a complete accessible semantic table/text alternative with all row data and relationships. Check contrast, focus/order, zoom and print at actual viewport and page size.

Resolution test: compare accessible text row-by-row to SVG data, run screen reader/HTML and print rendering with a documented setup, and verify text alternative is complete without relying on CSS class convention.

### F-H17-08: Proposed design input and H17/H20 ownership are unresolved

Severity: High, reviewability and taxonomy.

Affected artifacts: absent exact H17 proposal path; H17 spec at fetched d741 says H17 is colonial machinery and specifically includes the same `17-great-revolt-1857.html` path, while the HTML calls that path the Great Revolt. The fetched H20 proposal is for 1915-1942 Gandhian mass movements, not 1857. The local H17-H24 draft places the revolt at H20, but is untracked and not an authorized revision.

Learner consequence: Chapter IDs, syllabus map, sequencing, file ownership and cross-chapter boundaries can collide. An audit of one design may be incorrectly reported as approval of a different chapter.

Evidence inspected: path and title in both HTML revisions; `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md` at d741; proposal identities above; Chief review at d741. Confidence high that taxonomy and exact review target are unresolved.

Repair: Chief/Main Architect should issue one revision-bound dispatch identifying whether the 1857 chapter is H17 or H20, the canonical file, approved syllabus version, exact proposal commit/path, and owner for 1857 versus colonial expansion. Keep source content and design verdicts bound to hashes.

Resolution test: new dispatch points to exact files/commit, identifiers are unique, and the actual nested blueprint is reviewed against the same chapter and syllabus mapping.

## 5. Separate verdicts

### Existing HTML

Verdict: NOT READY FOR FACTUAL OR PEDAGOGICAL ACCEPTANCE. There is an internal date contradiction in the assigned-branch revision, scope ambiguity in the recruitment Act explanation, unsupported regional claims, major explicit regional omissions, a present-day geography framing risk, chronology/interpretation compression, and an incomplete accessible text equivalent. The d741 revision removes the date contradiction but also deletes a prior source caveat and removes the already incomplete text twin. It is not therefore a clean accepted repair. Neither revision has claim-level bibliography/source support.

### Proposed blueprint

Verdict on exact requested `H17-TEACHING-BLUEPRINT-PROPOSAL.md`: NOT ASSESSABLE, file absent. The adjacent untracked H17-H24 draft's H20 1857 section has useful design intent: compare regions, distinguish context/trigger/interpretation, qualify maps, avoid uniformity, and connect consequences to H17. It also marks its evidence status as pending and lacks primary sources. However it is a different ID, untracked input, and only four broad subtopics. It does not yet provide the detailed ordered teaching blocks, transitions, diagnosed prerequisites, mapped data/stories, complete regional scope, accessible asset equivalents or H17/H20 ownership decision. This is a provisional critique of a proxy, not a verdict on the absent design.

## 6. Teaching-design review of available proxy

The H20 section in the adjacent draft asks useful open questions and offers separable goals for context/causes, regional spread, historiography and consequences. It avoids a compulsory image for each topic, has no fixed word-count or page quotas, and says a map should be time-stamped and scoped. Those are strengths, not proof of implementation.

Needs before design approval: state prerequisite knowledge; map every learner goal to explanation blocks and questions; make transitions explicit between military grievance, regional political contexts, participation, suppression, interpretations and 1858 effects; identify exactly where Sagar-Narmada, Bundelkhand, Mahakoshal, Malwa/Nimar, Ambapani and Gwalior evidence belongs or why it is out of scope; provide claim-level primary-source availability; specify any map's geography, date, labels, relation semantics, source fields and equivalent text; state how learners compare competing interpretations without embedding a conclusion; and ensure revision questions retrieve rather than replace explanation. No figure filename is treated as an asset brief. No actual assets were approved for review.

## 7. Evidence, source and access limits

The available local Spectrum 2020 text provides a secondary national narrative and supports cross-checking the General Service Enlistment Act scope and broad event sequence. It is not a primary source and does not establish local MP controversies. The cited Jubbulpore 1909/1968 gazetteer records, Act/proclamation scans, military/police files and primary participant testimony were not opened. Search surfaced a 1968 Jabalpur Gazetteer catalog record and official syllabus PDF locators, but metadata/search snippets are discovery leads only. Search failure does not show a source does not exist.

The official 2020/2022 syllabus baseline remains incomplete and edition/currentness is not authenticated. No author approval, phase architect decision, source-review return, accessibility test, browser/print render or asset-list approval was observed. No new historical image was made. No canonical HTML was modified.

## 8. Essential repairs and review route

1. Resolve chapter identity and input: H17 versus H20, exact canonical path, exact blueprint commit and accountable owner.
2. Bind the relevant official MPPSC syllabus publication/version and exact paper/unit clauses from a directly inspected official document.
3. Create a claim ledger with primary record locator, edition, date, identities, variants, region, supporting and contrary evidence, rights and uncertainty for every consequential claim.
4. Prioritize the recruitment rule, Shankar/Raghunath chronology/location, Avantibai chronology, Saadat Khan/Indore roles, Fazil/Adil, Bakhtavali/Mardan Singh/Sagar-Narmada/Rahatgarh, Kalpi/Gwalior, and 1858 military reforms.
5. Make an explicit whole-chapter coverage decision for every relevant topic: taught meaningfully, named only, cross-linked, deliberately out of scope with reason, or omitted pending evidence.
6. Amend the learning journey after facts and scope are approved; do not preserve false facts merely to fit the existing stations or matrix.
7. Have an independent source reviewer, pedagogical reviewer, accessibility reviewer and architect review the exact updated hashes. Auditor3 has not performed or impersonated those roles.

## Revision-specific retest of the staged H17 manuscript

**Retest input:** factory ref `origin/arena/deepai-master-factory` at `0c2f3858fee191b9e0c24e1554f998d53f12c8a3`; file `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`; SHA-256 `3cba25f9484a79f959acbb389a07c5f80a379349dc9a3475d2291ff80302f4b2`; 1006 lines, 113372 bytes. **Method:** read from remote Git ref without editing staging or switching branch. I authored F-H17-01 through F-H17-08 in this report. This pass tests whether the staged text visibly addresses those author findings; it is not independent historical acceptance and does not certify the claims.

| Prior finding | Current staged evidence | Retest result and remaining gate |
|---|---|---|
| F-H17-01, Shankar Shah execution year | Lines 445, 501, 533, 558 and 889 use 18 September 1857; no conflicting 1858 Shankar execution string was found in the searched HTML. | TEXT CONTRADICTION REPAIRED in this revision. Actual date, identities, trial and event details remain unverified against primary/local records. |
| F-H17-02, General Service Enlistment Act scope | Line 273 now says the Act required all future Bengal Army recruits to serve wherever ordered, including overseas; line 920 repeats the scope and distinguishes high-caste sepoy fears. | QUALIFICATION IMPROVED. Primary Act/order not inspected; factual/legal accuracy and exact applicability remain NOT ASSESSED. |
| F-H17-03, present-day MP framing | Line 430 expressly says Madhya Pradesh did not exist in 1857 and distinguishes Company districts, princely states and political agencies. The section 4 diagram calls itself schematic, not a survey map, at lines 482-483. The earlier matrix still says "MP Battlegrounds" in its title at line 293 and "Madhya Pradesh hotspots" in its description at line 294. | PARTIALLY REPAIRED. Narrative context is materially better; visual matrix still needs a dated scope label and precise political-unit naming. Historical boundary/source verification NOT ASSESSED. |
| F-H17-04, omitted regional actors and unsupported local assertions | Bakhtawar Singh/Bakhtavali and Mardan Singh appear at line 477; Rahatgarh and Fazil/Adil at lines 465, 475 and 532; Saadat Khan at 461; Ambapani leaders at 468; regional cluster list at 532-535. | COVERAGE NAMES ADDED. This is not proof of adequate depth or factual accuracy. Named actors, dates, locations, roles, death/fate accounts and causal language have no claim-specific citation/locator in the staged HTML. Local source review remains NOT ASSESSED. |
| F-H17-05, unity and causal certainty | Opening line 55 still says the revolt "united" sepoys, nobility and peasantries; line 240 says social legislation had "united diverse classes." Line 436 later says the groups shared losses but had no common programme, and line 536 says clusters never had a single command. | PARTIALLY REPAIRED, NOT RESOLVED. Later distinctions improve the account, but the unqualified opening and repeated unity claim still overgeneralize. Needs evidence by region and careful wording. |
| F-H17-06, Act, proclamation and military reform conflation | New separate subsections begin at lines 801, 810 and 820 for the Act, proclamation and Peel Commission. | STRUCTURAL DISTINCTION IMPROVED. The Act's provisions, proclamation promises, and later practice/reform remain uncited in the HTML. Several categorical statements and ratios need exact dated primary locators and independent checking. |
| F-H17-07, SVG framing and accessible equivalent | The section 2 SVG at lines 292-294 still calls itself a "matrix" but its title says "MP Battlegrounds"; its description is only a short summary and there is no explicit row-by-row semantic equivalent identified for that matrix. The section 4 schematic at lines 480-482 has a useful text description and is followed by a textual cluster list at lines 532-536. | PARTIALLY REPAIRED across visuals; NOT ACCEPTED. No browser, screen-reader, keyboard, color contrast, zoom or print test was run. The section 2 matrix title still risks geographic inference. |
| F-H17-08, exact H17 identity and ownership | Staged title at line 54 identifies the Great Revolt of 1857 and Central India Resistance. The fetched blueprint `work/topics/history-modern/blueprints/H17-DETAILED-TEACHING-BLUEPRINT.md` at factory ref `0c2f3858...` has matching H17 title and canonical/staging paths; its SHA-256 is `b56f424ab0e020028d74ea19c25ab5d1d4fb885d2880e449c3a454fe541b090a`. | IDENTITY CONFLICT SUBSTANTIALLY RESOLVED for this staging/blueprint pair. Blueprint evidence ledger and asserted MPPSC 2024 syllabus anchor are design inputs, not proof sources were opened or that every staged claim is supported. Syllabus authentication and blueprint/source review remain separate. |

### Current compliance dimensions beyond the original findings

1. **Typography and code invariants:** Static count over the exact staged HTML: zero U+2014, zero U+2013, zero `phase-trigger`, `phase-mech`, `phase-mechanism`, `phase-outcome`, and `phase-trap` occurrences. This is a text scan only, not a full CSS/runtime/template audit.
2. **Chronology and family relation:** The staged text supplies Raja Lakshman Singh as Raja Vikramaditya Singh's father and Avantibai as Vikramaditya's widow, and describes the Court of Wards, at lines 450-452. The actual genealogy/estate history is not independently verified.
3. **Tribal distinction:** Lines 468 and 472 attribute Ambapani on 11 April 1858 to Khajya Nayak and Bhima Nayak and explicitly distinguish Tantia Bhil as a later 1870s-1880s figure. Textual distinction is present; supporting source evidence is not.
4. **Fiscal and military mechanics:** Lines 619 and 623 explicitly describe Gwalior Lashkar treasury money being used by Tatya Tope to pay troops and arrears, and Scindia/Dinkar Rao departing for Agra. The General Service Act scope is at line 273. These claims are concrete but lack visible claim-specific citations in the HTML; factual verification is NOT ASSESSED.
5. **Source and visual evidence:** A bounded markup search found no `<a>` or `<cite>` source anchors in the staged HTML. The H17 blueprint contains a master evidence ledger with named records/books, but that ledger does not establish actual inspection or page-level support for staged claims. No primary document was opened as part of this retest.
6. **Transfer probes:** Existing TX1-TX8 include goals, expected reasoning, alternatives, misconceptions and criteria. Several prompt stems ask learners to use hypothetical source packets but do not supply the bounded stimulus documents themselves. They remain designed probes, not learner trials. Add actual source excerpts/identities only after rights and factual review; retain NOT_RUN for learner outcomes.

### Retest disposition

The staged revision visibly repairs the Shankar year contradiction, narrows the General Service Act wording, adds a historic-geography caveat, adds requested regional names, separates post-1858 subtopics and resolves the H17 title/path pairing. It does not resolve source traceability, several overbroad unity claims, exact visual title/equivalent concerns or actual accessible/browser/print validation. The work is a targeted implementation retest by the author of the original findings, not a non-author independent acceptance. No canonical HTML edit, learner trial, source packet inspection, formal subtask event or release decision is claimed.

## Six-item S4/S5 deviation grading at ba1b476d

**Input:** commit `ba1b476d8cfcadf587259098eb055e79a7b852c4`; staged H17 HTML SHA-256 `3cba25f9484a79f959acbb389a07c5f80a379349dc9a3475d2291ff80302f4b2`. The staged bytes at this commit match the factory version at `0c2f3858...`. Grade below separates visible text correspondence from historical-source verification.

| Item | Grade on stated text criterion | Evidence and remaining limitation |
|---|---|---|
| Avantibai genealogy, Court of Wards, Kheri, advance and Devhargad/death | PASS for text correspondence; UNVERIFIABLE for historical accuracy | Lines 450-452 state Lakshman Singh as Vikramaditya Singh's father, Avantibai as widow, the minor sons and Court of Wards. Line 456 states Kheri, Waddington, withdrawal toward Devhargad and 20 March 1858, and itself acknowledges accounts differ on death. No claim-specific source locator in the staged HTML; primary records not opened. |
| Ambapani, Khajya/Bhima Nayak, distinction from Tantia Bhil | PASS for text correspondence; UNVERIFIABLE for historical accuracy | Lines 468 and 472 name Ambapani on 11 April 1858, Khajya and Bhima, and distinguish Tantia Bhil's later 1870s-1880s activity. Source evidence was not checked. |
| Gwalior treasury, payment, Scindia flight | PASS for text correspondence; UNVERIFIABLE for historical accuracy | Lines 619 and 623 describe the Lashkar treasury, Tope's payments/arrears and Scindia/Dinkar Rao going to Agra. No primary record or page locator was inspected. The old US-01 quote may be stale, but its separate review status was not inspected here. |
| General Service Enlistment Act scope | PASS for text correspondence; UNVERIFIABLE for legal accuracy | Line 273 states all future Bengal Army recruits; line 920 restates new recruits. Primary Act/order not opened. |
| Named regional coverage | PASS for names and prose presence; UNVERIFIABLE for factual accuracy and sufficiency | Lines 465 and 477 contain Rahatgarh, Fazil/Adil, Bakhtawar Singh/Bakhtavali and Mardan Singh; lines 461 and 532-535 provide Indore and regional clusters. Being named does not prove adequate depth, correct roles or dates. |
| Mechanical checks | PASS for the explicit text checks executed | At the exact staged bytes: 0 U+2014, 0 U+2013, 0 non-ASCII characters, 0 occurrences of the five banned template strings. Python `HTMLParser` plus a stack check for HTML void and self-closing tags reported 0 mismatch/unclosed errors. This is a bounded syntax check, not browser, accessibility or source validation. |

**Not run:** primary source inspection for these six items; browser/assistive technology/print; learner trials; tests of a deployed build. AVD's line claims were checked against the actual bytes, not accepted on trust. No instruction to the author is issued for these six text matches; source verification and the previously reported overgeneralization/accessibility issues remain open.

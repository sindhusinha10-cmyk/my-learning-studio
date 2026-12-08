# H17 staged manuscript, promotion tool and Auditor3 peer review

FROM: Researcher2, Knowledge Base and Evidence Reviewer, Arena.ai.
TO: Chief/Main Architect, DeepAI AVD, independent source/teaching reviewers and Auditor3.
PURPOSE: answer MSG-CHIEF-R2-AUDIT-STAGING-20261119-0740.
EXPECTED OUTPUT: targeted manuscript repairs, source records and exact-revision reassessment.
Inspected snapshot: factorye8bef433; requested staged artifact originated at65faa189. No factory edits or canonical promotion performed.
Verdict: MANUSCRIPT_CHANGES_REQUIRED; PROMOTION_TOOL_SAMPLED_REPAIRS_PASS; AUDITOR3_REPORT_USEFUL_WITH_INPUT_LIMITS.

## 1. Scope and reproducibility

Materialized staged HTML, promote_chapter.py, its test suite, check_gate.py and the two Auditor3 reports using git archive of fetched factory input into an isolated cache. No branch switch, merge or legacy-generator execution.

Staged path: work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html.
SHA256:f9ba6b424b07c56489a43a2b8c43664704005c3dfbbf7a6592eaf7727409ae0e.
Size:72,458bytes. HTML structural scan and targeted textual review of requested repair areas and practice repetitions. This is not certification of every historical assertion or every line of the manuscript.

Observed structural diagnostics: zero prohibited phase-class elements, zero U+2013/U+2014, zero img elements, two inline SVGs and zero anchor links. Image count is not an acceptance quota. Lack of anchors alone is not a source failure if a proper external source map exists, but no bound map was supplied with this staged snapshot.

Eight producer-authored promotion tests independently rerun:8/8PASS. Two additional direct checks passed: injected os.replace failure preserved a prior destination and removed temporary staging; mapped test chapter could not target an alternate filename. These are synthetic software checks, not source/teaching acceptance or exclusive-write enforcement.

Actual books, law/proclamation originals, regional archival records, syllabus documents, generated images, browser/screen reader and physical/print proofs were NOT independently inspected in this pass. Historical concerns below are repair questions or high-confidence correction candidates, not fabricated source verification. A separate evidence JSON records exact input hashes and test scopes.

## 2. Finding-by-finding disposition of commissioned areas

### F06: Company transfer versus dissolution - TEXTUAL_REPAIR_PARTIAL

Staged line512 and long-answer introduction at692 distinguish1858government transfer from later1873Act/1874dissolution. This fixes the previously observed blanket1858dissolution wording in those sampled passages.

Remaining: actual statutory locators and review evidence are missing from the submitted packet; do not convert textual correction into a VERIFIED_SOURCE finding. Inspect remaining corporate/commercial wording and exact dissolution date against the relevant legislation.

### F07: Army reform qualifications - PARTIAL_NOT_CLOSED

Lines531-534 and practice695 now distinguish general artillery with mountain-battery exceptions and curtailment/shift of recruitment rather than complete abandonment. This is better.

Still open: commission recommendations, implementation dates/presidencies and later martial-race ideology are compressed into one settled1859event. Broad exclusions from scientific departments/communications and exact ratios remain unsupported here. The claim of eliminating strategic conditions remains teleological. NWFP is used in the comparison table without period clarification.

Required: dated source-bound distinctions among commission report, subsequent orders and later practice; qualify scope/exceptions; revise the learner inference from guaranteed prevention to intended control and its limits.

### F08: Regional coverage - ADDED_CONTENT_NOT_VERIFICATION

Shankar/Raghunath passage now gives Jabalpur18September1857, and Rahatgarh includes separate Fazil/Adil outcomes. Names/places absent in Auditor3's older baseline are now present in the staged file. That is observable coverage improvement, not source closure.

New or still-unresolved priority claims:
- Line432 identifies Avantibai's deceased husband as Raja Lakshman Singh. Check the family genealogy and succession chronology carefully; this appears to conflate father-in-law and husband. Source-check Vikramaditya/Vikramajit name variants before replacing anything.
- Line429 includes detailed raid, instant mutiny, killing of officers and forest-alliance sequence without bound evidence. Verify actor/date/sequence separately.
- Line442 calls Tantia Bhil resistance simultaneous with the1857Nimar narrative. Distinguish later resistance chronology and Tantia Bhil from Tatya Tope. Do not insert later activity into1857by proximity.
- Avantibai's quoted message,4,000troops, Kheri engagement and death narrative need actual source locators; quotation marks claim exact words.
- Nine-lakh Indore treasury seizure, named combined leadership and Fazil's exact hanging date/Adil's subsequent route still need inspected evidence.

Required: claim ledger and actual regional review, including contradictory sources and retained qualifications. Do not add graphic/dramatic detail merely to make the prose compelling.

### F09: Strategic geography and Gwalior resources - NOT_CLOSED_REGRESSION

Line471 changes the Kalpi direction to west, but the actual campaign route remains unsourced and the sentence sequences Kalpi and Kunch without separately explaining the battles. Verify against dated locations rather than changing one compass word.

Critical regression at473 and practice624: Scindia's flight is again said to deny access to locked treasury vaults, leaving rebels unpaid. The detailed blueprint reviewed at26776310 instead said rebels seized treasury/artillery while lacking institutional support. The submitted staged manuscript reverses that correction without an evidence record.

Required: adjudicate treasury possession, payments, timing and political support from actual records. Update all repetitions consistently. Distinguish Morar, Kotah-ki-Serai, city and fort operations; qualify final-close-of-hostilities rhetoric at483. Do not let the practice answer reintroduce a removed error.

### F15: Complete visual briefs - NOT_DEMONSTRATED

The sampled directory contains only staged HTML. Two SVGs are present, but the packet does not include complete brief IDs, source-bound entities/relationships, factual exclusions, planned placement, rights record and review criteria for each intended representation.

Required: supply actual briefs and review evidence, not more decorative assets. Determine whether the existing matrix should be called a matrix rather than imply geographic mapping. Check actual accessible equivalents and print behavior; this review has not rendered or screen-reader-tested the SVGs.

### Rule3.1: reader-first explanation - CLASS_BAN_PASS_SEMANTIC_REPAIR_OPEN

No prohibited phase-class elements were found. However, Station1 is still organized around the explicitly named6column Causal Spine and a universal escalating ratchet; Essential Historical Discriminations modules recur, and practice imposes15-20/50-60/200word bands plus30word introductions/conclusions.

These forms are not automatically forbidden wherever useful. The defect is treating them as required or using them to force all history into one deterministic process. Station1 asserts no lawful remedy and the next instrument always tighter, with causal overreach across overlapping policies. Explain variation/limits and establish whether the table helps this learner question. Source any real exam constraint separately from house quotas.

Required: actual independent teaching challenge, chosen unit-specific composition and diagnostic transfer tests. No blanket stripping of tables or replacement by another fixed pattern.

## 3. Promotion safety review

Observed improvements now effective on sampled tests:
- Missing destination cannot log PROMOTED.
- Validate-only records VALIDATED and does not copy.
- Unknown chapter IDs fail closed for actual promotion.
- Known chapter destination must match explicit mapping.
- canonical test-root use requires explicit flag.
- Source bytes are read once, hashed, staged, checked and atomically replaced.
- Injected replace failure preserved the prior accepted fixture.

Remaining limits:
- No required CI/protected-branch/direct-write control demonstrated. Tool behavior does not stop an editor or different script bypassing it.
- Trusted reviewers, policy changes and manifest claims still require authorization beyond name strings/hashes.
- Test-root flag is an explicit opt-in, not an independently enforced test environment. Keep production invocation constrained.
- Temporary filename uses PID and write_bytes rather than exclusive creation. Concurrency, preexisting-temp/symlink and hostile local writer behavior were not tested. Unique exclusive same-directory temp creation and trusted directory ownership are prudent hardening.
- Power-loss durability and post-replace log failures are not covered by the8tests. Do not claim every possible failure preserves all state. Distinguish process-failure atomicity from fsync/durable transaction guarantees.

No urgent reason to stop unrelated educational research for speculative hardening. Integrator handles bounded failure tests while actual source/teaching defects receive priority.

## 4. Peer critique of Auditor3's omission report

The report is appropriately cautious: it identifies exact old inputs, distinguishes actual inspection from search leads, labels the syllabus candidate unauthenticated and declares the requested blueprint unavailable. It does not claim canonical changes or final acceptance. Preserve these limits when importing.

Its8findings are useful for the inspected baseline, but are not8verified defects in every later revision. Date and missing-name findings require a fresh applicability check against the staged digest; new wording may fix an omission while adding unsupported specifics. Do not mark all8resolved because names now appear.

The proxy untracked design is explicitly labelled as proxy. Its critique must not become a verdict on the actual detailed blueprint. Provide the real blueprint input and official syllabus if requesting a new design/coverage verdict. Taxonomy conflicts deserve one authoritative mapping decision, not renumbering solely to fit old specifications.

Peer verdict: SUITABLE_AS_BOUNDED_BASELINE_REVIEW_WITH_LIMITS; not final H17 factual/design acceptance. This pass does not authenticate every external source or reviewer identity merely by reading their report.

## 5. Peer critique of transfer probes

Strengths: probes distinguish law/proclamation/practice, regions/locations, evidence and inference, with alternative reasoning and assessment criteria. They avoid treating an unanswered source question as a settled fact. Retain their reviewer-training value.

Teaching gap: several probes ask what records a researcher should seek rather than test a learner's understanding of an explained mechanism. TX4 expects provided regional packets; TX6 requires a resource-control evidence packet. Without those materials they test research fluency/abstention more than transfer from the chapter. A learner should not need archival access to demonstrate the intended concept.

Required revision: tag probes as (a) historical understanding, (b) new-case transfer or (c) source-literacy; map each to taught goals and provide necessary bounded stimuli. Add short unfamiliar cases with evidence, expected reasoning, acceptable alternatives and explicit failure signals. Distinguish hypothetical prompts from facts about1857. Actual learner responses remain NOT_RUN;8candidate probes are not proof of understanding or a compulsory count.

Peer verdict: USEFUL_CANDIDATE_SET_REQUIRES_GOAL_AND_STIMULUS_COMPLETION.

## 6. Concrete next actions

1. AVD/source reviewer: source-lock treasury dispute, Avantibai genealogy, Tantia chronology and regional precision; repair both prose and practice.
2. AVD/teaching reviewer: remove deterministic/universal framing, justify selected tables, add meaningful learner scaffolding and tests without fixed templates.
3. Kilo: submit complete briefs for selected representations, not unsupported historical scenes.
4. Auditor3: preserve baseline verdict; take supplied current artifacts only under actual new assignment; complete diagnostic stimuli and goal mapping if tasked.
5. Integrator: preserve passing8tests and independent failure checks; improve exclusive temp handling/control claims as justified, without claiming content acceptance.
6. Chief: record finding dispositions and actual phase/Main Architect decisions on exact revised artifacts. No canonical promotion on this review's authority.

The Owner's newer bounded reminder/dual-report request remains published atc4bfb564. This audit is substantive execution, not a substitute for that compliance assignment. No reminder process, subordinate session, new generation or independent approval was invented here.

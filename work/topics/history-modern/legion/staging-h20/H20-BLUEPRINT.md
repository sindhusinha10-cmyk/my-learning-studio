# H20 Blueprint: The Gandhian Era and Mass Movements (1907-1942)

Blueprint ID: H20-B1-001. Author: Blueprint Architect B1, DeepAI Legion Stream B, chapter H20.
Status: DRAFT_FOR_INDEPENDENT_REVIEW. Production staging only; no canonical file is touched by this document.
Machine-readable mirror: `H20-BLUEPRINT-STRUCTURE.json` (same folder, same section IDs).
Output contract for this lane: this file plus the JSON mirror. Nothing else was written.

## 0. Inputs actually read for this blueprint

| Input | Used for |
|---|---|
| `staging-h20/P0-CHARTER.md` | goals G1-G5, boundary, bridge ownership, H21-H24 contract, R-L03 resolution |
| `staging-h20/dossiers/D1-NATIONAL-NARRATIVE.md` | 160 national claims, phase detail, date-function matrix, defects |
| `staging-h20/dossiers/D2-MP-PARTICIPATION.md` | 57 MP rows with VERIFIED / VERIFIED-LOCAL / LEAD-UNVERIFIED status |
| `staging-h20/P1-SOURCE-INTAKE.md` | per-edition locators, hashes, rights and watermark rules |
| `staging-h20/S4-CHAPTER-AUDIT.md` | structural audit, CSS and print conventions, target skeleton, two factual defects |
| `staging-h20/H20-CLAIM-COVERAGE.tsv` | claim IDs, confidence, gap notes (190 rows: 160 national, 30 MP) |
| `staging-h20/LEDGER-NOTES.md` | L-01 to L-06 known defects and divergences |
| `history/speckit/SPEC-HIS-H20-gandhian-era-mass-movements.md` | section skeleton and acceptance gates |

## 1. Format resolution (R-L03): what the reader surface is, and what it is not

Owner correction is non-negotiable and this blueprint follows it.

REJECTED for the reader surface:

1. Compulsory Trigger / Mechanism / Outcome / Exam Trap boxes per station.
2. Word caps and fixed per-section word quotas.
3. Model-answer bands (3-marker, 5-marker, 11-marker) printed as fill-in templates.
4. Fixed visual quotas, including any "N callouts per section" rule.
5. S4's target skeleton instruction that each station carry "exactly four phase divs in the order trigger, mechanism, outcome, trap". That instruction is explicitly REJECTED for the reader surface. S4's own prose warns that six identical stations read as one template instance six times; a compulsory four-box body guarantees exactly that failure.
6. Any statement that the chapter "must" carry one figure per station group. Visuals are justified per learner question, and "no visual" is a valid answer (see section 6, NV-01 to NV-05).

ADOPTED from S4 (technical conventions only, no lesson-box mandate):

1. One `<style>` block, no script, no external CSS, print block copied from the H16/H17 pattern with `print-color-adjust: exact` on `th`.
2. Header contract: `p.kicker`, `h1`, one orientation paragraph, then `div.meta-strip` carrying the syllabus anchor.
3. `footer.source-strip` naming canonical works only (author, title, edition, publisher), never a scan or a watermark string (P1 section 4.3).
4. `figure.svg-wrap` for inline SVG and `figure.plate-wrap` for image plates, each with `figcaption` and each followed by `div.sr-only.visual-twin` carrying the semantic text equivalent.
5. Station identity: `section` with a stable anchor id, a `p.station-id` line, then an `h2`. Legacy anchors preserved (section 3.1 below).
6. `<strong>` and `<em>` instead of `<b>` and `<i>`; `h4` styling and `ul`/`ol`/`li` spacing rules imported from the sibling stylesheet.
7. Page-break rules: `page-break-inside: avoid` on station, figure, table and the closing blocks; A4 proof must not split a table row block.

INTERNAL DRAFTING DISCIPLINE (not printed): trigger, mechanism, outcome and exam nuance remain the four questions every author must be able to answer before writing a paragraph. The author keeps them in mind; the reader gets prose, tiered headings, lists, tables, timelines and justified figures.

## 2. Reader-surface design contract

### 2.1 Heading tiers

- `h2`: one per section, numbered, assertive, and readable as a table-of-contents line. No generic labels such as "Introduction" or "Overview".
- `h3`: the analytical joints of the section, phrased as claims or questions, for example "Why the second league had 200 branches and the first had six".
- `h4`: only for statutory mechanisms, lists of demands, and single-clause exam clauses nested under an `h3`. Maximum two `h4` per `h3`.
- No `h5`. If a thought needs a sixth level, it belongs in prose.

### 2.2 Prose rules

- Paragraphs of three to six sentences; no monolithic walls. A legal or historical phase is broken at each change of actor, arena or date function.
- Every section carries at least one region of structured text (numbered list, table, stepper) where enumeration genuinely helps, and no section is forced to carry one where it does not.
- Numbers are written with their function attached: "379 identified dead, the official figure" is acceptable; a bare 379 is not.
- Where sources diverge, one crisp sentence names the divergence and then teaches the defensible reading. Silent harmonisation is a defect (L-04).

### 2.3 What each section must leave the learner able to do

Not "recall the box", but: place the phase in the sequence, name the mechanism that made it work or fail, name the social streams that carried it, and name the one nuance MPPSC tests. Section 11 teaches this reasoning explicitly instead of printing answer bands.

## 3. Section plan

### 3.1 Section register and anchors

Twelve sections. Eleven on the reader surface plus the companion. Anchors are lowercase and semantic; the six old anchors `h20-s1` to `h20-s6` survive as empty legacy spans inside the nearest surviving section so existing deep links still land somewhere sensible.

| # | Section ID | HTML id | Legacy anchors kept | Final h2 heading | Lane | Target words (range, not cap) |
|---|---|---|---|---|---|---|
| 1 | H20-BRIDGE | `h20-bridge` | none | 1. The Bridge Years, 1907-1915: Repression, Home Rule and the Lucknow Turn | L-A | 700 to 850 |
| 2 | H20-LAB | `h20-lab` | `h20-s1` | 2. The Method Is Built Locally: Champaran, Ahmedabad and Kheda, 1917-1918 | L-A | 750 to 900 |
| 3 | H20-1919 | `h20-rowlatt-1919` | `h20-s2` | 3. The Black Act and the Bagh: Rowlatt, Jallianwala and the Failure of Inquiry, 1919 | L-A | 800 to 950 |
| 4 | H20-KHILAFAT | `h20-khilafat-ncm` | `h20-s3` | 4. Two Movements, One Programme: Khilafat and Non-Cooperation, 1919-1922 | L-B | 850 to 1,000 |
| 5 | H20-SWARAJISTS | `h20-swarajists` | `h20-s4` | 5. Councils as an Arena: Swarajists, No-Changers and the Case for Entry, 1922-1926 | L-B | 600 to 750 |
| 6 | H20-SIMON | `h20-simon-purna` | none | 6. From Statutory Commission to Purna Swaraj: Simon, the Nehru Report and Lahore, 1927-1930 | L-B | 700 to 850 |
| 7 | H20-CDM | `h20-cdm-poona` | `h20-s5` | 7. Salt as Leverage: Civil Disobedience, Bargaining and the Poona Pact, 1930-1934 | L-C | 1,000 to 1,200 |
| 8 | H20-ACT1935 | `h20-act-1935-ministries` | none | 8. A Constitution Without Power: The 1935 Act, the 1937 Ministries and the 1939 Break | L-C | 650 to 800 |
| 9 | H20-QUIT | `h20-quit-india` | `h20-s6` | 9. Do or Die: The 1942 Resolution, Its Suppression and Its Afterlife, 1942-1944 | L-C | 800 to 950 |
| 10 | H20-MP | `h20-mp` | none | 10. Madhya Pradesh in the Gandhian Era: What the Sources Establish | L-D | 700 to 900 |
| 11 | H20-SYNTHESIS | `h20-synthesis` | none | 11. Reading the Record: How to Reason Across Phases, Dates and Divergence | L-D | 650 to 800 |
| 12 | H20-COMPANION | `h20-companion` | none | 12. Revision Companion: The Chapter in One Sitting | L-D | 800 to 1,000 |

Body total target: 9,000 to 10,950 words including the companion (the sum of the twelve section ranges), against the current draft's roughly 2,700. This is a range for a 35-year span with a state section, not a cap and not a quota per heading. S4 recorded the draft as under-weight by at least 40 per cent; the range corrects that without padding. A section that earns more words by carrying new sourced detail may exceed its range and must record why in the lane's claims footer.

### 3.2 Section 1: H20-BRIDGE (L-A)

- Final heading: 1. The Bridge Years, 1907-1915: Repression, Home Rule and the Lucknow Turn.
- Purpose: H19 ends at Surat in December 1907 and H20's old draft opened at 9 January 1915, leaving eight unclaimed years. This section fills that gap and supplies the constitutional furniture (Montagu, Montford, 1919 Act) that section 3 and section 4 depend on. It is one section, not a preface.
- Learner question: what had already failed, and what had already been conceded, before Gandhi had a mass base?
- Required tiering (h3): "The split, and the five laws that followed"; "Wartime repression: the Defence of India Act and the men it interned"; "The overseas plan that failed: Ghadr, Komagata Maru and 21 February 1915"; "Two leagues, two headquarters, two dates"; "Lucknow 1916 did two different things"; "The constitutional answer, 1917-1919".
- Claims drawn on: H20-N-001, N-002, N-003, N-004, N-005, N-006, N-007, N-008, N-009, N-010, N-011, N-012, N-013, N-014, N-015, N-016, N-017, N-018, N-019, N-020, N-021, N-022, N-023, N-024, N-025.
- Unresolved, must be written around: N-003 (the five laws are counted but their statute names were not read; write "five new laws between 1907 and 1911" and name no statute). N-004 (the conviction year is implied, not printed; state "sentenced in 1908" only as an inferable sequence, or say "after his trial" and let the Mandalay sentence carry the fact). N-010 is a plan, not an event; N-011 is a separate occurrence and must not be merged with it.
- Cross-referenced instead of duplicated: H19 tail (Surat split detail, one link sentence, no re-teaching); H21 (organized revolutionary work after 1915, one forward sentence); H23 and H24 (nothing beyond 1942 except a single forward pointer); H22 (peasant and tribal analysis of the wartime years is not developed here).
- Visuals: T-01 only. No inline SVG. Justification in section 6, NV-01 pattern.
- Boundary note: the Montagu statement (20 August 1917), the Montford report (July 1918) and the Act of 1919 sit here because they are the bridge's output. They must not also be developed in section 3, which uses them only as the immediate pre-history of Rowlatt.

### 3.3 Section 2: H20-LAB (L-A)

- Final heading: 2. The Method Is Built Locally: Champaran, Ahmedabad and Kheda, 1917-1918.
- Purpose: three local campaigns are the laboratory in which the Gandhian repertoire was assembled. Each added one instrument; the constant was the sequence of enquiry, limited demand, arbitration, follow-up. This section is where the learner first meets method as method, not as a series of victories.
- Learner question: which single instrument did each campaign add, and what stayed constant across all three?
- Required tiering (h3): "A year of deliberate silence"; "Champaran: the order that was defied"; "Ahmedabad: the fast as a bargaining instrument"; "Kheda: withholding revenue without withholding discipline"; "What the three campaigns transferred, and what they did not demand".
- Claims drawn on: H20-N-026, N-027, N-028, N-029, N-030, N-033, N-034, N-035, N-037, N-038, N-039, N-160.
- Conditional claims (may be used only with an in-text MED marker or dropped): N-031 (day-level Champaran dates), N-032 (the 1918 agrarian statute), N-036 (day-level Ahmedabad dates).
- Unresolved, must be written around: the label "Gandhi's first non-cooperation" for Kheda is contested and is not a coverage row. S4 flagged it; D1's trap block reports it as conventional exam shorthand. Resolution: write "often labelled in exam shorthand as the first non-cooperation campaign" and immediately give the sourced mechanism (revenue withheld, remission promised under the Revenue Code). Do not print the label as an unattributed fact. Also unresolved: the exact arrival day of 9 January 1915 and the Pravasi Bharatiya Divas detail have no coverage row; print "January 1915" (N-026) and, if the day is wanted, require a new row before print.
- Cross-referenced instead of duplicated: H22 (peasant grievance analysis and the tinkathia system as an agrarian structure); H26 (no MP content here at all).
- Visuals: FIG H20.1 (method triad). Why here: the learner question is a comparison plus a constant, which prose alone makes the reader assemble.

### 3.4 Section 3: H20-1919 (L-A)

- Final heading: 3. The Black Act and the Bagh: Rowlatt, Jallianwala and the Failure of Inquiry, 1919.
- Purpose: 1919 is the hinge from petitioning to mass non-cooperation. The section must carry the statutory mechanism, the April sequence with its three distinct dates, the casualty figures as a pair, and the inquiry outcome stated accurately, since the draft's Hunter sentence is a mark-losing error (correction C-01).
- Learner question: why did a law that was never used against most of its opponents destroy the credibility of the constitutional method?
- Required tiering (h3): "What the Act actually allowed"; "Every elected Indian member voted against it"; "The April sequence: launch, massacre, withdrawal"; "After the firing: martial law, honours and the price of inquiry"; "The Indemnity Act, not the report, is the scandal"; "What 1919 transferred to 1920".
- Claims drawn on: H20-N-040, N-041, N-042, N-043, N-044, N-045, N-046, N-047, N-048, N-049, N-052, N-053.
- Conditional claims (divergence, must be printed with disclosure): N-050 and N-051 (Kaiser-i-Hind placement), N-054 (Morning Post collection).
- Unresolved, must be written around: the casualty figures cannot be given as one number. N-049 requires the official pair plus the Congress estimate in the same sentence or the same table cell. The Morning Post figure contradicts itself inside one chapter, so the text says "a public subscription in Britain" and prints no amount, or prints both with the contradiction named.
- Cross-referenced instead of duplicated: H21 (the revolutionary turn after 1919 and Bhagat Singh's later presence, one sentence only); H22 (Punjab agrarian distress and recruitment pressure are named, not analysed).
- Visuals: T-02 (date-function table). No separate Hunter SVG, see NV-01.

### 3.5 Section 4: H20-KHILAFAT (L-B)

- Final heading: 4. Two Movements, One Programme: Khilafat and Non-Cooperation, 1919-1922.
- Purpose: the first nationwide mass movement. The section must keep three things apart that the draft flattens: the Khilafat occasion, the Congress method, and the parallel Akali and peasant strands. It must also present three defensible launch dates by body rather than one "start".
- Learner question: how did a religious grievance become the vehicle for a political general strike, and who actually launched what on which date?
- Required tiering (h3): "The Khalifa as a political fact"; "Three bodies, three launch dates"; "What the programme asked people to give up"; "Nagpur December 1920: the creed changes"; "Who moved, and who left"; "Chauri Chaura and the order to stop"; "Three explanations for one withdrawal".
- Claims drawn on: H20-N-055, N-056, N-057, N-058, N-059, N-060, N-061, N-062, N-063, N-065, N-066, N-067, N-068, N-158.
- Conditional claims: N-064 (Bardoli CWC meeting, February 1922; the day is not printed, so no day).
- Unresolved, must be written around: the withdrawal has three competing explanations (violence, doctrine, fatigue plus the collapse of the Khilafat theme). Any single-cause statement is incomplete. The Khilafat collapse (November 1922, abolition 1924) is a separate cause from Chauri Chaura and must not be narrated as its consequence.
- Cross-referenced instead of duplicated: H22 (peasant and tribal participation in 1920-22, trade union organisation); H21 (no revolutionary content).
- Visuals: T-03 (three-body launch table). The three-date confusion is enumerative, not relational, so a table beats a diagram.

### 3.6 Section 5: H20-SWARAJISTS (L-B)

- Final heading: 5. Councils as an Arena: Swarajists, No-Changers and the Case for Entry, 1922-1926.
- Purpose: the interlude that kept the organisation alive while the mass phase was suspended. The teaching point is institutional: a defeat at Gaya produced a party, and the party was later readmitted, which is not a 1907-style rupture (N-159).
- Learner question: why did council entry split the leadership without splitting the organisation?
- Required tiering (h3): "After the arrests: the transitional argument"; "Gaya 1922: the defeat, then the secession"; "The 1923 compromise and what the Swarajists won"; "Council work: the ceiling of obstruction"; "Constructive work as preparation, and its recorded limits".
- Claims drawn on: H20-N-069, N-070, N-071, N-072, N-073, N-074, N-075, N-159.
- Unresolved, must be written around: the brief's ambiguous session list ("Madras/Gaya/City Congress"). Resolved here and binding on authors: Gaya is December 1922; Delhi is a compromise meeting of September 1923, not a session; Madras is December 1927 and belongs to section 6. No session may be invented to fill the third slot.
- Cross-referenced instead of duplicated: H22 (No-Changer constructive work among tribals and lower castes belongs there as organisation analysis; here it is one paragraph of preparation). MP hook: the Central Provinces assembly majority (N-072) is stated once, here, and section 10 refers back to it in a clause rather than repeating the numbers.
- Visuals: none. See NV-02 pattern: the content is a two-position argument plus a seat count, which prose and one sentence of numbers carry better than a diagram.

### 3.7 Section 6: H20-SIMON (L-B)

- Final heading: 6. From Statutory Commission to Purna Swaraj: Simon, the Nehru Report and Lahore, 1927-1930.
- Purpose: the constitutional track and the street track converge. The section must hold four documents (Simon appointment, Nehru Report, Jinnah's points, the Lahore resolution) and four functions (appointment, arrival, report, resolution) without collapsing them.
- Learner question: why did the constitutional route produce a demand it was designed to avoid?
- Required tiering (h3): "Seven members, none of them Indian"; "The report nobody waited for"; "What the Nehru Report conceded and to whom"; "Three documents, three dates: Delhi Proposals, Jinnah's amendments, Fourteen Points"; "Lahore December 1929: resolution, flag, pledge"; "26 January 1930 is neither the resolution nor the march".
- Claims drawn on: H20-N-076, N-077, N-078, N-079, N-080, N-081, N-082, N-084, N-085, N-086, N-087, N-088, N-089, N-090, N-091, N-092.
- Conditional claims: N-083 (Nehru Report month, August 1928, MED from a different edition); N-157 (the 26 January 1950 commencement as a deliberate later echo, HIGH but not a page-locator claim, so it is printed as an attributed observation and never as a locator).
- Unresolved, must be written around: the Nehru Report's communal sticking point is precise (joint electorates with reservation only in minority provinces) and is routinely lost in summary. If the month is printed at all it carries the MED marker; otherwise write "1928" and let the Calcutta consideration carry the sequence.
- Cross-referenced instead of duplicated: H21 (the Saunders killing and the revolutionary response to Lajpat Rai's death, one sentence, no development).
- Visuals: none inline. The four-document sequence is a table candidate only if the author cannot keep the dates straight in prose; if used it is T-06 in the companion (section 12) rather than in the body.

### 3.8 Section 7: H20-CDM (L-C)

- Final heading: 7. Salt as Leverage: Civil Disobedience, Bargaining and the Poona Pact, 1930-1934.
- Purpose: the largest section, because it carries the movement's mechanism, its regional forms, its negotiated suspension, its second phase and the Poona Pact. Three distinct closures must be visible: negotiated suspension in 1931, unilateral resumption in 1932, final withdrawal in 1934.
- Learner question: why salt, what did the march actually do, and why did the movement end three times?
- Required tiering (h3): "Eleven demands and one choice"; "The march: letter, walk, breach"; "After the arrest: the no-tax phase and the forests"; "Regional forms that MPPSC asks for"; "The pact of 1931: what each side gave"; "Karachi 1931: the first statement of what swaraj meant"; "Three conferences, three outcomes"; "Resumption 1932 and the second phase"; "The Award, the fast and the Poona Pact"; "What the Pact did and did not settle".
- Claims drawn on: H20-N-093, N-094, N-095, N-096, N-098, N-099, N-100, N-101, N-102, N-103, N-104, N-105, N-106, N-109, N-110, N-111, N-112, N-113, N-114, N-115, N-116, N-117, N-118, N-119, N-120, N-121, N-122.
- Conditional claims (all divergence or contest): N-097 (arrest date), N-107 and N-108 (pact signing date).
- Unresolved, must be written around: the pact signing day is contested between 14 February 1931 in Spectrum and 5 March 1931 in standard references. Print 5 March 1931 as the examination answer, then one sentence naming Spectrum's 14 February. The arrest day is contested between 4 and 5 May 1930: print 4 May 1930 with the standard-chronology variant named once, not in every mention. The second-phase arrest figure (about 80,000 in four months) belongs to 1932, never to 1930.
- Cross-referenced instead of duplicated: H22 (no-rent campaigns and forest-rights analysis); H21 (Chittagong raid is named as a regional form and handed to H21 in one clause); H26 (MP jungle satyagraha detail).
- Visuals: STEP H20.2 (the march in five moves), T-05 (Award and Pact numbers), FIG H20.2 (closure types and re-mobilization) at the section's end.
- Trap that must survive revision: April 1934 is a withdrawal, not a consequence of the Poona Pact.

### 3.9 Section 8: H20-ACT1935 (L-C)

- Final heading: 8. A Constitution Without Power: The 1935 Act, the 1937 Ministries and the 1939 Break.
- Purpose: compressed deliberately. Constitutional architecture belongs to the polity lane; this section teaches only what the national movement did with the Act: reject it, contest the elections, work the ministries, resign over the war.
- Learner question: why did a bigger electorate and real ministries still leave the Congress unsatisfied?
- Required tiering (h3): "Four provisions, three of them inoperative"; "The second-stage debate: office as tactic"; "1937: the numbers that matter"; "What the ministries did, and what they could not do"; "Tripuri 1939 and the break over federation and war".
- Claims drawn on: H20-N-123, N-124, N-125, N-126, N-127, N-128, N-129, N-131, N-132, N-133, N-134, N-135, N-136, N-137, N-138, N-140, N-141.
- Conditional claims: N-130 (Faizpur date defect), N-139 (resignation spread), N-156 (LOW, constitutional-source proposition).
- Unresolved, must be written around: Faizpur is December 1936, not late 1937 as one printing has it; the source defect is disclosed in a clause, not repeated as a fact. The resignations sit in October 1939 with a spread to mid-November; day-level precision is not available. N-156 is LOW confidence and may only appear as an attributed proposition with no page locator, or not at all.
- Cross-referenced instead of duplicated: the polity lane for federalism, the three lists, emergency provisions and dyarchy levels; H23 for everything Bose did after Tripuri; H24 for the 1946-50 constitutional translation.
- Visuals: T-04 (architecture table, four blocks). No SVG, see NV-02.

### 3.10 Section 9: H20-QUIT (L-C)

- Final heading: 9. Do or Die: The 1942 Resolution, Its Suppression and Its Afterlife.
- Purpose: the movement with no central command, and the clearest case in the chapter where a decision, a ratification and an arrest are three different events on three different dates.
- Learner question: why did the most explosive movement of the era begin with a resolution nobody could implement?
- Required tiering (h3): "Five pressures, one decision"; "Wardha, Gowalia Tank, and the night of 9 August"; "The instructions that were read but never issued"; "Who moved after the leaders were gone"; "Parallel governments: where they were and where they were not"; "Who did not join, and why that is an exam point"; "Repression, and the difference between three numbers".
- Claims drawn on: H20-N-142, N-143, N-144, N-145, N-146, N-147, N-148, N-149, N-150, N-151, N-152, N-154.
- Conditional claims: N-153 (the 1943 Bengal famine, one attributed clause and a H23 pointer).
- Unresolved, must be written around: the instructions were read out and never formally issued (N-145). That is the analytical point behind the absence of central command, not a footnote. The three numbers 379 (Jallianwala official dead), 10,000 (Quit India repression deaths) and 1.5 to 3 million (Bengal famine) belong to three different events and must never be placed in one comparison.
- Cross-referenced instead of duplicated: H23 (INA, postwar trials, 1945-46); H24 (independence and partition); H26 (MP tribal fighters in 1942); H22 (peasant participation analysis).
- Visuals: STEP H20.3 (decision chain). T-05b (parallel governments, place and period only) is optional and must not include any MP princely state (see section 3.12).

### 3.11 Section 10: H20-MP (L-D)

Full design in section 4 below. Section ID H20-MP, heading "10. Madhya Pradesh in the Gandhian Era: What the Sources Establish", target 700 to 900 words, claims M-001 to M-006 plus the flagged local subset, cross-references to H22, H23, H24 and H26, visual FIG H20.3 plus T-06 and T-07.

### 3.12 Section 11: H20-SYNTHESIS (L-D)

- Final heading: 11. Reading the Record: How to Reason Across Phases, Dates and Divergence.
- Purpose: teach the reasoning the chapter has been demonstrating, without printing model-answer bands or fill-in templates. A candidate who has read sections 1 to 10 should be able to build a 5-marker or 11-marker answer from the chapter's own material; the chapter says how, not what to copy.
- Learner question: given an unfamiliar question on this period, how do I decide what to select, how deep to go, and what to do with two conflicting dates?
- Required tiering (h3): "Diagnose the question before recalling the content"; "Four kinds of question this period actually asks"; "Choosing evidence by function, not by chapter order"; "Two dates, one sentence: the disclosure habit"; "Where a diagram helps an answer and where it wastes a page"; "The three errors that cost most in this unit".
- Claims drawn on: citation only. This section introduces no fact that is not already stated in sections 1 to 10. Permitted claim IDs: any H20-N or H20-M ID already used by a reader-surface section, cited for selection and not for new detail.
- Prohibitions specific to this section: no "3-marker model answer", no "11-marker model answer", no band descriptors, no "write these five points" fill-in scaffolding, no mark-allocation table. The teaching device is worked reasoning from the chapter's own sentences, plus a short list of structural errors (date-function confusion, single-cause explanations for withdrawals, and treating one phase's participation pattern as another's).
- Visuals: none. A table of "question type to evidence function" is permitted only if it lists functions rather than model answers; that table is T-07 in the companion, not here.

### 3.13 Section 12: H20-COMPANION (L-D)

- Final heading: 12. Revision Companion: The Chapter in One Sitting.
- Purpose: a compact second-pass surface that condenses without introducing a single new claim. It ships as the chapter's final section and also as a standalone print fragment at `work/topics/history-modern/legion/staging-h20/companion/H20-REVISION-COMPANION.md` at assembly time (created downstream, not by this lane). The lane D text is the single source of truth for both; the assembly step must not fork it.
- Learner question: what must be in my head the night before, in the order my memory actually retrieves it?
- Content shape, in this order: (a) a one-page phase ladder with dates as functions; (b) a divergence list, six items, each one line; (c) a numbers list, each number tied to its event; (d) a people and institutions list by phase, no biography; (e) a five-line statement of what changed between 1919 and 1942; (f) the three errors.
- Claims drawn on: citation only, and only IDs already used in sections 1 to 10. The companion may not carry an MP claim that section 10 excluded.
- Unresolved: the companion inherits every flag from the body. A conditional claim that needed a MED marker in the body must keep the marker here or be dropped.
- Visuals: tables only (T-07, T-08). No SVG: the companion is a print revision surface and greyscale SVG at revision size loses legibility.

## 4. Madhya Pradesh section design

### 4.1 Evidence gate (binding on every author and validator)

Only VERIFIED or VERIFIED-LOCAL claims may appear in teaching copy. In practice:

1. Canonical, HIGH, may be taught plainly: H20-M-001, M-002, M-003, M-004, M-005, M-030 (negative finding).
2. Canonical but caveated: H20-M-006 (Nagpur geography). HIGH for the 1956 transfer; MED for the exact 1950 to 1956 framing. Print the 1956 transfer and "later capital of Madhya Pradesh"; do not print the 1950 to 1956 pairing until it is checked against a state reorganisation text.
3. VERIFIED-LOCAL, coaching-derived, MED, may appear only with an attribution or confidence flag in the same sentence: H20-M-007, M-008, M-009, M-010, M-011 (cross-reference sentence only), M-012 (cross-reference only), M-013 (cross-reference only), M-029 (trap warning only).
4. OUT of teaching copy entirely: H20-M-014, M-015, M-016, M-017, M-018, M-019, M-021, M-022, M-023, M-024, M-025, M-027, M-028. Each either belongs to another chapter, is LEAD-UNVERIFIED, or is a LOW-conflict item.
5. REFUTED claims, usable only as named errors: H20-M-020 (Charan Paduka as 1930 salt defiance), H20-M-026 (Dandi route and Jalgaon). They may be corrected in one clause each; they may never be narrated as history.

No MP date, name or place enters an SVG, table or teaching sentence without the coverage row it comes from. The MP section carries an explicit evidence-status note near its top, and the strictest reading wins wherever a lane is unsure.

### 4.2 Section structure (h3)

1. "Why the canonical record is thin here" (M-030, one short paragraph; states the negative finding as a finding).
2. "Two institutional anchors: Nagpur 1920, Nagpur 1930" (M-001, M-005, N-059 cross-reference for the national decision, M-006 caveat).
3. "The programme item that reached the forests" (M-002, M-003; the decisive sentence is that MP's jungle satyagrahas are the local execution of a named all-India Working Committee item, not a regional improvisation).
4. "The session held in Madhya Pradesh: Tripuri 1939" (M-004, N-140, N-141; hand Bose's trajectory to H23 in one sentence).
5. "What the local record adds, and how far it can be trusted" (M-007, M-008, M-009, M-010, each with its named non-canonical source and confidence).
6. "What the sources do not settle" (the pending-source note, section 4.3 below).
7. "MP exam traps that are safe to teach" (M-006 geography, M-029 as a corrected confusion, M-026 Dandi route, M-020 as a corrected error, Charan Paduka versus Boras as a cross-reference to H26 only).

### 4.3 The pending-source note (mandatory, one block, no assertion)

The section must contain a clearly marked note, in the reader's view and not in a comment, listing what the local library does not settle and which source would settle it. Required wording pattern: "The following are not established by any source examined here" followed by named items and named pending sources:

| Pending item | Claim status | Source that would settle it |
|---|---|---|
| Whether Gandhi toured Malwa, Mahakoshal, Gwalior, Indore, Bhopal, Jabalpur, Khandwa or Burhanpur in 1921 | H20-M-019 LEAD, zero hits | Collected Works of Mahatma Gandhi, chronological volumes for 1920-1921 with place index; district gazetteers |
| Ganjan Singh Korku, the August 1930 Ghodadongri forest satyagraha, and the named associates and martyr | H20-M-021 LEAD | OCR of `MP tribes unit 10.pdf` (53 pages, SHA-256 prefix 52a8d09e), then Betul district gazetteer and MP State Archives |
| Nimar kisan movement, Swami Gyananand, Premdhan, "Nimar Tikamgarhi" conference | H20-M-022 LEAD | Khandwa and Khargone gazetteers; a state-level MP national movement history; H22 ownership |
| 1942 parallel governments in Sitamau, Sailana, Bhainsdehi, Mandsaur, Shajapur, and the three named leaders | H20-M-023 LEAD, zero hits for all eight names | NMML `Towards Freedom 1942` volumes; MP State Archives Home Political files for August to December 1942 |
| Bhil participation in Jhabua, 1930-1932 | H20-M-025 LEAD | Jhabua gazetteer; Tribal Research and Training Institute, Bhopal |
| Durga Shankar Mehta's affiliation (salt versus Seoni jungle satyagraha) | H20-M-028 conflict | H26 source line plus a district gazetteer; H26 owns until resolved |

### 4.4 Explicit prohibitions for the MP section

1. Charan Paduka (14 January 1931, Urmil river, Chhatarpur district, Makar Sankranti) gets exactly one cross-reference sentence and no detail: no casualty figure, no village name (Navgaon versus Singhpur is unresolved), no officer's rank (Colonel versus Agent is unresolved). The sentence points to H26. Its claim ID is H20-M-011, MED.
2. The Quit India princely-state list is reduced to what a named source supports. Sitamau, Sailana, Bhainsdehi, Mandsaur and Shajapur are dropped from all copy, tables and SVGs. Vidisha and Ram Sahay ji (M-007) may appear only as a single-source local report with the source named in the sentence or in the table's confidence column.
3. No 1942 MP parallel government may be claimed. The Bhopal "Sipahi Bahadur government" is an 1857 item (M-029) and appears only as a corrected confusion, never in the 1942 section.
4. No Bhil, Korku, Baiga or Gond named leader may be taught from this chapter. Those names belong to H26, and where H26's own sourcing is thin the validator carries that exposure, not this chapter.
5. No "MP and Dandi" framing. Jalgaon is in Maharashtra and the route stays in Gujarat (M-026). One correcting clause is allowed and is worth marks.

## 5. Corrections required to the existing draft

Each instruction is binding on the lane that owns the section, and each is checkable in review. Claim IDs are given so the validator can verify the replacement is sourced.

C-01 (section 3, Hunter Committee). Delete the sentence describing the Hunter Committee report as having "whitewashed Dyer's actions as a mere error of judgment". Replace with: the report released in March 1920 censured Dyer and found the firing unjustified, judging the failure to warn and the length of the firing as grave errors and condemning the motive of producing a moral effect; and no penal action followed because an Indemnity Act had already been passed before the proceedings began, which is the procedural scandal rather than a mere leniency. Claims H20-N-052, H20-N-053. The word "whitewash" may appear only if it is attached to the Indemnity sequence, never to the report's findings.

C-02 (section 9, Matangini Hazra). Delete "73-year-old Matangini Hazra". She was born in 1892 and was killed in September 1942, so she was in her late forties, about 49. No dossier claim row covers her, so the primary instruction is: drop the age qualifier and either drop the name or open a new coverage row through the validator before print. The corrected fact recorded here is audit-supplied (S4 section 4.2) and must not be printed until a row exists.

C-03 (section 3, Rowlatt vote). Add the legislative fact that every elected Indian member of the Imperial Legislative Council voted against the Rowlatt Act and was overruled by official nominees, and that Jinnah, Madan Mohan Malaviya and Mazhar-ul-Haq resigned in protest. Claim H20-N-042. This belongs in the same h3 as the Act's powers, before the April sequence.

C-04 (section 3, casualty figures). Replace any single casualty number with a pair and an estimate in one construction: 379 identified dead and about 1,100 wounded as the official figures, and about 1,000 killed and over 1,500 injured as the Congress estimate. Claim H20-N-049. The word "identified" must not be dropped from 379, since 379 is identified dead, not total dead.

C-05 (section 3, withdrawal). Add Gandhi's withdrawal of the Rowlatt satyagraha on 18 April 1919, with its reason (the violence that preceded the intended 6 April launch had overwhelmed the movement) and its consequence (the masses had found a direction even as the method was suspended). Claim H20-N-044. This is what makes section 4's mass turn explicable instead of abrupt.

C-06 (section 2, additional, from S4 section 4.2). Soften or drop the unattributed label "Gandhi's First Non-Cooperation" for Kheda; keep the label only as exam shorthand with the mechanism immediately attached (see 3.3).

C-07 (whole file, additional, from S4 section 5). Replace every `<b>` and `<i>` with `<strong>` and `<em>`; add `div.meta-strip` inside the header and `footer.source-strip` before the container closes; adopt the H16/H17 print block with `print-color-adjust: exact` on `th`; add `h4` and list spacing rules to the stylesheet. This is a mechanical sweep, not a content edit.

C-08 (whole file, additional, from section 1 of this document). Remove every `div.phase`, `p.phase-label` and its four label classes from the reader surface. The four-phase reasoning survives only in the authors' drafting notes. A reviewer finding a `phase` div in the assembled staging file returns the file.

## 6. Visual specification

No count is mandated. Each proposal below answers a learner question, and five explicit no-visual decisions are recorded with the same discipline. Every node and label carries claim IDs. Nothing appears in a visual that is not allowed in prose.

### FIG H20.1: Three campaigns, three added instruments

- Learner question: how did Gandhi's method evolve across the three 1917-18 satyagrahas?
- Relationship shown: a constant procedure (enquire, defy an unlawful order, state a limited demand, arbitrate, follow up) running beneath three columns, each column adding exactly one new instrument (mass peasant mobilisation; the political fast; disciplined revenue withholding with social sanctions).
- Claim IDs on nodes and labels: left column H20-N-028 (tinkathia and illegal dues), N-029 (defiance, committee, 25 per cent compromise), N-030 (associates); centre column H20-N-033 (50 versus 20 per cent), N-034 (35 per cent demand, first fast, tribunal award), N-035 (Anusuya Sarabhai, 1920 union); right column H20-N-037 (remission rule, petition, threatened seizure), N-038 (Patel field leadership, Gandhi moral head), N-039 (settlement terms), N-160 (who supplied field leadership). Constant strip H20-N-026 (no political position for a year, non-violence as creed), N-027 (South African rules).
- Why this and not an alternative: a plain timeline shows sequence but not the relationship the question asks about; a three-column table flattens the constant-versus-variable distinction that is the whole teaching point; a mind map would scatter the comparison. A comparative triad with a shared base strip is the only form that shows both.
- Semantic text equivalent: an ordered list, one item per campaign, each naming the added instrument, the constant applied, the demand, the settlement, and the claim IDs. The twin must also state what none of the three demanded (independence), since that absence is the analytical payoff.
- Print and greyscale: three columns distinguished by fill at roughly 10, 35 and 70 per cent grey, never by hue alone; 1.5px strokes; minimum 11px label text at A4 and no text under 9px anywhere; the constant strip separated by a doubled rule so it survives a 300dpi monochrome proof. No gradients. No shadows.
- Insertion point: section 2, inside the closing h3, after the paragraph that states what the campaigns did not demand and before the section break. Not inside any station box, because boxes no longer exist.

### FIG H20.2: Closure types and re-mobilization, 1919-1934

- Learner question: how do decisions, negotiations, withdrawals and re-mobilizations relate without implying inevitability?
- Relationship shown: a horizontal band of five mobilizations, each leaving by a differently typed exit (leadership withdrawal after violence; negotiated suspension; unilateral resumption; statutory intervention; final withdrawal), with return arrows that are explicitly labelled by who decided.
- Claim IDs on nodes and labels: exit 1 H20-N-063, N-064 (Chauri Chaura, Bardoli resolution); exit 2 H20-N-104, N-105, N-106 (release, pact terms, refused inquiry); resumption H20-N-114 (29 December decision, 4 January arrest); statutory H20-N-116, N-117 (Award, Congress position); exit 3 H20-N-115 (April 1934 withdrawal, 80,000 jailed in the second phase); pact resolution H20-N-119, N-120; withdrawal of the first agitation H20-N-044 (18 April 1919), used as the earliest labelled exit so the pattern is visible from 1919.
- Why this and not an alternative: a single horizontal timeline implies one direction of travel and therefore inevitability, which is the exact error the question asks the learner to avoid; a table of closures would work but hides the return arrows, and the returns are the point. The loop-and-exit diagram is the minimum form that carries "who ended it, and how".
- Semantic text equivalent: a numbered list of exits, each with type, deciding body, date, and what it permitted next; plus one sentence stating explicitly that no phase led inevitably to the next.
- Print and greyscale: exits encoded by line style (solid, dashed, dotted) in addition to fill, because dashed versus dotted survives monochrome when fill contrast collapses; labels placed outside the band, left-aligned; band height fixed so the figure fits within one third of an A4 page and never splits.
- Insertion point: section 7, after the Poona Pact h3 closes, before the section 8 heading. The figure summarizes section 7 and is read once at its end.

### FIG H20.3: Two lanes, national phase and MP record, 1919-1942

- Learner question: how do the national and MP chronologies align 1919-1942 without inventing correspondence?
- Relationship shown: two parallel lanes with vertical alignment by decade, plus two labelled connectors that are genuine and sourced (the December 1920 Nagpur session as an institutional location of a national decision; the May 1930 Working Committee item naming the Central Provinces for forest-law violation) and one MP-located national session (Tripuri, March 1939). Every unconnected interval is drawn as a visible empty span labelled "not sourced", not left blank.
- Claim IDs on nodes and labels: national lane H20-N-043 (6 April 1919), N-059 (Nagpur December 1920), N-090 (Lahore December 1929), N-098 (forest law in the Central Provinces), N-143 (8 August 1942); MP lane H20-M-001 (Nagpur December 1920), H20-M-005 (Nagpur March 1930 reporting), H20-M-002 and H20-M-003 (the Central Provinces forest item and its regional execution), H20-M-004 (Tripuri March 1939); lane caveat label H20-M-006 (Nagpur is now in Maharashtra).
- Why this and not an alternative: a merged single timeline would assert that each national event had an MP counterpart, which the sources do not support and which M-030 explicitly denies. A map of MP is worse: only two safe locational nodes exist, one of them outside present-day MP, and a map would imply district coverage the chapter does not have. The two-lane form is the only one that can display an absence honestly.
- Semantic text equivalent: a two-column list, national row and MP row, with the phrase "no sourced MP counterpart" wherever the MP cell is empty, plus the same caveat about Nagpur's present-day state.
- Print and greyscale: two lanes separated by a 1px rule; national nodes as filled squares at 70 per cent grey, MP nodes as open squares with 1.5px outlines, so the two lanes remain distinguishable in monochrome and at reduced size; "not sourced" spans rendered as dotted rules with the words in text, never as an unlabelled gap; no colour-only encoding of verification status.
- Insertion point: section 10, immediately after the h3 "Why the canonical record is thin here" and before "Two institutional anchors". The figure is the section's opening argument.

### STEP H20.1: The march in five moves

- Learner question: what actually happened between the letter to the viceroy and the raid that never happened?
- Relationship shown: a static numbered stepper, five steps in strict order: 2 March 1930 letter to the viceroy (intention announced); 12 March 1930 departure from Sabarmati with 78 marchers (occurrence begins); 6 April 1930 salt law broken at Dandi (occurrence, with 24 days elapsed); April 1930 Nehru's arrest and the announced Dharasana raid; 4 May 1930 Gandhi's arrest with the standard-chronology variant named.
- Claim IDs: H20-N-095, N-096, N-097.
- Why this and not an SVG: the content is a strict ordered sequence with no branching and no comparison, so an ordered list carries it completely; an SVG would add decoration and a print failure mode.
- Semantic text equivalent: the stepper is itself semantic (an ordered list), so the twin states the date function of each step in a sentence.
- Print and greyscale: numbered circles at 60 per cent grey with black numerals, 0.5pt connector rules, `page-break-inside: avoid` on the list so all five steps stay on one page.
- Insertion point: section 7, inside "The march: letter, walk, breach".

### STEP H20.2: The Quit India decision chain

- Learner question: why is 8 August 1942 not the whole story of the movement's launch?
- Relationship shown: four steps: 14 July 1942 Wardha Working Committee authorizes a struggle; 8 August 1942 AICC ratifies at Gowalia Tank; night of 8 to 9 August arrests of the leadership; post-arrest devolution to students, workers, peasants and underground organizers.
- Claim IDs: H20-N-142, N-143, N-145 (instructions read but not issued), N-146, N-147, N-148.
- Why this and not a table or SVG: the causal point is sequence plus one void (the unissued instructions), and a numbered list makes the void visible in the gap between step two and step three without inventing a node for it.
- Semantic text equivalent: ordered list with a parenthetical at step two stating the instructions were read out but never formally issued.
- Print and greyscale: as STEP H20.1; keep on one page with the following paragraph.
- Insertion point: section 9, inside "Wardha, Gowalia Tank, and the night of 9 August".

### T-01: Bridge chronology table (section 1)

- Learner question: which of these many 1907-1919 items belongs to which year and function?
- Relationship shown: an enumerative date-function table with columns Date, Event, Body or actor, Function (repression, organisation, constitution), Claim ID.
- Claims: H20-N-001, N-003, N-004, N-005, N-006, N-009, N-010, N-012, N-013, N-015, N-018, N-021, N-024, N-025, with N-031 style MED markers avoided entirely here because no day-level bridge date is needed.
- Why a table and not a visual: the reader's question is lookup, not relationship; a diagram of fourteen dates with no structural relationship would be decoration.
- Text equivalent: the table is itself the text equivalent of nothing; no twin required. It must carry a `caption`.
- Print: five columns maximum to fit A4 portrait; `th` printed with `print-color-adjust: exact`; zebra rows at 6 per cent grey; header repeated on page break via `thead`; no row splitting.
- Insertion: section 1, after "The split, and the five laws that followed".

### T-02: 1919 date-function table (section 3)

- Learner question: which 1919 event is the committee, which is the statute, which is the hartal, which is the firing, which is the withdrawal, and which is the inquiry?
- Columns: Function, Date, Object, Claim ID.
- Claims: H20-N-040 (committee 1918, Act March 1919), N-043 (6 April intended launch), N-044 (18 April withdrawal), N-047, N-048 (13 April firing), N-052 (inquiry announced 14 October 1919, report March 1920), N-053 (Indemnity Act before proceedings).
- Why a table and not a timeline: the teaching error is function confusion, and a function column names the error directly; a timeline would display the same dates without naming their types.
- Print and text equivalent: as T-01.

### T-03: Three bodies, three launch dates (section 4)

- Columns: Body, Date, What it actually decided, Claim ID.
- Claims: H20-N-056 (Allahabad conference June 1920 approves the boycott and asks Gandhi to lead), N-057 (Khilafat Committee launches 31 August 1920, with Tilak's death on 1 August 1920 in the same row's note), N-058 (Calcutta special session September 1920), N-059 (Nagpur December 1920).
- Why a table: it exists to kill the single-cause answer "the Congress adopted non-cooperation at ...". Three rows prevent the collapse.
- Print: four columns, as T-01.

### T-04: The 1935 framework in four blocks (section 8)

- Learner question: which of the Act's provisions operated, which never operated, and which operated only in the provinces?
- Relationship shown: four labelled blocks, each with a status column (inoperative, operative 1937-1939, never formed, operative), so the "four provisions, three inoperative" pattern is visible rather than asserted.
- Claims: H20-N-123, N-124 (federation condition never met), N-125 (federal executive and legislature, 260 and 375, three lists, 80 per cent non-votable), N-126 (provincial autonomy), N-127 (321 sections, 10 schedules, list sizes, bicameral provinces, franchise 14 per cent), N-128 (rejection and Constituent Assembly demand), with N-156 either omitted or printed only as an attributed LOW proposition with no page locator.
- Why a table and not an SVG: the content is enumerative and status-based; an architecture diagram would imply relationships between the federal and provincial levels that the Act's non-operation makes misleading.
- Print: four columns, status column second, bold status text so it survives greyscale.

### T-05: Award and Pact by the numbers (section 7)

- Columns: Item, Communal Award 16 August 1932, Poona Pact 24 September 1932, Claim ID.
- Rows: depressed-class seats (78 with double vote, versus 147 provincial), central representation (18 per cent), separate electorates (granted, then abandoned), instrument (prime ministerial award, then an agreement accepted as an amendment to the award).
- Claims: H20-N-116, N-119, N-120, N-121.
- Why a table: the numbers are the exam content and the two columns force the direction of change; a diagram of 78 becoming 147 would add nothing.
- Print: three columns plus claim column, header row repeated.

### T-06 / T-07 / T-08: MP and companion tables

- T-06 (section 10): verified MP matrix. Columns: Item, Claim ID, Confidence, What it licenses in the text. Rows limited to H20-M-001 to M-006 and M-030, each with its confidence exactly as the ledger records it. No LEAD row may enter this table; LEAD items live only in the pending-source note as text.
- T-07 (section 10): local record with attribution. Columns: Report, Source as named in copy, Confidence, Claim ID. Rows: M-007, M-008, M-009, M-010 only. M-011 and M-012 do not appear here, because they are cross-reference sentences in prose.
- T-08 (companion): revision tables per 3.13, citation only.
- Why tables: all three are lookup surfaces, and the confidence column is the whole reason a table is safer than prose, since a flag cannot be quietly dropped from a cell.
- Print: four columns maximum; the confidence column must be readable at 9px minimum; `page-break-inside: avoid`.

### No-visual decisions

- NV-01: no separate Hunter Committee diagram. Two claims (N-052, N-053) and one date-function table already carry it; a diagram of an inquiry would teach the inquiry's sequence, not the report's finding, and the finding is the mark.
- NV-02: no SVG of the 1935 Act. The content is enumerative and status-based; T-04 does it better and prints without risk.
- NV-03: no map of Madhya Pradesh. Only two safe locational nodes exist (Nagpur, which is no longer in MP, and Tripuri near Jabalpur), and a map of a state with two nodes implies a district coverage the chapter does not have. FIG H20.3 carries the same information honestly, including the absences.
- NV-04: no comparison graphic across 379 dead (1919), 10,000 (1942) and 1.5 to 3 million (1943 famine). Such a graphic would visually equate three unrelated events and would teach precisely the number-scrambling error the chapter warns against. The numbers appear separately, each attached to its own event.
- NV-05: no phase wheel or "trigger, mechanism, outcome" summary graphic. This is the rejected format returning through the visual door.

## 7. Date-discipline rules per section

Every row states the required grammatical function, because the recurring error in this unit is a date attached to the wrong kind of event. Divergences are listed where they exist; a section with no divergence says so.

### Section 1 (bridge)

| Fact | Required statement form | Claim |
|---|---|---|
| Surat split | occurrence, December 1907 | H20-N-001 |
| Tilak's sentence and Mandalay | occurrence, 1908 as the trial year, no day | H20-N-004 (year implied) |
| Defence of India Act | passage, March 1915 | H20-N-006 |
| Planned Ghadr rising 21 February 1915 | plan, explicitly not an occurrence | H20-N-010 |
| Singapore mutiny 15 February 1915 | separate occurrence | H20-N-011 |
| Komagata Maru | arrival at Calcutta September 1914, 370 passengers, 22 dead | H20-N-009 |
| Tilak league April 1916, Besant league September 1916 | launches, two bodies, two headquarters | H20-N-012, N-013 |
| Besant arrest June 1917, release September 1917 | occurrence and release, separate | H20-N-015 |
| Lucknow session | occurrence, December 1916, two distinct acts (readmission, pact) | H20-N-018, N-019 |
| Montagu statement | announcement, 20 August 1917 | H20-N-021 |
| Montford report | report, July 1918 | H20-N-024 |
| Government of India Act 1919 | passage December 1919, in force 1921 | H20-N-024 (passage date from the dossier's date-function matrix) |

Divergence: none in this section. Risk: the 1919 Act is often dated 1921 by candidates; teach passage and commencement as two functions in one sentence.

### Section 2 (1917-18)

| Fact | Required statement form | Claim |
|---|---|---|
| Gandhi's return | arrival, January 1915 | H20-N-026 |
| The day 9 January and Pravasi Bharatiya Divas | NOT printable without a new row; audit-supplied only | no row |
| Champaran | occurrence, 1917; Motihari, committee and report months are MED | H20-N-028, N-029, N-031 |
| Champaran agrarian statute | sequence only, 1918, MED | H20-N-032 |
| Ahmedabad strike and fast | occurrence, 1918; SRC-01 gives March 1918; late February strike and mid-March fast are MED | H20-N-033, N-034, N-036 |
| Kheda | occurrence, 1918, concerning the assessment for 1919 | H20-N-037 |

Divergence: none contested at year level. Sub-date precision is MED and carries a marker or is omitted.

### Section 3 (1919)

| Fact | Required statement form | Claim |
|---|---|---|
| Rowlatt Committee | report, 1918 | H20-N-040 |
| Rowlatt Act | passage, March 1919 | H20-N-040 |
| Hartal | intended launch, 6 April 1919 | H20-N-043 |
| Jallianwala Bagh | occurrence, 13 April 1919, also Baisakhi | H20-N-047, N-048 |
| Rowlatt satyagraha withdrawal | decision, 18 April 1919 | H20-N-044 |
| Hunter Committee | announcement 14 October 1919, hearings from 29 October, report March 1920 | H20-N-052 |
| Indemnity Act | passage before proceedings, order matters | H20-N-053 |
| Kaiser-i-Hind | div-01: 1919 aftermath (N-050) versus formal return of medals 1 August 1920 (N-051) | both |
| Morning Post collection | div-02: 26,000 pounds and 30,000 pounds in one chapter (N-054) | N-054 |

Divergence handling: div-01 is printed as "Gandhi surrendered the title in the 1919 aftermath; standard chronologies date the formal return of medals to 1 August 1920". div-02 is printed as "a public subscription in Britain" with no amount, or with both amounts and the contradiction named. Both are one sentence, placed where the fact first appears, not repeated.

### Section 4 (Khilafat and non-cooperation)

| Fact | Required statement form | Claim |
|---|---|---|
| Khilafat Committee | formation, early 1919; Delhi conference November 1919 | H20-N-055 |
| Treaty of Sevres | occurrence, May 1920 | H20-N-056 |
| Allahabad all-party conference | decision, June 1920 | H20-N-056 |
| Tilak's death | occurrence, 1 August 1920 | H20-N-057 |
| Khilafat launch | launch, 31 August 1920 | H20-N-057 |
| Congress Calcutta | approval, September 1920 | H20-N-058 |
| Congress Nagpur | endorsement and creed change, December 1920 | H20-N-059 |
| Chauri Chaura | occurrence, 5 February 1922, 22 policemen | H20-N-063 |
| Bardoli Working Committee | resolution, February 1922, no day | H20-N-064 |
| Gandhi's arrest | occurrence, March 1922, six years | H20-N-065 |
| Khilafat collapse | occurrence, November 1922; abolition 1924 | H20-N-067 |

Divergence: none, but the three-launch-date structure is itself the discipline. The section must not print "non-cooperation began on 1 August 1920" or "on 8 August"; neither date is in the claim set.

### Section 5 (Swarajists)

| Fact | Required statement form | Claim |
|---|---|---|
| Gaya session | occurrence, December 1922 (the defeat) | H20-N-070 |
| Swaraj Party formation | secession after Gaya, not at Gaya with approval | H20-N-070 |
| Delhi compromise | decision, September 1923, a meeting not a session | H20-N-071 |
| Elections and seats | occurrence, November 1923, 42 of 141 | H20-N-072 |
| Belgaum session | occurrence, December 1924 | H20-N-073 |
| Withdrawal from legislatures | decision, March 1926; final walkout 1930 | H20-N-075 |

Divergence: the brief's session list is defective ("Madras/Gaya/City Congress"). Resolved in 3.6; authors may not invent a third session.

### Section 6 (Simon to purna swaraj)

| Fact | Required statement form | Claim |
|---|---|---|
| Simon Commission | appointment 8 November 1927, all-British, seven members | H20-N-076 |
| Madras session | decision, December 1927 | H20-N-077 |
| Arrival | arrival, Bombay, 3 February 1928 | H20-N-078 |
| Lajpat Rai | blows October 1928, death 17 November 1928 | H20-N-079 |
| Simon report | report, May 1930 | H20-N-080 |
| All Parties Conference | appointment, February 1928 | H20-N-081 |
| Nehru Report | report, 1928; month August is MED | H20-N-082, N-083 |
| Jinnah's amendments | rejection, Calcutta, December 1928 | H20-N-085 |
| Fourteen Points | issue, March 1929 | H20-N-086 |
| Irwin declaration | announcement, 31 October 1929 | H20-N-087 |
| Delhi Manifesto | document, 2 November 1929 | H20-N-088 |
| Lahore | resolution, December 1929 | H20-N-090 |
| Tricolour | occurrence, midnight 31 December 1929 | H20-N-091 |
| First Independence Day | observance, 26 January 1930 | H20-N-092 |
| Constitution commencement | later echo, 26 January 1950, attributed observation with no locator | H20-N-157 |

Divergence: none contested. The discipline is that 26 January 1930 is an observance, not a resolution and not a march, and that the 1950 echo is a separate fact.

### Section 7 (Civil Disobedience to Poona Pact)

| Fact | Required statement form | Claim |
|---|---|---|
| Eleven demands and choice of salt | decision, end of February 1930 | H20-N-093, N-094 |
| Letter to the viceroy | announcement, 2 March 1930 | H20-N-095 |
| March | occurrence begins 12 March 1930 | H20-N-096 |
| Dandi | occurrence, 6 April 1930, law broken | H20-N-096 |
| Nehru's arrest | occurrence, April 1930 | H20-N-097 |
| Gandhi's arrest | div-03: 4 May 1930 in Spectrum, 5 May in standard chronologies | H20-N-097 |
| Pact | div-04: 5 March 1931 as exam answer, 14 February 1931 in Spectrum | H20-N-107, N-108 |
| Executions | occurrence, 23 March 1931, before Karachi | H20-N-109 |
| Karachi | special session, 29 March 1931 | H20-N-109, N-110 |
| RTCs | openings 12 November 1930, 7 September 1931, 17 November 1932 | H20-N-111, N-112, N-113 |
| Resumption | decisions, 28 and 29 December 1931; arrest 4 January 1932 | H20-N-114 |
| Second phase | 80,000 jailed in four months; withdrawal April 1934 | H20-N-115 |
| Communal Award | announcement, 16 August 1932 | H20-N-116 |
| Fast | begins 20 September 1932 | H20-N-118 |
| Poona Pact | resolution, 24 September 1932; fast ends 26 September 1932 | H20-N-119 |
| Harijan follow-up | sequence, September 1932 to August 1934 | H20-N-122 |

Divergence handling: div-03 and div-04 each get one disclosure sentence at first mention. The 1934 withdrawal is never described as a consequence of the Pact.

### Section 8 (1935 to 1939)

| Fact | Required statement form | Claim |
|---|---|---|
| 1935 Act | passage August 1935 | H20-N-123 |
| Federation | provision, never formed | H20-N-124 |
| Provincial autonomy | operative 1937 to 1939 | H20-N-126 |
| Second-stage debate | positions, 1935 to early 1936 | H20-N-129 |
| Lucknow 1936 and Faizpur | sessions, Faizpur December 1936 | H20-N-130 |
| Elections | occurrence, 1937, with 716 of 1,161 contested of 1,585 | H20-N-131, N-132 |
| Ministries | formation 1937, listing eight provinces | H20-N-133 |
| Resignations | occurrence, October 1939, spread to mid-November, no day | H20-N-139 |
| Tripuri | session, March 1939, near Jabalpur | H20-N-140 |

Divergence handling: div-05, Faizpur is December 1936 and one printing misdates it to late 1937. div-06, the Act was passed in August 1935 and is described elsewhere as enforced in July 1935; teach passage, then provincial autonomy from 1937, and name the misdescription in one clause if the exam context needs it. Never print "enforced July 1935".

### Section 9 (Quit India)

| Fact | Required statement form | Claim |
|---|---|---|
| Wardha CWC | decision, 14 July 1942 | H20-N-142 |
| AICC | ratification, 8 August 1942, Gowalia Tank | H20-N-143 |
| Resolution contents | four elements, adopted text | H20-N-144 |
| Instructions | read, never formally issued | H20-N-145 |
| Arrests and bans | occurrence, early hours of 9 August 1942 | H20-N-146 |
| Aruna Asaf Ali | occurrence, 9 August 1942 | H20-N-147 |
| Parallel governments | Ballia August 1942; Tamluk December 1942 to September 1944; Satara mid 1943 to 1945 | H20-N-149 |
| Repression deaths | estimate, 10,000 | H20-N-151 |
| Gandhi's fast | occurrence, February 1943 | H20-N-152 |
| Bengal famine | occurrence, 1943, 1.5 to 3 million | H20-N-153 |

Divergence: none contested. The discipline is that 8 August is a ratification, not a launch of mass action, and that 9 August is the operative date for the movement's shape.

### Section 10 (MP)

| Fact | Required statement form | Claim |
|---|---|---|
| Nagpur session December 1920 | national decision at a Central Provinces location | H20-M-001 |
| Nagpur reporting March 1930 | reported observation, with the 12 March school desertion as reported | H20-M-005 |
| Working Committee item | decision, May 1930 aftermath of the arrest, naming the Central Provinces for forest-law violation | H20-M-002 |
| Regional execution | description, no district, no date | H20-M-003 |
| Tripuri | session, March 1939 | H20-M-004 |
| Nagpur's constitutional location | present-day state, with the 1956 transfer | H20-M-006 |
| Charan Paduka | cross-reference only, 14 January 1931, no casualty figure, no village, no rank | H20-M-011 |
| Vidisha 1942 | single-source local report, attributed in the sentence | H20-M-007 |
| No MP parallel government | negative statement | H20-M-023 |

Divergence: the MP record has no date conflict because it has almost no dates. The rule is the reverse: no day-level MP date may be printed except 14 January 1931 in the cross-reference sentence, and that sentence asserts no more than the event's existence and its H26 ownership.

### Sections 11 and 12

Citation only. No date may be introduced that sections 1 to 10 did not already state with its function. If the companion's compression tempts an author to write "1930-32 movement", that range must be spelled as "1930 to 1934" wherever the chapter's own closing date is meant, because the second phase ended in April 1934.

## 8. Authoring lane plan

Four lanes, three authors on national material and one on MP, synthesis and companion. Dispatch must respect the recorded concurrency cap of two delegates at a time; L-A and L-B go first, then L-C and L-D.

Common rules for every lane:

1. One deliverable file, markdown fragment only, at the path given. No HTML, no CSS, no JSON, no other file touched.
2. Fragment starts with a single line `## [SECTION-ID] heading text` per owned section, in blueprint order, followed by prose. No preamble, no explanation of method, no meta-commentary.
3. Each fragment ends with a claims footer: a list of every claim ID used, marked plain, conditional (MED marker present) or cross-referenced.
4. No em-dash and no en-dash characters, including inside code spans. Hyphens for ranges.
5. No `div.phase`, `p.phase-label`, `b`, `i`, `<script>`, inline handler or style attribute.
6. No new fact outside the lane's claim range. If a needed fact has no row, the author writes the sentence without the fact and records the gap in the footer.
7. No third-party channel, handle or coaching product named in copy. Local coaching material may be named only as "local MP compilation" in a confidence column, never as an authority and never by channel.
8. No canonical file write, no branch operation, no assembly.

### Lane L-A: Bridge to 1919

- Lane ID: `H20-LA`.
- Owns: H20-BRIDGE, H20-LAB, H20-1919 (sections 1, 2, 3).
- Permitted claim IDs: H20-N-001 through H20-N-054 only. Nothing else, ever.
- Files owned: `work/topics/history-modern/legion/staging-h20/drafts/lane-a-bridge-to-1919.md` only.
- Explicit prohibition: may not write in any other file, may not use N-055 or later, may not narrate Khilafat or later material even as a forward clause beyond the permitted one-sentence cross-reference, may not repair sections 4 to 9, may not touch the existing HTML.
- Carries corrections C-01, C-03, C-04, C-05 and C-06 (section 3 and section 2).
- Visuals owned: FIG H20.1 markup description in prose plus its semantic text equivalent, T-01, T-02. The lane writes the twin text and the node claim list, not SVG code.

### Lane L-B: Khilafat to purna swaraj

- Lane ID: `H20-LB`.
- Owns: H20-KHILAFAT, H20-SWARAJISTS, H20-SIMON (sections 4, 5, 6).
- Permitted claim IDs: H20-N-055 through H20-N-092 only.
- Files owned: `work/topics/history-modern/legion/staging-h20/drafts/lane-b-khilafat-to-purna.md` only.
- Explicit prohibition: may not write in any other file, may not use N-093 or later, may not re-teach the 1919 sequence (section 3) or the 1917-18 campaigns (section 2), may not resolve the Faizpur or pact-date divergences (not in range), may not touch the existing HTML.
- Carries corrections: none of C-01 to C-05 (they belong to L-A and L-C); must respect C-08 by writing no phase divs.
- Visuals owned: T-03. Writes no other visual.

### Lane L-C: Civil Disobedience to Quit India

- Lane ID: `H20-LC`.
- Owns: H20-CDM, H20-ACT1935, H20-QUIT (sections 7, 8, 9).
- Permitted claim IDs: H20-N-093 through H20-N-154, plus N-155 only if the NCERT framing is cited as a section-head reference.
- Files owned: `work/topics/history-modern/legion/staging-h20/drafts/lane-c-cdm-to-quit-india.md` only.
- Explicit prohibition: may not write in any other file, may not re-open the 1920-22 withdrawal debate beyond one back-reference, may not use H20-M identifiers (MP belongs to L-D), may not print a model-answer band, may not touch the existing HTML.
- Carries corrections C-02 (Matangini, section 9) and the date-divergence handling div-03, div-04, div-05, div-06.
- Visuals owned: FIG H20.2 markup description and twin, STEP H20.1, STEP H20.2, T-04, T-05.

### Lane L-D: MP, synthesis, companion

- Lane ID: `H20-LD`.
- Owns: H20-MP, H20-SYNTHESIS, H20-COMPANION (sections 10, 11, 12).
- Permitted claim IDs: teaching claims H20-M-001 through H20-M-030, restricted to the allow-list in 4.1; citation permission across H20-N-001 to H20-N-160 for sections 11 and 12 only, on condition that no new detail is stated.
- Files owned: `work/topics/history-modern/legion/staging-h20/drafts/lane-d-mp-synthesis-companion.md` only.
- Explicit prohibition: may not write in any other file, may not teach an MP claim outside the 4.1 allow-list, may not add a national claim that sections 1 to 9 do not already state, may not name Sitamau, Sailana, Bhainsdehi, Mandsaur, Shajapur, Ganjan Singh Korku, Gyananand, Premdhan, Charan Paduka village names or Fisher, may not print a model answer or mark band, may not touch the existing HTML.
- Visuals owned: FIG H20.3 markup description and twin, T-06, T-07, T-08.

### Assembly step (not a lane, recorded so lanes do not overreach)

Performed after all four fragments return: one agent merges fragments into the staging HTML, supplies head, meta-strip, source-strip, figcaptions, sr-only twins, figure ids, page-break CSS and legacy anchor spans, and runs the checks. Lanes supply text and visual specifications only. If assembly finds a missing claim row, it returns the fragment rather than writing the fact.

## 9. Risk register

| ID | Risk | Why it is real here | Action before canonical write |
|---|---|---|---|
| R-01 | MP ledger rows carry a wrong edition label | `H20-CLAIM-COVERAGE.tsv` labels S-M01 as "Spectrum 2019 RE print", but P1 registered the 805-page file as the 2017 23rd edition (S3-M01) and the 879-page file as 2019 (S3-M02). D2's locators (printed 371, 415, 419, 469) are consistent with the 2017 pagination, not the 2019 one used for the N rows | Relabel the edition on H20-M-001 to M-004, M-026 and M-030 rows; never convert a printed page between editions; re-observe one footer per chapter |
| R-02 | Every HIGH flag is the author's own | L-03 records that D1's confidence was not independently reviewed | Sample-verify at least one claim per section against the printed page, and all divergence claims |
| R-03 | Single-source claims | N-031, N-032, N-036, N-051, N-083, N-108, N-155, N-156; all of M-007 to M-018; M-030 is a negative finding | Mark in copy with MED or attribution; open a second source or drop the detail |
| R-04 | Coaching-derived MP material | M-007 to M-018 all come from one non-canonical MP test-series compilation with a glyph-lossy Devanagari layer | Never cited as authority; confidence column mandatory; prefer omission to assertion |
| R-05 | OCR-pending sources | `MP tribes unit 10.pdf` (53 pages, hash prefix 52a8d09e) and others have zero text layer; Grover and Basu are image-only | No page-level claim from them until OCR; treat every "NOT FOUND" as file-scoped (M-030 note) |
| R-06 | H26 inconsistencies that H20 must not inherit | Charan Paduka village Navgaon versus Singhpur; Fisher as Colonel versus Agent; Ganjan Singh Korku details unsourced; Durga Shankar Mehta conflict | H20 takes none of these; the validator raises them as H26 exposures, and H20 carries no village and no rank |
| R-07 | Divergence handling regresses to silent choice | Six divergences are live (div-01 to div-06) | Each must appear once as a disclosure sentence; the review checks for all six |
| R-08 | Number scrambling | 379, 10,000 and 1.5 to 3 million; 78, 147 and 18 per cent; 716 of 1,161 of 1,585; 42 of 141 | Each number appears attached to its event and its function; NV-04 forbids the comparison graphic |
| R-09 | Format regression | The launch pack and S4 skeleton both push phase boxes and quotas | A reviewer finding a phase div, a word cap note, a model-answer band or a callout count returns the file |
| R-10 | Zero-dash regression | Typing ranges and quotes from scanned sources reintroduces en and em dashes | Automated python scan on every fragment and on the assembled HTML, before and after assembly |
| R-11 | Attribution hygiene | P1 recorded Telegram watermark strings inside two local PDFs | Source strip names printed works only; no scan, no watermark, no third-party channel |
| R-12 | Thinness relapse | The current draft is roughly 2,700 words and S4 judged it under-weight by at least 40 per cent | Compare shipped per-section words to the target ranges and record any shortfall with a reason |
| R-13 | MP over-claim | H26 has richer, unsourced MP detail that authors may import out of habit | The 4.1 allow-list is exhaustive; any MP name outside it fails review |
| R-14 | Duplicating the polity lane | 1935 constitutional architecture is polity material | Compressed treatment only; T-04 carries the minimum |
| R-15 | Print failure | Wide tables, small SVG labels, `th` fill loss without `print-color-adjust` | A4 proof pass; column ceiling of five; 11px SVG label minimum; print block from H16/H17 |

Mandatory re-verification list before any canonical write: N-003 (statute names, or leave unnamed), N-024 (passage versus commencement), N-049 (the figure pair), N-052 to N-054 (the report finding, the Indemnity order, the subscription amount), N-072 (seat fractions), N-097 (arrest day), N-107 and N-108 (pact day), N-116 and N-119 (the seat arithmetic), N-123 (passage month), N-130 (Faizpur), N-139 (resignation spread), M-001 to M-006 with their corrected edition label, and every M row used in T-07.

## 10. Assembly contract and downstream checks

1. Merge order is L-A, L-B, L-C, L-D; section ids and headings come from the JSON mirror, not from lane prose.
2. Assembly adds and owns: `head`, `meta-strip` (syllabus anchor), `source-strip` (canonical works only), figure numbering, `figcaption` text, `sr-only visual-twin` blocks, `page-break-inside` rules, legacy anchor spans, `h4` and list CSS.
3. Assembly does not edit lane sentences except for mechanical sweeps (tag substitution, dash scan, figure id insertion) and logs every mechanical change.
4. Checks after assembly: zero-dash scan; no-JS content check; print proof; claim-coverage audit against this blueprint's per-section claim lists; semantic twin audit per figure; sibling consistency at the H19 tail and the H21 boundary sentence; word-range comparison.
5. Not-run tests are recorded as NOT_RUN, never as passes.

## 11. Open decisions escalated (not resolved by this lane)

1. Whether a new claim row will be opened for the 9 January 1915 day and the Pravasi Bharatiya Divas detail, or whether the chapter prints the month only.
2. Whether a new row will be opened for Matangini Hazra so the corrected detail can be printed, or whether the name is dropped.
3. Whether H26 will be softened on Ganjan Singh Korku and on the Charan Paduka village and rank, so that the two chapters do not diverge in public.
4. Whether the companion ships only as the final chapter section or also as the standalone print fragment described in 3.13.
5. Whether the module title is retitled to 1907-1942 (recommended by S4) or keeps 1915-1942 with the bridge section visible inside it.

Zero-dash rule observed in this document. No third-party channel or coaching handle is named. No fact is asserted beyond the dossiers, the audit and the source register, except the five correction instructions, each of which is attributed to the audit that supplied it and gated on a coverage row before print.

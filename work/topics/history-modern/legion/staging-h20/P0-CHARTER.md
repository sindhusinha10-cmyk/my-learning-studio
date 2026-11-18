# H20 P0 Charter: Gandhian Era and Mass Movements, 1915-1942

Charter ID: H20-P0-001. Owner: DeepAI Legion Stream B Chapter Architect (this thread).
Status: DRAFT_FOR_INDEPENDENT_REVIEW. Approved mapping accepted per Researcher2 revision2
launch pack (LEGION-STREAM-B-LAUNCH.md at 0cbf9274, origin/arena/0bc8aeb1-mp).
Canonical target: history/book/src/20-gandhian-era-mass-movements.html (Stream A owns H16-H19;
this lane edits nothing canonical before approvals; production first in staging-h20).

## 1. Target learner and scope
- Learner: MPPSC (Pre + Mains GS1) candidate reading a self-contained static chapter in a
  printed-proof HTML book; second-pass reader revising with the companion.
- Syllabus mapping: MPPSC Paper 1 Part A, modern India unit (national movement 1915-1942)
  plus MP-specific national movement content; UPSC GS Paper 1 overlapping range.
- Main boundary: January 1915 (Gandhi's final return to India, 9 Jan 1915) to 8 August 1942
  (Quit India launch and its 1942-44 aftermath in MP princely states). 1943-46 INA/partition
  material is cross-referenced to H23/H24, not developed here.
- Existing content worth reusing: the current draft (30,638 bytes) has sound national-phase
  stations (arrival, Rowlatt/Jallianwala, Non-Cooperation/Khilafat, Swarajist interlude,
  Civil Disobedience, Quit India) but zero MP participation content, zero verified source
  locators, and only one SVG. MP sections are the principal production gap.

## 2. Approved coverage list (from the published mapping; each item needs source support)
1. Early local satyagrahas: Champaran 1917, Ahmedabad 1918, Kheda 1918.
2. 1919 repression and political response: Rowlatt Act, Jallianwala Bagh, Hunter Committee.
3. Khilafat/Non-Cooperation 1920-22, Chauri Chaura 1922, withdrawal debate.
4. Swarajists/No-Changers, C.R. Das, Motilal Nehru; Pro-Changers vs Anti-Changers.
5. Simon Commission 1927, constitutional responses (Nehru Report, Jinnah points),
   Purna Swaraj (Lahore, Dec 1929), 26 Jan 1930 celebrations.
6. Civil Disobedience: Dandi 12 Mar - 6 Apr 1930, Gandhi-Irwin 1931, Karachi session, RTCs,
   resumption 1932; Poona Pact 24 Sep 1932.
7. 1935 Act framework, 1937 elections and ministries, 1939 resignation.
8. Quit India: 8 Aug 1942, Do or Die, parallel governments, suppression.
9. MP participation/context: verified items only; unverified leads stay flagged.

## 3. Prerequisite bridge (1907-1915) and cross-stream boundary
- H19 ends at Surat 1907 and colonial repression. H20 opens with a bounded bridge section:
  post-Surat extremism crushed, wartime repression, Ghadar (1913-15), Home Rule Leagues
  (Tilak, Besant, 1916), Lucknow Pact (1916), Montagu Declaration (20 Aug 1917),
  Montford reforms (1919).
- Ownership rule: the bridge is taught inside H20; no edit of H19. A bounded cross-link note
  (H20 bridge section + H19 tail cross-reference suggestion for the integrator) replaces any
  silent gap. Exact-date discipline: occurrence vs announcement vs arrival vs resolution is a
  required teaching dimension, especially Dandi (12 Mar start, 6 Apr breach) and Quit India
  (CWC resolution passed 8 Aug 1942 at Gowalia Tank, arrests pre-dawn 9 Aug).

## 4. MP verification leads (research inputs, NOT verified facts)
- Charan Paduka satyagraha: location, date, movement and actors unverified; research task D2.
- Ganjan Korku / Ghoda Dongri movement: tribe, place, year unverified; research task D2.
- 1921 Gandhi visits and Khilafat mobilization in Gwalior, Indore, Bhopal, Malwa, Mahakoshal.
- Civil Disobedience in MP: forest satyagrahas (Betul/Chhindwara contexts), Bhil participation.
- Quit India in MP princely states: parallel governments and named satyagrahis.
- RULE: no MP date, name or place enters an SVG, table or teaching text until it carries a
  source row in H20-CLAIM-COVERAGE.tsv with locator and confidence. Leads stay labelled.

## 5. Boundary contract with H21-H24
- H21 owns detailed revolutionary organizations (HSRA, Chittagong, Bhagat Singh): H20 gives
  one cross-reference sentence only.
- H22 owns extended peasant/tribal/trade-union analysis: H20 covers movements only as mass
  movement participants.
- H23 owns Bose/INA/postwar 1939-46: H20 stops at the 1942 resolution and its MP aftermath.
- H24 owns partition, independence, integration, 1956 reorganization: H20's bridge section
  mentions nothing beyond 1942 except a forward pointer.

## 6. Scoped goals
- G1: learner can sequence the Gandhian struggles with correct month-level dates and explain
  the mechanism of each phase (trigger, mechanism, outcome) without a compulsory box format.
- G2: learner can distinguish the demands and participation of each social stream (peasants,
  workers, traders, women, students, Muslims under Khilafat, dalits) at each phase.
- G3: learner can place MP's regional participation into the national narrative using only
  verified rows, with unverified leads explicitly marked as pending sources.
- G4: learner can answer 5-marker and 11-marker questions using the chapter's own reasoning,
  not memorized template paragraphs; the companion condenses without new claims.
- G5: chapter remains complete with JavaScript disabled, prints cleanly (A4 proof), zero
  em/en dashes, and every visual has a semantic text equivalent.

## 7. Phase questions and proposed independent tests
- Phase questions (open, not a quota): Which relationships need a diagram (e.g. the three
  1917-18 satyagrahas as Gandhi's method evolution; national vs MP chronology alignment)?
  Where does a table lose meaning compared to a stepper or timeline?
- Independent tests planned: T1 zero-dash automated scan (python) on final HTML; T2 no-JS
  completeness (render content check, no <script> carrying teaching content); T3 print/legibility
  pass (page-break rules, SVG grey-scale contrast by inspection); T4 claim-coverage audit:
  every factual assertion maps to a coverage row or is flagged; T5 accessibility semantic
  equivalence for each SVG (separate verdict from XML validity); T6 sibling-chapter consistency
  (H19 tail, H21 boundary sentences). NOT_RUN limits recorded per test when tooling is absent.

## 8. Charter conflict log (R-L03, narrow resolution)
- The handoff pack reintroduces mandatory Trigger/Mechanism/Outcome/ExamTrap modules, word
  caps, model-answer bands and fixed visual quotas. The owner has explicitly rejected
  compulsory lesson boxes and quotas. Resolution adopted: the four-phase reasoning (trigger,
  mechanism, outcome, exam nuance) is used as a THINKING and drafting discipline; the reader
  surface stays free-form (assertive headings, prose, structured lists, visuals where
  learner questions justify them). No fixed counts, no mandatory boxes, no answer bands.
  A focused architect clarification note is recorded in TASK-REGISTRY.json (R-L03-CLARIF-001).

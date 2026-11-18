# HANDOFF: H16 chapter, transferred to a new Gemini Flash High architect

Written by the outgoing DeepAI CTO. Read this before touching anything. It is the single source of
truth for state, decisions and what remains. Everything here was measured, not assumed.

Repo root: C:/Users/AkshatSinha/Documents/avd/mppsc avd
Branch: arena/deepai-master-factory. HEAD f87d584f0f924b4e294d2959d533c0578796473a.
Never switch, reset, merge, commit or push unless the owner says so.

## 1. The one goal

Complete ONE topic end to end: H16 "Advent of Europeans and British Territorial Expansion",
six stations S1 to S6, all phases P0 to P16, and get it SHOWCASED inside the React webapp at
webapp/, printable, verified, visually rich. Do not disperse into other chapters.

## 2. Cost policy, which governs who does what

- Antigravity (Gemini) is METERED. Use it only for high-reasoning architecture, P4 sign-off and
  settling genuine historical disputes. Never for drafting, citation parsing or bulk review.
- Free workhorses, use for all bulk work: DeepAI deepseek-v4.1-flash (authoring and repair),
  qwen-3.8-flash (independent review), glm-5.3-flash (spare).
- Maximum 2 concurrent DeepAI subagents. Exceeding it returns an explicit refusal.
- Cline and Kilo are DEAD ROUTES in this environment. Two dispatches, two different models,
  both returned "Insufficient balance. Your Cline Credits balance is $0.00". The free model tag
  does not bypass billing. There is no kilo binary on PATH. Do not claim Kilo is running.
- Chief 2 owns historical scene images and Kilo SVG execution outside this environment.

## 3. What exists, with measured hashes

| Station | File | sha256 (prefix) | Bytes | Rows | State |
|---|---|---|---|---|---|
| S1 | history/book/src/16-advent-europeans-expansion-v2.html | 6e9c54f5 | 42,924 | no table | Source lane ACCEPT, teaching lane ACCEPT, presentation NON-COMPLIANT |
| S2 | h16/manuscripts/S2-dutch-english-entry.md | 0913805b | 23,264 | 47 | Both lanes ACCEPT |
| S3 | h16/manuscripts/S3-troops-for-a-throne.md | c0737596 | 31,455 | 53 | Source review CHANGES_REQUESTED, 6 local fixes |
| S4 | h16/manuscripts/S4-revenue-and-palace.md | 6b8ab09e | 33,073 | 54 | Source review CHANGES_REQUESTED, 4 fixes listed |
| S5 | not started | - | - | - | Sources verified available |
| S6 | not started | - | - | - | Sources verified available |

Architecture and phase artifacts already produced:

- h16/REVISED-STATION-MAP.md, 55,261 bytes, sha 4ddfccf8. The authoritative station map.
  S3 Troops for a throne 1740-1763. S4 The revenue and the palace 1756-1772.
  S5 Two reformed armies 1767-1819. S6 The treaty and the annexation 1843-1849.
- h16/VISUAL-PLAN.md, 40,151 bytes, sha b3a309b7. Phase P4. NOT YET RATIFIED by the control plane.
- h16/CHAPTER-INTEGRATION-SPEC.md, 31,956 bytes, sha 3e9e4c2b. Ten acceptance gates.
- h16/INDEPENDENT-COVERAGE-AUDIT.md, 23,239 bytes, sha db2adbbf. Independent, different family.
- h16/audits/H16-CLAIM-EVIDENCE-TABLE.md, 40,560 bytes. 231 rows: S1 77, S2 47, S3 53, S4 54.
  This is now the ONLY place page mappings may live.
- h16/S1-LOCATOR-INVENTORY.json and .md. 77 claim-locator pairs across 26 pages, the proof
  instrument that no claim is dropped when S1's locators leave its prose.
- h16/S5-S6-SOURCE-AVAILABILITY.md, sha 882cab39. CTO mechanical verification: S5 24 of 24
  events found, S6 14 of 14. Negatives confirmed absent: Pollilur, Allard, Ventura,
  29 March 1849. Hedge assertions confirmed: First Mysore 1767-69 in Spectrum against 1766 in
  Krishna Reddy; Spectrum prints Khirki not Khadki.
- h16/CTO-TASK-REGISTRY.md. Durable decision and defect record. Read it. It is long but it is
  where every correction lives.
- audits/: H16-R1-SOURCE-REVIEW.md, H16-R2-S2-SOURCE-REVIEW.md, H16-R3-S4-SOURCE-REVIEW.md,
  H16-RV-S1-TEACHING.md, H16-RV-S2-TEACHING.md, plus retest files, plus H16-P12-TECHNICAL-AUDIT.md.

## 4. Binding rulings already made. Enforce, do not reopen.

Chief 2, ratified:
1. The word ceiling is revoked permanently. Teaching depth governs length. Both specs still
   contain a stale "3,200 words" line and it must be deleted from H16 and H17.
2. The H16 spec is to be realigned to REVISED-STATION-MAP.md. It currently still describes S2
   as the Carnatic Wars and is stale.
3. H16 covers war events and treaty terms at Mahidpur, Gwalior, Mandasor and Asirgarh. The MP
   administrative aftermath belongs to H17-S6.
4. H16 ends in 1849 with the Punjab annexation. No 1857 narration. Name it only as the next
   module.
5. The statutory acts of 1773, 1781 and 1784 are assigned to H17-S1.

CTO rulings that stand:
6. Boundary rule: H16 owns the event, the instrument, the settlement and its effect. H17 owns
   the policy name, its terms, the roster of states, the machinery, the MP princely states and
   the practice layer. No fact is taught twice. H16 may not use the words subsidiary alliance
   or paramountcy.
7. All page locators leave student prose. They live only in the claim evidence table.
8. No station ships without at least one figure and a non-empty screen-reader text twin.
9. Two Spectrum editions count as ONE witness, never as independent corroboration.
10. The legacy file history/book/src/16-advent-europeans-expansion.html is quarantined. It carries
    invented statistics (Rs 1.77 crore, a 40,000-strong army, ten million dead, one-third of
    Bengal's population). Never read a fact or a number from it.
11. Repair is not acceptance. Only an independent lane closes a defect.
12. Any count a worker reports must be re-derived in code by the controller. Five workers in this
    chapter reported numbers that were wrong.

## 5. Phase status, honestly

DONE or substantially done: P0 artifacts exist but the spec is stale and must be rewritten to the
map. P1 sources present. P1.5 fact validation present. P2 and P2.5 present. P4 produced, awaiting
sign-off. P10-A ran earlier and is superseded by a fuller source review. P12 partially: a
technical audit exists with 0 blockers, 5 major and 7 minor, and one of those majors was refuted
by the CTO as a current defect because S1 contains exactly one h1.

NOT DONE: P3 refresh is unwritten. P5, P6, P7 complete only for S1. P7.5 consolidation, P8 depth,
P9 editorial, P10-B betterment, P10.5 regression, P11 cross-chapter, P13 assembly, P16 benchmark
are not run. P14 is blocked and must stay blocked until every station passes both lanes. P15
learner proxy ran earlier and the transfer test failed, then teaching reviews re-ran that work and
accepted S1 and S2 after repair.

## 6. Webapp integration facts, verified by reading the code

- webapp/ is Next.js 14 App Router with Tailwind. Scripts: dev on port 3000, build, start, lint.
- webapp/src/lib/markdownLoader.ts loadChapterMarkdown resolves
  webapp/<subjectSlug>/book/src/<chapterId>-*.html and returns the RAW HTML string.
  Our chapter is at history/book/src/16-advent-europeans-expansion-v2.html, so mounting needs the
  file reachable under webapp/history/book/src/16-*.html, or a loader change.
- webapp/src/app/globals.css already has @media print with @page size A4 and 1.5cm margins.
- webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx currently renders a HARDCODED
  mock record including validation flags "factCheck PASS", "coverage 98%", "bdd 14/14 PASS".
  Those are invented and must not ship. Replace with real loaded content or remove.

## 7. What remains, in order

1. Ratify or reject P4 with conditions. This gates all visual work.
2. Clean text for S1 to S4: strip every inline locator from prose, keep the claim evidence table
   as the only ledger, prove by diff that no claim was dropped using the S1 locator inventory.
3. Fix S4's four required changes from its source review, then retest.
4. Land S3's source review, then its fixes.
5. Author S5 and S6 against the map, free lanes only, with the Seringapatam spelling correction:
   the sources print Seringapatam, not Srirangapatna.
6. Run the remaining phases in order: P3, P5 to P9, P10-B, P10.5, P11, P13, P12 full, P15, P16.
7. Mount into the webapp, showcase end to end, then P14.

## 8. Style invariants that fail the build if broken

Zero U+2014 and zero U+2013 anywhere. ASCII hyphens only. Zero script tags. Zero external
resources or web fonts. Static HTML and CSS only, with print achieved by @media print.
No invented sources, page numbers, quotations or statistics. If something cannot be sourced, the
text says so or omits it.

## 9. The honest position at handoff

Two of six stations are content-accepted. Two more are drafted and under review. Two do not exist.
The chapter has never been assembled, never printed, never mounted in the webapp, and never passed
P14. Any report that implies otherwise is false. The fastest route to a genuine showcase is:
ratify P4, clean S1 to S4, author S5 and S6, assemble, mount, prove print, then release.

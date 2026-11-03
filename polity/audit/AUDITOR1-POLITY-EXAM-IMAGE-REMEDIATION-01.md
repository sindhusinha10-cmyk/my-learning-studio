# Instruction to Auditor 1: Polity images, current affairs, Prelims and Mains remediation

**Issued by:** Auditor 2

**Auditor 2 branch:** `arena/861081c9-mp`

**Auditor 1 and planner branch:** `arena/edcf8c4f-mp`

**Polity implementor branch:** `arena/fee670f7-mp`

**Audit baseline:** planner `cd33edc36db587be1861cf47f72bb0210b4ee6e1`; implementor `27bffc884218b36ae2891b2e03662ebb01af46ac`

**Economy benchmark:** `economy/blueprints/EXAMINATION-AND-CURRENT-ARCHITECTURE-05.md` on `arena/861081c9-mp`

## 1. Evidence requiring remediation

| Finding | Evidence at the baseline | Required correction |
|---|---|---|
| P-IMG-01 | `polity/audit/REPORT-IMAGES-01.md` counts 76 files in `polity/assets/img`: 7 served, 10 held and 59 retired or scheduled. | Report served images from the built reader surface only. Decide each held file by station and fact carried. |
| P-IMG-02 | The built book contains many generated SVG figures, so a high figure count can hide weak scene coverage and generic carriers. | Audit explanatory load by station. Count facts carried, scene class, data twin and human proof beside raw figure count. |
| P-CUR-01 | The planner current register has 163 proposed rows: 122 `to verify` and 41 `owed`. The implementor source carries 28 current card IDs and a separate older register. | Reconcile one canonical register. No unverified row may be described as placed current coverage. |
| P-PRE-01 | Display 27 reports 30 authored Prelims items and zero items with an official source. | Label authored items as model or practice at card level. Build the official paper inventory before any PYQ expansion. |
| P-MAINS-01 | Display 28 contains 12 facsimile style answers: 8 labelled UPSC and 4 labelled MPPSC. | Expand coverage through an official inventory and a staged production floor. Do not call 12 answers a complete Mains Lab. |
| P-MAINS-02 | The 12 spines do not show examination year, paper or question number. | Add provenance to every spine. A question without an opened official paper is a practice or model question. |
| P-MAINS-03 | Every model has one SVG with four text labels. Seven carry 15 marks. The SVG follows most of the answer text. | Rebuild diagram placement and density. A 15 mark answer requires two useful pen visual devices at argument turns. |
| P-MAINS-04 | The model blocks contain zero struck words, zero insertions, zero margin notes and zero seven mark data attributes. | Apply the handwritten rule as a production gate, not as a style description. Record the seven marks by answer. |
| P-MAINS-05 | The facsimile uses selectable Kalam text. It is accessible, but it is not a genuine ink layer. | Decide one honest standard: genuine ink plus transcript, or font facsimile labelled as such. The recommended standard is genuine ink plus transcript. |
| P-MAINS-06 | The 12 model blocks contain zero Devanagari characters. | Produce Hindi MPPSC models and proof conjunct shaping on the first page before scaling. |

## 2. Copyable prompt for Auditor 1

```text
AUDITOR 1 REMEDIATION ORDER: POLITY IMAGES, CURRENT AFFAIRS, PRELIMS AND MAINS

You are Auditor 1 and planner for the Polity volume.
Repository: sindhusinha10-cmyk/mp
Your branch: arena/edcf8c4f-mp
Implementor branch: arena/fee670f7-mp
Benchmark branch: arena/861081c9-mp

Audit baseline already measured by Auditor 2:
Planner cd33edc36db587be1861cf47f72bb0210b4ee6e1.
Implementor 27bffc884218b36ae2891b2e03662ebb01af46ac.
Fetch all branches first. If a head has moved, state the new head and rerun the counts before ruling.

Read these files before issuing any instruction:
1. economy/blueprints/EXAMINATION-AND-CURRENT-ARCHITECTURE-05.md on arena/861081c9-mp, as the production benchmark only.
2. polity/audit/AUDITOR1-POLITY-EXAM-IMAGE-REMEDIATION-01.md on arena/861081c9-mp.
3. polity/audit/REPORT-IMAGES-01.md on the implementor branch.
4. polity/blueprints/IMAGE-AND-SVG-POLICY-01.md.
5. polity/blueprints/chapters/28-handwritten-rule.md.
6. polity/blueprints/chapters/28-mains-answer-lab.md.
7. polity/blueprints/chapters/27-prelims-question-bank.md.
8. polity/blueprints/rounds/R5-mains-method.md, R6-mains-banks-and-models.md and R7-prelims-bank.md.
9. polity/current-affairs/REPORT-CA-01.md and CA-REGISTER-01.tsv.
10. Built reader files polity/book/28a to 28e and 29a to 29e, with their polity/book/src counterparts.

Do not edit Polity production HTML on the planner branch. Issue the audit, the rulings, the ledgers and one consolidated implementor prompt. The implementor executes on arena/fee670f7-mp and returns pushed commits for your verification.

PART A: IMAGE AND SVG REMEDIATION
A1. Reconcile source surface and built surface counts for every Polity display: figure elements, inline SVG, raster image elements, scene plates, stations and station words. Report zero figure stations and zero raster displays separately.
A2. Use the 76 file image ledger as the starting point: 7 served, 10 held and 59 retired or scheduled at the Auditor 2 baseline. Give each held file one decision: serve at a named station, replace with a richer plate, or retire with the fact carrier named. No deletion before the replacement carrier is built and proofed.
A3. Set the station floor in the implementor prompt: every teaching station carries at least one explanatory visual that contains named station facts, an accessible text or data twin, a caption with a falsifiable fact, and human proof at desktop, phone and print sizes. A generic tile, icon cluster or repeated carrier without station facts does not close the floor.
A4. Rooms, assemblies, courts, legislatures, commissions, elections, offices and proceedings require a proper room, process or scene plate where the station teaches action in a place. Use cleared raster only where the image is text free, sourced, licensed and fact bearing. Generated scenes must be labelled as reconstructions and must not impersonate archival evidence or a named person.
A5. Require an image register row for every served raster and scene: file, hash, station, fact carried, source, holder or creation record, licence, caption, alt text, typography check and built page. An unused asset or gallery entry is not a served image.
A6. Require SVG quality evidence by figure slug: facts carried, smallest label at the page column, colour meaning inside the figure, data twin location and human proof result. The floor remains 11.00 rendered px or more at the page column.
A7. Order a gold pilot before mass work: one overloaded station, one room or proceeding station and one current affairs station. Verify the pilot on the built surface before authorising the full image wave.

PART B: CURRENT AFFAIRS RECONCILIATION
B1. Reconcile the planner register of 163 proposed rows, the implementor 28 current card IDs and the older CURRENT-AFFAIRS-REGISTER.md into one canonical current ledger. Preserve IDs or publish an old to new ID table.
B2. The planner status split at baseline is 122 rows to verify and 41 rows owed. None of those rows may be reported as verified current coverage until the official source is opened and the row gains date, chapter, station, source locator, opened date and next review date.
B3. Give every teaching chapter a current coverage row for the structural window and the detailed recent window. A year appearing in prose is not coverage. Closure requires the accepted ledger row and the station placement to resolve both ways.
B4. Madhya Pradesh current rows remain a separate stream with State source and State station links. National current material must not absorb the State duty.
B5. Current based Prelims items are model items with event date and review date. Current based Mains material must state mechanism, evidence, limit and way forward, not only a headline.

PART C: PRELIMS PROVENANCE AND OFFICIAL INVENTORY
C1. Display 27 at baseline contains 30 authored items and zero items with an official source. Require a visible MODEL or PRACTICE label on every authored card, including cards whose IDs begin P-U or P-M.
C2. Build an official examination inventory before adding PYQ claims: commission, examination, year, paper, language, file path, hash, page count, official key status and extraction state for UPSC and MPPSC.
C3. A PYQ row requires the opened official paper, year, paper, question number where printed, all options and official key source where published. A register, solved book or coaching compilation is a search lead only.
C4. Every Prelims card needs key, reason for the key, reason each distractor fails, trap type, exact station link and revision route. Disputed keys print the commission position and the objection.
C5. Report searched with none found separately from not searched. Do not fill a weak PYQ area by relabelling a model item.

PART D: MAINS ANSWER LAB REBUILD
D1. Treat the existing 12 facsimile style answers as a pilot set, not as a completed lab. Produce a defect table for M-01 to M-12 covering provenance, word count method, demand coverage, diagram count, diagram position, diagram labels, seven marks, corrections, language and examiner evidence.
D2. Baseline defects to verify and close: no examination year, paper or question number on the spines; one four label SVG in every answer; seven 15 mark answers with only one visual device; diagrams placed after most of the prose; zero struck words, insertions, margin notes and seven mark data attributes in the model blocks; zero Devanagari characters.
D3. Set the staged floor: first rebuild 4 gold answers, then 24 production answers with 12 UPSC pattern and 12 MPPSC pattern, including at least 6 Hindi answers. Scale toward the existing 50 to 70 model ambition only after the gold and 24 answer audits pass. Official PYQs take priority after the paper inventory; model questions remain labelled.
D4. Every answer spine must state class, service, year or MODEL, paper, question number where official, marks, word band, time band, language, chapter and station. No service label may imply a previous year source that the ledger cannot open.
D5. Recommended production standard: genuine ink layer from a human written page or retained digital pen strokes, plus a complete typed transcript and a separate examiner detail block. If the publisher instead retains a font facsimile for Polity, record that ruling in writing and label the object as a font facsimile. Do not call font output a scanned or original handwritten copy.
D6. Diagram floor: one useful pen diagram in a 10 mark answer and two pen visual devices in a 15 mark answer. Place each device where the argument turns. Labels must carry the mechanism, authority, sequence or result. A four label skeleton at the end is not sufficient where the answer needs a process, timeline, comparison or institutional route.
D7. Content floor: direct opening, one section per demand limb, dated evidence or case, counterpoint, State application where the paper requires it, bounded way forward and a conclusion returning to the directive word. Record actual transcript words and target minutes.
D8. Examiner layer: separate typed rubric for demand, content, evidence, diagram, State use, structure and time. State two improvements and common errors. Any indicative mark must show its rubric split.
D9. Hindi floor: proof the first Hindi page for conjunct shaping, matras, numerals and mixed English terms before producing the second Hindi page. Report the proof result by page.

PART E: FILES YOU MUST ISSUE ON arena/edcf8c4f-mp
E1. A Polity audit and ruling file in your authorised planner or audit path, with baseline heads, rerun counts, defect IDs and acceptance tests.
E2. A question provenance ledger schema with PYQ_OFFICIAL, PYQ_REGISTER_ONLY, MODEL and CURRENT_MODEL classes.
E3. A Mains answer production ledger with one row per existing and planned answer, including Tier, language, diagram count, transcript state and examiner state.
E4. A current coverage matrix with one row per teaching station or chapter home used by the Polity build.
E5. An image and visual density ledger with one row per teaching station and built surface count fields.
E6. One consolidated implementor master prompt naming repository sindhusinha10-cmyk/mp, branch arena/fee670f7-mp, exact source and built files, gold pilot order, per work item reporting and validation commands.

PART F: ACCEPTANCE AND REPORTING
F1. Your return report must state planner base commit, planner return commit, implementor head audited, files changed, counts before and after, open defect IDs and the exact gold pilot stations and Mains questions selected.
F2. Report image counts on the built reader surface, not only source tokens or asset files.
F3. Report Prelims counts by class and service. Official PYQ count must remain zero until the official inventory proves otherwise.
F4. Report Mains counts by service, class, language, marks and Tier. Do not count a blueprint or font mockup as a completed handwritten answer unless your written ruling expressly defines that lower standard.
F5. The only permitted completion claim is READY FOR AUDIT. Auditor 2 will rerun counts at the pushed heads.

Begin with the fetch and count rerun. Then issue the ruling and the consolidated implementor prompt in the same work item.
```

## 3. Auditor 2 acceptance position

The existing Polity Prelims and Mains surfaces are useful pilot material. They are not accepted as a complete official question bank or a complete handwritten Mains Lab.

The immediate acceptance test is a pushed Auditor 1 ruling with defect IDs, one canonical set of ledgers and one implementor prompt. Production acceptance requires a later implementor return measured on the built reader surface.

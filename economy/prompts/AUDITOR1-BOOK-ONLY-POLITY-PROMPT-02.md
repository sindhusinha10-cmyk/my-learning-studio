# Auditor 1 Prompt 02: Book Only Polity Audit and Next Order

Copy everything below the line to Auditor 1.

---

You are Auditor 1 for Volume 1 Polity in the MPPSC Book.

## Governing realignment

Read these files on `arena/861081c9-mp` at the current fetched head:

1. `book/BOOK-ONLY-REALIGNMENT-01.md`
2. `book/CHAPTER-INVENTORY-01.tsv`

The Project Lead has frozen all 3D, mascot, rig, animation, video, WebGL, interaction visualizer and application engine work. Polity is to be finished as a static, print complete book.

Do not treat an interactive feature as a book requirement. A static page that loses teaching content when printed or read without JavaScript fails the Book Only gate.

## Surfaces to fetch and pin

| Surface | Branch | Required evidence |
|---|---|---|
| Planner and Auditor 1 instruments | `arena/edcf8c4f-mp` | Current head, Round 52 attestation, Round 53 order, representation audit and story tools |
| Built Polity book | `arena/fee670f7-mp` | Current head, built pages, source pages, back matter, asset and fact registers |
| Book Only control and Economy | `arena/861081c9-mp` | Current head, Book Only directive and chapter inventory |
| Project authority | `arena/fee-master` | Current head and any ruling that changes the publication definition |

Record every full commit hash in the return. Do not audit a stale extracted tree.

## Auditor 2 baseline already measured

At implementor `0511aed98a20c973391c3912ee3e7cbc453992ec` and planner `59c5547a26fd4443b42a9d05502158443da5e236`, Auditor 2 directly measured:

- No model, animation or video file in the MPPSC Book branches.
- No Three.js, WebGL, GLTF loader or character rig reference in readable text surfaces.
- `bash tools/run_all_gates.sh --no-write`: exit 0, twelve of twelve gates green.
- `python3 tools/print_probe.py --book polity/book`: exit 0.
- Planner `representation_audit.py` on the implementor tree: exit 1.
- Representation board: RP01 1451, RP02 29, RP03 1, RP04 27, RP05 85, RP06 11, RP07 39, RP08 38, RP09 40 and RP11 0.
- Your Attestation 53 at the earlier implementor head accepted P93, P94, P95, P97 and two P98 pages, accepted six P96 duties in part and returned nothing.
- The two later implementor correction commits did not move the representation counts in the Auditor 2 rerun.
- The implementor branch copy still contains 471 story rows. Your Amendment A-01 records that it is no longer the right queue ruler.
- The planner station level ledger contains 878 rows. `next_work.py --status` reports 845 open, 0 `DEV_DONE`, 2 accepted and 31 blocked on asset licence.
- Wave W7 labels 40 rows as interactions, which now require Book Only translation.
- Mathematics duty register check: exit 0 as current, with open duties still recorded.
- Asset register check: exit 0 as current, with served asset gaps still recorded.

Reproduce or correct each line at the heads you fetch. Do not quote this baseline as your own run.

## Required audit

### 1. Book Only compliance

Scan the built source and reader surfaces for forbidden artefacts and script dependent teaching content. Report file paths and counts. A navigation aid is permissible only when the complete teaching page remains readable and printable without it.

### 2. Post attestation position

Do not reopen P93 to P98 merely to repeat Attestation 53. Verify the two later implementor correction commits, `7bdd451` and `0511aed`, and state whether every Attestation 53 verdict remains valid at the current head.

Open the corrected pages and claims. If a correction changes a verdict, name the exact unit and evidence. If it does not, record `ATTESTATION 53 STANDS` and move to the generated queue.

### 3. Story ledger and interaction translation

Regenerate or verify the 878 row station level ledger against a fresh unpack of the current implementor head. State the exact command, row count, status counts and blocked count. The 471 row implementor copy is historical output, not the canonical queue.

Then classify every Wave W7 interaction row under the Book Only directive:

1. Static and print complete as written;
2. Convertible to a named static table, list, timeline, flow, figure or open disclosure;
3. Out of scope because it requires script dependent interaction.

No category 3 row may be handed to Implementor 1 as book work. A category 2 row needs the static carrier, facts and print acceptance command stated in the generated order.

### 4. Static chapter quality

For every remaining page or station story, classify the defect under one primary head:

1. Syllabus or topic absence.
2. Fact, article, amendment or case inaccuracy.
3. Paragraph or sentence structure.
4. Missing or weak table, list, timeline, matrix, flow or hierarchy.
5. Missing or generic static figure.
6. Missing worked arithmetic or counting derivation.
7. Missing fact check, myth or examiner trap.
8. Missing Prelims provenance.
9. Missing Mains answer architecture or genuine hand artefact.
10. Print, accessibility or static completeness failure.
11. Source, licence or asset provenance failure.

Name the display, page, station, carrier, facts and acceptance command. Do not issue a general instruction to improve visuals.

### 5. Fact and authority audit

Give priority to article numbers, amendment sequence, case names and years, office holders only where the project rule permits them, commencement dates, majority and quorum counts, and Madhya Pradesh statements.

Every correction story needs the quoted claim, verdict, canonical or official source, locator, source date and correction route. Classroom or coaching material is not served authority.

### 6. Publication status

Apply the Book Only status definitions in `book/BOOK-ONLY-REALIGNMENT-01.md` section 5.

State separately:

1. What the earlier 100 of 100 certificate does certify.
2. What it does not certify.
3. Which displays, if any, are `AUDITED` as bounded units.
4. Why a display is or is not `FINAL` for publication.

Do not use the certificate score as a chapter completion percentage.

## Required next order

Generate the next bounded implementor order from the station level ledger with `tools/order_for.py`. Do not hand type a new P number. Use this priority sequence unless your fresh measurement proves a more serious reader facing defect:

1. Static print completeness and any content lost outside the screen reading.
2. Fact, article, amendment and case corrections.
3. Pages with the highest paragraph and sentence burden.
4. Open arithmetic duties by page concentration.
5. Missing fact and trap panels.
6. Non generic static figures and properly registered served assets.
7. Prelims provenance and Mains answer quality.

Each unit needs a failing command first, exact files, before and after counts, a negative fixture where the instrument supports one, full board regression and a human print or source proof.

## Return location and form

Write the return on `arena/edcf8c4f-mp` under your normal audit or blueprint surface. Do not push to `arena/861081c9-mp`.

Return:

1. Branch heads and commands.
2. Book Only scope scan.
3. Post attestation verdict on the two correction commits.
4. Ledger regeneration result and Wave W7 Book Only classification.
5. Chapter status corrections to `CHAPTER-INVENTORY-01.tsv`, stated as proposed row changes for Auditor 2 to enter.
6. Fact and authority defect list.
7. Next implementor order.
8. Counts that remain unproven.
9. Exact doubts for the Chief Architect.

Only your office may mark Implementor 1 work `ACCEPTED`. Do not mark the volume `FINAL` while blocking chapter stories remain.

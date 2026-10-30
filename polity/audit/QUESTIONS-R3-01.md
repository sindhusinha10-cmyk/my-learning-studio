# Questions for R3, three of them, two blocking

Written at the end of R3, per `QUESTION-PROTOCOL-01.md`, in the branch the work is in. The `sha` field
names the parent `b6328a9` and says plainly that the questions travel in the commit that carries this
file, because a commit cannot contain its own hash. Every question has a default, and each default was
applied where the answer was needed to finish, marked `assumed, see Q-R3-nn` in the report.

---

## Q-R3-01

| field | value |
|---|---|
| `id` | Q-R3-01 |
| `sha` | the commit that carries this file, on top of `b6328a9` |
| `question` | Do the two dead markers stand deleted, when the previous round had already served the two pictures behind them as figures? |
| `evidence` | `R3-IMPLEMENTATION-01.md` section 3 orders both markers deleted because each page already draws the event, and `IMAGE-AND-SVG-POLICY-01.md` section 5.7 forbids a second plate of an event the page draws. The tree at `b6328a9` had instead served `01-s01-plassey.webp` as 01a Fig 17 and `01-s03-buxar-1764.webp` as 01b Fig 1, both now gone. Measured after the deletion: `python3 tools/check_markers.py` exit 0, 0 markers in 36 pages; `python3 tools/check_images.py` exit 0, 7 served, 10 held, 59 retired, 0 unaccounted. |
| `options` | **(a) the sheet wins:** the markers stay deleted and the two files stay `retired, deletion scheduled: end of R8`. **(b) the earlier round wins:** the two markers come back as figures, the two rows go back to `served`, and section 3 of the sheet is corrected. **(c) both:** deleted here, re-served in R8 when the duplicate rule is re-read against the annotation work. |
| `default` | **(a)**, which is what the round did: the sheet says delete, the carrier is named in each ledger row, and no allowance line moved. |
| `blocking` | **blocking**: it decides whether the two files are served or retired in the ledger, and every later round quotes that count. It stops the ledger from being final and it stops the R8 deletion list being countable. |
| `needed by` | the R8 image deletion commit, and any report that quotes served versus retired |

## Q-R3-02

| field | value |
|---|---|
| `id` | Q-R3-02 |
| `sha` | the commit that carries this file, on top of `b6328a9` |
| `question` | Does `check_annot.py` count as accepted when it exits 1 on the prototype because the prototype itself breaks two of the eight rules? |
| `evidence` | `python3 tools/check_annot.py <prototype>` exit 1, three lines: `pin=punkah BAD SOURCE "Reconstruction. See the note at the top of the plate."`, `pin=boy BAD SOURCE "Reconstruction."`, and `pin=plate BROKEN HREF ../../../assets/img/01-p13-nandakumar.webp`, which resolves to the repository root and not to `polity/assets/img/`. The prototype is on the planner branch at `polity/audit/prototypes/scene-nandakumar.html`; the standing rule forbids copying it into this branch, so the proof ran on a copy in `/tmp` and the file is not in this tree. `python3 tools/check_annot.py --selftest` exit 0, four rules proved on a fixture. |
| `options` | **(a) accepted as it stands:** the tool is proved on its own fixture and reports the prototype's three faults as findings; the prototype is corrected on the branch that owns it. **(b) the source rule widens:** `Reconstruction.` becomes a permitted source for a pin whose identity the record does not give, and the tool then passes seven of eight. **(c) the prototype is copied into this branch** so it can be corrected here, which breaks the no-copy rule. |
| `default` | **(a)**: the rule stands as `INTERACTIVE-SVG-SPEC-01.md` section 6 writes it, the prototype's three faults are in this report as findings, and no file was copied. |
| `blocking` | **blocking**: R4 annotates a served scene, and the tool that judges it is the one under question. If (b) is the answer, R4's first scene may use `Reconstruction.` as a source and the rule needs to say so before the scene is built. |
| `needed by` | R4, the facsimile proof and the first annotated scene |

## Q-R3-03

| field | value |
|---|---|
| `id` | Q-R3-03 |
| `sha` | the commit that carries this file, on top of `b6328a9` |
| `question` | Do the 19 unit counts get fixed in a round that the same sheet forbids to edit a chapter? |
| `evidence` | `R3-IMPLEMENTATION-01.md` section 0.2 orders every row the tool prints as *"the only count of its class in this station, and no base word within a sentence of it"* fixed; section 14 forbids any chapter edit beyond the two markers, and `polity/blueprints/rounds/00-INDEX.md` section 2 rule 5 says do not open a second chapter inside a round. Measured: `python3 tools/check_units.py` exit 0, `19 count(s) without a base on 32 page(s)`, of which 19 rows are in the defective class and 22 are pairs read together. The 19 are named by page, station, count and noun in `polity/audit/R3-UNITS-01.md`. |
| `options` | **(a) deferred with the list:** no chapter prose is edited this round and the 19 are fixed in the round that may edit chapters. **(b) fixed here:** the 19 sentences are edited in this commit, which makes R3 a chapter round as well as a tool round. **(c) fixed page by page in R8,** with the figure rewrites, since R8 is already the chapter touch round. |
| `default` | **(a)**: the narrower instruction wins, and the list is named so nothing is lost. |
| `blocking` | **not blocking**: the round finished without the edits and the count is reported. It bounds what R3 claims, and it decides which round carries the work. |
| `needed by` | the round that next edits chapter prose, and the R13 press audit's count |

# Whole Book Blueprint 01: implementor prompt template

Use this template only within the authority in planner review `4503d8026ff71663bb9ed75b9d9c184f3527d8a4`. At this amendment, R3 is the only production wave authorised from this packet, with Chapter 02 plates in parallel. Replace every angle bracket field. Delete a section only when it is genuinely not applicable and state why.

```text
Chapter <NO> · <CHAPTER NAME>
Work unit: <ONE BOUNDED OUTCOME>

REPOSITORY AND BRANCHES
Repository: sindhusinha10-cmyk/mp
Production branch: arena/fee670f7-mp
Production baseline commit: <FULL HASH>

Planner authority:
- branch: arena/edcf8c4f-mp
- commit: <FULL HASH>
- files and sections:
  1. <PATH>, sections <...>
  2. <PATH>, sections <...>

Auditor input:
- branch: arena/861081c9-mp
- commit: <FULL HASH>
- folder: polity/audit/WHOLE-BOOK-BLUEPRINT-01/
- files and sections:
  1. 02-CHAPTER-BLUEPRINT-MATRIX.csv, row Chapter <NO>
  2. 03-CHAPTER-BY-CHAPTER-IMPROVEMENT-BLUEPRINT.md, Chapter <NO>
  3. <OTHER FILE>, sections <...>

Read planner and auditor files by git show at the named commits.
Do not merge arena/edcf8c4f-mp or arena/861081c9-mp.
Do not edit polity/blueprints/ on the production branch.
Do not hand edit built HTML.

OBJECTIVE
<One paragraph stating the learning outcome and production outcome.>

EXACT PRODUCTION SURFACE
Source page: polity/book/src/<SLUG>.html
Stations in scope: <IDS>
Stations out of scope: <IDS OR ALL OTHERS>
Figure slugs: <SLUGS>
Figure functions: <FILE AND FUNCTION NAMES>
Figkit layouts: <LAYOUT NAMES>
New layout authorised: NO, unless a planner ruling is cited here: <RULING>

RESEARCH AND FACTS
Research part files: <PATHS>
Blocks in scope, in slug / station / block form:
- <SLUG> / <STATION> / <BLOCK>
- <SLUG> / <STATION> / <BLOCK>

Facts that already print and must survive:
- <NUMBER, NAME, DATE OR CLAIM>
- <NUMBER, NAME, DATE OR CLAIM>

To verify items:
- <ITEM, CURRENT PRINTED WORDING, BLOCK>

No fact may first appear in the plate, caption or image.
If a needed fact has no block, stop that entry and report it.

EXPLANATION CHANGE
Station class: <CORE / OPENER / WORKED CASE / MAP / CARD / LEDGER>
Prose before, with command: <COUNT>
Prose target: <COUNT OR BAND>

Fact placement table required in the return:
D drawn, P prose, F footer, C caption or data twin, T retained table,
X duplicate restatement only with surviving home named.

Paragraphs or lists proposed for movement:
- <SOURCE LOCATION AND NEW HOME>

Prose that must remain because it carries argument:
- <LOCATION AND REASON>

SVG PLATE SPECIFICATION
Plate question: <QUESTION>
Layout: <FIGKIT LAYOUT>
Entries, with WHAT, WHO, HOW OR PRODUCED, NUMBER, WHY HERE:
1. <ENTRY DATA>
2. <ENTRY DATA>

Arithmetic line: <...>
Outcome line: <...>
Exam line: <...>
Trap: <...>
Data twin required: <YES OR NO>
Hand redraw version required: <YES OR NO>

Fit rule:
- production canvas 980 wide unless the planner ruling states otherwise;
- no text below 11 rendered px;
- grow, use two columns or split the plate;
- do not shrink type;
- report overlaps and frame crossings at 980, 768 and 360.

IMAGE DECISION
Choose exactly one:

A. IMAGE: none. SVG only.

B. IMAGE: existing verified image.
image_id: <ID>
served file: polity/assets/img/<FILE>.webp
register path and row: <...>
scene token: <!--SCENE:<ID>-->

C. IMAGE: generation brief proposed. Generation itself is NOT authorised while WB-D07 remains deferred to the publisher.
image_id: <ID TO BE ASSIGNED OR ASSIGNED ID>
subject:
date:
place:
people or groups:
must show:
must not show: lettering, map, named person likeness, modern object, wrong flag
aspect:
caption fact:
alt text:
source blocks:
annotation pins proposed:

No image may be inserted before its register identity exists.
Generated material must be labelled reconstruction.

BUILD ROUTE
1. Edit the source page and figure function files named above.
2. Run: python3 tools/build_polity.py
3. Run: python3 tools/build_book.py
4. Render the affected figures and inspect them visually.
5. Do not edit generated polity/book/*.html by hand.

REQUIRED CHECKS
Run and report exact commands and exit codes:
- python3 tools/build_book.py --check
- python3 tools/check_polity.py
- python3 tools/check_units.py
- python3 tools/check_numbering.py
- python3 tools/nodash.py
- station word command: <COMMAND>
- render command: <COMMAND>
- plate context command: python3 tools/check_plate_context.py --strict for new plates, or the exact current command printed by the tool
- annotation command, if applicable: <COMMAND>

ALLOWANCE
Before: <GLOBAL AND CHAPTER COUNTS, WITH COMMAND>
Expected: <RETIRED ROWS OR NO CHANGE>
Rule: the ledger may not rise. Report rows by stable identity when
available; until migration, report station, figure slug, generator call, ordinal and problem together, with a row diff for any renumber.

RETURN
Create: polity/audit/REPORT-<WORK-UNIT>.md
Commit on arena/fee670f7-mp only.
Return the full commit hash.

The report must contain:
1. baseline and return commits;
2. exact files changed;
3. station IDs before and after;
4. prose words before and after;
5. plate text nodes and plate words before and after;
6. smallest rendered type and the command;
7. fact placement table;
8. claim list in slug / station / block form;
9. build and checker commands with exits;
10. allowance before and after;
11. image IDs, files and inspection result;
12. renders inspected at 1200, 768 and 360 where applicable;
13. to verify items remaining;
14. every deviation from this prompt.

STOP CONDITIONS
Stop and report instead of improvising if:
- a figure slug or function cannot be found;
- a fact has no block;
- a source contradicts the printed page;
- the plate cannot fit at 11 rendered px;
- a new layout appears necessary;
- an image has no approved brief or register identity;
- a checker cannot fail its broken sample;
- the work would start annotation before R3 closes, Chapter 01 surgery before R7, or Chapter 27 or 28 production beyond its authorised proof;
- the allowance would rise.
```

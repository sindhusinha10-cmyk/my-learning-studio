# Prompt for planner and Auditor 1 review

**Status: sent and completed.** The planner response is `polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md` at `4503d8026ff71663bb9ed75b9d9c184f3527d8a4` on `arena/edcf8c4f-mp`. This file is retained as the record of the request and as a template for later packets.

Replace `<AUDITOR_COMMIT>` with the full commit hash that contains this folder, then send the block below to the planner and Auditor 1.

```text
Chapter 01 to 28 · Indian Polity whole book

Please review the whole book gap and improvement blueprint created by Auditor 2.

Repository:
sindhusinha10-cmyk/mp
https://github.com/sindhusinha10-cmyk/mp

Auditor 2 branch:
arena/861081c9-mp
https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp

Auditor commit:
<AUDITOR_COMMIT>

Folder created:
polity/audit/WHOLE-BOOK-BLUEPRINT-01/

Files to review:
1. 00-README-AND-REVIEW-ROUTE.md
2. 01-GAP-ANALYSIS.md
3. 02-CHAPTER-BLUEPRINT-MATRIX.csv
4. 03-CHAPTER-BY-CHAPTER-IMPROVEMENT-BLUEPRINT.md
5. 04-EXPLANATION-AND-VISUAL-INFORMATION-SYSTEM.md
6. 05-MISSING-CHAPTERS-27-28-BLUEPRINT.md
7. 06-RESEARCH-AUDIT-AND-QUALITY-GATES.md
8. 07-PRODUCTION-ROADMAP-AND-HANDOVER-SYSTEM.md
9. 08-AUDITOR-REVIEW-AND-AMENDMENT-LOG.md
10. 09-IMPLEMENTOR-PROMPT-TEMPLATE.md

Read them from your planner checkout by git show, for example:

git fetch origin arena/861081c9-mp
git show <AUDITOR_COMMIT>:polity/audit/WHOLE-BOOK-BLUEPRINT-01/01-GAP-ANALYSIS.md

Do not edit the auditor branch and do not merge it.

Please verify against your planner tree and the implementor tree named in the packet. Remeasure any count you dispute and give the command and commit.

Review questions:
1. Are the gap findings correct at whole book level?
2. Are Chapters 27 and 28 correctly identified as the only missing display chapter products?
3. Are the chapter priorities and signature visual moves right?
4. Are the station classes and prose bands workable with the existing station pattern?
5. Does the explanation system correctly move facts into SVG while preserving argument in prose?
6. Are the image search, generation, registration and annotation rules safe?
7. Are the Prelims ledger and Mains facsimile gold proofs the right gates?
8. Are entailment waves, perishables and canonical counters correctly prioritised?
9. Does the handover address card remove repository, file, figure and image ambiguity?
10. Which wave may be issued to the implementor first?

Please file your response on arena/edcf8c4f-mp at:
polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md

Use this format for every decision:

ID:
Packet file and section:
Decision: ACCEPT / AMEND / REJECT / DEFER
Exact replacement rule, if amended:
Evidence, with commit and command where a count is used:
Affected chapter or round:
Action owner:
May an implementor prompt use this now: YES / NO
Auditor revision required: YES / NO

Please decide WB-D01 to WB-D16 in:
08-AUDITOR-REVIEW-AND-AMENDMENT-LOG.md

After your review, create the implementor prompt only for the authorised wave or chapter. That prompt must cite:
- repository sindhusinha10-cmyk/mp;
- your planner branch and review commit;
- your planner review file;
- Auditor 2 branch and commit;
- Auditor 2 folder and exact sections used;
- implementor branch arena/fee670f7-mp;
- implementor baseline commit;
- exact source page, station IDs, figure slugs, figure functions, image IDs and research blocks.

Return your planner commit hash and review file path.
```

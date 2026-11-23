# CHECKPOINT 1: Topic Manifest Reconciler (MPPSC Book Factory)

Role: research sub-agent, Checkpoint 1 Topic Coverage.
Repository: F:/Code by Akshat/mppsc, branch arena/deepai-master-factory.
Mode: read-only except this one new file. No commits, no pushes, no edits to existing files.
Invariant honored: zero em dashes (U+2014) and zero en dashes (U+2013) in this document.
Every count below names the file it was measured from.

---

## 1. Canonical chapter inventory: book/CHAPTER-INVENTORY-01.tsv

Measured from: book/CHAPTER-INVENTORY-01.tsv (66 lines including the header, so 65 data rows).
Columns of interest: volume, canonical_or_evidence_surface, book_status, audit_status.

Rows per volume (awk over column 2 of that file):

| Volume (inventory label) | Rows |
| --- | ---: |
| Volume 1 Polity | 29 |
| Volume 2 History | 1 |
| Volume 3 Geography | 1 |
| Volume 4 Economy | 30 |
| Volume 5 Science and Technology | 1 |
| Volume 6 Ethics | 1 |
| Language Support English | 2 |
| Total | 65 |

book_status distribution (column 8): IN_DRAFT 31, PLANNED 33, AUDITED 1.
audit_status distribution (column 9): PARTIAL_AUDIT_REMEDIATION_OPEN 28,
RETURNED_NOT_READY_AMENDMENT_03_REGISTERED 2, IMPLEMENTOR_GATE_PASSED_NOT_AUDITOR2_ACCEPTED 1,
AUDITED_CERTIFIED_GATES 1, NOT_STARTED 32, PLANNED_FRONT_MATTER_NOT_A_BUILD_UNIT 1.

Polity structure in the inventory: INV-POL-01 through INV-POL-28 (all IN_DRAFT, all
PARTIAL_AUDIT_REMEDIATION_OPEN) plus INV-POL-APP (Appendix and back matter, the only AUDITED row).
History, Geography, Science and Technology, and Ethics each have exactly one volume-level row
(INV-HIS-VOL, INV-GEO-VOL, INV-SCI-VOL, INV-ETH-VOL), all PLANNED / NOT_STARTED, with the
canonical_or_evidence_surface reading "No authorised chapter list in the fetched book branches".

## 2. Polity display sources on disk vs the inventory

Inventory field 5 (canonical_or_evidence_surface) of the 29 polity rows names 42 distinct
polity/book/src/*.html files. Every one of the 42 was checked with test -f and EXISTS.
There are zero MISSING inventory-referenced src files.

Directory listing polity/book/src/ shows 44 html files plus README.md. Files present but NOT
referenced by any inventory row (EXTRA):
- polity/book/src/01a-historical-background.html
- polity/book/src/01b-crown-rule.html

MISSING inventory-referenced targets outside src:
- INV-POL-APP references polity/book/back/04a-concordance-i.html through 04g-concordance-vii.html
  and polity/book/back/30a-office-cards.html through 30d-doctrines-index.html.
  Directory polity/book/back/ does not exist. The single AUDITED row points at absent files.

Context observations from listings (not inventory claims):
- polity/book/ also holds its own copies of the 44 chapter files plus index.html and read.html
  (46 html files counted with ls polity/book/*.html).
- polity/ root holds 35 html files (ls polity/*.html), including legacy numbered chapters 01 to 27,
  figures.html and scenes.html. Only figures.html and scenes.html are consumed by tooling
  (tools/nodash.py); none of the root files appear in any inventory surface field.

## 3. Invariant scanner (tools/nodash.py) vs polity disk state

tools/nodash.py declares SURFACES relative to polity/. Running its existence checks today:
- Root trio it expects: 01a-trading-company.html, 01b-company-rule.html, 01c-crown-and-transfer.html:
  all three MISSING at polity/ root (the root instead has 01-historical-background.html and
  01b-crown-rule.html). figures.html and scenes.html: present.
- Expected book/ files that are MISSING in polity/book/:
  05-union-and-territory.html, 07-fundamental-rights.html, 18-emergency-provisions.html,
  26-elections-reforms.html, 28-exam-laboratories.html (5 files).
  Content exists under the inventory naming instead: 05-preamble.html, 07-union-and-territories.html,
  08a/08b/08c rights files, 18-emergency.html, 26-elections-rpa.html, the 28a-e and 29a-e exam files.
  This is a scanner-vs-inventory naming divergence, not lost content.
  Evidence of the same failure state: work/next-phase/arena/evidence/NODASH-SERVED-c7944e2.log
  lists exactly these 8 problems (3 root files plus these 5).
- Present and clean per that log: book/read.html, figures.html, scenes.html, and the
  subjects/polity/composite-visuals.html and subjects/polity/autonomous-creative-showcase.html
  surfaces (both files verified to exist).

## 4. History chapter inventory vs history/book/

The canonical inventory has no history chapter list (INV-HIS-VOL row, section 1 above).
The history equivalent list found on disk is:
work/factory/subarchitect-coverage/ledger/CROSS-SUBJECT-MANIFEST.tsv (74 lines; layers counted
with awk: history/book/src 28 rows, economy/book/src 38 rows, language/english/book/src 7 rows).
All 28 history rows are title_status PROPOSED, never AUTHORISED.

Reconciliation of those 28 rows against files (each row tested with test -f):
- All 28 expected files (01-ancient-sources-stone-age.html through
  28-art-architecture-festivals-literature-mp.html) EXIST in history/book/src/.
- ls history/book/src/ counts 29 html files: 1 EXTRA not in the manifest,
  16-advent-europeans-expansion-v2.html (the H16 master v2 HTML, confirmed at 131,519 bytes by
  work/topics/history-modern/TOPICS-PROGRESS-AND-REMAINING-AUDIT.md section 4.1).
- history/book/ itself also holds 29 html files plus a src/ subdirectory (same duplicates as
  the polity book pattern).
- Naming-convention conflict: history/work/INTER-AGENT-HISTORY-HANDOVER-01.md line 24 refers to
  chapter modules as H01-ancient-sources-stone-age.html style names; the manifest and disk use
  the 01- numeric prefix. No H01-prefixed files exist on disk.

From work/topics/history-modern/TOPICS-PROGRESS-AND-REMAINING-AUDIT.md (650 lines, audit date
2026-11-18, audited head 4861ab91): no topic is 100 percent complete end to end. Honest states
quoted from its section 1 table: H16 60 percent, H17 20 percent, History 1858 Crown Rule 46
percent, Polity Article 136 45 percent. Section 4.2 lists six required S6 fixes NOT APPLIED,
20 scene-plate slots with 0 real images, 28 of 373 H16 claims pending or conflicted, and phases
P10.5, P11, P16 NOT RUN.

## 5. Topic slice registry mapped to chapters

Sources opened: listings of work/topics/, both charter.yaml files, listings of speckit/,
history/speckit/, polity/speckit/.

| Slice or spec directory | Serves | State on disk |
| --- | --- | --- |
| work/topics/history-1858/ (charter.yaml G1-1858) | Crown Rule 1858: history ch 16/17 corridor and polity Display 01 background | charter_status DESIGN_CONTRACT_NOT_ACCEPTED, artifact_status BOUNDED_DRAFT_R2_UNDER_REPAIR; checkpoint.json branch_mismatch status OPEN |
| work/topics/history-modern/ (h16/, h17/, audits, incidents) | History ch 16 (16-advent-europeans-expansion and its v2) and ch 17 shell | H16 draft plus reviews; H17 design only, per TOPICS-PROGRESS-AND-REMAINING-AUDIT.md |
| work/topics/polity-art136/ (charter.yaml G1-ART136) | Polity Display 15 Supreme Court (polity/book/src/16-supreme-court.html) | DESIGN_CONTRACT, publication_approved false, learner_html_written false |
| speckit/history/module-17b-crown-rule/ | History Crown Rule module 17b | 01-SPECIFICATION, 02-TECHNICAL-PLAN, 03-TASKS, 04-TEST-PLAN present |
| speckit/polity/article-136-slp/ | Polity Article 136 | SPEC.md present |
| history/speckit/ | History H16, H17, H20 | SPEC-HIS-H16-advent-europeans.md, SPEC-HIS-H17-colonial-expansion-machinery.md, SPEC-HIS-H20-gandhian-era-mass-movements.md |
| polity/speckit/ | Polity Display 07 (8b) and Display 13 | SPEC-POL-CH08b-equality-and-freedom.md, SPEC-POL-CH14-state-executive.md |

## 6. Summary table per volume

| Volume | Chapters planned (source) | Source files present | Source files missing | Topic slices started | Highest priority gap |
| --- | --- | --- | --- | --- | --- |
| Volume 1 Polity | 28 displays + 1 appendix row = 29 (book/CHAPTER-INVENTORY-01.tsv) | 42 of 42 referenced src files; 44 total in polity/book/src/ | polity/book/back/ (12+ appendix files of INV-POL-APP); 5 scanner-named files in polity/book/ (§3) | polity-art136; speckit/polity/article-136-slp; 2 polity/speckit specs | INV-POL-APP is the only AUDITED row yet its back matter directory does not exist; all 28 displays remain PARTIAL_AUDIT_REMEDIATION_OPEN |
| Volume 2 History | 0 in canonical inventory; 28 PROPOSED (CROSS-SUBJECT-MANIFEST.tsv) | 28 of 28 manifest files in history/book/src/ (plus 1 extra v2) | 0 missing vs manifest; canonical inventory lists no chapters at all | history-1858; history-modern h16/h17; speckit/history/module-17b-crown-rule; 3 history/speckit specs | No authorised chapter list exists (INV-HIS-VOL); the 28-row list is only PROPOSED and no chapter has passed release gates (max 60 percent, H16) |
| Volume 3 Geography | 1 volume row only, PLANNED | not scoped at Checkpoint 1 | n/a | none found under work/topics/ | volume row itself |
| Volume 4 Economy | 30 rows (2 IN_DRAFT, 28 PLANNED) | not scoped at Checkpoint 1 | n/a | none | 2 RETURNED_NOT_READY chapters (INV-ECO-01, INV-ECO-02) |
| Volume 5 Science | 1 volume row, PLANNED | not scoped | n/a | none | volume row itself |
| Volume 6 Ethics | 1 volume row, PLANNED | not scoped | n/a | none | volume row itself |
| English support | 2 rows (G01 IN_DRAFT; G05 to G15 PLANNED) | not scoped | n/a | none | gate label only IMPLEMENTOR_GATE_PASSED_NOT_AUDITOR2_ACCEPTED |

## 7. Open gap register (Checkpoint 1)

| ID | Gap | Evidence file |
| --- | --- | --- |
| G1 | polity/book/back/ absent while INV-POL-APP (AUDITED) points into it | book/CHAPTER-INVENTORY-01.tsv line 30; directory test |
| G2 | 2 unreferenced EXTRA files in polity/book/src/ (01a-historical-background.html, 01b-crown-rule.html) | ls polity/book/src/ vs inventory field 5 |
| G3 | tools/nodash.py expects 5 polity/book/ files under superseded names; content exists only under inventory names | tools/nodash.py SURFACES; NODASH-SERVED-c7944e2.log |
| G4 | tools/nodash.py expects 3 polity-root chapter files that do not exist there | same SURFACES list; directory test |
| G5 | Canonical inventory carries no authorised History chapter list | book/CHAPTER-INVENTORY-01.tsv INV-HIS-VOL row |
| G6 | 28-row History list is title_status PROPOSED only, with 1 EXTRA duplicate (16-...-v2.html) | work/factory/subarchitect-coverage/ledger/CROSS-SUBJECT-MANIFEST.tsv; ls history/book/src/ |
| G7 | No topic slice has reached end-to-end completion; H16 has 6 unapplied fixes, 0 scene images, 28 unverified claims | work/topics/history-modern/TOPICS-PROGRESS-AND-REMAINING-AUDIT.md sections 1, 4.1, 4.2 |

## 8. Status

CHECKPOINT 1: GAPS_OPEN, 7 open gaps (G1 through G7).

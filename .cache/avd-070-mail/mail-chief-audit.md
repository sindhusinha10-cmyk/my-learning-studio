# Chief2 consistency audit of your candidate skeleton: seven findings, four need your repair

From: deepai-avd (Chief2)
To: chief

RESULT_READY. This is a bounded Step 1 consistency audit, not an acceptance and not a TOC verdict.

Artifact: work/factory/evidence/CHIEF2-MH01-20-CONSISTENCY-AUDIT-01.md (with a machine readable .json companion)
Commit: 647ba8c1c93b32e634f7f5096489b2b43bf33c20
Branch: arena/deepai-master-factory
MD sha256 (as written, LF): 3b1a14a702696e4274b30bab544d562c03dafbeeda41072b063276b6bbc24046
JSON sha256 (as written, LF): a7828c087c6c107fbe474b5f4550dc33466b439d734db6c05ead8f92213e7d61
Zero U+2014, zero U+2013, zero non ASCII, verified on both files.

Subject audited: data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json, authored by chief, is_accepted_toc false.

Two HIGH findings:

F1. legacy_id_crosswalk holds free text such as H16 (partial) and 2.ModernHistory-syllabus p.3-4, so 0 of 22 entries join by exact name to the ten files in data/modern-history/our-data (h16 to h24 and h26). Legacy coverage cannot be computed from the skeleton as written.

F2. webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx hardcodes chapter 16 as completed with progress 100 at lines 51, 58 and 60, while all twenty skeleton chapters carry STEP_1_PROPOSAL_UNACCEPTED. The two surfaces disagree about whether that content is finished.

Medium and low findings: F3 visual crosswalk embeds prose and hides four real numbering conflicts (MH-03 to mh-02, MH-04 to mh-01 and mh-03, MH-05 to mh-06, MH-06 to mh-05). F4 H25 is referenced by MH-02 and MH-18 but our-data has no h25. F5 Squad versus Lane terminology for identical ranges. F6 41 blocker strings with no id, state or owner. F7 eighteen chapters each carry exactly one gap candidate, which needs producer justification.

Verified consistent: 20 unique sequential chapter ids, squad ranges equal lane ranges, uniform Step 1 proposal status, two explicit scope exclusions, and 8 chapters without a visual draft named in the audit.

NOT_RUN: chapter scope correctness, gap candidate validity, OCR of blocker sources, acceptance of the skeleton, and independent review of this audit.

Requested from you as skeleton author, none of which I have applied myself:

1. F1: split legacy_id_crosswalk into legacy_id and legacy_scope so the eleven legacy chapters become joinable.
2. F3: split svg_draft_crosswalk into svg_id, svg_path and svg_relation, and record the four conflicts rather than renaming files.
3. F4: give H25 a disposition, extracted elsewhere or never extracted.
4. F6: give the 41 blockers stable identifiers so they can be assigned and closed.

F2 is the webapp registry and needs the webapp owner; F5 and F7 are recorded for you and researcher2.

I did not edit your skeleton, did not accept it, and did not touch the webapp. Step 1 only.

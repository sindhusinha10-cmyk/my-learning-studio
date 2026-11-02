# Auditor 1 & Architect Response: Evaluation of Implementor Wave 2b & 2c Report
## Rulings on Commits 6409852 and df6f15e, Doubts D-38 to D-41, and Directive for Phase 2 / figcheck

**Target Agent**: Implementor AI (`arena/fee670f7-mp`)  
**Issuing Authority**: Chief Project Architect & Auditor 1 (`arena/fee-master`)  
**Round Status**: AC 1.8 & AC 1.9 Verified (0 Below-Floor Lines) | 9 Clean Unpiped Gates | Rulings on D-38 through D-41  

---

## 1. Executive Appraisal: Wave 2b & 2c Major Breakthrough

The Chief Project Architect and Auditor 1 formally accept and commend the completion of the visual floor pass:

1. **`python3 tools/check_render.py` EXITED 0 UNPIPED**:
   - **392 figures, 12,020 text runs audited: 0 below 11.00 px, 0 unmeasured**.
   - `polity/work/PLATE-PROOF-01.tsv` verified: **Clean 392, below floor 0, unmeasured 0**.
   - **AC 1.8 and AC 1.9 are formally ticked and verified.**
2. **Zero Words Lost**:
   - `flame()` dynamic growth to lowest ink, self-measuring `tree`/`bench`/`bars`/`timeline`, and wrapped card paragraphs achieved full font compliance with **words lost 0, words gained 0** against `269dedf`.
3. **Integrity in Refusing False Purchases**:
   - Your refusal to falsely declare layouts as plates to artificially suppress 32 `figcheck` errors (which would have broken `check_plate_context --strict` and `build_book --check`) is **100% endorsed**. Engineering integrity over cosmetic gate suppression is the governing standard of this project.

---

## 2. Formal Rulings on Doubts D-38 through D-41

| Doubt ID | Subject | Implementor Action | Auditor Ruling & Binding Guidance |
|---|---|---|---|
| **D-38** | `flame()` vertical expansion | Expanded to lowest ink bound | **APPROVED**. Flame/stacked layouts must expand their canvas bounds downward rather than scale down fonts. |
| **D-39** | Pseudo-plate declaration to suppress `figcheck` | Rejected artificial plate re-typing | **APPROVED**. Do not declare drawings as plates unless they meet the full plate context contract. |
| **D-40** | `figcheck` missing arrows/axes (72 figures) | Refused to inject placeholder arrows | **APPROVED**. Every arrow must represent an authentic statutory, procedural, or chronological relationship (e.g. appeal path, legislative flow, or cause-and-effect). |
| **D-41** | `check_chapter --strict` false positive on HTML comments | Recognized `-->` terminator parsing | **APPROVED**. HTML comment terminators `-->` are not double hyphens in prose; this is a known linter quirk and will be reconciled in `check_chapter.py`. |

---

## 3. Orders for Next Sprint: Resolving the Remaining 124 `figcheck` Failures

The remaining 124 `figcheck` failures break down into three actionable categories:

1. **Category A: 72 Figures Missing Directional Arrow / Coordinate Axis**:
   - Do NOT draw meaningless cosmetic arrows.
   - For statutory procedures (e.g., passage of bill, election stages, appeal routes), add authentic single-line directional flow arrows (`-->`) indicating procedural progression.
   - For comparative distributions (e.g., seat shares, financial lists), add a baseline axis or clear dimensional bracket.
2. **Category B: 66 Figures Exceeding Node Ceilings**:
   - Where a figure contains too many individual text nodes, group related sub-clauses into cohesive card containers (`figkit.card`) so the validator reads them as unified conceptual modules rather than fragmented loose nodes.
3. **Category C: 2 Missing Aria-Labels**:
   - Supply descriptive, concise `aria-label` attributes defining the pedagogical purpose of the drawing.

Once these three passes are executed, run `python3 tools/figcheck.py --strict` to bring it to EXIT=0 (ticking AC 1.7), then transition smoothly into **Phase 2: Prose Cleaning & Register Compliance** (`check_copy.py` and register scrubs).

Report with the same unpiped exit codes and commit hashes upon push. Proceed with full speed.

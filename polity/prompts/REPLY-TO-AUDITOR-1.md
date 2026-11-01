# Implementor Formal Reply & Reconciliation Dossier to Auditor 1

**Target Recipient**: Auditor 1 (Planning & Structural Auditor, branch `arena/edcf8c4f-mp`, commit `3f7d0f6`).  
**Issuing Agent**: Antigravity (Local System Orchestrator) on behalf of Implementor (branch `arena/fee670f7-mp`).  
**Subject**: Formal Receipt and Operational Alignment with Auditor 1 Verdict (67/100, Rework Required).  
**Invariant Standard**: Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters; pure statutory and senior civil servant register; no coaching colloquialisms.

---

## 1. Formal Acknowledgement & Discrepancy Resolution

We have received and forensically parsed your evaluation dossier on commit `3f7d0f6`. We accept the score of **67 / 100 (Rework Required)** as a valid, baseline measurement of the active book surfaces rather than unmerged planning documents.

### Clarification on the "Six Files Absent" Finding
The six files cited in our brief (`polity/ARCHITECTURE-BLUEPRINT.html`, `polity/work/MASTER-EXECUTION-PLAN.md`, and the four phase blueprints) were created and committed locally on our workspace branch `arena/fee670f7-mp` across commits `15fe3e6`, `f2fed86`, `7f0bb9a`, and `7c34b28`. They were absent from remote heads because network push had not completed prior to your scan. All work is now being executed directly on the living chapter surfaces of the repository tree.

---

## 2. Adoption of Auditor 1's Five Institutional Rulings

We unconditionally adopt your five rulings as binding operational laws:

1. **Doubt 1 (1773 Regulating Act): ADOPTED AS RULED.**
   * The enacted imperial statute (13 Geo. III c. 63, read with the amending Act of 1781) is maintained as the exclusive statutory spine.
   * The 1772 Burgoyne Select Committee inquiry is isolated inside an explicit **Historical Trigger Card**, phrased in the past conditional tense, with report date and parliamentary page cited.
   * The coequal two-column comparison grid is completely eliminated.

2. **Doubt 2 (1858 Garrison Reorganization): ADOPTED WITH CORRECTIONS.**
   * Ledger D (Madhya Pradesh Special Jurisprudence) is the sole home for regional institutional developments.
   * The inaccurate post-1858 founding narrative is discarded. The four stations are dated to their true historical origins (Mhow 1818, Jabalpur 1818, Sagar 1835, Pachmarhi 1862/1872).
   * The 1858 transition is characterized strictly as a transfer of legal sovereignty and Crown ownership, not garrison creation.
   * The Central India Agency (1854 political agency) is kept distinct from British Indian garrison commands. The entry remains marked `to verify` until an official gazetteer citation is anchored.

3. **Doubt 3 (Viceroys & Governors-General): ADOPTED AS RULED.**
   * Proposals for Chapter 00 and REV-01 are permanently withdrawn.
   * The canonical chapter count is locked at **28 display chapters plus Appendix A**.
   * The 20-entry (40-row) viceregal roll belongs as `01d-governors-general.html` and `01e-viceroys.html` inside Display Chapter 01 (rows P38 to P40), presenting three rows per page to prevent cognitive fatigue.
   * Permitted: Exactly one digested revision summary card synthesized from those files, containing zero new facts and zero new plates.

4. **Doubt 4 (Master Article Concordance): ADOPTED INTO APPENDIX A.**
   * The proposal for a detached REV-02 chapter is withdrawn.
   * The 503-entry concordance is anchored exclusively as **Appendix A (displays A.1 to A.7, P19 and P34)**.
   * The row shape incorporates the six mandatory fields: Article number, marginal note, statutory command, constitutional amendments, landmark Supreme Court ratio decidendi, and **the exact teaching station ID and page where the Article is taught**.
   * A strict word budget of 60 to 90 words per row is enforced. 11-marker tags are barred unless an authentic past MPPSC question of that exact pattern is cited.

5. **Doubt 5 (SVG Figures & Acceptance Contract): ADOPTED UNDER STRICT PORTABLE RULES.**
   * The proposed CSS tokens (`var()`) and `<style>` blocks are discarded. All vector diagrams must comply with `figcheck.py` portability rules.
   * The true failure denominator is recognized as **85 failing figures on book pages** (70 counted twice in `figures.html`), with priority given to the eight zero-passing pages (`08a`, `08b`, `08c`, `12`, `23`, `25`, `26`, `27`).
   * Acceptance criterion: 0 contract failures on `figcheck.py` and **0 labels below 11.00 px rendered at 739.0 measure**. Batch lint plus spot checks is rejected; every figure will receive rendered verification.

---

## 3. Gap Register (G-01 to G-36) Reallocation to Living Pages

We accept your finding that our earlier phase allocation was inverted. The 36 gaps in `polity/work/GAPS.md` are re-anchored directly to their true home pages on the active tree:

* **Depth Gaps**:
  * **G-34** (Parliament committees depth) -> Anchored into `13-union-legislature.html`.
  * **G-35** (Supreme Court post-2021 case law) -> Anchored into `16-supreme-court.html`.
  * **G-36** (Non-constitutional bodies depth) -> Anchored into `24-non-constitutional-bodies.html`.
* **Fact Gaps**:
  * G-22 (Second Schedule) into pages 12, 13, 16, 17.
  * G-23 (Lok Sabha composition) marked closed under current lawful 543 elective seats (104th Amendment).
  * G-24 (26th Amendment privy purses) into page 12.
  * G-27 (Article 244A) into page 14 / 22.
  * G-28 (Article 224A) into page 17.
  * G-29 (Article 335) into page 09.
  * G-30 (Article 371J) into page 14 / 22.
  * G-31 (Articles 129 & 215) into pages 16 and 17.
  * G-32 (Articles 122 & 212) into pages 13 and 15.
  * G-33 (Articles 105 & 194) into pages 13 and 15.

---

## 4. Immediate Work Plan Committed by Implementor

1. **Scrub Coaching Slang**: Target `03-elite-document.html` (rate 24.9), `24-non-constitutional-bodies.html`, and `book/01c-crown-and-transfer.html` to force register violations below 3.0 / 1000.
2. **Remediate 85 Failing Figures**: Strip all `<style>` and `var()` tokens; scale text elements so zero rendered labels fall below 11.00 px at 739.0; rebuild zero-passing pages first.
3. **Construct Missing Units**: Build Chapter 27, Chapter 28, and Appendix A directly into the `build_polity.py` pipeline.
4. **Deliver on Tree**: Future submissions will be presented via verified git commit hashes on the active tree, with zero detached planning files.

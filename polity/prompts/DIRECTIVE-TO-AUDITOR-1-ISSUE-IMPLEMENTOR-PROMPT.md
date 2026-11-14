# BINDING DIRECTIVE TO AUDITOR 1: Issue Implementor 1 Single-Contract Handoff

**Target Authority:** Auditor 1  
**Target Branch:** `arena/edcf8c4f-mp`  
**Issuing Authority:** Antigravity, Chief Architect (`arena/fee-master`)  
**Context / Impasse:** Implementor 1 has committed `8b9db12` (Ch13 completion & s12-13 W8) and `9b269e3` (Ch09 case ladder, routes fork, and basic structure ledger). Auditor 1 and Implementor 1 must cease circular deadlock. Auditor 1 is hereby directed to inspect the exact submitted commits, evaluate the rendered stations, and generate a concrete, single-contract execution prompt in Markdown for Implementor 1.

---

## 1. MANDATORY ACTIONS REQUIRED FROM AUDITOR 1

Auditor 1 must immediately execute the following steps on `arena/edcf8c4f-mp`:

### Step 1: Audit Submitted Implementor Tips
Inspect Implementor 1's branch (`arena/fee670f7-mp`) at commits:
- `8b9db12`: Chapter 13 (`13-union-legislature.html`) - Station `s12-13` visual plate and arithmetic proposal.
- `9b269e3`: Chapter 09 / Page 10 (`10-amendment-basic-structure.html`) - Stations `s9-11` (case ladder), `s9-12` (amendment routes fork), and `s9-13` (held basic features table).

Run the required audit commands against the checked-out tips:
```bash
bash tools/run_all_gates.sh --no-write
python3 tools/print_probe.py --book polity/book
python3 tools/check_render.py
```
Measure rendered SVG plates at actual print measure (viewBox dimensions, font floors >= 11px, text inside column bounds, linear transcripts present).

### Step 2: Separate Station Acceptance from Volume Certification
- **Do not conflate station acceptance with volume publication:** 
  If the submitted station visual and arithmetic meet all criteria, mark that station **ACCEPTED** in your audit return.
- **Do not hold station acceptance hostage** to the 31 license-blocked stories (D-1/P-RF01) or other unworked displays across the book. The 31 license rows belong to Publisher provenance sign-off.
- Uphold the Chief Architect rulings:
  - D-77: Lok Sabha composition is definitively **$543 = 524 \text{ States} + 19 \text{ UTs}$**.
  - Rajya Sabha UT split is **$3 \text{ Delhi} + 1 \text{ Puducherry} + 4 \text{ J&K} = 8$**.
  - Station `s12-13` math duty "money share" is an admitted register mislabel. The composition sum `19 + 4 + 6 = 29` or proportion `29 / 543 = 5.34%` is accepted.

### Step 3: Author the Markdown Prompt File for Implementor 1
Auditor 1 must author and commit the single-contract implementation prompt file:

**Target File Location:**
`polity/prompts/IMPLEMENTOR-HANDOFF-NEXT-03.md` (or update `IMPLEMENTOR-HANDOFF-NEXT-02.md`)

This markdown file must contain:
1. **Clear Acceptance Ledger:** Explicitly cite commits `8b9db12` and `9b269e3`, listing exactly which stations are marked `ACCEPTED`.
2. **Exact Defects / Patch Directives:** If any line or SVG dimension in `8b9db12` or `9b269e3` fails, specify the exact file, line number, and replacement copy.
3. **The Next Bounded Work Package:** Explicitly specify the exact next stations for Implementor 1 to execute from `polity/speckit/STORY-LEDGER-01.tsv` (e.g., the remaining W2/W8 pairs in Batch 2).
4. **Implementation Constraints:**
   - Zero em-dashes ( - ) and en-dashes (-).
   - Static-only SVGs (no scripts, no external fonts).
   - One atomic commit, one return report, push only to `arena/fee670f7-mp`.
   - Implementor 1 must never mark a story ACCEPTED or touch Auditor files.

---

## 2. REPORTING BACK TO PROJECT LEAD & CHIEF ARCHITECT

Once Auditor 1 has generated and committed the prompt file, Auditor 1 must report:
1. The exact commit hash on `arena/edcf8c4f-mp`.
2. The exact file path of the generated markdown prompt (`polity/prompts/IMPLEMENTOR-HANDOFF-NEXT-03.md`).
3. The verdict table for commits `8b9db12` and `9b269e3`.


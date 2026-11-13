# Subtopic Quality Review Checklist: Unit Tests for Requirements & Content

**Purpose:** Quality, clarity, and completeness validation for all atomic subtopic blueprints and textbook production modules across Indian Polity.  
**Ownership:** Reviewer-owned requirements-quality checklist. `[ ]` indicates unverified criterion; `[x]` indicates criterion verified by reviewer.  
**Standard:** Strict Zero-Dash Rule (`python tools/nodash.py` verified).

---

## 1. Canonical Source & Fact Inventory Completeness

- [ ] Does the subtopic trace its claims exclusively to authorized canonical sources (Bare Acts, CAD Volumes 1 to 12, Granville Austin, D.D. Basu, M. Laxmikanth 8e)?
- [ ] Is every empirical statement and numerical figure cross-referenced with a permanent fact key (`F-{CH}-{NNN}`)?
- [ ] Are all third-party coaching handles, informal YouTube channels, and unverified coaching notes completely absent?
- [ ] Are primary statute citations complete with exact article, section, schedule, and amendment numbers?

---

## 2. Four-Pillar Pedagogical Scaffolding Integrity

- [ ] **Catalyst / Trigger:** Is the historical dilemma, political crisis, or comparative legal necessity clearly identified without vague generalities?
- [ ] **Statutory Mechanism:** Are the precise legal rules, voting formulas, quorum requirements, or constitutional amendments explicitly detailed?
- [ ] **Institutional Outcome:** Is the long-term republican impact, administrative balance, or judicial precedent clearly distinguished from the triggering event?
- [ ] **Exam Trap:** Are specific chronological pitfalls, terminology traps (e.g. "Federation" vs "Union of States", positive vs negative secularism), and state PSC lures explicitly highlighted?

---

## 3. Visual Scaffolding & Calm Matte Palette Standards

- [ ] Does the visual design strictly adhere to the calm matte editorial palette (`#f8fafc`, `#eff6ff`, `#f0fdf4`, `#fffbeb`, `#fff1f2` with `#0f172a` typography)?
- [ ] Are solid pitch-black cards (`#000000`, `#0a0a0a`) and dark monolithic blocks completely eliminated?
- [ ] Are electric bright neon yellows (`#ffff00`, `#facc15`) and high-saturation aggressive reds completely absent?
- [ ] Do all SVG containers define responsive `viewBox` coordinates with fluid scaling (`width="100%" height="100%"` or `max-height`)?
- [ ] Is text contrast verified across all containers, ensuring zero light-on-light or dark-on-dark unreadable labels?

---

## 4. Triple Visual Representation & Recommendations

- [ ] Are three distinct visual representations specified for the subtopic:
  - **Option A:** Comparative Matrix / Asymmetry Table
  - **Option B:** Process Flowchart / Sequential Stepper SVG
  - **Option C:** Radial Hub / Dialectical Balance Diagram
- [ ] Is an explicit **Best Recommendation** designated with clear pedagogical justification?
- [ ] Does the atom include an **Accessible Text Twin** (80 to 100 words) providing complete semantic equivalence for screen readers and rapid revision?
- [ ] Does the atom provide an actionable **45-Second Exam Sketch** with step-by-step ballpoint drafting instructions for 5-marker and 11-marker answer writing?

---

## 5. Model Answer Precision & MPPSC Scoring Compliance

- [ ] Is a 3-Marker model question provided with an exact 15 to 20-word crisp definition?
- [ ] Is a 5-Marker model question provided with a structured 50 to 60-word point-wise explanation?
- [ ] Is an 11-Marker model question provided with a comprehensive 200-word structured essay containing Introduction, Statutory Analysis, Case Law / Critical Evaluation, and Conclusion?
- [ ] Are all model answers written in complete grammatical prose rather than fragmented bullet notes?

---

## 6. Madhya Pradesh Special Governance Footprint

- [ ] Does the subtopic integrate state-specific MPPSC anchors where applicable (e.g. CP & Berar leaders, MP Constituent Assembly delegates, MP High Court Jabalpur, MP PSC Indore, MP Panchayati Raj Act 1993)?
- [ ] Are historical and legal facts concerning Madhya Pradesh verified against official state archives and Gazette notifications?

---

## 7. Punctuation Invariant: Zero-Dash Rule

- [ ] Is the document completely free of em-dashes (`\u2014`)?
- [ ] Is the document completely free of en-dashes (`\u2013`)?
- [ ] Does `python tools/nodash.py` report clean on all affected served surfaces?

---

## 8. Safe Candidate Review & Workspace Isolation

- [ ] Are automated AI revisions staged in an isolated candidate directory (`_candidate/` or `_temp/ai_workspaces/`) rather than overwriting production files directly?
- [ ] Does the review packet provide a clear side-by-side diff, primary source citations, and copy-ready feedback text?
- [ ] Is final promotion to production guarded by automated verification checks?


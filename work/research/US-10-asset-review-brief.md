# US-10: Independent H17 Candidate Asset Review — Research Brief

**Objective:** Define "candidate asset review" in the pedagogical context of the AVD History book project (H17: The Great Revolt of 1857), specify assets, criteria, status, gaps, and recommended review approach with an independent reviewer.

---

## 1. Definition of "Candidate Asset Review"

In the AVD History book pedagogical context, a **candidate asset review** is a bounded, evidence-bound inspection of visual and supporting assets nominated for inclusion in a chapter's staged HTML presentation. The review evaluates each asset against a fixed checklist of quality, accessibility, historical, and typographical criteria. Its purpose is to determine whether the asset is **ACCEPT_RECOMMENDATION**, **CHANGES_REQUIRED**, or **NOT_ASSESSABLE** before it can be mounted into the chapter's living revision.

Key properties of a candidate asset review (per US-10.json and coordination framework):

- **Eligibility:** Actual available non-author reviewer; Auditor3 excludes assets it created.
- **Inputs:** Actual five H17 SVG candidate files plus source briefs and planned placements.
- **Output:** Per-asset verdict with evidence at `work/backlog/outputs/US-10/<actual-worker>/ASSET-REVIEW.md`.
- **Acceptance:** Inspect real bytes and meaning, provenance/rights, source limits, labels, geography, accessible equivalents and useful print size. No asset silently closes Chief/architect gates.
- **State:** READY for bounded eligible review (US-10.json).
- **Dependencies:** Missing source briefs remain blockers. Generated schematic scenes are not archival evidence.

The review is **independent** — the reviewer must not be the person who created the assets, and the chapter author must not self-approve (per work/backlog/USER-STORIES-BUCKET.md: "the teaching review is self-approved" is flagged as a blocker).

---

## 2. Specific Assets to Review

The five H17 SVG candidate assets identified for US-10, all housed in `history/assets/svg/`:

| Asset ID | File | Subject | Current Status (from US-10-H17-ASSET-REVIEW.md) |
|----------|------|---------|-----------------------------------------------|
| 01 | `svg-h17-img-01-shankar-shah.svg` | Execution of Raja Shankar Shah and Kunwar Raghunath Shah, Jabalpur 1857 | **REVISE** — 1 stroke-width fix (ground texture lines `stroke-width="1"`) |
| 02 | `svg-h17-img-02-rani-avantibai.svg` | Rani Avantibai of Ramgarh Defense Against Major Waddington 1857 | **REVISE** — contrast failure (WCAG AA) + 15+ stroke-width fixes |
| 03 | `svg-h17-img-03-saadat-khan-indore.svg` | Saadat Khan and Malwa Mutineers Storming Indore Residency 1 July 1857 | **REVISE** — contrast failure (WCAG AA) + 25+ stroke-width fixes |
| 04 | `svg-h17-img-04-tatya-tope.svg` | Tatya Tope Narmada Crossing Autumn 1858 | **REVISE** — contrast failure (critical, near-monochrome dark-on-dark) + 3 stroke-width fixes |
| 05 | `svg-h17-img-05-gwalior-fort.svg` | Rebel Entry into Gwalior Fort 1 June 1858 | **REVISE** — 3 stroke-width fixes only; contrast borderline acceptable |

**Additional asset types in the H17 chapter (not the five US-10 candidates but part of the broader review context):**

- **HTML staging:** `17-great-revolt-1857.staged.html` at `work/topics/history-modern/avd/staging-h17/` — the living chapter revision containing the five SVG placements, causal spine tables, key-discrimination boxes, and accessible data twins.
- **Practice tables:** 6-column causal spine table (Station S1), practice question tables embedded in each station.
- **Repetition data:** MPPSC high-yield takeaways panel, revision takeaways at the chapter end.
- **SVG fallbacks and semantic twins:** `<div class="sr-only visual-twin"><table>` data twins embedded as SVG comments (present in all five assets).

---

## 3. Review Criteria

Each asset is evaluated against the following 10 criteria (per the US-10 asset review report structure). All criteria must achieve **PASS** for an **ACCEPT** verdict; otherwise **CHANGES_REQUIRED**.

| # | Criterion | Description | Threshold |
|---|-----------|-------------|-----------|
| 1 | **XML Validity** | `<?xml version="1.0" encoding="UTF-8"?>` present; `<svg>` well-formed | PASS: all 5 assets |
| 2 | **viewBox** | `viewBox="0 0 960 540"` on `<svg>` element | PASS: all 5 assets |
| 3 | **ARIA** | `role="img" aria-labelledby="title desc"` | PASS: all 5 assets |
| 4 | **Title/Desc Matching IDs** | `<title id="title">` + `<desc id="desc">` with matching IDs | PASS: all 5 assets |
| 5 | **WCAG 2.1 AA Contrast** | Foreground/background ≥ 4.5:1 for all meaningful element pairs | **FAIL:** Assets 2, 3, 4 critically; Asset 1 passes; Asset 5 borderline |
| 6 | **Zero em-dashes (U+2014) / en-dashes (U+2013)** | No U+2014 or U+2013 found in file | PASS: all 5 assets |
| 7 | **Entity Escaping** | All `&` escaped as `&`; no bare `&` characters | PASS: all 5 assets |
| 8 | **Semantic Text Twin** | `<div class="sr-only visual-twin"><table>` present with complete element/historical detail table | PASS: all 5 assets |
| 9 | **Print-Safe Stroke Width** | All structural `<line>`, `<path>`, `<rect>`, `<circle>`, `<ellipse>`, `<polygon>` strokes ≥ 1.5 | **FAIL:** All 5 assets have sub-1.5 strokes on detail lines |
| 10 | **Historical Accuracy** | All anchors present per `IMAGE-GENERATION-PIPELINE.md` (subject, context, visual composition, style/specs) | PASS: all 5 assets (anchors correct, but remediation needed for other criteria) |

**Additional typographical constraints from the Zero-Dash Status (IMAGE-GENERATION-PIPELINE.md: "Certified clean (0 em-dashes, 0 en-dashes)"):**

- Zero U+2014 (em-dash) and U+2013 (en-dash) characters in any asset or associated prose.
- The broader AVD project enforces this at the chapter level (AGENTS.md: "Strictly 0 em-dashes and 0 en-dashes").

---

## 4. Source Citations for Each Asset

Each asset's historical accuracy is anchored to specific sources documented in `evidence.json` and the `IMAGE-GENERATION-PIPELINE.md` master catalogue:

| Asset | Primary Source Anchors |
|-------|----------------------|
| 01 (Shankar Shah) | `IMAGE-GENERATION-PIPELINE.md` [H17-IMG-01]: Execution of Raja Shankar Shah and Kunwar Raghunath Shah, Jabalpur 18 Sept 1857. Anchors: arrested at Purwa 14 Sept 1857 after poetry discovery; executed 18 Sept 1857 by Deputy Commissioner E. Clark. Visual: regal Gond attire, bound to two 9-pounder field guns, overcast morning sky. Also cited in `17-great-revolt-1857.staged.html` lines 459-478 (accessible data twin: Shankar Shah execution). |
| 02 (Rani Avantibai) | `IMAGE-GENERATION-PIPELINE.md` [H17-IMG-02]: Rani Avantibai of Ramgarh Defense. Anchors: Ramgarh estate (Mandla). Refused Court of Wards, mobilized 4,000 fighters, initial victory near Mandla, final stand at Devhargad. Visual: dark horse, Bundela armor and veil, curved talwar, directing archers/matchlock riflemen, forested hill ravines, colonial infantry in red coats. Also cited in `17-great-revolt-1857.staged.html` lines 482-488 (Court of Wards dispute). |
| 03 (Saadat Khan) | `IMAGE-GENERATION-PIPELINE.md` [H17-IMG-03]: Saadat Khan and Malwa Mutineers Storming Indore Residency. Anchors: 1 July 1857, 8:40 AM. Resident Colonel Henry Marion Durand caught unprepared; rebel cavalry stormed gates; treasury captured; Durand fled toward Sehore and Hoshangabad. Visual: Saadat Khan on horseback with drawn talwar, Holkar sowars through iron gates, white neoclassical Residency, two 6-pounders, panic sentries in red coats, morning sunlight. Also cited in `17-great-revolt-1857.staged.html` lines 490-510 (Saadat Khan and Malwa mutineers). |
| 04 (Tatya Tope) | `IMAGE-GENERATION-PIPELINE.md` [H17-IMG-04]: Tatya Tope's Mobile Cavalry Evading Converging Columns. Anchors: Autumn 1858, crossing Betwa and Narmada rivers between Bundelkhand, Malwa, Satpura ranges, evading British divisions under Napier, Michel, Roberts. Visual: Tatya Tope in Maratha turban and woolen cloak on horseback at riverbank shallows at dusk, scouts on ridgeline, supply horses with AMMO boxes, rugged sandstone ravines. Also cited in `17-great-revolt-1857.staged.html` lines 248-290 (Peasant ruin and moneylender's ledger; cartridge trigger). |
| 05 (Gwalior Fort) | `IMAGE-GENERATION-PIPELINE.md` [H17-IMG-05]: Entry of Rebel Forces into Gwalior Fortress. Anchors: 1 June 1858. Rebel coalition (Rani Lakshmibai, Rao Sahib, Tatya Tope) entered Gwalior Fort after routing Scindia forces at Morar. Visual: sandstone ramparts and Man Mandir twin towers with blue tile bands, Elephant Gate (Hathi Pol), Rani in warrior attire beside Rao Sahib, cheering Gwalior garrison sepoys, Maharaja Jayajirao Scindia and Dinkar Rao fled to Agra. Also cited in `17-great-revolt-1857.staged.html` lines 430-480 (Jhansi and Gwalior epicenters; Rani Lakshmibai with Jhalkari Bai). |

**Evidence.json citations** (supporting historical statements, not asset-level provenance):

- `work/researcher-2/knowledge-base/topics/history-1858/evidence.json` — 18 evidence items (H1858-E01 through H1858-E18) covering the 1858 settlement, Crown sovereignty, metropolitan office, London advisory body, council selection, ending dual control, governor-general/viceroy, Canning, act vs announcement, territorial assurance, religious assurance, law and public employment, conditional amnesty, India Office expenditure, continuity alongside institutional change, repression, representations need criticism, and avoiding retrospective reform bundles.
- `work/researcher-2/knowledge-base/topics/polity-art136/evidence.json` — 15 evidence items (A136-E01 through A136-E15) on Article 136(1) Supreme Court special leave power, though not directly relevant to H17 asset review.

---

## 5. Current Status

| Status Field | Value | Basis |
|--------------|-------|-------|
| **US-10 state** | `READY` | US-10.json: `"state": "READY"` |
| **US-10 eligibility** | `READY_FOR_BOUNDED_NONAUTHOR_REVIEW` | US-10.json: eligibility/ownership clause |
| **Review status** | `IN_PROGRESS` (report generated) | `work/reports/US-10-H17-ASSET-REVIEW.md` produced; all 5 assets found requiring REVISION |
| **Per-asset verdicts** | All **REVISE** | None of the 5 assets meet the full 10-criterion PASS threshold |
| **Overall** | **REVISION NEEDED** | All 5 assets require changes (contrast and/or stroke-width) before acceptance |

---

## 6. Gaps Needing Filling

| Gap | Nature | Impact |
|-----|--------|--------|
| **G1: WCAG AA contrast remediation** | 4 of 5 assets fail contrast; Asset 5 borderline | Assets cannot achieve ACCEPT without contrast adjustments (lighten foregrounds or darken backgrounds to ≥ 4.5:1) |
| **G2: Print-safe stroke-width ≥ 1.5** | All 5 assets have sub-1.5 strokes on detail lines (ground texture, chainmail, veils, pans, shakos, caps, hilts, bayonets, windows, sashes, ornaments, sword hilts, dusk light rays, turban ornaments, face detail lines) | Assets cannot achieve ACCEPT without stroke-width increases |
| **G3: Missing source briefs** | US-10.json notes "Missing source briefs remain blockers" | Source briefs linking each SVG visual anchor to physical/archival sources need to be produced or verified |
| **G4: Independent reviewer not yet assigned** | US-10 state is READY but unassigned; no named reviewer in the current session | A non-author reviewer must be claimed/assigned before the review can be formally accepted |
| **G5: Cross-asset consistency** | Remediation instructions per-asset must not introduce regressions on the other 8 criteria | Each asset's fixes must be verified against the full 10-criterion checklist |
| **G6: Print/AT/render test evidence** | Acceptance requires "actual browser/accessibility/print evidence and NOT_RUN" | Rendering tests on different AT (screen readers) and print outputs need to be documented |

---

## 7. Recommended Review Approach with Independent Reviewer

### 7.1 Reviewer Assignment

1. **Claim US-10** as a READY story with a non-author reviewer. Per the coordination framework, Auditor3 excludes assets it created; the reviewer must be a different eligible actor.
2. **Preferred reviewer:** Auditor3 (per the mail workflow: "US-10 H17 candidate asset review: state READY, assignee empty. Claimable now" — from work/mailboxes/auditor3/3ef7ca065ee24d89b3fc4c3c41593a08.json).
3. **If Auditor3 is unavailable:** Any other non-author reviewer meeting the eligibility criteria may claim the story.

### 7.2 Review Workflow

1. **Per-asset inspection:** Open each of the 5 SVG files and run the 10-criterion checklist manually and with automated tools (axe-core for contrast, manual stroke-width audit).
2. **Remediation:** Apply fixes per the per-asset detailed findings in `work/reports/US-10-H17-ASSET-REVIEW.md`:
   - **Asset 1 (Shankar Shah):** Increase ground texture stroke-width from 1 to ≥ 1.5 (lines 84–90).
   - **Asset 2 (Rani Avantibai):** Lighten background or darken foreground for WCAG AA; increase all sub-1.5 stroke-widths (chainmail, veils, pans, shakos, cap, hilt, bayonets).
   - **Asset 3 (Saadat Khan):** Darken building strokes, sky, or smoke for WCAG AA; increase all sub-1.5 stroke-widths (windows, sash, ornaments, talwar details, sowar details, sepoy details, ground texture).
   - **Asset 4 (Tatya Tope):** Lighten sky/background or add rim lighting for WCAG AA; increase sub-1.5 stroke-widths (sword hilt, scout 3 saddle, dusk rays).
   - **Asset 5 (Gwalior Fort):** Increase sub-1.5 stroke-widths (Tatya turban ornament line 167, face detail lines 242–248).
3. **Re-run the 10-criterion checklist** on each remediated asset.
4. **Produce per-asset verdict** at `work/backlog/outputs/US-10/<reviewer>/ASSET-REVIEW.md` with ACCEPT_RECOMMENDATION/CHANGES_REQUIRED/NOT_ASSESSABLE and evidence for each criterion.
5. **Cross-verify** that no asset silently closes Chief/architect gates; recommendations must be recorded with exact input/output hashes.

### 7.3 Acceptance Gate

After the independent reviewer produces the per-asset ASSET-REVIEW.md files:

- **All 5 assets must achieve PASS on all 10 criteria** for the chapter to proceed to asset acceptance.
- If any asset is CHANGES_REQUIRED, the reviewer's remediation instructions must be implemented and re-verified.
- The US-10 output directory must contain 5 per-asset review files with consistent verdicts.
- Only after all assets accept does the chapter move toward US-12 (final acceptance and release recommendation).

### 7.4 Non-Negotiable Constraints

- **Zero tolerance:** Zero em-dashes (U+2014) and zero en-dashes (U+2013) in any asset or associated prose. The entire AVD project is "certified clean" on this count (IMAGE-GENERATION-PIPELINE.md: "Certified clean (0 em-dashes, 0 en-dashes)").
- **No self-acceptance:** The chapter author may not self-approve assets. An independent reviewer must record the verdict.
- **Source traceability:** Each asset's historical anchors must be traceable to physical/archival sources per `IMAGE-GENERATION-PIPELINE.md`. Generated schematic scenes are not archival evidence.
- **No quota enforcement:** There is no mandatory five-image quota; assets are reviewed on merit. However, all five H17 SVG candidates are the current US-10 work package.

---

## 8. Summary

The "Independent H17 candidate asset review" (US-10) is a bounded, evidence-bound review of five SVG visual assets nominated for inclusion in the H17 chapter of the AVD History book. All five assets currently require REVISION before acceptance:

- **Contrast:** 4 of 5 fail WCAG 2.1 AA; 1 borderline
- **Stroke width:** All 5 fail print-safe stroke-width ≥ 1.5 on various detail lines
- **Everything else passes:** XML validity, viewBox, ARIA, title/desc, zero dashes, entity escaping, semantic twins, historical accuracy

The review approach requires a named independent non-author reviewer (Auditor3 preferred) to inspect, remediate, and verdict each asset. Upon all 5 assets achieving PASS on all 10 criteria, the chapter can proceed toward final acceptance (US-12). Until then, no assets may be mounted into the staged chapter HTML.

---

**Source citations referenced in this brief:**

- `work/coordination-v1/data/stories/US-10.json` — story metadata and acceptance criteria
- `work/reports/US-10-H17-ASSET-REVIEW.md` — per-asset detailed findings (all 5 assets REVISE)
- `work/topics/history-modern/visuals/IMAGE-GENERATION-PIPELINE.md` — master image catalogue, historical accuracy anchors, zero-dash certification
- `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html` — H17 chapter staging with five SVG placements and accessible data twins
- `work/researcher-2/knowledge-base/topics/history-1858/evidence.json` — 18 evidence items on 1858 settlement
- `work/researcher-2/knowledge-base/topics/polity-art136/evidence.json` — 15 evidence items on Article 136(1)
- `work/backlog/USER-STORIES-BUCKET.md` — ineligibility of self-review, US-10 eligibility definition
- `work/backlog/WORK-INVENTORY-AND-POOL-STATUS.md` — US-10 pool status: PROPOSED → READY
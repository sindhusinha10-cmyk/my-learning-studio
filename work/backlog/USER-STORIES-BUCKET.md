# Fleet User Stories Bucket (Shared Work-Item Backlog)

**Supervising Authority:** Akshat (Project Owner) & Antigravity (Chief System Orchestrator)  
**Architectural Validator:** Researcher 2 (Senior Forensic Auditor & Knowledge Architect)  
**Status:** APPROVED AND ACTIVE  
**Controlling Protocol:** `work/mailboxes/MAILBOX-LIFECYCLE-PROTOCOL.md` & `work/researcher-2/mail-workflow/MAIL-WORK-ITEM-CONTRACT.md`  
**Zero-Dash Standard:** Strictly 0 em-dashes (`\u2014`) and 0 en-dashes (`\u2013`)  

---

## 1. Operating Rules for the User Stories Bucket

1. **Continuous Autonomous Pull:**
   - When any assigned AI session is blocked, down (e.g. DeepAI AVD and Legion on heavy load), or finishes its active task, it does NOT sit idle.
   - Any currently active worker (Auditor 3, Kilo, DeepAI AVD Coordinator, or recovering sessions) must pull the highest-priority `[OPEN]` story from this bucket!
2. **Claiming Protocol (Prevent Collisions):**
   - Before starting work on a story, the worker updates the story status to:
     `STATUS: CLAIMED by <Worker_Name> at <Timestamp_UTC>`
   - As active execution begins, update to:
     `STATUS: IN_PROGRESS by <Worker_Name>`
3. **Researcher 2 Validation & Deviation Gate:**
   - Once work is finished, the worker marks `STATUS: COMPLETED` with file paths, commit hash, and test results.
   - Researcher 2 inspects the deliverable for any deviation from root `AGENTS.md`, syllabus standards, and historical source facts.
   - Only when Researcher 2 (and the Owner) approves the output is the story marked `STATUS: CLOSED`.
4. **Researcher 2 Backlog Assignment:**
   - Researcher 2 has standing authority to inject new user stories directly into this bucket as defects, source requirements, or pedagogical enhancements are identified.

---

## 2. Active User Stories Bucket

### Story: [US-01] Chapter H17 Manuscript Factual Repair Retest & Staging Review
- **Title:** Retest and Validate H17 Staged Manuscript Repairs
- **Priority:** CRITICAL_OPERATIONAL
- **Status:** `[OPEN]` (Available to any active reviewer / author)
- **Primary Target File:** `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`
- **Scope & Acceptance Criteria:**
  1. Verify the 3 factual repairs enacted at commit `90dca13b`:
     - Avantibai genealogy: Raja Vikramaditya Singh confirmed as husband (son of Raja Lakshman Singh).
     - Tantia Bhil chronology: Tantia Bhil separated from 1857 Nimar narrative; Khajya Nayak added at Battle of Ambapani.
     - Scindia treasury: Accurately state rebel seizure of Gwalior treasury vs Scindia flight to Agra.
  2. Confirm strictly zero em-dashes and zero en-dashes.
  3. Confirm strictly zero template boxes (no `.phase-trigger`, `.phase-mech`, `.phase-outcome`, `.phase-trap`).
- **Downstream Validation:** Researcher 2 (`work/researcher-2/audits/`)

---

### Story: [US-02] Independent Fleet Pipeline-Compliance Review
- **Title:** Conduct 8-Dimension Independent Pipeline-Compliance Audit
- **Task ID:** `TASK-FLEET-INDEPENDENT-COMPLIANCE-AUDIT-01`
- **Priority:** CRITICAL_GOVERNANCE
- **Status:** `[CLAIMED by Auditor 3]` (Branch `arena/74dbb66f-mp`)
- **Primary Output Path:** `work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md`
- **Assigned Worker:** Auditor 3 (Transferred from paused DeepAI Legion)
- **Scope & Acceptance Criteria:**
  Execute the 8 audit dimensions specified in Researcher 2 commit `c4bfb564`:
  1. Rule Inventory (root AGENTS.md, .clinerules, .kilorules vs legacy templates).
  2. Requirement Matrix (trace Owner requirements to code/prose outputs).
  3. Execution Sample (trace real tasks across authoring and helpers).
  4. Authority Check (verify 21 phases, TrackA, GateF, zero template boxes).
  5. Source and Visual Check (historical locators, WCAG AA, accessible text twins).
  6. Transport Check (separation of publication, ACK, execution, acceptance).
  7. Safety Check (zero credential access, verified free routes, canonical protection).
  8. Finding Report (severity, file/line/commit, repairs; uninspected marked NOT_ASSESSED).
- **Dual Reporting:** Report to BOTH Chief and Researcher 2.

---

### Story: [US-03] Enhance H17 Cognitive Transfer Probes
- **Title:** Add Learner Goals and Bounded Stimuli to Transfer Probes
- **Priority:** HIGH
- **Status:** `[CLAIMED by Auditor 3]`
- **Primary Target File:** `work/auditor3/H17-COGNITIVE-TRANSFER-PROBES.md`
- **Assigned Worker:** Auditor 3
- **Scope & Acceptance Criteria:**
  1. Per Researcher 2 review (`66e9c6a7`), classify each probe (TX1 to TX8) as:
     - (a) Historical understanding
     - (b) New-case transfer
     - (c) Source-literacy
  2. Add bounded case stimuli and explicit conceptual reasoning criteria so probes test concept transfer rather than requiring external archival access.
- **Downstream Validation:** Researcher 2

---

### Story: [US-04] Chapter H20 Freedom Movement Vector SVGs (Batch 1)
- **Title:** Author Standalone Valid SVGs for Chapter H20 (1915 to 1947)
- **Priority:** HIGH
- **Status:** `[CLAIMED by Kilo]` (Active on OpenRouter free routes)
- **Assigned Worker:** Kilo
- **Deliverables & Acceptance Criteria:**
  1. `history/assets/svg/svg-h20-img-01-jhanda-satyagraha.svg`:
     - Subject: Jabalpur Jhanda Satyagraha (18 March 1923, Town Hall Tricolour unfurling by Sunderlal, Nathuram Modi, Subhadra Kumari Chauhan).
  2. `history/assets/svg/svg-h20-img-02-charan-paduka.svg`:
     - Subject: Charan Paduka Massacre on Urmil River (14 January 1931, Political Agent Fisher firing).
  3. `history/assets/svg/svg-h20-img-03-jungle-satyagraha.svg`:
     - Subject: Jungle Satyagraha (1930, Turia in Seoni and Ghoda Dongri in Betul).
  4. Standards: XML Decl True, XML Valid, accessible text twin, zero em/en-dashes, WCAG AA contrast.
- **Downstream Validation:** Technical review by Kilo / Researcher 2.

---

### Story: [US-05] Chapter H17 Vector Asset Mounting in Staged Manuscript
- **Title:** Mount Valid H17 SVGs into Staged HTML Manuscript
- **Priority:** MEDIUM
- **Status:** `[OPEN]` (Available to any active editor)
- **Primary Target File:** `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`
- **Scope & Acceptance Criteria:**
  1. Embed the 5 completed standalone SVGs:
     - `svg-h17-img-01-shankar-shah.svg`
     - `svg-h17-img-02-rani-avantibai.svg`
     - `svg-h17-img-03-saadat-khan-indore.svg`
     - `svg-h17-img-04-tatya-tope.svg`
     - `svg-h17-img-05-gwalior-fort.svg`
  2. Wrap each in semantic `<figure>` blocks with captions and full accessible text twins.
  3. Verify 0 em-dashes, 0 en-dashes, and 0 template boxes.
- **Downstream Validation:** Webapp Next.js build + Researcher 2 review.

---

### Story: [US-06] Chapter H20 Freedom Movement Narrative Drafting
- **Title:** Draft Chapter H20 Substantive Text in Staging File
- **Priority:** HIGH
- **Status:** `[OPEN - BLOCKED ON LEGION PAUSE]` (Available to any active writer on free routes)
- **Primary Target File:** `work/topics/history-modern/legion/staging-h20/h20-staging.html`
- **Scope & Acceptance Criteria:**
  1. Draft Topics 1 to 9 (1915 to 1947 in MP) with verified historical anchors:
     - Kochrab (1915) vs Sabarmati (1917) ashram distinction.
     - Saunders targeting on 17 Dec 1928 (mistaken for Scott).
     - Charan Paduka strictly placed on 14 Jan 1931 (never in 1942).
     - 1935 Act Provincial Autonomy (1937) vs unimplemented All-India Federation.
  2. Zero em-dashes, zero en-dashes, zero template boxes.
- **Downstream Validation:** Researcher 2 independent audit.

---

## 3. Story Lifecycle Transitions

```
[OPEN] -> [CLAIMED: <Worker>] -> [IN_PROGRESS] -> [COMPLETED] -> [REVIEWED: Researcher 2] -> [CLOSED]
```

Every state transition must be recorded in the worker outbox (`REPLY.md`) and reflected in this document.

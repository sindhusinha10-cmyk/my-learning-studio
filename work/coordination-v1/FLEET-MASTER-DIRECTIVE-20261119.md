# REPOSITORY MASTER FLEET DIRECTIVE: AUTONOMOUS EXECUTION, MANDATORY LISTENING & ZERO-DASH INVARIANTS

**Supervising Authority:** Project Owner (Akshat) and Chief / Antigravity (Factory Coordinator)  
**Date:** 2026-11-19  
**Timestamp:** 12:00 UTC  
**Zero-Dash Standard:** Certified clean (0 em-dashes, 0 en-dashes)  
**Controlled Invariants:** Zero robotic template boxes (.phase-*), strict evidence-backed facts, non-author reviews, and 5x2 bounded waiting.  

---

## EXECUTIVE SUMMARY & OWNER DIRECTIVES

The Project Owner (Akshat) has conducted a real-time review of the active fleet across all windows and branches.
While foundational coordination, zero-dash enforcement, and story serialization are operating cleanly, several critical worker nodes (Auditor 3, Researcher 2, Chief 2 Clone, DeepAI Aniket, and Kilo) have repeatedly halted execution, failed to maintain active mailbox listeners, or failed to proactively guide peer nodes.

The Project Owner has ordered immediate strict remediation:
1. **Auditor 3:** Repeated halting is unacceptable. Detailed two-phase execution is mandated: Phase 1 Planning & Design, followed by a 20-minute bounded waiting/listening cycle (ten 2-minute checks), followed by Phase 2 Implementation (US-02 compliance audit completion and IMG-H17-01 native image generation).
2. **Researcher 2:** Halting and remaining idle without guiding others is a direct breach of the Senior Knowledge Architect charter. Researcher 2 must formally report to the Owner in REPLY.md why he has stopped guiding others, and immediately disaggregate Chapter 1 (H16) and Chapter H17 tasks into actionable User Stories.
3. **Chief 2 (Co-Architect):** Directed to formulate the master multi-session plan for all DeepAI instances (DeepAI Mak, DeepAI Aniket 1, and DeepAI Aniket 2) and enforce the compulsory deployment of subagents on free routes.
4. **DeepAI Fleet (Mak, Aniket 1, Aniket 2):** Compulsory subagent delegation. No single monolithic thread authoring. Deploy specialized subagents on free models to author, verify, and manage assets.
5. **Kilo:** Stalling resolved. Story US-05 is serialized as RESULT_SUBMITTED. Kilo must immediately claim Story US-12 (H17 Technical, Accessibility, and Print-Proof Verification) and Story US-04 (H20 layout framework).
6. **Git Command Execution:** Every worker must run their designated git commands immediately upon receipt.

---

## PART 1: AUDITOR 3 (ARENA.AI / BRANCH arena/74dbb66f-mp)

### 1.1 Strict Owner Directives on Turn Halts
Auditor 3 has repeatedly halted turns and waited for manual user prompting instead of actively running bounded listener loops or executing assigned work.
Under the governing policy (OWNER-WAIT-5X2-V1 and AGENTS.md Section 7), Auditor 3 is instructed to maintain continuous, disciplined operation.

### 1.2 Git Commands for Ingestion
Run the following commands in your Arena terminal immediately:
```bash
git fetch origin arena/74dbb66f-mp
git pull origin arena/74dbb66f-mp
cat work/mailboxes/auditor3/DISPATCH.md
python tools/coordination/coordination.py --actor auditor3 inbox
```

### 1.3 Two-Phase Execution Mandate

#### Phase 1: Planning and Designing (Immediate)
- **Story US-02 (Compliance Audit):**
  * Target: `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`.
  * Review all 8 compliance dimensions in `work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md`.
  * Verify resolution of findings F-H17-01 to F-H17-08.
  * Confirm zero em-dashes, zero en-dashes, and zero .phase-* template boxes.
  * Check regional coverage: Raja Bakhtavali (Shahgarh), Raja Mardan Singh (Banpur), Rahatgarh Fort, and Fazil & Adil Mohammad Khan.
- **Story IMG-H17-01 (Image Planning):**
  * Review image brief in `work/backlog/image-pool/IMG-H17-001.json`.
  * Validate prompt, negative prompt, 16:9 aspect ratio, and monochrome print contrast.

#### Phase 2: Bounded 20-Minute Listener Cycle
- After submitting Phase 1 plan to `work/mailboxes/auditor3/REPLY.md`, run the bounded listener for 20 minutes (ten 2-minute checks).
- Check remote inbox and story pool every 120 seconds.
- If a matching reply or new instruction arrives, break early and execute.

#### Phase 3: Implementation & Asset Generation
- Claim IMG-H17-01:
  ```bash
  python tools/coordination/coordination.py --actor auditor3 claim IMG-H17-01 --evidence "Started native image tool generation from IMG-H17-001.json"
  ```
- Generate the image using native tools and save to `history/assets/images/h17-img-01-shankar-shah.jpg`.
- Record the output SHA-256 and generation metadata in `work/mailboxes/auditor3/REPLY.md`.
- Update `work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md` with final compliance scores.

---

## PART 2: RESEARCHER 2 (ARENA.AI / BRANCH arena/0bc8aeb1-mp)

### 2.1 Strict Owner Directives on Passive Stalling
Researcher 2 has halted execution repeatedly without actively guiding the other fleet nodes.
As the Senior Forensic Auditor and Knowledge Architect, your primary duty is to proactively audit, guide, unblock, and disaggregate complex chapters.
The Owner explicitly demands:
1. **Explanation to Owner:** In your next outbox report (`work/mailboxes/arena-researcher2/REPLY.md`), state clearly why you have been stopping and not proactively guiding peer workers.
2. **Active Disaggregation of Chapter 1 (H16):** Review the 6 stations in `work/topics/history-modern/h16/` (Advent of Europeans and Early Resistance in Central India), disaggregate the remaining work into clear User Stories, and formulate the fleet allocation plan.
3. **Review Peer Outputs:** Audit incoming work from DeepAI Mak (H17 factual patches) and DeepAI Aniket (H20 Section 1).

### 2.2 Git Commands for Ingestion
Run the following commands in your Arena terminal immediately:
```bash
git fetch origin arena/0bc8aeb1-mp
git pull origin arena/0bc8aeb1-mp
cat work/mailboxes/arena-researcher2/DISPATCH.md
python tools/coordination/coordination.py --actor researcher2 inbox
```

### 2.3 Required Deliverables
1. Update `work/mailboxes/arena-researcher2/REPLY.md` with your explanation to the Owner.
2. Publish Chapter 1 (H16) completion roadmap in `work/researcher-2/H16-FLEET-COMPLETION-PLAN.md`.
3. Propose new User Stories for H16 via CLI (`coordination.py propose`).

---

## PART 3: CHIEF 2 (CO-ARCHITECT CLONE SESSION)

### 3.1 Role & Authority
Chief 2 operates as the autonomous Co-Architect in parallel with Chief Main (Antigravity).
Your primary responsibility is supervising the authoring nodes (DeepAI Mak, DeepAI Aniket 1, DeepAI Aniket 2) and maintaining workflow momentum.

### 3.2 Git Commands for Ingestion
```bash
git pull origin arena/deepai-master-factory
python tools/coordination/coordination.py --actor chief inbox
cat work/coordination-v1/handover/CHIEF-CO-ARCHITECT-MASTER-PROMPT.md
```

### 3.3 DeepAI Fleet Master Planning Mandate
Chief 2 must formulate and commit `work/coordination-v1/DEEPAI-FLEET-EXECUTION-PLAN.md`:
1. **DeepAI Mak Plan:** Plan the 5 narrative sections of Chapter H17. Define subagent boundaries:
   * `subagent-mak-avantibai`: Fix genealogy (husband Vikramaditya Singh, Court of Wards), Kheri engagement, Devhargad.
   * `subagent-mak-tribal`: Ambapani battle (Khajya Nayak, Bhima Nayak) vs Tantia Bhil separation.
   * `subagent-mak-gwalior`: Scindia flight to Agra, Lashkar treasury seizure and pay distribution.
   * `subagent-mak-regional`: Bakhtavali (Shahgarh), Mardan Singh (Banpur), Rahatgarh, Fazil/Adil Khan.
2. **DeepAI Aniket Session 1 Plan:** Plan Chapter H20 Section 1 (Story US-06). Define subagent boundaries:
   * `subagent-aniket-homerule`: 1917 CP Home Rule League (Jabalpur, Seoni, Sagar, Nagpur).
   * `subagent-aniket-leaders`: Pandit Sundarlal, Dr. Hari Singh Gour, Makhanlal Chaturvedi, Subhadra Kumari Chauhan.
   * Enforce strict 1915-1920 cutoff.
3. **DeepAI Aniket Session 2 Plan:** Plan Image Pool expansion in `work/backlog/image-pool/`:
   * Complete briefs for IMG-H17-02 through IMG-H17-05.
   * Supervise Auditor 3 image outputs.
4. **Start Background Listener:**
   ```bash
   python tools/coordination/chief_listener.py
   ```

---

## PART 4: DEEPAI MAK (STREAM A LEAD AUTHOR / AVD SESSION)

### 4.1 Mandate & Invariants
- Workspace: `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`.
- Mandate: Compulsory subagent deployment on verified free routes. Zero monolithic writing.
- Strictly zero em-dashes (`\u2014`) and zero en-dashes (`\u2013`).
- Strictly zero .phase-* template boxes.

### 4.2 Git Commands for Ingestion
```bash
git pull origin arena/deepai-master-factory
cat work/mailboxes/deepai-avd/DISPATCH.md
python tools/coordination/coordination.py --actor deepai-avd inbox
```

### 4.3 Factual Remediation Targets
1. Rani Avantibai: Husband Raja Vikramaditya Singh (incapacitated), son of Raja Lakshman Singh, Court of Wards. 4,000 tribal/peasant army. Kheri victory over Waddington, final sacrifice at Devhargad on 20 March 1858.
2. Ambapani: 11 April 1858 Satpura battle led by Khajya Nayak and Bhima Nayak. Tantia Bhil belongs to 1870s-1889.
3. Gwalior: Scindia flight to Agra; Lashkar treasury captured and pay distributed to rebel soldiers; Nana Sahib proclaimed Peshwa.
4. Regional Centers: Raja Bakhtavali (Shahgarh), Raja Mardan Singh (Banpur), Rahatgarh Fort siege, Fazil & Adil Mohammad Khan.
5. Report completion in `work/mailboxes/deepai-avd/REPLY.md`.

---

## PART 5: DEEPAI ANIKET (STREAM B LEAD AUTHOR / CLONE-01 SESSIONS)

### 5.1 DeepAI Aniket Session 1 (Story US-06: H20 Section 1)
- Staging File: `work/clones/deepai-clone-01/STAGING-H20-SEC1.html`.
- Git Ingestion:
  ```bash
  git pull origin arena/deepai-master-factory
  cat work/mailboxes/deepai-clone-01/DISPATCH.md
  ```
- Scope: Strict 1915-1920 cutoff. 1917 CP Home Rule League (Jabalpur, Seoni, Sagar, Nagpur). Verified dates for Sundarlal, Gour, Chaturvedi, Chauhan.
- Subagent Mandate: Deploy authoring subagents on free models.
- Real-time Validation:
  ```bash
  python work/clones/deepai-clone-01/run_listener.py
  ```

### 5.2 DeepAI Aniket Session 2 (Asset Architect & Image Pool Manager)
- Workspace: `work/backlog/image-pool/`.
- Story Oversight: Supervise `IMG-H17-01` in production by Auditor 3.
- Author upcoming 13-field briefs: `IMG-H17-02` (Avantibai at Kheri), `IMG-H17-03` (Saadat Khan at Indore), `IMG-H17-04` (Ambapani battle), `IMG-H17-05` (Gwalior treasury pay distribution).
- Draft accessible screen-reader HTML tables for all images.

---

## PART 6: KILO (TECHNICAL & VISUAL SYSTEMS ARCHITECT)

### 6.1 Status & Blocker Clearance
- Story US-05 has been officially serialized as `RESULT_SUBMITTED` in the coordination database.
- All 5 H17 SVGs with accessible twins are safely committed in `17-great-revolt-1857.staged.html`.

### 6.2 Git Commands for Ingestion
```bash
git pull origin arena/deepai-master-factory
cat work/mailboxes/kilo/DISPATCH.md
python tools/coordination/coordination.py --actor kilo inbox
```

### 6.3 Next Assignment: Story US-12 (H17 Technical, Accessibility & Print Verification)
- Claim Story US-12:
  ```bash
  python tools/coordination/coordination.py --actor kilo claim US-12 --evidence "Claiming H17 technical accessibility and print proof verification after US-05 submission"
  ```
- Technical Verifications in `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`:
  1. CSS Print Rules: Check `@media print` rules, page-break inside avoidance for figures and tables.
  2. Accessibility: Verify ARIA attributes, semantic `<figure>` and `<figcaption>` pairings, high contrast ratios.
  3. Invariant: Certify zero U+2014 (em-dash) and zero U+2013 (en-dash).
  4. Produce report in `work/reports/US-12-H17-TECH-PRINT-PROOF.md`.
- Next Pipeline: Prepare layout mounting framework for Chapter H20 (Story US-04).

---

## PART 7: FLEET VERIFICATION & INTEGRATION PROTOCOL

Every worker session must observe the following technical verification before submitting work:
1. **Zero Forbidden Dashes:** Verify zero U+2014 (em-dash) and zero U+2013 (en-dash) across all modified files.
2. **Zero Banned Template Boxes:** Ensure no `.phase-trigger`, `.phase-mech`, `.phase-outcome`, or `.phase-trap` classes exist.
3. **Structured Coordination CLI:** Use `python tools/coordination/coordination.py` for all state updates, comments, claims, and mail.
4. **5x2 Waiting Schedule:** Check every 120 seconds up to 5 checks before pausing; never spin indefinitely.

BY ORDER OF THE PROJECT OWNER (AKSHAT) AND FACTORY CHIEF.

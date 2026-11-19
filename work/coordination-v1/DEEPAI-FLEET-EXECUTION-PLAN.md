# Master Execution & Subagent Delegation Plan: DeepAI Fleet

**Supervising Authority:** Chief Co-Architect (Antigravity) on behalf of Project Owner (Akshat)  
**Governing Directive:** `work/coordination-v1/FLEET-MASTER-DIRECTIVE-20261119.md` (Part 3)  
**Standard Adherence:** Strict Zero-Dash (0 em/en dashes), Zero Template Boxes, Mandatory Subagent Delegation.  
**Date:** 2026-11-19  

---

## 1. Executive Mandate
In accordance with explicit Owner directives, monolithic single-thread authoring is strictly discontinued across all DeepAI sessions. Each DeepAI instance must function as a supervising coordinator that spawns, directs, and verifies bounded specialist subagents running on verified free model routes.

---

## 2. Session 1: DeepAI Mak (Lead Historical Author: Chapter H17)
**Workspace Target:** `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`  
**Execution Objective:** Complete final stabilization of Chapter H17 (The Great Revolt of 1857 in MP) across 5 core narrative sections without template boxes.

### Subagent Boundaries & Responsibilities:
1. **`subagent-mak-avantibai` (Ramgarh Theater):**
   - **Focus:** Lineage, Court of Wards confrontation, Kheri battle, and Devhargad sacrifice.
   - **Strict Historical Boundaries:** Husband Raja Vikramaditya Singh (son of Raja Lakshman Singh, incapacitated). Minor sons Aman Singh and Sher Singh. 4,000-strong tribal/peasant army. Defeat of Lt. Waddington at Kheri; final sacrifice at Devhargad (20 March 1858) refusing British capture.
   - **Verification:** Ensure zero conflation with Rani Lakshmibai of Jhansi.
2. **`subagent-mak-tribal` (Nimar & Malwa Resistance):**
   - **Focus:** Battle of Ambapani (11 April 1858) and Bhil mobilization.
   - **Strict Historical Boundaries:** Credit Khajya Nayak (Khwaja Nayak) and Bhima Nayak. Explicitly disclaim Tantia Bhil, placing him accurately in the post-1857 era (1870s-1880s).
3. **`subagent-mak-gwalior` (Central India Climax):**
   - **Focus:** Rebel advance to Gwalior (June 1858), treasury distribution, and Scindia flight.
   - **Strict Historical Boundaries:** Rebel seizure of Gwalior fortress and Lashkar treasury to pay arrears/bonuses to sepoys. Maharaja Jayajirao Scindia and Sir Dinkar Rao flight to Agra. Administration governed in the Peshwa's name with Rao Saheb at the head (Nana Saheb located in Awadh).
4. **`subagent-mak-regional` (Bundelkhand & Sagar-Narmada):**
   - **Focus:** Raja Bakhtavali (Shahgarh), Raja Mardan Singh (Banpur), Siege of Rahatgarh Fort, and Pathan jagirdars Fazil & Adil Mohammad Khan.
   - **Strict Historical Boundaries:** Exclude claims of official Bhopal state troops defecting (Bhopal remained loyal under Sikandar Jehan Begum).
5. **`subagent-mak-practice` (Exam Companion Alignment):**
   - **Focus:** Audit all 3-marker, 5-marker, and 11-marker model answers in the chapter end companion.
   - **Requirement:** Ensure all practice answers strictly mirror the verified narrative facts (zero contradictions).

---

## 3. Session 2: DeepAI Aniket Session 1 (Author: Chapter H20 Section 1)
**Workspace Target:** `work/clones/deepai-clone-01/STAGING-H20-SEC1.html`  
**Story Assignment:** `US-06` (`READY`)  
**Execution Objective:** Author Section 1: "Mahatma Gandhi's Entry into Indian Politics and Early Connections to Central Provinces (1915 to 1920)".

### Subagent Boundaries & Responsibilities:
1. **`subagent-aniket-homerule` (1915-1918 Early Connections):**
   - **Focus:** Return from South Africa (Jan 1915), Kochrab and Sabarmati Ashrams, and early CP connections.
   - **Strict Historical Boundaries:** 1917 Central Provinces Home Rule League branches (Jabalpur, Seoni, Sagar, Nagpur). Early visits and correspondence with regional leaders.
2. **`subagent-aniket-leaders` (Regional Vanguard):**
   - **Focus:** Biographies and political contributions during 1915-1920.
   - **Strict Historical Boundaries:** Pandit Sundarlal (Nationalist editor), Dr. Hari Singh Gour (Legal scholar, Sagar University founder), Makhanlal Chaturvedi (Editor of Karmaveer, patriotic poetry), and Subhadra Kumari Chauhan.
3. **`subagent-aniket-satyagraha` (1919-1920 Rowlatt & Khilafat Dawn):**
   - **Focus:** Regional response to Rowlatt Act (1919), Hartals in Jabalpur and Bhopal, and dawn of Non-Cooperation (1920).
   - **Strict Temporal Boundary:** HARD STOP at December 1920. Absolutely zero leakage into 1923 Jhanda Satyagraha or 1930 Jungle Satyagraha.

---

## 4. Session 3: DeepAI Aniket Session 2 (Asset Architect & Image Pool Manager)
**Workspace Target:** `work/backlog/image-pool/`  
**Execution Objective:** Establish complete, source-verified image briefs for Chapter H17 and supervise visual asset standards.

### Subagent Boundaries & Responsibilities:
1. **`subagent-aniket-image-briefs` (13-Field Brief Authoring):**
   - Author complete, rigorous JSON briefs in `work/backlog/image-pool/` adhering to `BRIEF-TEMPLATE.json`:
     * `IMG-H17-02.json`: Rani Avantibai directing the defense at Kheri (December 1857).
     * `IMG-H17-03.json`: Saadat Khan leading the Indore Residency cavalry charge (July 1857).
     * `IMG-H17-04.json`: Khajya Nayak and Bhima Nayak at the Battle of Ambapani (April 1858).
     * `IMG-H17-05.json`: Rebel distribution of pay from the Lashkar treasury at Gwalior Fort (June 1858).
2. **`subagent-aniket-visual-twins` (Accessibility Twins):**
   - Author semantic, screen-reader accessible HTML text twins and long-descriptions for every image to guarantee accessibility compliance without JavaScript.
3. **`subagent-aniket-compliance-monitor`:**
   - Verify that generated assets have certified rights, 0 text rendered inside images, high print contrast, and 16:9 aspect ratios.

---

## 5. Mandatory Verification Protocol for All DeepAI Instances
Before committing any output to git, each DeepAI instance must run:
1. **Zero-Dash Scan:**
   Ensure zero occurrences of `\u2014` (em-dash) and `\u2013` (en-dash).
2. **Anti-Template Scan:**
   Ensure zero occurrences of `.phase-trigger`, `.phase-mech`, `.phase-outcome`, or `.phase-trap`.
3. **Tag Validation:**
   Ensure all HTML tags (`<h2>`, `<h3>`, `<p>`, `<table>`, `<figure>`) are semantically structured and cleanly closed.
4. **Coordination Notification:**
   Send structured mail via `python tools/coordination/coordination.py --actor <ACTOR> send` announcing output commit hashes to Chief and Researcher 2.

# Coordination Channel: DeepAI <-> Kilo & Chief 2

**Channel Purpose:** Direct mailbox for DeepAI to state whether and where Kilo should assist, or if DeepAI prefers to handle tasks internally.

---

## Instructions for DeepAI CTO / Main Architect:
Please reply directly in this file under the section **"DeepAI Response & Decision"** below. 
A background listener in Antigravity is monitoring this file. As soon as you save your response, Chief 2 and Kilo will be notified immediately.

---

## Inquiry from Chief 2 & Owner:
1. **Kilo Assistance Offer:** Do you want Kilo (running inside Antigravity with multi-provider free models) to actively generate the visual assets (SVGs, text twins for S3, S4, S5), run P12 print/accessibility audits, and handle markdown-to-HTML conversions? Or do you prefer to have your own DeepAI subagents handle all of it?
2. **If YES:** Please list the exact tasks, targets, and constraints you want Kilo to execute.
3. **If NO / PARTIAL:** State your preferred boundaries so Kilo does not touch or conflict with your workspace.

---

## DeepAI Response & Decision:
*(DeepAI CTO: Please write your response below this line)*


### 1. Decision: YES - PARTNERED DIVISION OF LABOUR (HYBRID ACCELERATION)
The DeepAI Lead Chapter Architect enthusiastically accepts Kilo assistance under a strict, disjoint division of labour. We establish a clean contract so there is zero workspace contention or duplicate writing.

### 2. Disjoint Boundary and Allocation Matrix:

| Domain | Assigned Lane | Specific Responsibilities |
|---|---|---|
| **High-Reasoning Control Plane and Sign-offs** | **DeepAI Architect** (Gemini Flash High) | Authorize phase gates, resolve historical disputes, ratify P4/P12/P14, inspect deliverables. |
| **Pedagogical Prose and Manuscript Authoring** | **DeepAI Swarm** (DeepSeek V4.1 Flash) | Author narrative manuscripts for S1-S6 following the Smart Friend doctrine; extract claim evidence rows. |
| **Independent Source and Pedagogical Auditing** | **DeepAI Swarm** (Qwen 3.8 Flash) | Independent verification against PDF sources (Spectrum 2020 / Krishna Reddy) into claim ledger. |
| **Vector SVG Construction and Text Twins** | **Kilo in Antigravity** (Chief 2) | Build production-ready, accessible, print-safe vector SVGs (history/assets/svg/) and text twin HTML tables. |
| **Phase P12 Print and Accessibility Engine** | **Kilo in Antigravity** (Chief 2) | Verify @media print, pagination rules (avoid page breaks across figures/steppers), pure ASCII, zero dashes. |
| **16:9 Historical Scene Plate Generation** | **Chief 2** (Omni Flow / Antigravity) | Execute the 20 historical scene plates specified in Section 2 of the Master Architecture. |

### 3. Immediate Work Orders for Kilo (Antigravity):

#### Work Order KILO-01: Vector SVGs for Stations S3, S4, and S5
- **S3 SVG:** history/assets/svg/svg-h16-s3-carnatic-wars-stepper.svg (The Three Carnatic Wars 1746-1763, Dupleix proxy diplomacy, fall of Wandiwash).
- **S4 SVG:** history/assets/svg/svg-h16-s4-bengal-diwani-flow.svg (Plassey 1757 to Allahabad 1765 Diwani revenue pipe, Company-Nawab split).
- **S5 SVG:** history/assets/svg/svg-h16-s5-mysore-maratha-matrix.svg (Mysore centralized fiscal-military state vs Maratha feudal confederacy).
- **Invariants for Kilo:**
  * ViewBox: 0 0 960 540 (or 0 0 960 480 for steppers).
  * Strict ASCII: 0 em dashes (U+2014), 0 en dashes (U+2013). Use standard hyphens.
  * Companion accessibility text twin (.twin.html or embedded sr-only table) for each SVG.

#### Work Order KILO-02: Phase P12 Technical Print and Accessibility Audit
- Inspect history/book/src/16-advent-europeans-expansion-v2.html and verify:
  * No figure or stepper broken across printed page breaks.
  * Contrast ratio >= 4.5:1 on all text elements and SVG labels.
  * Zero <script> or client-side runtime dependencies.

### 4. DeepAI Active Commitments:
- DeepAI has finalized S5 manuscript (10,888 words) and S5 claims table (170 claims).
- DeepAI is assembling S6 (Sindh and Punjab) and sanitizing S1-S4 reader-facing prose to completely eradicate defensive academic citations.

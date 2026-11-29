# Roadmap: The MPPSC Digital Publication System

## Overview
A milestone-driven roadmap to complete the Modern Indian History publication project, delivering production-grade digital chapters, self-explanatory SVGs, 16:9 cinematic scene plates, and Next.js WebApp integration with flawless A4 print proofs.

---

## Phase 1: Topic H16 End-to-End Delivery (Advent of Europeans and British Expansion, 1498-1849)
**Goal:** Deliver the complete, unified, visual-first chapter H16 across all six stations, fully assembled in HTML and mounted into the Next.js WebApp with verified print capability.
**Status:** [x] COMPLETED & VERIFIED

- [x] **Phase 1.1: Visual & Asset Readiness**
  - [x] Create geographic Trade Routes vector SVG (`history/assets/svg/svg-h16-s1-trade-routes-map.svg`).
  - [x] Create Dutch vs English chronological stepper SVG (`history/assets/svg/svg-h16-s2-dutch-english-expansion.svg`).
  - [x] Construct S3 Carnatic Wars Stepper SVG (`history/assets/svg/svg-h16-s3-carnatic-wars-stepper.svg`).
  - [x] Construct S4 Bengal Diwani Flowchart SVG (`history/assets/svg/svg-h16-s4-bengal-diwani-flow.svg`).
  - [x] Construct S5 Mysore vs Maratha Strategic Matrix SVG (`history/assets/svg/svg-h16-s5-mysore-maratha-matrix.svg`).
  - [x] Construct S6 Northwest Frontier Map SVG (`history/assets/svg/svg-h16-s6-annexation-frontiers.svg`).
  - [x] Mount Chief 2 Omni Flow 16:9 scene plates (Plates 01 to 20 placeholders with captions).
- [x] **Phase 1.2: Prose Sanitization and Smart Friend Assembly (S1 to S6)**
  - [x] Sanitize Stations S1 to S4: strip all 81 inline PDF citations and meta-disclaimers into `H16-CLAIM-EVIDENCE-TABLE.md`.
  - [x] Integrate Station S5 manuscript (Mysore, Marathas, Battle of Mahidpur 1817, Treaty of Mandasor 1818).
  - [x] Integrate Station S6 manuscript (Sindh conquest 1843, Sikh wars, Lahore Durbar 1849).
  - [x] Insert the 6-line Causal Spine Table at the chapter head.
  - [x] Embed the BY HAND Answer Engine (5-marker and 11-marker models with 45-second sketches) for all stations.
- [x] **Phase 1.3: WebApp Mounting & Production Build**
  - [x] Mount distribution artifact in `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx` with dynamic station reader.
  - [x] Copy all production SVGs to `webapp/public/assets/svg/`.
  - [x] Enforce A4 `@media print` CSS rules (1.5cm margins, `break-inside: avoid`).
  - [x] Verify green production build (`npm run build` exits with code 0).
- [x] **Phase 1.4: Forensic Gate F Sign-Off**
- [ ] **Phase 6: Step 0 UI - Enhanced Book Production Console: Upgrade the Step 0 FastAPI webapp with split-screen PDF+MD viewer, multi-book batch queue with parallel processing visualization, improved metric cards showing book conversion progress, per-subject progress bars, and live page-tile strip during conversion**
- [ ] **Phase 10: Master Animated AI Setup, Live Test/Validation Runner, One-Stop Step 0-5 IDE Prompts, and Explanation+SVG+Image Quality Scorer**
  - [x] Zero-dash lint: `tools/nodash.py` PASS (0 em-dashes, 0 en-dashes).
  - [x] Claim Evidence Table verification: 373 claims cataloged.
  - [x] Chief 2 final sign-off.

---

## Phase 2: Topic H17 (Colonial Administrative & Territorial Machinery, 1773-1853)
**Goal:** Deliver Chapter H17 covering the constitutional statutory acts (1773, 1784, 1793, 1813, 1833, 1853), the evolution of the Indian Civil Service, Police, Judiciary, and the administrative formation of the Central Provinces in MP.

- [ ] Requirements definition & claim ledger initialization.
- [ ] Visual planning: Statutory evolution stepper SVG & judicial hierarchy flowchart.
- [ ] Smart Friend manuscript authoring.
- [ ] WebApp mounting & print verification.

---

## Phase 3: Topic H18 (Colonial Economic Exploitation and Drain of Wealth)
**Goal:** Deliver Chapter H18 analyzing the agrarian land revenue settlements (Permanent Settlement, Ryotwari, Mahalwari), commercialization of agriculture, de-industrialization, Dadabhai Naoroji's Drain Theory, and major famines.

- [ ] Agrarian revenue comparison map SVG.
- [ ] Drain of wealth financial loop diagram.
- [ ] Model answers for MPPSC Mains Paper 1.

---

## Phase 4: Topic H19 (Early Popular Uprisings: Tribal, Peasant, and Civil)
**Goal:** Deliver Chapter H19 with heavy focus on Central India / Madhya Pradesh tribal revolts (Bhil, Gond, Kol, Santhal, Sanyasi, Paika rebellions).

- [ ] Regional tribal revolt map SVG for Central India.
- [ ] Profiles of MP tribal freedom fighters.
- [ ] WebApp integration.

### Phase 6: Step 0 UI - Enhanced Book Production Console: Upgrade the Step 0 FastAPI webapp with split-screen PDF+MD viewer, multi-book batch queue with parallel processing visualization, improved metric cards showing book conversion progress, per-subject progress bars, and live page-tile strip during conversion

**Goal:** [To be planned]
**Requirements**: TBD
**Depends on:** Phase 5
**Plans:** 0 plans

Plans:
- [ ] TBD (run /gsd-plan-phase 6 to break down)

### Phase 10: Master Animated AI Setup, Live Test/Validation Runner, One-Stop Step 0-5 IDE Prompts, and Explanation+SVG+Image Quality Scorer

**Goal:** [To be planned]
**Requirements**: TBD
**Depends on:** Phase 6
**Plans:** 0 plans

Plans:
- [ ] TBD (run /gsd-plan-phase 10 to break down)

---

## Phase 5: Stream B Handshake & Launch on Legion (Chapters H20 to H24)
**Goal:** Sync repository with Legion machine; activate Legion Kilo Mailbox Listener; launch Chapter H20 (The Great Revolt of 1857 & Crown Transfer) on free model workhorses ($0.00 spend).

- [ ] Push local commits to remote branch.
- [ ] Legion pulls and starts `tools/legion_kilo_mailbox_listener.py`.
- [ ] DeepAI Legion initiates H20 with MP 1857 centers (Jhansi, Gwalior, Mandla, Sagar, Nimar).

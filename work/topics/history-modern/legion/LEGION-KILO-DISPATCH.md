# Legion Kilo Dispatch Channel & Chief Technical Work Orders

**Authority:** Antigravity (Chief System Orchestrator)  
**Assigned Technical Director:** Kilo CTO (powered by `nvidia/nemotron-3.5-super-vl:free` / `nemotron-3.5-lightning:free`)  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  
**Cost Invariant:** 100% Free Route ($0.00 spend)  

---

## Active Work Order: WO-H17-SVG-SUITE (Chapter H17: The Great Revolt of 1857)

Kilo CTO is instructed to activate its 4 child subagents (`subagent-svg-architect`, `subagent-svg-builder`, `subagent-twin-builder`, `subagent-nodash-validator`) to generate the following 4 standalone vector SVGs for Chapter H17:

### Task 1: `svg-h17-s1-expansion-mechanisms.svg`
- **Output Target:** `history/assets/svg/svg-h17-s1-expansion-mechanisms.svg` (mirrored to `webapp/public/assets/svg/`)
- **Dimensions:** 900x520 viewBox
- **Accessibility:** Standalone XML, WCAG 2.1 AA contrast, `<title>`, `<desc>`, role="img", aria-labelledby
- **Content:**
  * Title: British Colonial Expansionist Mechanisms (1765-1857)
  * Left Column: The Subsidiary Alliance System (Lord Wellesley 1798-1805). Core mechanisms: Buffer states, British subsidiary force stationed at native state expense, external relations surrendered, European employment banned, British Resident at court. Chronology: Hyderabad (1798), Mysore (1799), Tanjore (1799), Awadh (1801), Peshwa Baji Rao II (Treaty of Bassein 1802), Bhonsle & Scindia (1803).
  * Right Column: Doctrine of Lapse (Lord Dalhousie 1848-1856). Core mechanisms: Sovereign title lapses to British Crown upon absence of natural male heir; adopted sons inherit private property only, not state gaddi. Chronology: Satara (1848), Jaitpur & Sambalpur (1849), Baghat (1850), Udaipur (1852), Jhansi (1853), Nagpur (1854). Awadh annexed in 1856 under pretext of chronic misgovernance (Outram Report).
- **Text Twin:** Accompanying `<div class="sr-only visual-twin">` HTML table.

---

### Task 2: `svg-h17-s4-steel-frame-pyramid.svg`
- **Output Target:** `history/assets/svg/svg-h17-s4-steel-frame-pyramid.svg` (mirrored to `webapp/public/assets/svg/`)
- **Dimensions:** 900x520 viewBox
- **Content:**
  * Title: The Colonial Steel Frame: Administrative Hierarchy of British India
  * Level 1 (Imperial Apex): Secretary of State for India (Cabinet Minister, London) & Viceroy / Governor-General in Council (Calcutta).
  * Level 2 (Executive Pivot): Covenanted Civil Service (ICS) - District Magistrate / Collector uniting revenue collection, executive power, and magistracy.
  * Level 3 (Institutional Arms): 
    - Police: Police Act 1861 (Superintendent of Police, Kotwal, Thanadar).
    - Army: Post-1858 Peel Commission reorganization (Martial vs Non-martial races, 2:1 native to European ratio in Bengal, European monopoly on heavy artillery).
    - Judiciary: Sadar Diwani / Nizamat Adalat replaced by Indian High Courts Act 1861 (Calcutta, Bombay, Madras).
  * Level 4 (Subordinate Native Base): Tahsildars, Patwaris, and village chowkidars enforcing colonial land revenue extraction.
- **Text Twin:** Accompanying `<div class="sr-only visual-twin">` HTML table.

---

### Task 3: `svg-h17-s9-mp-1857-epicenters.svg`
- **Output Target:** `history/assets/svg/svg-h17-s9-mp-1857-epicenters.svg` (mirrored to `webapp/public/assets/svg/`)
- **Dimensions:** 900x520 viewBox
- **Content:**
  * Title: Central India & Madhya Pradesh Epicenters of the 1857 Revolt
  * Node 1: Jhansi & Gwalior - Rani Lakshmibai (battle of Kotah-ki-Serai, martyrdom 18 June 1858) & Tatya Tope (guerilla campaign, betrayed by Man Singh at Paron forest, executed at Shivpuri 18 April 1859).
  * Node 2: Garha-Mandla (Jabalpur) - Gond King Raja Shankar Shah & Prince Raghunath Shah (poetic defiance, martyred by British cannon firing on 18 Sept 1857) and Rani Avantibai of Ramgarh (battle of Kheri, martyrdom 20 March 1858).
  * Node 3: Mhow & Indore - Saadat Khan & Bhagirath Silawat (uprising against British residency on 1 July 1857).
  * Node 4: Sehore & Bhopal - 1824 early martyr Kunwar Chain Singh of Narsinghgarh; 1857 mutiny by Risaldar Wali Shah & Mahavir.
  * Node 5: Nimar & Malwa Tribal Resistance - Bhima Nayak (Mandleshwar uprising, Ambapani battle 1858) & Tantia Bhil.
  * Node 6: Sagar & Bundelkhand - Raja Bakht Bali of Shahgarh & Raja Mardan Singh of Banpur (liberation of Sagar and Chanderi).
- **Text Twin:** Accompanying `<div class="sr-only visual-twin">` HTML table.

---

### Task 4: `svg-h17-s11-1858-constitutional-shift.svg`
- **Output Target:** `history/assets/svg/svg-h17-s11-1858-constitutional-shift.svg` (mirrored to `webapp/public/assets/svg/`)
- **Dimensions:** 900x520 viewBox
- **Content:**
  * Title: Constitutional Reorganization: Dual Company Rule to Direct Crown Sovereignty (1858)
  * Left Block (Company Dual Government 1784-1858): Court of Directors (Commercial) + Board of Control (Political) leading down to Governor-General of India in Council.
  * Middle Pivot (The Catalyst): Government of India Act 1858 (2 August 1858) & Queen Victoria Proclamation (read at Allahabad Darbar on 1 November 1858 by Lord Canning).
  * Right Block (Direct Crown Governance 1858-1947): Secretary of State for India in London (British Cabinet member, assisted by 15-member Council of India) directly commanding the Viceroy and Governor-General of India. Abolition of Doctrine of Lapse; guarantee of princely territorial dignity.
- **Text Twin:** Accompanying `<div class="sr-only visual-twin">` HTML table.

---

## Listener Contract:
1. Parse this dispatch using `tools/legion_kilo_mailbox_listener.py`.
2. Generate all 4 SVGs into `history/assets/svg/` and mirror to `webapp/public/assets/svg/`.
3. Append completion entries to `work/topics/history-modern/legion/LEGION-KILO-STATUS.md`.

---
## Test Handshake
- **Token:** `TEST-HANDSHAKE-1795042145`
- **Source:** Self-test Preflight

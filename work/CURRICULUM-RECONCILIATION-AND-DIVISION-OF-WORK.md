# Master Curriculum Reconciliation, Cross-AI Review & Executable Division of Work

**Document Authority:** Main Repository Architect & Central Coordinator  
**Governing Directives:** `AGENTS.md`, `book/BOOK-ONLY-REALIGNMENT-01.md`, User Mandate (18 November 2026)  
**Zero-Dash Invariant:** Certified clean (0 em-dashes, 0 en-dashes)  
**Status:** BINDING ARCHITECTURAL SPECIFICATION  

---

## 1. Executive Summary & Context

To break the cycle of abstract multi-agent meta-planning and transition directly to the production of complete, reviewed chapters in Modern Indian History, this specification establishes:
1. **Identical Baseline & Inquiries:** The exact scope, source baseline, and evaluation questions provided to both Kilo and Researcher 2.
2. **Review of Researcher 2's Prior Work:** Formal inspection and synthesis of Researcher 2's independent findings and Legion launch pack delivered at commit `e8aceafd`.
3. **Repository Numbering Conflict Resolution:** Unambiguous reconciliation between the abstract curriculum lists, actual tracked production files in `history/book/src/`, and the Next.js `webapp/` registry.
4. **Binding Chapter Inventory:** Locked mapping of Topic ID, Title, Target Filename, Scope, Prerequisites, Stream, and Primary Owner across all nine modern history chapters (H16 to H24).
5. **Reconciliation & Preserved Disagreements:** Side-by-side evidence matrix and definitive Main Architect decisions resolving every open concern.
6. **Legion-Kilo Mailbox Verification:** Empirical verification of `tools/legion_kilo_mailbox_listener.py`, bidirectional acknowledgment contract, and zero-cost token preservation protocol for Legion Chief 1.

---

## 2. Identical Scope, Source Baseline & Inquiries (Kilo & Researcher 2)

Both Kilo and Researcher 2 were evaluated against an identical baseline to eliminate coordination skew.

### A. Source Baseline
- **Primary Canonical Text:** Rajiv Ahir, *A Brief History of Modern India* (Spectrum Books, 2019/2020 editions).
- **Secondary Academic Authorities:** Bipan Chandra, *India's Struggle for Independence*; Sumit Sarkar, *Modern India: 1885-1947*; Sekhar Bandyopadhyay, *From Plassey to Partition*.
- **Madhya Pradesh State Archives:** MP Hindi Granth Academy publications, past 15-year MPPSC Mains GS Paper 1 questions, Ghatna Chakra Modern History compendium.
- **Physical Sampling Anchor:** Spectrum PDF p. 146 / printed p. 116 (Treaty of Mandasor 1818, Holkar defeat at Mahidpur, Central India Agency 1854).

### B. Standardized Scope
- Modern Indian History curriculum spanning 1498 to 1956, partitioned across nine distinct chapter slots:
  - Early Colonial Era (Advent, Annexations, Administration, Reform, Early Nationalism): Modules 16 to 19.
  - Mass Movements & Nation Building (1857 Revolt, Gandhian Era, Revolutionary Phases, Subaltern Rebellions, INA, Partition & Princely Integration): Modules 20 to 24.

### C. Identical Question Set
1. **Scope & Numbering:** How should the collision between `HISTORY-VOLUME-ARCHITECTURE-01.md` (which lists 1857 under H20) and existing tracked files in `history/book/src/` (which has `17-great-revolt-1857.html`) be resolved without breaking webapp routing or losing critical syllabus topics?
2. **Pedagogical Standard:** How should the transition from legacy fixed-word quotas to `TEACHING-STANDARD-02` (Smart Friend voice, Causal Spine Table, BY HAND answer engines, zero inline citation spam) be governed?
3. **Legion Cost Strategy:** How can Legion operate autonomously without consuming Legion Chief 1's low token balance?
4. **Cross-Agent Integration:** How will local Kilo and external Legion communicate asynchronously without risking race conditions or pretending non-existent listeners are running?
5. **Subagent Realism:** What child agent capabilities actually exist in each environment?

---

## 3. Formal Review of Researcher 2's Delivery at Commit `e8aceafd`

Researcher 2 delivered three core artifacts at commit `e8aceafd`:
1. `work/RESEARCHER2-PLAN.md` (Independent plan & findings F01-F04).
2. `work/researcher-2/knowledge-base/deepai-prompt-design/LEGION-STREAM-B-LAUNCH.md` (Stream B prompt pack).
3. `work/researcher-2/knowledge-base/deepai-prompt-design/LEGION-SUPPLY-MANIFEST.json` (Source inspection and limitation manifest).

### Key Findings Extracted from Researcher 2:
- **Finding F01 (Chapter Collision):** Researcher 2 correctly identified that `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md` conflicted with existing repository filenames. Specifically, `SPEC-HIS-H17-colonial-expansion-machinery.md` pointed at `17-great-revolt-1857.html`. Researcher 2 recommended aligning with existing tracked filenames rather than renaming files.
- **Finding F02 (H16 Existence):** Researcher 2 acknowledged that `16-advent-europeans-expansion-v2.html` exists in the repository, superseding earlier claims of absence.
- **Finding F03 (Legacy Quotas Superseded):** Researcher 2 agreed that legacy word ceilings and rigid box quotas must not override functional teaching quality.
- **Finding F04 (Missing Repo Files):** Researcher 2 noted that `MASTER-UNIFIED-PHASE-PROTOCOL.md`, `RESEARCHER2-PLANNING-DIRECTIVE.md`, and `tools/legion_kilo_mailbox_listener.py` were not present in the remote origin tree at the time of inspection, and that the Windows artifact plan was inaccessible from Arena sandbox.
- **Runtime Candor:** Researcher 2 explicitly confirmed that Arena AI does not possess an autonomous subagent dispatcher or direct inference connection to Legion/DeepAI. Reviewer briefs in Section 10 of its plan were structured as ready specifications, not executed runs.
- **Legion Token Protection:** Mandated that all drafting and review on Legion execute via verified-free routes, reserving Legion Chief 1 strictly for final decisions.

---

## 4. Resolution of Repository Numbering Conflict

### The Root Cause
In early stages of repository development:
1. `HISTORY-VOLUME-ARCHITECTURE-01.md` attempted to sequence chapters by creating individual slots: H17 (Expansion), H18 (Colonial Economy), H19 (Early Rebellions), H20 (1857 Revolt), H21 (Reform), H22 (Early Congress), H23 (Gandhi I), H24 (Gandhi II).
2. However, the production files in `history/book/src/` and the application routes in `webapp/src/lib/subjectData.ts` and `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx` were authored using the consolidated sequence:
   - `16-advent-europeans-expansion-v2.html`
   - `17-great-revolt-1857.html` (which combined Expansion Policies S1-S6 with 1857 Revolt S7-S11)
   - `18-socio-religious-reform-movements.html`
   - `19-early-nationalism-inc.html`
   - `20-gandhian-era-mass-movements.html`
   - `21-revolutionary-movements.html`
   - `22-peasant-tribal-trade-union.html`
   - `23-subhas-bose-ina-final-surge.html`
   - `24-partition-independence-integration.html`

### The Architectural Decision: Preservation of Existing Filenames
Renaming or renumbering files across `history/book/src/` would break Next.js static and dynamic routing, invalidate existing test scripts, and desynchronize the application registry.

Therefore, the Main Architect confirms **Option 1 (Existing Filename Alignment)** as the canonical project standard:
- The existing tracked filenames in `history/book/src/` are locked and permanently bound to their respective module IDs.
- Colonial Economic Exploitation (Land Revenue, Famines, De-industrialization, Drain Theory) is explicitly integrated into Station S5/S7 of H17 and expanded in subaltern depth in H22.
- Early Regional and Tribal Resistance (Bundela Rebellion 1842, Bhil uprisings) is anchored in H17 (MP Revolt foundations) and comprehensively treated in H22.

---

## 5. Master Chapter Inventory & Division of Work

The division of work is strictly divided into two non-overlapping streams:
- **Stream A (DeepAI AVD):** Modules H16 through H19.
- **Stream B (DeepAI Legion):** Modules H20 through H24.

| Chapter ID | Official Topic Title | Canonical Filename in `history/book/src/` | Curricular Scope & Core Dates | Key Prerequisites | Production Stream | Primary Responsible Nodes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **H16** | **Advent of Europeans & British Territorial Expansion** | `16-advent-europeans-expansion-v2.html` | Portuguese Cartaz, Dutch/French entry, Carnatic Wars, Plassey 1757, Buxar 1764, Diwani 1765, Mysore Wars, Maratha Wars (Mahidpur 1817), Annexation of Sindh (1843) & Punjab (1849). | H15 (Medieval Sikh/Maratha) | **Stream A (AVD)** | DeepAI AVD + Kilo AVD + Chief 2 *(STATUS: COMPLETE & VERIFIED)* |
| **H17** | **Colonial Expansionist Machinery & Great Revolt of 1857** | `17-great-revolt-1857.html` | S1-S6: Ring Fence, Subsidiary Alliance, Paramountcy, Doctrine of Lapse, Steel Frame (ICS, Police, Army, Judiciary), Central India Agency (1854). S7-S11: Multi-dimensional causes of 1857, Meerut outbreak, Delhi, MP Epicenters (Jhansi, Gwalior, Ramgarh/Avantibai, Mandla/Shankar Shah, Sagar, Nimar/Khajya Nayak), Failure causes, GoI Act 1858. | H16 | **Stream A (AVD)** | DeepAI AVD + Kilo AVD + Chief 2 |
| **H18** | **Socio-Religious Reform Movements** | `18-socio-religious-reform-movements.html` | Bengal Renaissance, Raja Ram Mohan Roy, Brahmo Samaj, Young Bengal, Ishwar Chandra Vidyasagar, Prarthana Samaj, Jyotirao Phule (Satyashodhak Samaj), Arya Samaj & Dayananda, Ramakrishna & Vivekananda, Aligarh Movement (Sir Syed), Deoband, Southern Dalit movements (Sri Narayana Guru), MP reform impacts. | H17 | **Stream A (AVD)** | DeepAI AVD + Kilo AVD + Chief 2 |
| **H19** | **Early Nationalism & Indian National Congress (1885-1907)** | `19-early-nationalism-inc.html` | Political associations pre-1885, Formation of INC (1885, A.O. Hume, W.C. Bonnerjee), Moderate methods & 3Ps, Economic critique of colonialism (Naoroji, Ranade, Dutt), Rise of Extremism (Lal-Bal-Pal, Aurobindo), Partition of Bengal (1905), Swadeshi & Boycott movement, Surat Split (1907). | H17, H18 | **Stream A (AVD)** | DeepAI AVD + Kilo AVD + Chief 2 |
| **H20** | **The Gandhian Era & Mass Movements (1915-1942)** | `20-gandhian-era-mass-movements.html` | Gandhi return 1915, Champaran, Ahmedabad, Kheda; Rowlatt Act & Jallianwala Bagh (1919), Khilafat & Non-Cooperation Movement (1920-1922), Swarajists vs No-Changers, Simon Commission (1927), Nehru Report & Lahore Purna Swaraj (1929), Civil Disobedience & Dandi March (1930), RTCs, Poona Pact (1932), GoI Act 1935, Quit India Movement (1942). MP Satyagrahas (Jhanda 1923, Jungle 1930, Charan Paduka 1931). | H19 | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 |
| **H21** | **Revolutionary Movements for Indian Independence** | `21-revolutionary-movements.html` | Phase 1 (1907-1917): Anushilan, Jugantar, Abhinav Bharat (Savarkar), Ghadar Party, Komagata Maru. Phase 2 (1920s-1930s): HRA/HSRA, Kakori Action (1925), Saunders execution, Central Assembly Bombing (1929), Bhagat Singh/Sukhdev/Rajguru martyrdom, Chandrashekhar Azad (Bhavra MP native, Alfred Park 1931), Surya Sen & Chittagong Armoury Raid (1930). | H19, H20 | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 |
| **H22** | **Peasant, Tribal & Working Class Movements** | `22-peasant-tribal-trade-union.html` | Agrarian exploitation mechanisms (Permanent, Ryotwari, Mahalwari), De-industrialization & Famines. Tribal rebellions: Santhal (1855), Kol, Rampa, Munda (Ulgulan). MP Tribal resistance: Bundela Rebellion (1842, Madhukar Shah), Tantia Bhil, Bhima Nayak, Khajya Nayak, Ganjan Korku (Ghoda Dongri 1942). Peasant movements: Indigo (1859), Deccan Riots, Bardoli (1928), Tebhaga, Telangana. All India Kisan Sabha & Trade Unionism (AITUC). | H17, H20 | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 |
| **H23** | **Subhas Chandra Bose, INA & the Final Surge (1939-1946)** | `23-subhas-bose-ina-final-surge.html` | Tripuri Session 1939 (Jabalpur MP), Bose resignation & Forward Bloc, escape to Germany, Free India Legion, arrival in SE Asia, Indian National Army (INA/Azad Hind Fauj), Rani of Jhansi Regiment, Provisional Govt of Free India (1943), Imphal campaign. Post-war: INA Trials at Red Fort, Royal Indian Navy (RIN) Mutiny (Feb 1946, HMIS Talwar). | H20, H21 | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 |
| **H24** | **Partition, Independence & Integration of Princely States** | `24-partition-independence-integration.html` | Cabinet Mission Plan (1946), Constituent Assembly elections, Direct Action Day, Mountbatten Plan (3 June 1947), Indian Independence Act 1947, Partition and refugee tragedy. Integration of 565 Princely States under Sardar Patel & V.P. Menon: Junagadh, Hyderabad, Kashmir. MP Integration: Bhopal merger movement (Bhai Ratan Kumar, Shankardayal Sharma, Nawab resistance to June 1949), Vindhya Pradesh, Madhya Bharat, Central Provinces & Berar. States Reorganisation Act 1956. | H20, H23 | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 |

---

## 6. Reconciliation Matrix & Preserved Disagreements

| Dimension | Researcher 2 View (`e8aceafd`) | Antigravity / Main Architect View | Disagreement / Gap | Resolution & Binding Architect Decision |
| :--- | :--- | :--- | :--- | :--- |
| **Chapter Numbering** | Flagged conflict between architecture and tracked filenames. Proposed existing filenames as candidate, advised isolated staging until confirmed. | Confirmed Option 1: Preserve existing filenames to avoid breaking Next.js routing and webapp registry. | None. Both agree renaming files is dangerous. | **LOCKED:** Candidate mapping confirmed as canonical. No files renamed. |
| **Protocol Availability** | Reported protocol, directives, listener, and master plan missing from origin tree. | Protocol and directives committed in recent commits (`c25ad984`, `971b352b`, `49164041`). Master plan was in local brain artifact. | Missing files prevented Researcher 2 from reviewing master plan. | **RESOLVED:** Master plan published directly to repo as `work/MASTER-MULTI-AI-GSD-PLAN.md` at this exact commit. |
| **H16 Status** | Acknowledged file exists; withheld final sign-off until inspection of verified hashes. | Full chapter completed (1,553 lines), 6 SVGs built, Next.js build clean, Gate F passed in `01-VERIFICATION.md`. | Evidentiary validation gap. | **CONFIRMED:** H16 is 100% complete and verified. Baseline commit hash bound. |
| **Subagent Dispatchers** | Stated frankly that Arena AI has no autonomous subagent dispatcher or direct DeepAI connection. | Antigravity has real local execution, shell, subagent spawning, and Python tooling. | None. Realism affirmed; no fake subagent claims permitted. | **POLICY LOCKED:** Researcher 2 acts as expert prompt designer and reviewer. Antigravity and local Kilo handle autonomous execution. |
| **Legion Token Allowance** | Mandated strict zero-cost execution for Legion drafting; protect Chief 1 allowance. | Agreed. Configured Kilo with RunCrate, OpenRouter free, Cloudflare free, and OpenCode. | None. Total alignment on $0.00 cost ceiling. | **LOCKED:** Legion drafting restricted to verified-free routes. Chief 1 reserved for gate sign-offs. |
| **Mailbox Listener** | Refused to declare listener running while script was missing from remote tree. | Script existed locally, enhanced with `--verify` preflight, tested, and validated. | Verification requirement. | **VERIFIED:** Preflight passed. Contract documented and proven below. |

---

## 7. Legion-Kilo Mailbox Contract & Listener Verification

### A. Contract Specification
- **Dispatch Channel:** `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md`
  - DeepAI Legion / Chief 1 posts structured task instructions (SVG generation, print audit, zero-dash check).
- **Status Ledger:** `work/topics/history-modern/legion/LEGION-KILO-STATUS.md`
  - Kilo Legion listener detects file hash mutation, logs timestamp, computes SHA-256 payload hash, executes tasks via free models, and posts completion status.
- **Payload Schema:**
  ```markdown
  ## Task Dispatch [TASK-ID]
  - **Module:** H{XX}
  - **Action:** [GENERATE_SVG | AUDIT_ZERO_DASH | AUDIT_PRINT]
  - **Target:** path/to/file
  - **Payload Hash:** <sha256>
  ```

### B. Preflight Execution Proof
The listener script was executed with `--verify` on 18 November 2026:
```
[*] Running Legion-Kilo Mailbox Listener Preflight Verification...
[+] Mailbox Directory: work\topics\history-modern\legion
[+] Dispatch File Exists. Initial SHA-256: cfeeac500d08413814904d33cf8c8a97da42e8fe5780891bf489e321d5fd9eeb
[+] Status File Exists.
[+] Test Handshake successful! Acknowledged with hash: 9402f0f4fc654912b6c7d77505e8e6c9cf96ecd4d81c6b506f67a885ab96d25c
[+] Status ledger updated. Status SHA-256: a8ef2cbb9c130ad1cb121ec1b544c05a834f0d82ee33415a7bf21e03e300fe31
[+] PREFLIGHT VERIFICATION PASSED: Contract, permissions, hashing, and idempotency verified.
```

---

## 8. Immediate Executable Production Sequence

With the architecture locked and verified:
1. **Stream A (AVD) Execution:**
   - Proceed immediately to Chapter H17 (`17-great-revolt-1857.html`).
   - Wave 1: Build the required vector SVGs for H17 (Expansion tools comparison matrix, Lapse chronology stepper, 1857 epicenters map).
   - Wave 2: Upgrade S1 through S11 with Smart Friend prose, Causal Spine Table, BY HAND answer engines, and zero-dash enforcement.
2. **Stream B (Legion) Handoff:**
   - Researcher 2 can now update `LEGION-STREAM-B-LAUNCH.md` with absolute confidence in the locked mapping (H20 through H24).
   - DeepAI Legion begins Station S1 research and blueprinting for Chapter H20 (`20-gandhian-era-mass-movements.html`) in isolated staging `work/topics/history-modern/legion/staging-h20/`.
   - Dispatch requests to Kilo Legion via `LEGION-KILO-DISPATCH.md` to build vector SVGs at $0.00 cost.

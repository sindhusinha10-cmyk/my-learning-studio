# Master Execution Prompt: Auditor 1 & Cline (Modern Indian History H16 to H24)

**Target AI**: Auditor 1 (Blueprint & Forensic Audit) / Cline (Assembly) / Antigravity (Integration)  
**Target Output**: Static HTML modules `16-advent-europeans-expansion.html` through `24-partition-independence-integration.html` in `history/book/src/`  
**Quality Bar**: 100% compliant with `history/work/tests/test_history_acceptance.py`. Strictly zero em-dashes and zero en-dashes.

---

## 0. Universal Invariants & Format Requirements

1. **Book-Only Static Scope**: Pure semantic HTML5 with `@media print` CSS. Strictly zero JavaScript, zero dynamic scripts.
2. **Zero-Dash Rule**: Strictly 0 em-dashes (U+2014) and 0 en-dashes (U+2013). Use hyphens (`-`), colons (`:`), or parentheses.
3. **Four-Phase Pedagogical Station Structure**: Every section MUST be broken down into:
   - `<div class="phase phase-trigger">...</div>` (The historical catalyst or crisis)
   - `<div class="phase phase-mech">...</div>` (The statutory rule, treaty terms, or military machinery)
   - `<div class="phase phase-outcome">...</div>` (The institutional result or imperial shift)
   - `<div class="phase phase-trap">...</div>` (Specific MPPSC and UPSC Prelims/Mains traps)
4. **Visual Scaffolding**: Every module MUST include at least one inline static SVG diagram (`<div class="svg-wrap"><svg role="img" aria-labelledby="...">...</svg></div>`). All SVGs must be valid XML with `<title>` and `<desc>`.
5. **Mains Question Bank**: Every module MUST conclude with:
   - One 3-Marker model answer (concise 15-20 words, 3 distinct facts).
   - One 5-Marker model answer (50-60 words, 4-5 structured points).
   - One 11-Marker model answer (200 words, multi-dimensional headings).

---

## 1. Module-by-Module Blueprint & Statutory Syllabus

### Module H16: Advent of Europeans and British Territorial Expansion
- **File**: `history/book/src/16-advent-europeans-expansion.html`
- **Stations**:
  - H16-S1: Portuguese, Dutch, French and British Trading Factories (1498-1740)
  - H16-S2: Anglo-French Carnatic Wars and the Treaty of Paris (1746-1763)
  - H16-S3: Conquest of Bengal: Battle of Plassey (1757) and Battle of Buxar (1764) with Treaty of Allahabad (1765 Diwani Rights)
  - H16-S4: Anglo-Mysore (1767-1799) and Anglo-Maratha Wars (1775-1818)
  - H16-S5: Instruments of Annexation: Ring Fence Policy, Subsidiary Alliance (Wellesley 1798), and Doctrine of Lapse (Dalhousie 1848)
- **Inline SVG**: Static flowchart comparing the mechanisms of Subsidiary Alliance vs Doctrine of Lapse with annexed territories timeline.

---

### Module H17: The Great Revolt of 1857
- **File**: `history/book/src/17-great-revolt-1857.html`
- **Stations**:
  - H17-S1: Catalysts and Underlying Causes: Economic Exploitation, Religious Discontent, Enfield Rifle Cartridge
  - H17-S2: Spark at Meerut and Spread to Delhi: Proclamation of Bahadur Shah Zafar as Shahenshah-e-Hindustan
  - H17-S3: Major Storm Centers and Leaders: Nana Saheb and Tantia Tope (Kanpur), Rani Lakshmibai (Jhansi), Kunwar Singh (Jagdishpur/Bihar), Begum Hazrat Mahal (Lucknow)
  - H17-S4: The 1857 Revolt in Madhya Pradesh: Raja Shankar Shah and Raghunath Shah (Jabalpur), Sadat Khan (Indore), Raja Bakhtawar Singh (Amjhera), Jhalkari Bai (Jhansi/Gwalior), Rani Avanti Bai Lodhi (Ramgarh)
  - H17-S5: British Suppression and Institutional Aftermath: Government of India Act 1858 and Queen Victoria's Proclamation
- **Inline SVG**: Strategic map and matrix of 1857 leaders, suppression generals (Hugh Rose, Colin Campbell, James Neill), and MP battle sites.

---

### Module H18: Socio-Religious Reform Movements
- **File**: `history/book/src/18-socio-religious-reform-movements.html`
- **Stations**:
  - H18-S1: Raja Rammohan Roy and Brahmo Samaj: Abolition of Sati Regulation XVII 1829, Western Education
  - H18-S2: Ishwar Chandra Vidyasagar and Hindu Widows' Remarriage Act XV of 1856
  - H18-S3: Western India and Subaltern Awakening: Jyotirao Phule, Savitribai Phule, and Satyashodhak Samaj (1873)
  - H18-S4: Revivalist vs Reformist Movements: Arya Samaj (Dayananda Saraswati, Shuddhi, Go Back to the Vedas), Ramakrishna Mission (Swami Vivekananda, Chicago 1893, Neo-Vedanta)
  - H18-S5: Muslim, Parsi and Sikh Reforms: Aligarh Movement (Sir Syed Ahmed Khan, MAO College), Rahnumai Mazdayasnan Sabha, Singh Sabha Movement
- **Inline SVG**: Comparative quadrant classifying 19th-century movements by Reformist vs Revivalist orientation, foundational scriptures, and statutory outcomes.

---

### Module H19: Early Nationalism and the Indian National Congress (1885-1907)
- **File**: `history/book/src/19-early-nationalism-inc.html`
- **Stations**:
  - H19-S1: Pre-Congress Associations: Landholders Society, Indian Association (Surendranath Banerjee), Madras Mahajana Sabha, Bombay Presidency Association
  - H19-S2: Foundation of INC (1885): A.O. Hume, Safety Valve Theory debate, First Session at Bombay (W.C. Bonnerjee)
  - H19-S3: The Moderate Phase (1885-1905): 3Ps methodology (Prayer, Petition, Protest), Indian Councils Act 1892
  - H19-S4: Economic Nationalism: Drain of Wealth Theory (Dadabhai Naoroji *Poverty and Un-British Rule in India*, R.C. Dutt, G.V. Joshi)
  - H19-S5: The Swadeshi Movement (1905-1908) and Surat Split (1907): Curzon's Partition of Bengal, Lal-Bal-Pal radicalization, Rash Behari Ghosh vs Extremists
- **Inline SVG**: Economic Drain circular flow diagram and ideological split matrix (Moderates vs Extremists).

---

### Module H20: The Gandhian Era and Mass Movements (1915-1942)
- **File**: `history/book/src/20-gandhian-era-mass-movements.html`
- **Stations**:
  - H20-S1: Early Experiments in Truth: Champaran Satyagraha (1917 Tinkathia system), Ahmedabad Mill Strike (1918 hunger strike), Kheda Satyagraha (1918 non-payment of tax)
  - H20-S2: Rowlatt Satyagraha, Jallianwala Bagh Massacre (13 April 1919), and Hunter Commission
  - H20-S3: Non-Cooperation and Khilafat Movement (1920-1922): Nagpur Session, Boycott, Chauri Chaura incident (4 February 1922) and withdrawal
  - H20-S4: Civil Disobedience Movement (1930-1934): Eleven Demands, Dandi Salt March (12 March to 6 April 1930), Dharasana Salt Raid, Gandhi-Irwin Pact 1931, Second Round Table Conference, Poona Pact 1932
  - H20-S5: The Quit India Movement (August 1942): 'Do or Die' resolution at Gowalia Tank Bombay, Operation Zero Hour, parallel governments (Satara, Ballia, Tamluk)
- **Inline SVG**: National timeline showing the escalating intensity, social base, and withdrawal triggers of the three nationwide Gandhian mass campaigns.

---

### Module H21: Revolutionary Movements for Indian Independence
- **File**: `history/book/src/21-revolutionary-movements.html`
- **Stations**:
  - H21-S1: First Phase of Revolutionary Activities (1897-1918): Chapekar Brothers (Plague Commissioner Rand assassination), Anushilan Samiti (Barindra Ghosh), Abhinav Bharat (V.D. Savarkar), Jugantar
  - H21-S2: Overseas Revolutionary Centers: India House (Shyamji Krishna Varma in London), Ghadar Party (Lala Har Dayal, Sohan Singh Bhakna, San Francisco 1913), Komagata Maru incident (1914)
  - H21-S3: Hindustan Republican Association (HRA 1924) and Kakori Train Action (9 August 1925): Ram Prasad Bismil, Ashfaqullah Khan, Roshan Singh
  - H21-S4: Hindustan Socialist Republican Association (HSRA 1928): Feroz Shah Kotla, Saunders execution (Lala Lajpat Rai revenge), Central Assembly Bomb Case (8 April 1929 Bhagat Singh and B.K. Dutt), Lahore Conspiracy Case, 63-day hunger strike and martyrdom of Jatin Das
  - H21-S5: Revolutionary Action in Central India and Chittagong: Chandra Shekhar Azad (born Bhavra/Alirajpur MP, martyr at Alfred Park 1931); Surya Sen (Master Da) and Chittagong Armoury Raid (1930)
- **Inline SVG**: Network diagram of revolutionary societies, operational branches, trials, and martyrs with Madhya Pradesh roots highlighted.

---

### Module H22: Peasant, Tribal and Working Class Movements
- **File**: `history/book/src/22-peasant-tribal-trade-union.html`
- **Stations**:
  - H22-S1: 19th-Century Peasant Uprisings: Indigo Revolt (1859-1860 Nil Darpan), Pabna Agrarian Leagues (1873), Deccan Riots (1875)
  - H22-S2: 20th-Century Peasant Movements: Kisan Sabha Movement (Sahajanand Saraswati), Eka Movement (Madari Pasi), Bardoli Satyagraha (1928 Vallabhbhai Patel earned title 'Sardar'), Tebhaga and Telangana Struggles
  - H22-S3: Major Tribal Rebellions Across India: Santhal Hool (1855 Sido and Kanhu), Munda Ulgulan (1899-1900 Birsa Munda), Rampa Rebellion (1922-1924 Alluri Sitarama Raju)
  - H22-S4: Forest Satyagrahas in Central India: Jungle Satyagraha (1930 Betul Ganjan Singh Korku, Seoni Durga Shankar Mehta, Harda, Chhindwara)
  - H22-S5: Working Class & Trade Union Mobilization: Formation of AITUC (1920 Lala Lajpat Rai first president), Meerut Conspiracy Case (1929)
- **Inline SVG**: Matrix classifying peasant and tribal uprisings by grievances (zamindari cess, land alienation, forest laws, indigo contracts), leadership, and statutory outcomes.

---

### Module H23: Subhas Chandra Bose, the INA and the Final Surge
- **File**: `history/book/src/23-subhas-bose-ina-final-surge.html`
- **Stations**:
  - H23-S1: Subhas Chandra Bose and the Congress: Haripura Session (1938 National Planning Committee), Tripuri Session (1939 Jabalpur MP) presidential election defeat of Pattabhi Sitaramayya, resignation and founding of Forward Bloc
  - H23-S2: Great Escape (1941) and European Odyssey: Journey through Afghanistan, Moscow, Berlin, Free India Legion, submarine transfer to Southeast Asia
  - H23-S3: Azad Hind Fauj (INA): Mohan Singh, Rash Behari Bose handoff, Netaji assuming Supreme Command (Singapore, 21 October 1943), Rani of Jhansi Regiment (Captain Lakshmi Sahgal)
  - H23-S4: Military Campaigns in Imphal and Kohima (1944): Provisional Government of Free India, liberation of Andaman and Nicobar (Shaheed and Swaraj Islands)
  - H23-S5: The INA Trials at Red Fort (1945): Prem Sahgal, Gurbaksh Singh Dhillon, Shah Nawaz Khan; legal defense by Bhulabhai Desai, Tej Bahadur Sapru, Nehru; Royal Indian Navy (RIN) Mutiny of February 1946 on HMIS Talwar
- **Inline SVG**: Dual-axis campaign diagram tracing Netaji's trajectory and the post-war imperial crisis (Red Fort Trials $\to$ RIN Mutiny $\to$ British departure).

---

### Module H24: Partition, Independence and Integration of Princely States
- **File**: `history/book/src/24-partition-independence-integration.html`
- **Stations**:
  - H24-S1: Constitutional Impasse: Cripps Mission (1942), Wavell Plan and Simla Conference (1945), Cabinet Mission Plan (1946 Grouping of provinces)
  - H24-S2: Direct Action Day (16 August 1946), Interim Government Formation (2 September 1946), and Constituent Assembly Boycott
  - H24-S3: Mountbatten Plan (3 June 1947 Plan), Boundary Commission (Cyril Radcliffe), and Indian Independence Act 1947
  - H24-S4: The Tragedy and Logistics of Partition: Mass Migration, Communal Violence, Refugee Rehabilitation
  - H24-S5: Integration of Princely States: Sardar Vallabhbhai Patel and V.P. Menon; Instrument of Accession and Standstill Agreement; accession challenges of Junagadh (plebiscite), Hyderabad (Operation Polo September 1948), Jammu & Kashmir (October 1947), and Bhopal State (Nawab Hamidullah Khan integration June 1949)
- **Inline SVG**: Flowchart illustrating the constitutional partition timeline and the integration formula of Sardar Patel across the three thorny princely states.

---

## 2. Acceptance Verification Command

Once generated, run the acceptance suite:
```powershell
python history/work/tests/test_history_acceptance.py
```
**Exit Condition**: 28 of 28 chapter modules passing 100%, zero dashes, all SVGs valid, all four phases present.

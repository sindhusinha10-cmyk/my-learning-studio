# HISTORIAN MP DIRECTIVE: MADHYA PRADESH DYNASTIES & CULTURE (H25 - H28)

**Assigned AI:** Historian Madhya Pradesh  
**Working Branch:** `feature/history-mp` (branched off `main`)  
**Mission:** Author chapters H25 to H28 in Volume 2 (Madhya Pradesh Dynasties, Freedom Movement, Heritage, Culture) in `history/book/src/`.

---

## 1. Core Operating Invariants (Must Follow Without Exception)

1. **Book-Only Static Scope:**
   - Pure semantic HTML5 with `@media print` CSS.
   - Absolutely ZERO JavaScript runtime logic, zero WebGL/Canvas, zero client-side dynamic DOM.
   - Every diagram must be static inline SVG. Complete rendering with JavaScript disabled.
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`—`, U+2014) and ZERO en-dashes (`–`, U+2013).
   - Use standard ASCII hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **4-Phase Pedagogical Sequence:**
   - Every historical section must strictly adhere to the 4-phase architecture:
     - **Phase 1: Trigger** (The historical catalyst or regional crisis)
     - **Phase 2: Mechanism** (The dynastic lineage, revenue structure, administrative reforms, or architectural style)
     - **Phase 3: Outcome** (The cultural legacy, monuments, or lasting historical impact)
     - **Phase 4: Exam Trap** (Nuances and pitfalls specifically tested by MPPSC)
4. **Canonical & Fact-Checked Attribution Only:**
   - Incorporate the forensic researcher verified findings:
     - **Tantia Bhil:** Cite documented resistance and popular nickname "Robin Hood" as an epithet; do not assert unsubstantiated birth dates.
     - **Shankar Shah and Raghunath Shah:** Official execution date by the British on 18 September 1858 (Jabalpur).
     - **Badal Bhoi:** 1923 Chhindwara Collector bungalow protest and August 1930 Ramakona forest law disobedience; Badal Bhoi State Tribal Freedom Fighters Museum inaugurated 15 November 2024.
     - **Hathnora:** Attribute to Arun Sonakia (1982) as the "Narmada hominin calvarium" without speculative species naming.
     - **Bhimbetka:** V.S. Wakankar (1957), UNESCO World Heritage (2003), 700+ rock shelters, Paleolithic through Mesolithic.
5. **MPPSC Mains Model Answers:**
   - Every module must end with a `<section class="mains">` containing:
     - 3-Marker model answer (10 to 20 words, precise factual points).
     - 5-Marker model answer core (50 words, structured bullet points).
     - 11-Marker comprehensive answer blueprint (200 words, multi-dimensional analysis).

---

## 2. Target Chapter Inventory for Madhya Pradesh History (H25 - H28)

All files reside in `history/book/src/`:

1. **H25:** `25-major-dynasties-of-madhya-pradesh.html`
   - **Gondwana Dynasty (Garha-Mandla):** Sangram Shah (52 garhs), Dalpat Shah, Rani Durgavati and her heroic resistance against Asaf Khan (Mughal general of Akbar) at Narrai Nala (1564), Madan Mahal.
   - **Bundela Dynasty of Orchha:** Raja Rudra Pratap Singh (founded Orchha 1531), Bir Singh Deo (Jehangir Mahal, Datia Palace, Jhansi Fort), Raja Chhatrasal ("Bundel Kesari") and alliance with Peshwa Baji Rao I.
   - **Baghelkhand Dynasty of Rewa:** Vyaghra Dev, Raja Ramchandra (patron of Tansen), merger into Vindhya Pradesh.
   - **Holkar Dynasty of Indore:** Malhar Rao Holkar I, Subedar of Malwa; Punyashlok Rajmata Ahilyabai Holkar (Maheshwar capital, textile promotion, reconstruction of Kashi Vishwanath and Somnath temples); Yashwantrao Holkar I.
   - **Scindia Dynasty of Gwalior:** Ranoji Scindia, Mahadji Scindia (Paterna of Delhi politics, French modernized army), Daulat Rao Scindia (shifted capital from Ujjain to Gwalior Lashkar), Jayaji Rao Scindia (1857 role and Moti Mahal).
   - **Bhopal Princely State:** Dost Mohammad Khan (Islamnagar and Fatehgarh); Era of the Begums (Qudsia Begum / Gohar Begum, Sikandar Begum, Shah Jahan Begum - builder of Taj-ul-Masajid, Sultan Jahan Begum).

2. **H26:** `26-tribal-and-regional-freedom-fighters-of-mp.html`
   - **Tantia Bhil (Tantia Mama):** Guerilla warfare in Nimar region against British exploitation, Robin Hood epithet, Patalpani memorial.
   - **Bhima Nayak:** Leader of the 1857 uprising in Barwani and Nimar hills, ambushing British convoys, sentenced to transportation.
   - **Shankar Shah and Raghunath Shah:** Gond rulers of Garha-Mandla, composed anti-British patriotic verses, executed by cannon on 18 September 1858 in Jabalpur.
   - **Badal Bhoi:** Tribal hero from Chhindwara, 1923 rally, 1930 Ramakona forest satyagraha, museum inaugurated 15 Nov 2024.
   - **Khajya Nayak:** Barwani tribal warrior, close associate of Bhima Nayak, fought at Ambapani (1858).
   - **Rani Avantibai of Ramgarh:** 1857 resistance in Mandla region, battle of Kheri, ultimate sacrifice at Devharigarh.
   - **Heroines of 1857:** Jhalkari Bai (commander of Durga Dal, defender of Jhansi), Girdhari Bai (confidante of Rani Avantibai).
   - **Regional Freedom Events:** Charan Paduka Massacre (14 Jan 1931 - "Jallianwala Bagh of MP"), Jungle Satyagraha of Betul and Seoni (1930), Jhanda Satyagraha of Jabalpur (1923), Bhopal Seva Praja Mandal.

3. **H27:** `27-world-heritage-and-historic-monuments-of-mp.html`
   - **Khajuraho Group of Monuments (UNESCO 1986):** Nagara style Chandela temples, western/eastern/southern groups, Kandariya Mahadeva temple, erotic sculptures symbolism (Puruṣārtha: Dharma, Artha, Kama, Moksha).
   - **Buddhist Monuments at Sanchi (UNESCO 1989):** Stupa No. 1 (Great Stupa) commissioned by Ashoka, toranas (gateways) added by Satavahanas, harmika, chhatra, Jataka tales carvings.
   - **Rock Shelters of Bhimbetka (UNESCO 2003):** Discovery by Dr. V.S. Wakankar (1957), Vindhyan sandstone, prehistoric rock paintings spanning Upper Paleolithic, Mesolithic to Chalcolithic; linear stick figures, red ochre and white mineral pigments, zoo-archaeological depictions.
   - **Tentative UNESCO Sites & Historic Forts:** Orchha historic ensemble (Ram Raja Temple, Chaturbhuj Temple, Chhatris on Betwa river), Gwalior Fort ("Pearl in the necklace of castles of Hind"), Mandu ("City of Joy" - Jahaz Mahal, Hindola Mahal, Rani Roopmati Pavilion, Baz Bahadur Palace).

4. **H28:** `28-art-architecture-festivals-literature-mp.html`
   - **Tribal Art & Crafts:** Pithora ritual painting of Rathwa/Bhil tribes (Pema Fatya, Bhuri Bai); Gond art (Jangarh Singh Shyam, Jangarh Kalam school); Dhokra bell metal casting; Chanderi and Maheshwari silk weaves; Bagh print of Dhar.
   - **Folk Theatre & Dance:** Maach (folk theatre of Malwa), Rai (traditional dance of Bundelkhand), Matki (dance of Malwa), Karma & Saila (Gond and Baiga dances), Bhagoria haat festival of Bhils.
   - **Major Cultural Festivals:** Khajuraho Dance Festival, Tansen Samaroh (Gwalior), Kalidas Samaroh (Ujjain), Dhrupad Samaroh (Bhopal), Lokrang Festival.
   - **Literary Heritage of MP:** Ancient (Kalidasa, Bhartrihari, Bhavabhuti, Banabhatta); Medieval (Keshavdas of Orchha, Padmakar); Modern (Makhanlal Chaturvedi - "Ek Bharatiya Atma", Pushp Ki Abhilasha; Subhadra Kumari Chauhan - Jhansi Ki Rani; Harishankar Parsai - Hindi satire; Sharad Joshi; Gajanan Madhav Muktibodh).

---

## 3. Verification & Git Submission

1. Check your work locally with the acceptance tester:
   ```powershell
   python history/work/tests/test_history_acceptance.py
   ```
2. Confirm zero em-dashes and zero en-dashes across all files.
3. Commit and push your changes to your feature branch:
   ```powershell
   git add history/book/src/25*.html history/book/src/26*.html history/book/src/27*.html history/book/src/28*.html
   git commit -m "feat(history): author MP Dynasties and Heritage modules H25-H28 with 4-phase pedagogy and zero dashes"
   git push origin feature/history-mp
   ```


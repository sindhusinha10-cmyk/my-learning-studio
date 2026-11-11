# KILO MASTER DIRECTIVE: MP DYNASTIES AUTHOR & VISUAL SVG SPECIALIST

**Assigned AI:** Kilo  
**Working Branch:** `arena/861081c9-mp` (or `main`)  
**Mission:** 
1. Author modules H25 to H28 (Madhya Pradesh History, Dynasties, Freedom Fighters & Culture) in `history/book/src/`.
2. Integrate master Council & Elite Group SVG diagrams (`history/assets/svg/`) into completed history modules.

---

## 1. Operating Invariants

1. **Book-Only Static Scope:** Pure semantic HTML5 with `@media print` CSS. Zero JavaScript, zero dynamic DOM.
2. **Zero-Dash Invariant:** Strictly ZERO em-dashes (`—`) and ZERO en-dashes (`–`).
3. **4-Phase Pedagogy:** Trigger -> Mechanism -> Outcome -> Exam Trap across every station.
4. **Visual Scaffolding:** Replace long dense paragraphs with SVG flowcharts and comparison tables.
5. **MPPSC Mains Answers:** 3-marker, 5-marker, and 11-marker models.

---

## 2. Chapter Inventory to Author (H25 to H28)

1. **H25:** `25-major-dynasties-of-madhya-pradesh.html`
   - Gondwana Dynasty (Sangram Shah, Rani Durgavati at Narrai Nala 1564)
   - Bundela Dynasty of Orchha (Rudra Pratap, Bir Singh Deo, Raja Chhatrasal)
   - Holkar Dynasty of Indore (Malhar Rao Holkar, Punyashlok Ahilyabai Holkar at Maheshwar)
   - Scindia Dynasty of Gwalior (Mahadji Scindia, Daulat Rao Scindia)
   - Bhopal Princely State (Dost Mohammad Khan, Begums of Bhopal: Qudsia, Sikandar, Shah Jahan, Sultan Jahan)

2. **H26:** `26-tribal-and-regional-freedom-fighters-of-mp.html`
   - Tantia Bhil (Robin Hood epithet, Patalpani)
   - Bhima Nayak & Khajya Nayak (Nimar & Barwani 1857 resistance)
   - Shankar Shah & Raghunath Shah (Executed 18 September 1858 in Jabalpur)
   - Badal Bhoi (1923 rally, 1930 Ramakona satyagraha, museum 15 Nov 2024)
   - Rani Avantibai of Ramgarh, Jhalkari Bai, Girdhari Bai
   - Charan Paduka Massacre (14 Jan 1931 - "Jallianwala Bagh of MP"), Jhanda Satyagraha 1923

3. **H27:** `27-world-heritage-and-historic-monuments-of-mp.html`
   - Khajuraho (UNESCO 1986, Chandela architecture, Kandariya Mahadeva)
   - Sanchi (UNESCO 1989, Great Stupa, Satavahana gateways)
   - Bhimbetka (UNESCO 2003, Dr. V.S. Wakankar 1957, Paleolithic & Mesolithic shelters)
   - Orchha, Gwalior Fort ("Gibraltar of India"), Mandu ("City of Joy")

4. **H28:** `28-art-architecture-festivals-literature-mp.html`
   - Tribal Art: Pithora painting (Bhils), Gond art (Jangarh Kalam)
   - Handlooms: Chanderi and Maheshwari weaves, Bagh prints
   - Folk Dances: Maach (Malwa), Rai (Bundelkhand), Matki, Bhagoria haat
   - Literary heritage: Kalidasa, Bhavabhuti, Makhanlal Chaturvedi, Subhadra Kumari Chauhan, Harishankar Parsai

---

## 3. Visual SVG Integration Task
Embed the newly created council SVGs into their respective chapter files:
- `history/assets/svg/svg-navratnas-gupta.svg` -> `history/book/src/07-gupta-empire-classical-age.html`
- `history/assets/svg/svg-navratnas-akbar.svg` -> `history/book/src/11-mughal-empire.html`
- `history/assets/svg/svg-ashtapradhan-maratha.svg` -> `history/book/src/13-maratha-empire.html`

Run verification:
```powershell
python history/work/tests/test_history_acceptance.py
```

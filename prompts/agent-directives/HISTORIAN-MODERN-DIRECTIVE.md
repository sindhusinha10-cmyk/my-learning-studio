# HISTORIAN MODERN DIRECTIVE: MODERN INDIA AUTHOR (H16 - H24)

**Assigned AI:** Historian Modern  
**Working Branch:** `feature/history-modern` (branched off `main`)  
**Mission:** Author chapters H16 to H24 in Volume 2 (Modern Indian History) in `history/book/src/`.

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
     - **Phase 1: Trigger** (The historical catalyst or crisis)
     - **Phase 2: Mechanism** (The institutional rule, treaty formula, battle tactics, or legislative act)
     - **Phase 3: Outcome** (The formal resolution, territorial annexation, or constitutional output)
     - **Phase 4: Exam Trap** (Nuances and pitfalls specifically tested by MPPSC / UPSC)
4. **Canonical Attribution Only:**
   - Derivation exclusively from authoritative sources: Bipan Chandra, Satish Chandra, Upinder Singh, Rajiv Ahir (Spectrum Modern India), CAD transcripts, and MPPSC past paper keys.
   - Strictly ZERO third-party coaching platform or YouTube handles.
5. **MPPSC Mains Model Answers:**
   - Every module must end with a `<section class="mains">` containing:
     - 3-Marker model answer (10 to 20 words, precise factual points).
     - 5-Marker model answer core (50 words, structured bullet points).
     - 11-Marker comprehensive answer blueprint (200 words, multi-dimensional analysis).

---

## 2. Target Chapter Inventory for Modern India (H16 - H24)

All files reside in `history/book/src/`:

1. **H16:** `16-advent-of-europeans-british-expansion.html`
   - Portuguese, Dutch, English, French trading settlements.
   - Carnatic Wars and Dupleix's failure.
   - Battle of Plassey (1757) and Battle of Buxar (1764); Treaty of Allahabad (1765) and Dual Government.
   - Subsidiary Alliance (Wellesley) and Doctrine of Lapse (Dalhousie).

2. **H17:** `17-revolt-of-1857-causes-outbreak-suppression.html`
   - Economic, political, administrative, military, and socio-religious causes.
   - Centers and leaders: Kunwar Singh (Bihar), Nana Saheb & Tatya Tope (Kanpur), Begum Hazrat Mahal (Awadh), Rani Lakshmibai (Jhansi), Khan Bahadur Khan (Bareilly).
   - Causes of failure and character of the revolt.
   - Outcomes: Government of India Act 1858, Queen Victoria's Proclamation, military reorganization (Peel Commission).

3. **H18:** `18-socio-religious-reform-movements.html`
   - Hindu Reform: Brahmo Samaj (Raja Ram Mohan Roy), Arya Samaj (Swami Dayanand Saraswati), Ramakrishna Mission (Swami Vivekananda), Theosophical Society.
   - Lower Caste Movements: Jyotiba Phule (Satyashodhak Samaj), Sri Narayana Guru, Self-Respect Movement.
   - Muslim & Sikh Reforms: Aligarh Movement (Sir Syed Ahmad Khan), Deoband, Singh Sabha.
   - Legislative outcomes: Sati Abolition 1829, Hindu Widows' Remarriage Act 1856, Age of Consent Act 1891.

4. **H19:** `19-early-nationalism-inc-moderates-extremists.html`
   - Pre-Congress political associations (Indian Association, Poona Sarvajanik Sabha).
   - Formation of INC (1885), A.O. Hume, Safety Valve Theory debate.
   - Moderates (Naoroji, Gokhale, Ranade): Economic critique of colonialism (Drain of Wealth theory).
   - Extremists (Tilak, Bipin Chandra Pal, Lala Lajpat Rai, Aurobindo Ghosh): Swaraj concept.
   - Partition of Bengal (1905), Swadeshi & Boycott movement, Surat Split (1907).

5. **H20:** `20-gandhian-era-ncm-cdm-qim.html`
   - Early experiments: Champaran Satyagraha (1917), Ahmedabad Mill Strike (1918), Kheda Satyagraha (1918).
   - Rowlatt Act, Jallianwala Bagh massacre (1919), Khilafat agitation.
   - Non-Cooperation Movement (1920-1922): Nagpur session, Chauri Chaura withdrawal.
   - Civil Disobedience Movement (1930-1934): Salt Satyagraha, Gandhi-Irwin Pact, Round Table Conferences.
   - Individual Satyagraha (1940), Cripps Mission (1942), Quit India Movement (1942), "Do or Die".

6. **H21:** `21-revolutionary-movements-for-independence.html`
   - First Phase (1907-1917): Anushilan Samiti, Jugantar, Abhinav Bharat (V.D. Savarkar), Ghadar Party, Komagata Maru.
   - Second Phase (1920s-1930s): Hindustan Republican Association (HRA), Kakori Train Action (1925).
   - HSRA, Bhagat Singh, Chandrashekhar Azad, Saunders assassination, Central Legislative Assembly bombing.
   - Chittagong Armoury Raid (1930) and Surya Sen; Revolutionary women (Kalpana Datta, Pritilata Waddedar, Bina Das).

7. **H22:** `22-peasant-tribal-trade-union-movements.html`
   - Tribal Revolts: Santhal Hool (1855-1856), Kol Uprising (1831-1832), Munda Ulgulan (Birsa Munda 1899-1900), Rampa Rebellion (Alluri Sitarama Raju).
   - Peasant Movements: Indigo Revolt (1859-1860), Pabna agrarian leagues, Deccan Riots (1875), Kisan Sabha movement, Eka movement, Bardoli Satyagraha (1928), Tebhaga & Telengana movements.
   - Working Class: All India Trade Union Congress (AITUC 1920), Lala Lajpat Rai, Meerut Conspiracy Case.

8. **H23:** `23-subhas-chandra-bose-ina-naval-mutiny.html`
   - Subhas Chandra Bose: Haripura (1938) & Tripuri (1939) sessions, resignation and Forward Bloc formation.
   - Escape from India, Indian National Army (INA / Azad Hind Fauj) with Mohan Singh and Rash Behari Bose.
   - Provisional Government of Free India (Singapore 1943), Rani of Jhansi Regiment, Imphal and Kohima campaigns.
   - INA Trials at Red Fort (1945), public upheaval.
   - Royal Indian Navy (RIN) Mutiny (February 1946) in Bombay and Karachi.

9. **H24:** `24-partition-independence-constitutional-integration.html`
   - Shimla Conference & Wavell Plan (1945), Cabinet Mission Plan (1946), Direct Action Day.
   - Interim Government under Jawaharlal Nehru.
   - Mountbatten Plan (3 June 1947), Indian Independence Act 1947, Radcliffe Line.
   - Integration of Princely States: Role of Sardar Vallabhbhai Patel and V.P. Menon, accession of Junagadh, Hyderabad (Operation Polo), and Jammu & Kashmir.

---

## 3. HTML Structure Template

Refer to `history/book/src/01-ancient-sources-stone-age.html` and `history/book/src/08-post-gupta-harsha-kannauj.html` as structural templates:
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H16: Modern Indian History - Advent of Europeans and British Expansion</title>
<style>
/* DejaVu Sans, standard colors, zero print JS */
body { font-family: "DejaVu Sans", Arial, Helvetica, sans-serif; color: #1F2937; line-height: 1.6; margin: 0; padding: 0; background: #FFFFFF; }
.container { max-width: 739px; margin: 0 auto; padding: 24px 16px; }
header { border-bottom: 3px solid #854D0E; padding-bottom: 16px; margin-bottom: 24px; }
h1 { font-size: 1.6rem; color: #854D0E; margin: 0 0 6px; }
.kicker { font-family: Arial, Helvetica, sans-serif; font-size: 0.8rem; letter-spacing: 0.12em; text-transform: uppercase; color: #6B7280; margin: 0 0 10px; }
h2 { font-size: 1.25rem; color: #854D0E; margin: 24px 0 10px; border-left: 5px solid #854D0E; padding-left: 12px; }
h3 { font-size: 1.05rem; color: #374151; margin: 18px 0 8px; }
p { margin: 0 0 12px; text-align: justify; }
.station { background: #FEFCE8; border: 1px solid #FEF08A; border-radius: 10px; padding: 18px 20px; margin-bottom: 24px; page-break-inside: avoid; }
.station-id { font-family: Arial, Helvetica, sans-serif; font-size: 0.8rem; font-weight: 700; color: #854D0E; text-transform: uppercase; letter-spacing: 0.08em; margin: 0 0 8px; }
.phase { margin: 10px 0; padding: 8px 12px; border-radius: 6px; }
.phase-trigger { background: #FEE2E2; border-left: 4px solid #EF4444; }
.phase-mech { background: #FEF3C7; border-left: 4px solid #F59E0B; }
.phase-outcome { background: #DCFCE7; border-left: 4px solid #10B981; }
.phase-trap { background: #EFF6FF; border-left: 4px solid #3B82F6; }
.phase-label { font-family: Arial, Helvetica, sans-serif; font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px; }
.trigger-label { color: #B91C1C; }
.mech-label { color: #B45309; }
.outcome-label { color: #047857; }
.trap-label { color: #1D4ED8; }
.svg-wrap { margin: 18px 0; border: 1px solid #E2E8F0; border-radius: 10px; background: #FFFFFF; padding: 8px; page-break-inside: avoid; }
svg { display: block; width: 100%; height: auto; }
.mains { background: #FFFBEB; border: 1px solid #FDE68A; border-radius: 10px; padding: 18px 20px; margin: 22px 0; page-break-inside: avoid; }
.mains h3 { color: #92400E; margin-top: 0; }
@media print {
  body { background: #FFFFFF; color: #000000; }
  .station { border: 1px solid #666666; background: #FFFFFF; }
}
</style>
</head>
<body>
<div class="container">
<!-- Header, Stations with 4 phases, and Mains Section -->
</div>
</body>
</html>
```

---

## 4. Verification & Git Submission

1. Check your work locally with the acceptance tester:
   ```powershell
   python history/work/tests/test_history_acceptance.py
   ```
2. Confirm zero em-dashes and zero en-dashes across all files.
3. Commit and push your changes to your feature branch:
   ```powershell
   git add history/book/src/1*.html history/book/src/2*.html
   git commit -m "feat(history): author Modern India modules H16-H24 with 4-phase pedagogy and zero dashes"
   git push origin feature/history-modern
   ```


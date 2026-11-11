# AUDITOR 1 MASTER DIRECTIVE: MODERN INDIAN HISTORY AUTHOR (H16 - H24)

**Assigned AI:** Auditor 1  
**Working Branch:** `arena/edcf8c4f-mp` (or `main`)  
**Mission:** Author chapters H16 to H24 in Volume 2 (Modern Indian History & Freedom Struggle) in `history/book/src/`.

---

## 1. Operating Invariants (Strict Enforcement)

1. **Book-Only Static Scope:**
   - Pure semantic HTML5 with `@media print` CSS. Zero JavaScript, zero dynamic DOM.
   - Every diagram must be static inline SVG. Complete rendering with JavaScript disabled.
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`—`, U+2014) and ZERO en-dashes (`–`, U+2013).
   - Use standard ASCII hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **4-Phase Pedagogical Sequence:**
   - Every station must follow:
     - **Phase 1: Trigger** (Historical crisis or demand)
     - **Phase 2: Mechanism** (Statutory clause, military maneuver, political negotiation, or administrative machinery)
     - **Phase 3: Outcome** (Formal treaty, territorial transfer, or constitutional resolution)
     - **Phase 4: Exam Trap** (Nuances and pitfalls specifically tested by MPPSC / UPSC)
4. **Visual-First Layouts:**
   - Replace long monolithic paragraphs with static SVG flowcharts and structured tables.
5. **MPPSC Mains Model Answers:**
   - Every module must end with `<section class="mains">` containing 3-marker, 5-marker, and 11-marker model answers.

---

## 2. Chapter Inventory to Author (H16 to H24)

1. **H16:** `16-advent-of-europeans-british-expansion.html` (Carnatic Wars, Plassey 1757, Buxar 1764, Subsidiary Alliance, Doctrine of Lapse)
2. **H17:** `17-revolt-of-1857-causes-outbreak-suppression.html` (1857 Revolt causes, leaders: Tatya Tope, Kunwar Singh, Nana Saheb, Begum Hazrat Mahal, Rani Lakshmibai; Government of India Act 1858)
3. **H18:** `18-socio-religious-reform-movements.html` (Brahmo Samaj, Arya Samaj, Ramakrishna Mission, Aligarh, Jyotiba Phule, Satyashodhak Samaj)
4. **H19:** `19-early-nationalism-inc-moderates-extremists.html` (Formation of INC 1885, Moderates & Drain of Wealth, Extremists & Swaraj, Bengal Partition 1905, Surat Split 1907)
5. **H20:** `20-gandhian-era-ncm-cdm-qim.html` (Early satyagrahas, Rowlatt Act, Jallianwala Bagh 1919, Non-Cooperation Movement, Civil Disobedience & Dandi March, Quit India Movement 1942)
6. **H21:** `21-revolutionary-movements-for-independence.html` (Phase 1: Anushilan, Jugantar, Abhinav Bharat; Phase 2: HRA, Kakori, HSRA, Bhagat Singh, Chandrashekhar Azad, Surya Sen & Chittagong)
7. **H22:** `22-peasant-tribal-trade-union-movements.html` (Santhal Hool, Kol, Munda Ulgulan, Indigo revolt, Deccan riots, Bardoli satyagraha, AITUC 1920)
8. **H23:** `23-subhas-chandra-bose-ina-naval-mutiny.html` (Tripuri crisis 1939, Forward Bloc, INA / Azad Hind Fauj, Imphal-Kohima, Red Fort trials, RIN Mutiny 1946)
9. **H24:** `24-partition-independence-constitutional-integration.html` (Cabinet Mission 1946, Mountbatten Plan, Indian Independence Act 1947, Integration of Princely States by Sardar Patel & V.P. Menon)

---

## 3. Verification Command
After authoring, run:
```powershell
python history/work/tests/test_history_acceptance.py
```
*(Must report 100% compliance and zero defects).*


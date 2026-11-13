# Master Multi-Agent "One-Go" Completion Plan: All Volumes to 100%

**Goal:** Drive all four book volumes (Polity, History, Economics, and English) to 100% production completion, forensic verification, and formal accreditation in a single coordinated execution wave.  
**Governing Invariants:** `AGENTS.md` and `book/BOOK-ONLY-REALIGNMENT-01.md`.  
**Active Working Branch:** `arena/861081c9-mp`.

---

## 1. Executive Strategy: Decoupled Parallel Ownership

To finish "in one go" without file collisions or merge blocks, work is partitioned into **four independent lanes**. Each AI agent owns a dedicated set of files and has a deterministic test gate:

```
+-------------------------------------------------------------------------------------------------------+
| LANE A: HISTORY AUTHORING (H02 to H28)                                                                |
| Owner: CLINE & ANTIGRAVITY                                                                            |
| Deliverable: 27 HTML chapters in `history/book/src/` with 4-phase pedagogy, inline SVGs, MPPSC models|
| Gate: `python history/work/tests/test_history_acceptance.py` (Exit 0, 0 defects, 0 dashes)            |
+-------------------------------------------------------------------------------------------------------+
                                                   |
+-------------------------------------------------------------------------------------------------------+
| LANE B: POLITY FORENSIC FINISHING                                                                     |
| Owner: iCLINE & RESEARCHER                                                                            |
| Deliverable: Apply F04-F10 patches, MP SEC Art 243K, MP PESA 2022, scrub coaching prose in `polity/`  |
| Gate: Zero dashes, valid headings, no coaching handles, and verified primary citations               |
+-------------------------------------------------------------------------------------------------------+
                                                   |
+-------------------------------------------------------------------------------------------------------+
| LANE C: ECONOMICS FINALIZATION (Displays 24, 25, 26)                                                  |
| Owner: KILO & AUDITOR 2                                                                               |
| Deliverable: Finalize Displays 24-26, embed infographics, resolve pre-existing ledger row fixtures    |
| Gate: `python book/auditor2-regression/scan_retest_399a52a.py` (Exit 0) & 37/37 Unit Tests OK          |
+-------------------------------------------------------------------------------------------------------+
                                                   |
+-------------------------------------------------------------------------------------------------------+
| LANE D: ENGLISH VOLUME LOCK & CROSS-VOLUME CERTIFICATION                                             |
| Owner: AUDITOR 1 & AUDITOR 2                                                                          |
| Deliverable: `check_english.py` verification, global zero-dash audit, volume acceptance reports       |
| Gate: Final 100/100 multi-volume accreditation certificate                                           |
+-------------------------------------------------------------------------------------------------------+
```

---

## 2. Non-Overlapping File Ownership Matrix

| AI Agent | Target Directory / Files Owned | Key Deliverables | Verification Command |
| :--- | :--- | :--- | :--- |
| **Cline** | `history/book/src/02-*.html` to `08-*.html` (Ancient) + `09-*.html` to `15-*.html` (Medieval) | 14 Chapters, 4-phase pedagogy, inline SVG timelines, MPPSC answers | `python history/work/tests/test_history_acceptance.py` |
| **Antigravity** | `history/book/src/16-*.html` to `24-*.html` (Modern) + `25-*.html` to `28-*.html` (MP History) | 13 Chapters, 4-phase pedagogy, inline SVG timelines, MPPSC answers | `python history/work/tests/test_history_acceptance.py` |
| **iCline** | `polity/book/01b-*.html`, `07-*.html`, `polity/src/21-local-government.html`, etc. | Patch F04 (Art 370), F05 (243M/PESA), F06 (Telegraph), MP SEC (243K), MP PESA | Regex scan for 0 dashes and valid HTML |
| **Kilo** | `economy/book/src/24-*.html`, `25-*.html`, `26-*.html` | Displays 24-26 finalization, ledger fixture rows in `economy/work/` | `python book/auditor2-regression/scan_retest_399a52a.py` |
| **Researcher** | `history/work/` dossiers & `polity/audit/` | Primary citations for MP dynasties (H25-H28) and MP statutes | `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv` |
| **Auditor 1 & 2** | `history/audit/`, `polity/audit/`, `book/audit/` | Independent forensic audits, Zero-Dash certification, final sign-off | Regression scanners exit 0 across all volumes |

---

## 3. Workstream A: History Volume Full Authoring (H02 to H28)

History Volume is divided into two parallel generation tracks to achieve complete execution in one pass:

### Track A1: Ancient & Medieval India (Assigned to: CLINE)
- **H02:** `02-indus-valley-civilization.html` (Town planning, citadel, drainage, script, trade, decline models).
- **H03:** `03-vedic-age-philosophy.html` (Rigvedic vs Later Vedic: Sabha/Samiti, social transition, Upanishads).
- **H04:** `04-mahajanapadas-buddhism-jainism.html` (16 Mahajanapadas, 4 Buddhist Councils, Triratna, sects).
- **H05:** `05-mauryan-empire-ashoka-dhamma.html` (Arthashastra, 14 Major Rock Edicts, administration, Megasthenes).
- **H06:** `06-post-mauryan-dynasties-art.html` (Shungas, Satavahanas, Kushanas, Gandhara vs Mathura art, Indo-Roman trade).
- **H07:** `07-gupta-empire-classical-age.html` (Administration, Kalidasa, science of Aryabhata/Varahamihira, cave art).
- **H08:** `08-post-gupta-harsha-kannauj.html` (Kannauj Assembly, Xuanzang records, tripartite struggle origins).
- **H09:** `09-early-medieval-tripartite.html` (Gurjara-Pratiharas, Rashtrakutas, Palas; Chola naval & village autonomy).
- **H10:** `10-delhi-sultanate-slave-khalji-tughlaq.html` (Alauddin's market reforms, Muhammad bin Tughlaq's experiments).
- **H11:** `11-sultanate-administration-iqta.html` (Iqta system, Amir Khusrau, Indo-Islamic architecture).
- **H12:** `12-bhakti-and-sufi-movements.html` (Kabir, Nanak, Mirabai, Chishti/Suhrawardi orders, socio-religious impact).
- **H13:** `13-vijayanagara-bahmani-empires.html` (Krishnadevaraya, Nayankara system, Hampi architecture).
- **H14:** `14-mughal-empire-babur-to-akbar.html` (Mansabdari, Zabt system, Sulh-i-Kul, Rajput alliances).
- **H15:** `15-maratha-swarajya-peshwas.html` (Shivaji's Ashtapradhan, Chauth & Sardeshmukhi, Peshwa expansion).

### Track A2: Modern India & Madhya Pradesh Dynasties (Assigned to: ANTIGRAVITY)
- **H16:** `16-european-arrival-buxar-diwani.html` (Carnatic wars, Plassey 1757, Buxar 1764, Diwani 1765).
- **H17:** `17-british-expansionist-policies.html` (Ring Fence, Subsidiary Alliance, Doctrine of Lapse).
- **H18:** `18-colonial-economy-drain-of-wealth.html` (Permanent, Ryotwari, Mahalwari; Naoroji's Drain theory; de-industrialization).
- **H19:** `19-early-tribal-peasant-revolts.html` (Santhal, Kol, Munda, Sanyasi, Indigo uprisings).
- **H20:** `20-great-revolt-of-1857.html` (Causes, spread, leaders: Tatya Tope, Rani Lakshmibai, Crown Takeover 1858).
- **H21:** `21-socio-religious-reform-movements.html` (Brahmo, Arya, Ramakrishna, Aligarh, Phule, Periyar).
- **H22:** `22-inc-moderate-extremist-swadeshi.html` (1885-1918, Bengal partition 1905, Swadeshi, Surat split 1907).
- **H23:** `23-gandhian-era-non-cooperation-cdm.html` (Rowlatt, Jallianwala Bagh 1919, Khilafat, Dandi March 1930).
- **H24:** `24-quit-india-ina-freedom-1947.html` (Quit India 1942, Subhas Bose & INA, Cabinet Mission 1946, Mountbatten Plan).
- **H25:** `25-ancient-mp-bhimbetka-avanti.html` (Bhimbetka rock art, Avanti Mahajanapada: Ujjain/Mahishmati, Sanchi, Heliodorus).
- **H26:** `26-major-dynasties-mp-chandelas-paramaras.html` (Chandelas: Khajuraho; Paramaras: Raja Bhoj; Tomars of Gwalior).
- **H27:** `27-gondwana-bundelkhand-holkars-scindias.html` (Rani Durgavati, Chhatrasal, Ahilyabai Holkar, Mahadji Scindia).
- **H28:** `28-mp-freedom-struggle-tribal-heroes.html` (Tantya Bhil, Bhima Nayak, Shankar Shah, Jabalpur Jhanda Satyagraha 1923, Charan Paduka 1931).

---

## 4. Workstream B: Polity Volume Final Forensic Polish (Assigned to: iCLINE)

Apply the remaining targeted forensic patches from `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`:
1. **F04 (Article 370 / Reorganisation Holding):** In `polity/book/07-union-and-territories.html`, clarify the Supreme Court's constitutional holding regarding conversion of states into Union Territories without making unexamined sweeping assertions.
2. **F05 (Article 243M & PESA Section 3 Pinpoint):** In `polity/book/01b-crown-rule.html`, accurately distinguish between Article 243M(1) (exclusion of Scheduled Areas from Part IX) and Article 243M(4)(b) (Parliament's power to extend Part IX via PESA 1996).
3. **F06 (1885 Telegraph Act Chronology):** In `polity/book/01b-crown-rule.html`, ensure the 1885 Telegraph Act is categorized under Crown rule (post-1858) rather than Company rule, with accurate commencement notices.
4. **State-Specific Institutional Integration:**
   - In `polity/src/21-local-government.html`, insert the MP State Election Commission (Art 243K), MP State Finance Commission (Art 243I), and the 2022 MP PESA Rules.
   - In statutory bodies, document the MP Lokayukta and Up-Lokayukta Act 1981.
5. **Attribution & Fluff Scrub:** Remove remaining informal coaching mentions in `01a-historical-background.html:2026` and `01b-crown-rule.html:5037`.

---

## 5. Workstream C: Economics Final Displays & Ledger Fixtures (Assigned to: KILO)

1. **Displays 24, 25, 26 Finalization:**
   - Review and format `24-statistics-evidence.html`, `25-schemes-delivery-systems.html`, and `26-budgets-surveys-current-economy.html` in `economy/book/src/`.
   - Embed inline SVGs and align station IDs with `economy/work/STATION-COVERAGE-LEDGER-01.tsv`.
2. **Resolve Ledger Row Fixtures:**
   - Ensure `economy/work/schemes-ledger.tsv` and `economy/work/question-ledger.tsv` have their standard rows populated to resolve the 2 pre-existing structural unit test warnings.
3. **Verification:** Confirm `scan_retest_399a52a.py` reports 0 narrow findings and unit tests show 37/37 pass.

---

## 6. Workstream D: Cross-Volume Certification (Assigned to: AUDITORS & ANTIGRAVITY)

Once Lanes A, B, and C complete:
1. Run full Zero-Dash verification across all HTML, Markdown, and SVG files.
2. Run `history/work/tests/test_history_acceptance.py` (confirming all 28 modules pass with 0 defects).
3. Run `tools/check_english.py` (confirming all 7 pages and 16 stations pass).
4. Run `scan_retest_399a52a.py` and unit tests on Economics.
5. Issue the definitive **100/100 Master Multi-Volume Accreditation Report** in `book/FINAL-MULTI-VOLUME-ACCEPTANCE-REPORT.md`.

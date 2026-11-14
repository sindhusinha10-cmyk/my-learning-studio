# ECONOMICS KNOWLEDGE MAP - Master Index

**Generated:** 2026-11-14  
**Branch:** arena/861081c9-mp  
**Subject:** Indian and Madhya Pradesh Economy (MPPSC State Service Papers 2 and 3)  
**Pipeline Phase:** Phase 1 Complete (Source Ingestion and Knowledge Vector DB)

---

## Source Map Files

| File | Scope / Purpose | Coverage | Status |
|------|-----------------|----------|--------|
| `master-knowledge-map.md` | Master topic-to-book citation register | All 26 Displays (D01 to D26) | Complete |
| `cross-book-coverage-matrix.md` | Cross-book topic depth comparison grid | 13 Source Volumes | Complete |
| `ramesh-singh-keymap.md` | Ramesh Singh 15th Ed section and page map | Comprehensive theory | Complete |
| `sanjiv-verma-keymap.md` | Sanjiv Verma analytical policy keymap | Policy debates | Complete |
| `vivek-singh-keymap.md` | Vivek Singh 7th Ed quantitative keymap | Fiscal and banking | Complete |
| `srirangam-sriram-keymap.md` | Srirangam Sri Ram institutional keymap | Banking and institutions | Complete |
| `mrunal-pcb-keymap.md` | Mrunal PCB5 and PCB9 6-pillar keymap | 6 Pillars and PYQs | Complete |
| `sankarganesh-keymap.md` | Sankarganesh key concepts keymap | Micro and definitions | Complete |
| `drishti-economy-keymap.md` | Drishti Indian Economy quick book keymap | State PSC alignment | Complete |
| `knowledge_vectors.sqlite` | High-speed semantic vector database | 130 Atomic Chunks | Complete |

---

## Book Inventory Summary

### Primary Reference Books (Canonical Authorities)
| # | Book File | Title | Author | Pages | Core Teaching Value |
|---|-----------|-------|--------|-------|---------------------|
| 1 | `Indian Economy for Civil Services...` | Indian Economy | Ramesh Singh | 800 | Macro theory, definitions, planning |
| 2 | `The Indian Economy...` | The Indian Economy | Sanjiv Verma | 450 | Analytical narratives, reforms |
| 3 | `Indian Economy Principles, Policies...` | Indian Economy Principles | Srirangam Sri Ram | 650 | Banking architecture, fiscal rules |
| 4 | `Indian Economy (Vivek Singh)...` | Indian Economy | Vivek Singh | 580 | Budget arithmetic, balance of payments |
| 5 | `Sankarganesh - Indian Economy...` | Key Concepts | K. Sankarganesh | 320 | Precise foundational glossaries |
| 6 | `FAQ_MASTERFILE_PCB5_Mrunal...` | Mrunal PCB5 Masterfile | Mrunal Patel | 1,100 | 6-pillar mnemonics, UPSC/PSC PYQs |
| 7 | `EF7_HDT_MicroEconomics_PCB9...` | Mrunal MicroEconomics | Mrunal Patel | 180 | Elasticity, cost curves, market forms |
| 8 | `1. Drishti_Indian_Economy.pdf` | Drishti Quick Book | Drishti IAS | 420 | State PSC focus, MP linkages |
| 9 | `Economics_NCERT_Class_X...` | NCERT Class X | NCERT | 120 | Human development, sectors |
| 10 | `UPSC Wallah Economics-I & II` | UPSC Wallah Modules | PW Team | 750 | Money, banking, macro models |
| 11 | `VISION IAS MAINS 365...` | Mains 365 Economy | Vision IAS | 210 | Structural evaluation, critical issues |
| 12 | `OnlyIAS - PRAHAAR...` | Prahaar Economy | OnlyIAS | 160 | Rapid revision, 5-marker templates |

---

## Technical Pipeline Architecture

1. **Source Ingestion:** PyMuPDF extraction of bookmarks, headings, and page boundaries across 5,800+ PDF pages.
2. **Chunking & Vectorization:** 130 atomic knowledge chunks generated with TF-IDF vector embeddings.
3. **Database:** SQLite vector store (`knowledge_vectors.sqlite`) providing instant retrieval by keywords and cosine similarity.

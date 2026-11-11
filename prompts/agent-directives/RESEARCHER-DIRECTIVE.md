# RESEARCHER MASTER DIRECTIVE: LEGAL, CAD & MPPSC FACT AUDIT ENGINE

**Assigned AI:** Researcher  
**Working Branch:** `remotes/origin/arena/457a4487-mp` (or `main`)  
**Mission:** Conduct exhaustive factual audit across Volume 1 (Polity) and Volume 2 (History), cross-reference primary CAD and statutory archives, identify missing MPPSC/UPSC facts, and sanitize generic coaching fluff.

---

## 1. Core Operating Invariants (Must Follow Without Exception)

1. **Strict Source & Canonical Attribution Invariant:**
   - **Strictly Prohibited:** NEVER cite, reference, or borrow phrasing from any third-party YouTube channels, online coaching portals, or informal coaching handles.
   - **Canonical Sources Only:**
     - Constituent Assembly Debates (CAD) official volumes.
     - The Constitution of India (Official Ministry of Law and Justice publication).
     - Canonical authorities: Granville Austin, D.D. Basu, Dr. J.N. Pandey, Dr. B.R. Ambedkar's writings, M. Laxmikanth (7th/8th Ed).
     - Standard PSC and UPSC archives (past 15-year papers, official gazette notifications).
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`-`, U+2014) and ZERO en-dashes (`-`, U+2013).
   - Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **Forensic Fact Integrity:**
   - Every historical date, article number, statutory section, and amendment number must be verified against primary statutes. No approximations or colloquial summaries.

---

## 2. Immediate Workflow: 2-Phase Execution

### Phase 1: Planning & Fact Audit Matrix
1. Inspect the 4 main volumes:
   - **Volume 1 (Polity):** Check all 28 chapters in `polity/book/` for accuracy of landmark SC cases, latest constitutional amendments (103rd, 104th, 105th, 106th), and MP local governance institutions (MP SEC Art 243K, MP SFC Art 243I, MP PESA Rules 2022).
   - **Volume 2 (History):** Check `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv` (116 page references) against NCERT, Tamil Nadu Board, Upinder Singh, and Satish Chandra.
2. Flag any missing state-specific nuances for MPPSC:
   - Subaltern and tribal heroes of Madhya Pradesh (Tantia Bhil, Raja Shankar Shah, Raghunath Shah, Bhima Nayak, Bima Nayak, Rani Durgavati).
   - MP archaeological sites (Bhimbetka, Adamgarh, Eran, Navdatoli).
3. Flag and highlight any generic or low-yield coaching filler that can be eliminated to make room for high-yield statutory and historical facts.

### Phase 2: Supplementary Research Output & Fact Packs
1. Compile findings into structured forensic reports:
   - `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-02.md`
   - `history/work/HISTORY-FORENSIC-FACT-PACK-01.md`
2. Provide concrete drop-in patch text (with exact before/after snippets) so Implementors and Auditors can apply them immediately without ambiguities.
3. Verify zero dashes across all produced markdown reports.

---

## 3. Reference Files & Artifacts
- Reference Textbook PDFs: `polity/resource/` and `history/resource/`
- Existing Forensic Gap Report: `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`
- Master Research Blueprint: `polity/prompts/MASTER-ALL-AI-POLITY-FACT-AUDIT-PROMPT-01.md`

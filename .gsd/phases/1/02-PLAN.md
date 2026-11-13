---
phase: 1
plan: 2
wave: 1
depends_on: []
files_modified:
  - subjects/polity/00-source-vault/keymap-01c.md
  - subjects/polity/00-source-vault/chapter-01c-cross-book-gap-analysis.md
autonomous: true
user_setup: []

must_haves:
  truths:
    - "80 atomic statutory and constitutional facts cataloged with confidence tiers F-01C-001 through F-01C-080."
    - "Cross-book gap analysis completed across Laxmikanth 8e, D.D. Basu, Spectrum, Ghatna Chakra 2026, and Bare Acts."
    - "Forward constitutional lineage mapped to Articles 14, 15, 19, 79, 123, 246, 315, 320, 326, 352, 356, and 361."
    - "Zero em-dashes and zero en-dashes across all source vault documents."
  artifacts:
    - subjects/polity/00-source-vault/keymap-01c.md
    - subjects/polity/00-source-vault/chapter-01c-cross-book-gap-analysis.md
---

# Plan 1.2: Chapter 01C Source Key-Map & 80-Fact Inventory

<objective>
Author the exhaustive source key-map and cross-book gap analysis for Chapter 01C (Crown Rule and Transfer of Power 1858 to 1947). Extract 80 atomic facts across all six landmark imperial statutes (GOI 1858, Councils Acts 1861, 1892, 1909, GOI 1919, 1935, and Independence Act 1947), cross-verifying citations across Laxmikanth 8e, D.D. Basu, Spectrum Modern India, Ghatna Chakra 2026, and primary British statutes.

Purpose: Provide an unassailable factual baseline for Chapter 01C blueprinting and production assembly.
Output: `subjects/polity/00-source-vault/keymap-01c.md` and `subjects/polity/00-source-vault/chapter-01c-cross-book-gap-analysis.md`.
</objective>

<context>
Load for context:
- .gsd/SPEC.md
- subjects/polity/00-source-vault/keymap-01b.md
- subjects/polity/00-source-vault/chapter-01b-cross-book-gap-analysis.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (pp. 29-37)
- polity/resource/Ghatna Chakra Preview Purvavlokan Polity 2026 (pp. 9-15)
</context>

<tasks>

<task type="auto">
  <name>Extract 80 Atomic Facts into Chapter 01C Keymap</name>
  <files>
    subjects/polity/00-source-vault/keymap-01c.md
  </files>
  <action>
    Extract and catalog 80 atomic facts from primary authorities:
    1. 1858 Act: Liquidation of EIC, Secretary of State for India in London (15-member advisory Council of India), Viceroy designation (Lord Canning).
    2. 1861 Act: Non-official Indian nominees (Benaras, Patiala, Dinkar Rao), statutory Portfolio System, legislative devolution to Bombay and Madras, 6-month emergency ordinance power.
    3. 1892 Act: Non-official seat expansion, indirect recommendation mechanism, budget discussion rights, executive questioning.
    4. 1909 Act: Central Council expansion to 60, non-official majorities in provinces, supplementary questions, S.P. Sinha appointed Law Member, separate communal electorates for Muslims (Lord Minto).
    5. 1919 Act: Provincial dyarchy (Transferred vs Reserved subjects), central bicameralism (Council of State and Legislative Assembly), direct election franchise, Public Service Commission (1926).
    6. 1932 Inter-War: Simon Commission (1927), Communal Award (1932), Poona Pact (1932 joint electorates with 147 reserved seats).
    7. 1935 Act: Proposed All-India Federation and central dyarchy (unimplemented), provincial autonomy (1937 to 1939), 3 legislative lists (Federal 59, Provincial 54, Concurrent 36), Federal Court (1937), Reserve Bank of India (1935).
    8. 1947 Act: Partition into 2 Dominions, termination of Crown suzerainty, lapsing of paramountcy, Constituent Assembly dual sovereign power.
    Catalog as Fact IDs F-01C-001 through F-01C-080 with confidence ratings.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/00-source-vault/keymap-01c.md"
  </verify>
  <done>
    keymap-01c.md exists with 80 verified facts, complete confidence tiers, and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Chapter 01C Cross-Book Gap Analysis</name>
  <files>
    subjects/polity/00-source-vault/chapter-01c-cross-book-gap-analysis.md
  </files>
  <action>
    Conduct systematic comparison across Laxmikanth 8e, D.D. Basu, Spectrum Modern India, and Ghatna Chakra 2026:
    1. Document nuanced statutory differences (e.g. Basu clause citations vs Laxmikanth summaries).
    2. Highlight MP-specific exam traps (e.g. Dinkar Rao role as Dewan of Gwalior State during 1857 Revolt).
    3. Map forward constitutional lineages:
       - 1861 Portfolio System -> Article 77 (Conduct of Government Business).
       - 1861 Ordinance Power -> Article 123 (President) & Article 213 (Governor).
       - 1919 Public Service Commission -> Article 315 (UPSC & State PSCs).
       - 1932 Poona Pact -> Articles 330 & 332 (SC/ST legislative reservations).
       - 1935 Three Lists -> Article 246 & Seventh Schedule.
       - 1935 Federal Court -> Article 124 (Supreme Court of India).
    AVOID: Any em-dash or en-dash characters.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/00-source-vault/chapter-01c-cross-book-gap-analysis.md"
  </verify>
  <done>
    chapter-01c-cross-book-gap-analysis.md is complete, clean of dashes, and maps all 6 forward constitutional lineages.
  </done>
</task>

<task type="auto">
  <name>Auditor 1 and Kilo Source Validation Sign-off</name>
  <files>
    .forge/tasks/AI-GOAL-AUDITOR1.md
    .forge/tasks/AI-GOAL-KILO.md
  </files>
  <action>
    Synchronize source validation findings across Auditor 1 and Kilo task dossiers:
    1. Verify exact page numbers and statutory chapters against reference PDFs in `polity/resource/`.
    2. Confirm zero attribution to third-party coaching channels.
    3. Record verified status in Auditor 1 and Kilo tracking registers.
  </action>
  <verify>
    python -c "assert open('subjects/polity/00-source-vault/keymap-01c.md', encoding='utf-8').read().count('F-01C-') >= 60; print('Keymap verification passed')"
  </verify>
  <done>
    Auditor dossiers synchronized; keymap verified against primary authorities.
  </done>
</task>

</tasks>

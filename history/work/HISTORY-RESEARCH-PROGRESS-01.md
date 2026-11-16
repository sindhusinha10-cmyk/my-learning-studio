# History research progress and source locator 01

Baseline `70eaba8`, reviewed 2026-10-25. **Incomplete research. No chapter accepted.**

## What was actually done

- Opened physical pages in two locally supplied Class 12 History PDFs and wrote four limited research notes: `01-raw-extracted-sources-H02.md`, `01-raw-extracted-sources-H04.md`, `01-raw-extracted-sources-H12.md`, and `01-raw-extracted-sources-H14.md`.
- Indexed searchable text in five PDFs using `index_history_candidates.py`. The resulting `HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv` contains candidate locations for the 28 module labels, not 28 fully researched dossiers. It records source path, SHA-256, physical PDF page and explicit review status.
- An exact term match can be an unrelated sense, table of contents, question, incomplete extract or corrupt text. Each candidate requires opening the page and surrounding pages, identifying the source and edition, checking claim context and resolving differences against further authorities. Search failure does not prove absence.
- The first four identified gaps include spelling or extraction failures for Lakshmibai, Chandella, Durgavati and Tatya Tope. Locate variants and relevant MP primary records. The MP freedom struggle is not covered by a hit for the word Jabalpur alone.

## Source and dependency cautions

The source files include legitimate textbooks alongside notes and question books. The resource register's description of all 46 PDFs as primary authorities is not verified. Text extraction in `NCERT_Class_12_History_Part3_Modern.pdf` was visibly corrupted on opened pages, and several other PDFs have image-only text or unavailable encryption. Do not invent page citations from extraction failure. Open images or use a trusted accessible copy and reconcile edition identity.

`index_history_candidates.py` requires PyMuPDF. Run it from the repository root after installing the dependency in an external environment. The results do not mark facts verified, establish source completeness or license wholesale copying. The four notes preserve distinctions between primary evidence, textbook interpretation and uncertainty.

## Remaining work

H01 to H28 need complete source study, provenance and cross-checks. The four notes are examples of partially opened material, not delivery of four complete chapters. The four-phase structure is a teaching plan, not proof of an outcome. MP regional history, reliable current syllabus mapping, actual exam papers and answer keys remain open. Label unverified questions as original practice. Do not apply alleged 3, 5 and 11 mark formats as official without the relevant paper and scheme.

Automated verification of the index checks that each candidate term appears on the cited extracted physical page and the SHA-256 matches. It does not assess historical correctness, completeness, publisher identity, visual extraction or external corroboration.

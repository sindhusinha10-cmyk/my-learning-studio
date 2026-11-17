# Per-resource knowledge readiness

Correction after broader branch inspection: this register describes Researcher 2 preparation only. Legacy Polity TF-IDF databases exist on other refs, but their inspected builder generates template chunks and fallback page references, not verified full-book evidence. Thus NOT_BUILT means not built by this pipeline, not no vector files anywhere. Auditor 1 has since published a bounded CHANGES_REQUESTED return. See `../CHIEF-RECONCILIATION-AND-INPUT-REQUEST.md` for exact refs and findings. No fully reviewed book completion follows.

This register describes inspected producer outputs, not unpushed agent work. Original inventory scope: tracked PDF, EPUB and DOCX, not every possible format or branch. A unique byte object is not necessarily a unique book: notes, parts and editions are mixed. Titles/editions have not been bibliographically reconciled. Source IDs deduplicate identical bytes, not equivalent content.

## Actual totals

- tracked_document_paths: 237
- unique_tracked_byte_objects: 215
- candidate_paths: 118
- candidate_objects: 106
- scan_status_counts: {'SCANNED_UNREVIEWED': 99, 'UNSUPPORTED_FORMAT': 5, 'ENCRYPTED_NO_BYPASS': 2}
- register_rows_including_supplemental: 217
- supplemental_objects_outside_inventory: 2
- partial_pilot_sources: 5
- partial_pilot_units: 15
- partial_pilot_pages: 15
- complete_reviewed_resources_confirmed: 0
- semantic_vectorized_resources_confirmed: 0

## What can be reused now

- Inventory, hashes and aliases: reusable source identification and queue, subject to edition/rights review.
- Local discovery FTS5: candidate keyword search across the 99 scanned PDFs, not a reviewed fact store. Some text is low quality or corrupted; no full-library OCR/visual verification was done. Cache is excluded from Git and must be rebuilt in another environment using the producer tools and exact source bytes. Do not upload raw books without authorization.
- Structured pilot: fifteen source-linked authored evidence units, claims and coverage rows from five sources, all pages PARTIAL. Useful as an explicitly provisional development/review slice, not production truth or current-policy authority.
- Semantic vectors: NOT BUILT. Keyword indexes are not vectors. Vectorizing text later would not itself establish accuracy, coverage or rights.
- Whole-resource accepted knowledge packages: zero confirmed by the inspected outputs. This is a confirmed-completion count, not proof that unpublished work does not exist.

## Register interpretation

The CSV contains one row per unique tracked byte object plus two supplemental mirror-cache sources used in the pilot. This yields 217 rows, not 217 verified books. The 106 resource candidates are a subset of the 215 tracked objects; the other 109 still need classification, not silent exclusion from the user's library scope. The two supplemental pilot objects are outside that tracked inventory. Three pilot sources overlap the tracked candidates.

The table below lists every register row. CSV adds source IDs, aliases, page flags and scope. All rows currently have vectors NOT_BUILT, full review NOT_CONFIRMED and whole-resource completion NO. A scan is not complete structured knowledge.

| Resource path | Scan | Scanned pages | Pilot units | Partial pilot pages |
|---|---|---:|---:|---:|
| .cache/coi-en-jul2024.pdf | NOT_IN_LIBRARY_SCAN | 0 | 3 | 1 |
| .cache/showcase/ncert-india-environment.pdf | NOT_IN_LIBRARY_SCAN | 0 | 3 | 4 |
| economy/ankit agrawal old static notes part1/1.Basic Understanding Of Economics.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/11 Structure Of Indian Economy Unemployment Part 2.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/12.Structure Of Indian Economy (Skill Development) (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/13.Structure Of Indian Economy (Self employment &Skill Development Program).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/16.Planning Before Independence.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/17.Planning In India.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/18.Five Year Plans.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/19.Niti Aayog.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/2.Central Problems Of Economy.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/21 liberalisation and privatisation.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/22 Globalization.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/23 Disinvestment.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/25 Banking and Financial Sector Intro.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/26 Banking and Financial Sector Money.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/27 Types of market capital market.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/28 Banking and Financial Sector Money Market.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/29 Commodity and Forex Market.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/3.Micro & Macro Economics.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/31 RBI.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/34 Cooperative Banks.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/35 Bank Nationalisation.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/36 Non Banking Institutions.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/37 Priority Sector Lending (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/38 Non Performing Assets (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/4.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/5.Factors Of Production.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/53 Measurement of National Income.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/54 Financial Inclusion.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/6.Sectors Of Economy.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Bank Nationalisation.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Banking Institution.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Banking Institutions.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Banking and Financial Sector.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Basic Understanding Of Economics.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/COOPERATIVE BANKS.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Central Problems Of Economy.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Commodity _ Forex Market.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Disinvestment.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Factors Of Production.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Financial Inclusion.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Five Year Plans.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/GDP Nominal Real.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Globalization.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Human Development (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Human Development.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/INFLATION (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Inequality & its measurement.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Inflation.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Introduction- Banking _ Financial Sector.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Introduction- Structure Of Indian Economy.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Introduction.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Liberalisation _ Privatisation.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Measurement of National Income.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Micro _ Macro Economics.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Monetary Policy of RBI (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Monetary Policy of RBI.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Money Market.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Money.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/NITI Aayog.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/NPA.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/National Income (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/National Income.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Non-Banking Institutions (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/POLICY RATE AND GROWTH.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Parallel Economy.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Pension Regulator.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Pension- Regulator.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Planning Before Independence.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Planning in India.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Policy Rate _ Growth.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Population 1.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Population 2 (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Priority Sector Lending (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Public Sector Reform.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Public Sector Reforms.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/RBI.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Reforrms Introducation.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Savings & Investment.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Sectors Of Economy.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Self employment _ Skill development Programs.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Skill Development (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Structure Of Indisn Economy Population Part 1 (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Structure of Indian Economy Unemployment.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Structure of the Indian Economy.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Types Of Economy (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Types Of Market- Capital Market.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Types of Economy.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Unemployment in India.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/Unemployment.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/inequality and its measurement.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/parallel economy (1).pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/ankit agrawal old static notes part1/savings and investment.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/resource/1. Drishti_Indian_Economy.pdf | SCANNED_UNREVIEWED | 274 | 0 | 0 |
| economy/resource/EF7_HDT_MicroEconomics_PCB9.pdf | SCANNED_UNREVIEWED | 29 | 0 | 0 |
| economy/resource/Economics By Afreen Ma'am.pdf | SCANNED_UNREVIEWED | 89 | 0 | 0 |
| economy/resource/Economics_NCERT_Class_X__Economics_Understanding_Economic_Development_with_anno.pdf | SCANNED_UNREVIEWED | 44 | 0 | 0 |
| economy/resource/Economics_Updated_Notes_by_Afreen Mam(@yoursmahboob).pdf | SCANNED_UNREVIEWED | 89 | 0 | 0 |
| economy/resource/FAQ_MASTERFILE_PCB5_Mrunal_Economy.pdf | SCANNED_UNREVIEWED | 321 | 0 | 0 |
| economy/resource/General Studies for Civil Services Preliminary Examination Vol II Indian Polity and Economy by Edgar Thorpe, Showick Thorpe (z-lib.org).pdf | SCANNED_UNREVIEWED | 505 | 0 | 0 |
| economy/resource/Indian Economy (Vivek Singh) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 475 | 0 | 0 |
| economy/resource/Indian Economy Principles, Policies and Progress by Srirangam Sri Ram (z-lib.org).pdf | SCANNED_UNREVIEWED | 528 | 0 | 0 |
| economy/resource/Indian Economy Quick Revision (for Competitive Exams) (AKS IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 46 | 0 | 0 |
| economy/resource/Indian Economy for Civil Services, Universities and Other Examinations by Ramesh Singh (z-lib.org).pdf | SCANNED_UNREVIEWED | 800 | 3 | 3 |
| economy/resource/OnlyIAS - PRAHAAR - Economy.pdf | SCANNED_UNREVIEWED | 188 | 0 | 0 |
| economy/resource/PMF IAS Economic Geography - Mineral Resources (PMF IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 168 | 0 | 0 |
| economy/resource/Sankarganesh - Indian Economy - Key Concepts.pdf | SCANNED_UNREVIEWED | 102 | 0 | 0 |
| economy/resource/The Indian Economy by Sanjiv Verma (z-lib.org).pdf | SCANNED_UNREVIEWED | 350 | 0 | 0 |
| economy/resource/UPSC Wallah Economics-I (UPSC Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 278 | 0 | 0 |
| economy/resource/UPSC Wallah Economics-II (UPSC Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 282 | 0 | 0 |
| economy/resource/VISION IAS MAINS 365 ECONOMY 2020.pdf | SCANNED_UNREVIEWED | 149 | 0 | 0 |
| economy/resource/exam/26 Years UPSC IAS IPS Prelims Topic-wise Solved Papers 1  2 (1995 - 2020) 11th Edition (Mrunal Patel) (Z-Library).pdf | SCANNED_UNREVIEWED | 604 | 0 | 0 |
| economy/resource/exam/State_Service_Syllabus_2020.pdf | SCANNED_UNREVIEWED | 37 | 0 | 0 |
| economy/resource/exam/UPSC Civil Services IAS Prelims 2023 Subjectwise Topic Wise PYQ Notes -2011-2022 All Questions and Their Options (Distilled IAS) (Z-Library).epub | UNSUPPORTED_FORMAT | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Basics-of-Economy-4-Final_1694077216.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Budget-and-Fiscal-Policy_1694077426.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Class-24-Unemployment-and-Labour-Reforms-final-File_1694077689.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Copy-of-Banking-Final-Final_1694077251.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/External-Sector-Final---Copy_1694077452.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Financial-Market--FINAL-Final_1694077441.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Growth-and-Development--FINAL-Final_1694077628.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Inclusive-Growth-FINAL-Final_1704623568.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Industrial-Policy-and-Manufacturing-FINAL-Final_1694077701.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Inflation-Final-Final_1694077267.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Monetary-Policy-Final-Final_1694077282.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Money-Final_1694077237.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/National-Income-Final_1694077226.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Population-and-Demographic-dividend-Final_1694077676.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Poverty-Inequality--Hunger-Final_1694077655.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| economy/studyiq upsc economics crux/Taxation-FINAL_1694077297.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |
| english/reference/aman-vashishth-english-grammar-class-notes.pdf | SCANNED_UNREVIEWED | 292 | 0 | 0 |
| history/resource/ancient/Ancient_India_Aryan_Notes.pdf | SCANNED_UNREVIEWED | 18 | 0 | 0 |
| history/resource/ancient/IAS_Network_Ancient_Medieval_Notes.pdf | SCANNED_UNREVIEWED | 117 | 0 | 0 |
| history/resource/ancient/NCERT_Class_11_History.pdf | SCANNED_UNREVIEWED | 260 | 0 | 0 |
| history/resource/ancient/NCERT_Class_12_History_Part1_Ancient.pdf | SCANNED_UNREVIEWED | 117 | 0 | 0 |
| history/resource/ancient/OnlyIAS_Udaan_Ancient_History.pdf | SCANNED_UNREVIEWED | 57 | 0 | 0 |
| history/resource/ancient/PW_Udaan_Ancient_India.pdf | SCANNED_UNREVIEWED | 86 | 0 | 0 |
| history/resource/ancient/Sources_Buddhism_Jainism_Mauryan_Compilation.pdf | SCANNED_UNREVIEWED | 711 | 0 | 0 |
| history/resource/ancient/Tamil_Nadu_Board_Class_11_History_Ancient_Medieval.pdf | SCANNED_UNREVIEWED | 284 | 0 | 0 |
| history/resource/ancient/Upinder_Singh_Ancient_and_Early_Medieval_India.pdf | SCANNED_UNREVIEWED | 1094 | 0 | 0 |
| history/resource/ancient/Vision_2021_Ancient_History.pdf | ENCRYPTED_NO_BYPASS | 0 | 0 | 0 |
| history/resource/exam/Krishna_Reddy_Indian_History_Comprehensive.pdf | SCANNED_UNREVIEWED | 2230 | 0 | 0 |
| history/resource/exam/MCQs_Based_on_History_NCERTs.pdf | SCANNED_UNREVIEWED | 150 | 0 | 0 |
| history/resource/exam/Modern_History_10000_MCQs.pdf | SCANNED_UNREVIEWED | 145 | 0 | 0 |
| history/resource/exam/Prayas_Ancient_Medieval_Answer_Booklet.pdf | SCANNED_UNREVIEWED | 79 | 0 | 0 |
| history/resource/exam/Prayas_Ancient_Medieval_Question_Booklet.pdf | SCANNED_UNREVIEWED | 45 | 0 | 0 |
| history/resource/medieval/Medieval_History_Ch18.pdf | SCANNED_UNREVIEWED | 62 | 0 | 0 |
| history/resource/medieval/Medieval_History_Ch19.pdf | SCANNED_UNREVIEWED | 67 | 0 | 0 |
| history/resource/medieval/Medieval_History_Ch20.pdf | SCANNED_UNREVIEWED | 37 | 0 | 0 |
| history/resource/medieval/NCERT_Class_12_History_Part2_Medieval.pdf | SCANNED_UNREVIEWED | 146 | 0 | 0 |
| history/resource/medieval/PW_Sampoorna_Medieval_India.pdf | SCANNED_UNREVIEWED | 126 | 0 | 0 |
| history/resource/medieval/Satish_Chandra_History_of_Medieval_India.pdf | SCANNED_UNREVIEWED | 406 | 0 | 0 |
| history/resource/modern/1.MODERNHISTORYSlides (1).pdf | SCANNED_UNREVIEWED | 215 | 0 | 0 |
| history/resource/modern/10.ModernHistory-1927-35supM.pdf | SCANNED_UNREVIEWED | 29 | 0 | 0 |
| history/resource/modern/11.ModernHistory-1935-47supM.pdf | SCANNED_UNREVIEWED | 30 | 0 | 0 |
| history/resource/modern/12.NewspapersandJournals.pdf | SCANNED_UNREVIEWED | 2 | 0 | 0 |
| history/resource/modern/13.reformers.pdf | SCANNED_UNREVIEWED | 8 | 0 | 0 |
| history/resource/modern/14.TheRevoltof1857.pdf | SCANNED_UNREVIEWED | 7 | 0 | 0 |
| history/resource/modern/15.tribalandpeasantsrevolt.pdf | SCANNED_UNREVIEWED | 2 | 0 | 0 |
| history/resource/modern/2.ModernHistory-syllabus (1).pdf | SCANNED_UNREVIEWED | 15 | 0 | 0 |
| history/resource/modern/3.Governors1773-1828infographic.pdf | SCANNED_UNREVIEWED | 5 | 0 | 0 |
| history/resource/modern/4.GGofIndia1833-1856infographics.pdf | SCANNED_UNREVIEWED | 4 | 0 | 0 |
| history/resource/modern/5.Viceroys1856-1948infographics.pdf | SCANNED_UNREVIEWED | 10 | 0 | 0 |
| history/resource/modern/6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf | SCANNED_UNREVIEWED | 26 | 0 | 0 |
| history/resource/modern/7.ModeratePhase1858-1905.pdf | SCANNED_UNREVIEWED | 11 | 0 | 0 |
| history/resource/modern/8.ModernHistory-1905-1918supM.pdf | SCANNED_UNREVIEWED | 14 | 0 | 0 |
| history/resource/modern/9.ModernHistory-1918-27supM.pdf | SCANNED_UNREVIEWED | 9 | 0 | 0 |
| history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf | SCANNED_UNREVIEWED | 616 | 0 | 0 |
| history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf | SCANNED_UNREVIEWED | 481 | 0 | 0 |
| history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf | SCANNED_UNREVIEWED | 178 | 0 | 0 |
| history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf | SCANNED_UNREVIEWED | 805 | 0 | 0 |
| history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf | SCANNED_UNREVIEWED | 879 | 3 | 4 |
| history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf | SCANNED_UNREVIEWED | 156 | 0 | 0 |
| history/resource/modern/Spectrum_Short_Notes.pdf | SCANNED_UNREVIEWED | 83 | 0 | 0 |
| history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf | SCANNED_UNREVIEWED | 203 | 0 | 0 |
| history/resource/modern/Udaan_Modern_History_2021.pdf | SCANNED_UNREVIEWED | 104 | 0 | 0 |
| history/resource/modern/Vision_2021_Modern_History.pdf | ENCRYPTED_NO_BYPASS | 0 | 0 | 0 |
| language/english/resource/DISHA SSC ENGLISH .pdf | SCANNED_UNREVIEWED | 137 | 0 | 0 |
| language/english/resource/Kiran's_SSC_English_Language_.pdf | SCANNED_UNREVIEWED | 1052 | 0 | 0 |
| language/english/resource/sc gupta english.pdf | SCANNED_UNREVIEWED | 975 | 0 | 0 |
| language/english/resource/sp bakshi english.pdf | SCANNED_UNREVIEWED | 784 | 3 | 3 |
| polity/resource/22.)  Polity Part-1  (Vision-2021).pdf | SCANNED_UNREVIEWED | 263 | 0 | 0 |
| polity/resource/23.)  Polity Part-2    (VISION-2021).pdf | SCANNED_UNREVIEWED | 241 | 0 | 0 |
| polity/resource/24.)  Polity Part-3   (VISION-2021).pdf | SCANNED_UNREVIEWED | 140 | 0 | 0 |
| polity/resource/25.)  Polity Part-4   (VISION-2021).pdf | SCANNED_UNREVIEWED | 178 | 0 | 0 |
| polity/resource/7. Polity complete Hand Written.pdf | SCANNED_UNREVIEWED | 96 | 0 | 0 |
| polity/resource/A Complete Solution to Important Judgements and Their Significance for upsc civil services examination (Only IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 61 | 0 | 0 |
| polity/resource/Ghatna Chakra Preview Purvavlokan Polity 2026 Indian Polity and Governance (Ghatna Chakra) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 530 | 0 | 0 |
| polity/resource/INDIAN POLITY HINDI NOTES BY IAS NETWORK.pdf | SCANNED_UNREVIEWED | 120 | 0 | 0 |
| polity/resource/INDIAN POLITY SHORT NOTES BY IAS NETWORK.pdf | SCANNED_UNREVIEWED | 103 | 0 | 0 |
| polity/resource/Indian Constitution  Indain Polity For Civil Service Preliminary  Main Examinations (S. G. Subramanian) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 521 | 0 | 0 |
| polity/resource/Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 1198 | 0 | 0 |
| polity/resource/Indian Polity (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 1646 | 0 | 0 |
| polity/resource/Indian Polity Quick Revision (for Competitive Exams) (AKS IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 68 | 0 | 0 |
| polity/resource/Introduction To The Constitution Of India (Dr. Durga Das Basu) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 513 | 0 | 0 |
| polity/resource/Introduction to the Constitution of India by D D Basu (z-lib.org).pdf | SCANNED_UNREVIEWED | 248 | 0 | 0 |
| polity/resource/JN Pandey - constitution (JN Pandey) (Z-Library).pdf | SCANNED_UNREVIEWED | 550 | 0 | 0 |
| polity/resource/Laxmikant 8th edition (M. Laxmikant) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 1186 | 0 | 0 |
| polity/resource/M.Laxmikant Polity Notes By Raj holkar.pdf | SCANNED_UNREVIEWED | 64 | 0 | 0 |
| polity/resource/Polity  Governance 2021 in English (Vision IAS) (Vision IAS) (Z-Library).pdf | SCANNED_UNREVIEWED | 98 | 0 | 0 |
| polity/resource/Polity (Ufaber, UPSC Pathshala) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 658 | 0 | 0 |
| polity/resource/Polity Notes Manuj Jindal AIR 53.pdf | SCANNED_UNREVIEWED | 250 | 0 | 0 |
| polity/resource/Polity Notes for Civil Services UPSC Prelims, Main IASIFSIPSIRS(IT)IRS(CCE) (English) by Vedanta IAS Academy (z-lib.org).epub | UNSUPPORTED_FORMAT | 0 | 0 | 0 |
| polity/resource/Polity Notes.docx | UNSUPPORTED_FORMAT | 0 | 0 | 0 |
| polity/resource/Polity short Notes.docx | UNSUPPORTED_FORMAT | 0 | 0 | 0 |
| polity/resource/SAMPOORNA INDIAN POLITY AND CONSTITUTION 1 (onlyIAS) (Z-Library).pdf | SCANNED_UNREVIEWED | 322 | 0 | 0 |
| polity/resource/SAMPOORNA INDIAN POLITY AND CONSTITUTION 2 (onlyIAS) (Z-Library).pdf | SCANNED_UNREVIEWED | 222 | 0 | 0 |
| polity/resource/SHORT NOTES POLITY  CONSTITUTION GENERAL KNOWLEDGE SERIES FOR ALL COMPETITIVE EXAMS  SSC UPSC CDS RAILWAY STATE PSCs TET ARMY NAVY POLICE TEACHING CLERK by Publishers Rainbow (z-lib.org) (1).epub | UNSUPPORTED_FORMAT | 0 | 0 | 0 |
| polity/resource/The Polity  Governance Compendium for IAS Prelims General Studies CSAT Paper 1, UPSC  State PSC (Disha Experts) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 220 | 0 | 0 |
| polity/resource/UPSC 2026 Udaan 500+ Indian Polity (Physics Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 98 | 0 | 0 |
| polity/resource/UPSC CSE Smash Mains 2026 X-Factor Notes Indian Polity (CivilsDaily IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 331 | 0 | 0 |
| polity/resource/UPSC Mindmap Indian Polity (Physics Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 134 | 0 | 0 |
| polity/resource/UPSC Prelims 2026 Magnum CA Yearly Polity and Governance (PMF IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 105 | 0 | 0 |
| polity/resource/UPSC Udaan 2026 Polity (Physics Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf | SCANNED_UNREVIEWED | 158 | 0 | 0 |
| polity/resource/VISION IAS PT-365 POLITY 2022@UPSC_SUCCESS_TIME1.pdf | SCANNED_UNREVIEWED | 60 | 0 | 0 |
| work/researcher-2/end-to-end/evidence/language-print.pdf | NOT_IN_LIBRARY_SCAN | 0 | 0 | 0 |

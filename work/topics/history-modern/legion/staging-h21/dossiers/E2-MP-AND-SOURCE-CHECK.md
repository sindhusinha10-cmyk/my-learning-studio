# E2 Dossier: Madhya Pradesh in the Revolutionary Record, and the Searchable-Source Survey for H21

Agent: Research Agent E2, DeepAI Legion Stream B, chapter H21 (Revolutionary Movements and Their Ideas, about 1897 to 1934).
Output file: this file only. No other file was created, modified, or deleted in the repository.
Repo root: F:/Code by Akshat/mppsc deepai.
Rules enforced: zero em-dash and zero en-dash characters in all prose and in all copied quotations (dashes inside source quotations were replaced with colons or hyphens); no page number was transferred between editions; every negative search is labelled as a file-specific finding, never as proof of absence.

## 0. Method note on the resource files (read this before Part B)

`history/resource/modern/` does not exist in the working tree of this checkout. `history/resource` contains only `mp_gk/`. Reason found during this audit: the branch uses a sparse checkout whose rules include `!**/resource/` and `!**/resource/**`, so all tracked resource files are deliberately not materialized on disk. The same files ARE tracked in git (verified against `origin/main`, `origin/arena/0bc8aeb1-mp`, and `origin/feature/history-modern`). Agent E1 reported the path as missing; the correction is that the objects exist in git even though the directory does not exist on disk.

To probe the PDFs without touching repository state, each file was read from the git object store with `git show origin/main:history/resource/modern/<file>` into a scratch directory outside the repo, then scanned with python and pypdf. The SHA-256 values in Part B are therefore hashes of the bytes of the tracked git object, which is the honest identity for citation: another agent reproducing this survey must extract the same object from the same or an equivalent commit, because a different re-upload of the same book will have a different hash and can have different page numbering.

Scanning method: pypdf 6.18.0, `extract_text()` per page, case-insensitive literal substring search for the 18 required terms, then a second pass for spelling variants and control terms (B-Table 4). For each hit the script records the physical PDF page, a heuristic reading of the printed page number from the page furniture, and the shortest sentence on the page that contains the term. Quotations were truncated at about 260 characters. The three edition offsets calibrated by hand against running heads: Spectrum Ahir edition, body pages printed = PDF minus 25 or 26 depending on unpaginated insertions, so the running head must be read, not computed; Spectrum 2020 edition, PDF 380 and 381 carry printed 349 and 350; Ishita Banerjee Dube, PDF 340 carries printed 324.

---

# PART A: MADHYA PRADESH IN THE REVOLUTIONARY RECORD

## A1. Chandrashekhar Azad: what is established, what is contested, and what the repository can and cannot support

### A1.1 Established to a standard suitable for teaching in H21

Items 1 to 6 are organisation-history and therefore H21's own subject under the charter (H20 hands detailed revolutionary organisation to H21). Items 7 to 9 are the MP-specific and death-scene items where the confidence label matters most.

1. Kanpur, October 1924: the Hindustan Republican Association was founded there by Ram Prasad Bismil, Jogesh Chandra Chatterjee and Sachindra Nath Sanyal, with a federal-republic constitution and the manifesto "The Revolutionary". In-repo support: Spectrum_Short_Notes.pdf, PDF p 22 (printed p 15 of that pagination): "The HRA was founded in October 1924 in Kanpur by Ramprasad Bismil, Jogesh Chandra Chatterjee and Sachin Sanyal, with an aim to organise an armed revolution...". The same page states that the HRA's written constitution and the manifesto "The Revolutionary" were produced as evidence in the Kakori conspiracy case of 1925. Verify the running head before citing.
2. Kakori, 9 August 1925: the 8-Down train was held up at Kakori near Lucknow and the railway treasury cash was looted; the crackdown produced 17 jail sentences, four transportations for life, and four hangings (Bismil, Ashfaqullah Khan, Roshan Singh, Rajendra Lahiri). In-repo support, two independent Spectrum editions: Ahir edition PDF p 415 (printed p 390) and 2020 edition PDF p 381 (printed p 350), same sentence, both listing the four hanged men.
3. Azad's presence at Kakori and his evasion of arrest: standard in the literature; in-repo support is partial. Ishita Banerjee Dube, PDF p 340 (printed p 324): Azad is described as "a member of the Hindustan Republican Army who had successfully evaded imprisonment and conviction in the Kakori Conspiracy Case in 1925".
4. Delhi, Feroz Shah Kotla ruins, September 1928: HRA reorganised and renamed as the Hindustan Socialist Republican Association under Azad's leadership, with socialism adopted as the official goal and collective leadership decided. In-repo support: Ahir PDF p 415 (printed 390) and 2020 PDF p 381 (printed 350), both naming Azad as the leader of the reorganisation and listing Bhagat Singh, Sukhdev, Vohra, Kapur, Sinha and Verma as participants.
5. The HSRA's turn to open mass work: the Punjab Naujawan Bharat Sabha founded 1926 as an open wing, and Bhagat Singh's secular rules for it. In-repo support: Spectrum 2020 PDF p 385 (printed 354) and p 386 (printed 355). This is the corpus's best evidence for the "from individual action to organised mass-linked action" argument the charter asks the chapter to teach.
6. Saunders, December 1928, and the Assembly bomb, April 1929: corpus-supported (Spectrum 2020 PDF p 381 printed 350 for Saunders; PDF p 387 printed 356 lists both events as HRA/HSRA activity). CAUTION for the drafter: the Spectrum sentence at printed p 350 says "Bhagat Singh, Azad and Rajguru shot dead Saunders", while the standard narrative (and the repo's own H21 draft) has Singh and Rajguru firing and Azad covering the escape and shooting Head Constable Chanan Singh. This is an intra-corpus conflict about who fired; H21 should not print Azad as one of the shooters on Spectrum's wording alone.
7. Bhavra as Azad's birthplace: the strong, universally repeated regional claim (birth on 23 July 1906 at Bhavra), and the village's official census name now carries him ("Chandra Shekhar Azad Nagar (Bhavra)", Alirajpur district, carved from Jhabua district in 2003). But NO searchable file in this repository mentions Bhavra: the literal term returns zero hits in every text-layer file probed, and "Alirajpur" and "Jhabua" likewise return zero. The Bhavra claim is therefore established by extra-repository convention (district gazetteers, state commemoration, standard biographies), not by the current repo corpus. Teaching confidence: MED-HIGH as received wisdom with an honest locator gap. The locator that would settle it at HIGH: the Alirajpur or Jhabua District Gazetteer (MP District Gazetteers series) and the state government freedom-fighter commemoration volumes. Note two secondary contested details the draft must not harden: the birth date has competing printed variants in popular biographies (23 July 1906 is the commemorative standard), and several tellings place his childhood in Alipura, Jhabua, after the family moved, so "born Bhavra, raised elsewhere" is the careful formulation.
8. Allahabad as the scene of his death on 27 February 1931: the date is the universally printed martyrdom date, but the corpus is silent: "Alfred Park" returns zero hits in all seven searchable files, "27 February 1931" variants return zero hits, "Nott" returns zero hits, and every "alfred" hit in the corpus refers to other men (Alfred Lyall, Alfred Milner, Alfred Webb, Alfred Knopf). H21 can teach "died in a police encounter at Alfred Park, Allahabad, on 27 February 1931" as the consensus core (MED-HIGH), but every detail beyond date and place currently rests on sources outside this repository (A1.2).
9. The Allahabad period generally, including the late-1926 reorganisation meeting at Nine Knights, Allahabad, through which Azad rebuilt the HRA after the Kakori arrests: standard in revolutionary-movement histories (Sanyal's account in Bandi Jeevan and later memoirs is the usual spine), but "Nine Knights" returns zero hits in all searchable in-repo files. Status: LEAD-UNVERIFIED for the in-repo corpus; teachable with external sourcing at MEDIUM confidence. The sources that would settle it: UP State Archives, Lucknow (CID and police files on HRA reconstruction, 1926 to 1928); the Lahore Conspiracy Case record, which recites HSRA organisational history; and archival-citing biographies or the HSRA memoir corpus (Shyam Sundar Agrawal's edited memoir collection, translated by Savita and Shampa Shah). Until one is opened, print the Allahabad reorganisation with no page claim.

### A1.2 The death at Alfred Park, 27 February 1931: the competing accounts, stated as accounts

The repository corpus contains none of these details (all zero hits, recorded in Part B), so what follows is the historiographic map the chapter must navigate, each reading attributed to its source type. H21's job, per the charter coverage item 8 and the learner question "why does Madhya Pradesh appear in this story, and exactly how, without inflating it", is to teach the death with the map visible, not to pick the most dramatic column.

Reading 1, the police and contemporary-press reading: Azad was at a secret meeting in Alfred Park when police surrounded him; a gunfight followed; he was shot and died the same day. The baseline facts come from UP police and district records and from press coverage of 28 February to 2 March 1931. What these records do not fix: who fired the final wound.

Reading 2, the last-bullet martyrdom reading: true to his resolve never to be taken alive, Azad fired his last remaining bullet into himself after turning his revolver on the police cordon. This is the form carried in comrade memoirs (HSRA associates' reminiscences recorded from the 1950s onward), in the standard biographical literature, in state commemoration, and in the repo's own current H21 draft ("fired his final remaining bullet into his own right temple"). Evidence type: retrospective memoir plus unbroken commemorative consensus, not a contemporaneous forensic record. Confidence: HIGH that this is the accepted and teachable reading; LOW-MEDIUM that the temple detail or the popular fifteen-round arithmetic ("fourteen for the enemy, one for myself") is literally documented.

Reading 3, the commemorative accretion cluster: that the raid was led in person by Superintendent J.R.H. Nott-Bower and that Azad wounded him; that Azad killed exactly three (other tellings: four) policemen including a British officer; that the gunfight lasted about thirty minutes; that a named police informer (commonly "Yaduvir", in other tellings a hotel employee) betrayed the meeting time and then, in some versions, was himself killed by revolutionaries months later. These circulate in popular biographies and in the repo draft. The names, numbers and durations differ from telling to telling; none appears in the in-repo corpus; the superintendent's personal presence is not fixed by the sparse official record. Status: LEAD-UNVERIFIED item by item. The single source class that would settle the cluster: the UP State Archives, Lucknow police and CID file on the Alfred Park affair, plus the inquest or post-mortem entry, the contemporary press report of 28 February 1931, and any police reward or inquiry record bearing on the informer.

What H21 should print, in one honest formulation: Azad died at Alfred Park, Allahabad, on 27 February 1931 in a confrontation with police after years underground; the lone gunfight and his refusal to be captured are the consensus core; the informer's identity, the casualty counts, the superintendent's presence and the last-bullet detail vary between the police account and the memoir tradition, and the chapter should say so in one sentence rather than silently choosing.

### A1.3 Central Provinces and United Provinces links, stated precisely

- Geography discipline the chapter must keep: Bhavra (Alirajpur) was NOT in the Central Provinces. The Jhabua-Alirajpur tracts were feudatory states under the Central India Agency, while Azad's revolutionary operational geography was the United Provinces and Punjab belt: Kanpur (founding), Lucknow and Kakori (action), Allahabad (rebuilding, Nine Knights adda, and death). "Central Provinces connection" as a phrase therefore overstates the case and should not appear as a heading; "Central India agency birth, United Provinces career" is the defensible formula. The existing repo draft sentence "He maintained secret contacts across Bhopal, Gwalior, and Jabalpur" is exactly the inflation the charter bans: LEAD-UNVERIFIED, no corpus support, no named archival basis; cut unless a CID file supports it.
- The Bundelkhand hideout cluster: the popular account that Azad lived undercover as "Pandit Harishankar Brahmachari" (or "Vidyarthi") in forest huts by the Satar river ravines near Orchha (Tikamgarh), training recruits in shooting and bomb-making, is standard in MP local memory, school texts and tourism interpretation, and appears in the repo draft. Its documentary basis is weak and late: regional commemorative literature rather than police or trial records, and the corpus returns zero hits for Orchha, Satar, Tikamgarh and Harishankar in the revolutionary sense. Status: LEAD-UNVERIFIED as history, HIGH as memory. The locators that would settle it: the Sagar and Indore range CID records in UP State Archives (pre-1956 Bundelkhand police records), the Tikamgarh District Gazetteer, or an archival-citing biography. Failing that, teach it, if at all, explicitly labelled as regional commemorative tradition, and put that teaching in H26, not H21.

## A2. Other Central India revolutionary links: named basis or LEAD-UNVERIFIED

Per the brief: no invented district, date or name. Each row states what exists, and what source class would settle it.

1. Punjab Mail / Khandwa train action of 24 July 1931 (loot of government cash in the mail van at Khandwa station, Central Provinces and Berar; the repo's H26 draft names Veer Yashwant Singh of Damoh, Devnarayan Tiwari and Dalpat Rao). Named basis inside this repository: history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html asserts the case and the three names, but that is an in-repo draft assertion with no page-level citation, not a canonical source. Named basis in the searchable PDF corpus: NONE: "Khandwa" zero hits, "Punjab Mail" zero hits in all text-layer files. External locator that would settle it: State Archives Bhopal, Central Provinces and Berar Criminal Branch and police proceedings series for 1931 to 1932, the trial record, the Khandwa and Damoh District Gazetteers, and the MP state freedom-struggle compilations. Status for H21: the best-attested revolutionary action on MP soil in the interwar years, but the detailed narrative and the biographies belong to H26. H21 may carry at most one aftermath cross-reference sentence, and only once the archival basis is opened; until then the chapter must not state it as fact, because its only in-repo basis is another draft.
2. HRA or HSRA cells in the Central Provinces proper (a CP unit, named local cadre, oath circles in Nagpur, Jabalpur or Amraoti): beyond the Khandwa action there is no named, dated cell in the standard searchable literature, and the corpus shows zero revolutionary-content hits for these districts. Status: LEAD-UNVERIFIED. Settling sources: Central Provinces Intelligence Branch annual reports and the Government of India Fortnightly Reports (British Library, IOR series L/PJ, police and criminal intelligence), which itemise revolutionary cases by province; a cell not visible there should not be printed.
3. Nagpur thread (claim: arms or funds moved through Nagpur on the Bombay-Calcutta main line): the corpus mentions "Nagpur" 22 times in each Spectrum edition, but a page-level read shows agrarian settlement, provincial organisation, Congress and 1853-era contexts, not revolutionary logistics. Status: LEAD-UNVERIFIED. Settling sources: the same CP Intelligence Branch series and the Nagpur District Gazetteer. Honest baseline: the documented revolutionary arms routes run through Karachi, Bombay and the Bengal ports, not central India, and the absence itself is a citable finding once the intelligence reports confirm it.
4. Jabalpur thread: the corpus's Jabalpur hits are 1857-era and 1939 (Tripuri session) contexts, zero revolutionary-organisation content for 1897 to 1934. Status: LEAD-UNVERIFIED for any H21-era Jabalpur revolutionary link. Settling sources: CP Intelligence Branch files and the Jabalpur District Gazetteer; what those will more likely substantiate is Congress and socialist politics, which belong to H23 and H26.
5. Arms or funding trail inside MP (depots, treasure, sympathiser subscriptions) in 1897 to 1934: no documented trail in corpus or standard literature beyond the disposal of the Khandwa proceeds. Status: LEAD-UNVERIFIED; do not print one. Settling sources: Khandwa case file series in State Archives Bhopal; HSRA finance is documented in the Lahore Conspiracy Case appendix material, which is UP/Punjab, not MP.
6. Maulana Azad false-positive warning for every future search: in this corpus the token "Azad" is overwhelmingly Maulana Abul Kalam Azad (Khilafat, Congress presidentship, 1857 commentary) or "Azad Hind" (Bose's provisional-government sphere, H23 territory). Full-name "Chandra Shekhar Azad" search yields only 2 pages in each Spectrum edition (Ahir PDF 414 and 415; 2020 PDF 380 and 381), 1 page each in Dube, Short Notes and the Slides, and zero in Udaan, whose nine bare "Azad" hits are all Maulana Azad or Azad Hind. Any agent counting bare "Azad" hits as Chandrashekhar Azad evidence will silently corrupt the ledger. This also means the 18-term survey row "Azad: 25+" for the Spectrum editions must be read as a token count, not a person count.

## A3. Boundary discipline: per-item ownership for H21 versus H26 versus cross-reference only

| MP-related item | H21 teaches | H21 cross-references only | Leave entirely to H26 |
|---|---|---|---|
| Kanpur 1924 HRA founding | YES (organisation, H21 core) | | |
| Kakori 1925 and the trials | YES (organisation, H21 core) | | |
| Nine Knights Allahabad reorganisation, late 1926 | YES, once externally sourced (organisation) | | |
| Kotla 1928 HSRA renaming | YES (organisation) | | |
| Azad birth at Bhavra | ONE anchor line, MED-HIGH, gazetteer flag | | Full biography to H26 |
| Alfred Park death, 27 February 1931 | YES: date, place, encounter core, one sentence on the competing accounts | | Detailed commemorative biography to H26 |
| Informer, Nott-Bower, casualty counts, last-bullet details | Only inside a visible "accounts differ" frame; never as bare fact | | |
| Orchha and Satar hideout, Pandit Harishankar alias | NO (LEAD-UNVERIFIED; if taught at all, only as regional memory) | | YES, as labelled memory |
| Bhopal, Gwalior, Jabalpur "contact network" | NO (cut: inflation) | | |
| Khandwa / Punjab Mail case, 24 July 1931 | NO (not the national organisations' spine) | One aftermath sentence at most, after archival sourcing | YES: case and biographies (Yashwant Singh, Devnarayan Tiwari, Dalpat Rao) |
| CP cells, Nagpur and Jabalpur revolutionary threads | NO (LEAD-UNVERIFIED) | | Nothing to hand over until sourced |
| "Maulana Azad" appearances in Khilafat-era corpus hits | NO: different person | H20 owns Khilafat; one disambiguation note in the ledger | |

---

# PART B: SEARCHABLE-SOURCE SURVEY FOR H21 IN THIS REPOSITORY

Scope probed: the 14 most relevant tracked files under `history/resource/modern/`, namely the four books named in the brief (Spectrum Ahir, Spectrum 2020, NCERT Class 12 Part 3, Ishita Banerjee Dube) plus every other modern-history PDF in the same tracked directory that could plausibly carry Ghadar or revolutionary handout content (the SupM handout series files 8, 9, 10 covering 1905 to 1918, 1918 to 1927 and 1927 to 1935, the Newspapers and Journals handout 12, two more Spectrum compilations, Udaan, Vision 2021, B.L. Grover, and the lecture-slides deck). No separately titled "Ghadar handout" or "revolutionary handout" file exists in the tracked tree; the closest named items are handouts 8, 9, 10 and 12, and all four are image-only (see B-Table 1), so the repository currently has ZERO searchable handout coverage of the revolutionary movements. That is itself the headline finding for the drafting lane.

The 18 required terms were searched case-insensitively as literals: Ghadar, Komagata Maru, Anushilan, Jugantar, Abhinav Bharat, Savarkar, Dhingra, Kakori, Hindustan Republican, HSRA, Naujawan, Bhagat Singh, Chittagong, Surya Sen, Azad, Bhavra, Alfred Park, Defence of India Act. A second control pass (B-Table 4) added the variants and the MP-specific control terms found to matter: "Ghadr" (Spectrum's house spelling, which is why the required term "Ghadar" alone under-counts), "Yugantar" (Spectrum's spelling of Jugantar), the full name "Chandra Shekhar Azad", "Nine Knights", "27 February 1931", "Nott", "Khandwa", "Punjab Mail", "Orchha", "Satar", "Tikamgarh", "Harishankar", "Alirajpur", "Jhabua", and "Azad Park".

Three standing interpretation rules for every number below:
1. A search miss is a file-specific finding. It records that the term does not appear in that file's machine-readable layer. It is not evidence that the book lacks the content (the image-only files prove the point: the SupM handouts certainly contain revolutionary matter, but nothing is searchable until OCR).
2. Token counts are not person counts. "Azad" conflates Chandrashekhar Azad, Maulana Abul Kalam Azad and Azad Hind; "Chittagong" in the Spectrum editions includes the 1757 cession of the district to the Company, which is what several of the earliest hits are; "Naujawan" in Ahir/2020 includes Bhagat Singh's own essay titles.
3. Printed page numbers in the quote table are the page furniture read by the script and are labelled "as seen"; the hand-calibrated offsets in section 0 should be re-verified page by page before any claim goes into the ledger. Never transfer a printed page between the Ahir edition (805 PDF pages), the 2020 edition (879 PDF pages) and any other printing, including the external F-drive Spectrum copy reported by Agent E1 (287 PDF pages, yet another pagination).

## B-Table 1 and the file inventory

### B-Table 1: File inventory

All files were read from git objects on `origin/main` at the tracked paths below because this branch has a sparse-checkout exclusion for `**/resource/**`; no repository file was created, moved, or modified. Extraction went to a scratch directory outside the repo.

| Tracked path | SHA-256 of extracted bytes | PDF pages | Text layer verdict |
|---|---|---:|---|
| history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf | `0ad305209e31b8e46a2d10e0842f002fafdb816c79cf334bae374a2f6dd4c58f` | 805 | SEARCHABLE, embedded text layer |
| history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf | `c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416` | 879 | SEARCHABLE, embedded text layer |
| history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf | `f78b7fa338b8f94cbed1b558ed83f0a7cb4f7369e61d62753c6178b51df1a102` | 178 | TEXT LAYER DEFECTIVE: running heads extract, body renders as unmapped glyph substitutions, keyword search unreliable, needs re-encoding or OCR |
| history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf | `e63a3cb434cf770171af27028e53d101c6c0cd365d1aa553ec07a5bbe78d3852` | 481 | SEARCHABLE, embedded text layer |
| history/resource/modern/8.ModernHistory-1905-1918supM.pdf | `abdac08189314a1650f1c0027013ab6416d13487097059126c6c8b51dd132797` | 14 | IMAGE-ONLY (0 text pages), OCR required |
| history/resource/modern/9.ModernHistory-1918-27supM.pdf | `14034783e437da35e121278d58b8de81f59bcd320a38937954f7de80c05fc11e` | 9 | IMAGE-ONLY (0 text pages), OCR required |
| history/resource/modern/10.ModernHistory-1927-35supM.pdf | `84c543dbc2c96c6fd1bcf621fe8d929be6666858df787ec13a000ae179c3cfa6` | 29 | IMAGE-ONLY (0 text pages), OCR required |
| history/resource/modern/12.NewspapersandJournals.pdf | `5bf5cdc7c1d843695e81e8fed8760aea4df4e49077e2c419f65be6097e967637` | 2 | IMAGE-ONLY (0 text pages), OCR required |
| history/resource/modern/Spectrum_Short_Notes.pdf | `a0be2b5aa4735aa902eb504355d76f792bdf367437de1da340f2457294e99e5f` | 83 | SEARCHABLE, embedded text layer |
| history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf | `65bfed8d911c5f8b8fdf852b6f0117c6dc14587cacb4fe6ab5ef41dee0cd269c` | 156 | SEARCHABLE, embedded text layer |
| history/resource/modern/Udaan_Modern_History_2021.pdf | `fce9671c552b02d2a99aecbbdbf3790158ee5bf09dfb02726eff74fcdcf38714` | 104 | SEARCHABLE, embedded text layer |
| history/resource/modern/Vision_2021_Modern_History.pdf | `8bd8538cda6014bcf42699759fa434cbe46aa263ce0bf22577b5dde29b9b762a` | n/a | ENCRYPTED: File has not been decrypted (owner password), unreadable by pypdf, no terms probed |
| history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf | `5c2388ca32fc240ec6540e558b809bc6a232061a8ec4f216f5c14fde61a850c6` | 616 | IMAGE-ONLY IN SUBSTANCE: only a repeated Telegram watermark line extracts per page, no book text, OCR required |
| history/resource/modern/1.MODERNHISTORYSlides (1).pdf | `887c81b946ca96665aabde9d2f2f642717af14ebd2f31e7bcf759acc81ba48cb` | 215 | SEARCHABLE, embedded text layer (slides, 16 blank-image pages of 215) |

## B-Table 2 and B-Table 3 (counts, then shortest-sentence quotations with locators)

### B-Table 2: Term hit counts in the seven searchable files (case-insensitive, first 25 pages per term)

|---|---|---|---|---|---|---|---|
| Term | Spectrum Ahir (805p) | Spectrum 2020 (879p) | Ishita Dube (481p) | Spectrum Short Notes (83p) | Spectrum Revision Notes (156p) | Udaan (104p) | Slides (215p) |
| Ghadar | 1 | 1 | 2 | 2 | 1 | 2 | 2 |
| Komagata Maru | 2 | 2 | 2 | 3 | 1 | 0 | 0 |
| Anushilan | 8 | 8 | 4 | 2 | 3 | 5 | 1 |
| Jugantar | 2 | 1 | 1 | 0 | 0 | 1 | 0 |
| Abhinav Bharat | 2 | 2 | 0 | 1 | 1 | 0 | 1 |
| Savarkar | 8 | 9 | 5 | 2 | 3 | 4 | 1 |
| Dhingra | 3 | 2 | 0 | 1 | 1 | 1 | 0 |
| Kakori | 3 | 4 | 1 | 1 | 1 | 2 | 0 |
| Hindustan Republican | 2 | 2 | 1 | 2 | 2 | 0 | 1 |
| HSRA | 5 | 3 | 3 | 1 | 1 | 0 | 0 |
| Naujawan | 6 | 6 | 0 | 2 | 1 | 0 | 0 |
| Bhagat Singh | 14 | 14 | 4 | 2 | 5 | 0 | 2 |
| Chittagong | 10 | 9 | 8 | 3 | 4 | 3 | 1 |
| Surya Sen | 6 | 6 | 1 | 2 | 4 | 0 | 1 |
| Azad | 25+ | 25+ | 15 | 4 | 7 | 9 | 4 |
| Bhavra | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Alfred Park | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Defence of India Act | 3 | 4 | 1 | 0 | 2 | 0 | 0 |

### B-Table 3: Representative shortest-sentence hits with locators

PDF page is the physical page of the extracted PDF object. Printed page is the page number visible in the running text or head of that page where present. Never transfer a printed page number between editions.

#### Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf

| Term | PDF page | Printed page (as seen) | Shortest sentence containing term |
|---|---:|---|---|
| Ghadar | 42 | 11 | Indian nationalists and revolutionaries living abroad published newspapers and journals: Indian Sociologist (London, Shyamji Krishnavarma), Bande Matram (Paris, Madam Cama), Talwar (Berlin, Virendranath Chattopadhyay), a |
| Komagata Maru | 349 | 323 | Their plans were encouraged by two events in 1914:the Komagata Maru incident and the outbreak of the First World War. |
| Komagata Maru | 353 | 327 | Attempt to bring about an armed revolt in India on February 21, 1915 amidst favourable conditions created by the outbreak of First World War and the Komagata Maru incident (September 1914). |
| Anushilan | 342 | 316 | The first revolutionary groups were organised in 1902 in Midnapore (under Jnanendranath Basu) and in Calcutta (the Anushilan Samiti founded by Promotha Mitter, and including Jatindranath t.me/Ebooks_Encyclopedia27. t.me/ |
| Anushilan | 343 | 317 | In April 1906, an inner circle within Anushilan (Barindra Kumar Ghosh, Bhupendranath Dutta) started the weekly Yugantar and conducted a few abortive ‘actions’. |
| Anushilan | 344 | 318 | In 1908, Barrah dacoity was organised by Dacca Anushilan under Pulin Das to raise funds for revolutionary activities. |
| Jugantar | 344 | 318 | The western Anushilan Samiti found a good leader in Jatindranath Mukherjee or Bagha Jatin and emerged as the Jugantar (or Yugantar). |
| Jugantar | 345 | 319 | The Jugantar party raised funds through a series of dacoities which came to be known as taxicab dacoities and boat dacoities, so as to work out the Indo-German conspiracy. |
| Abhinav Bharat | 346 | 320 | Jackson, the Collector of Nasik, who was also a well-known indologist, was killed by Anant Lakshman Kanhere, a member of Abhinav Bharat. |
| Abhinav Bharat | 352 | 326 | 1904:Mitra Mela merged with Abhinav Bharat. |
| Savarkar | 226 | 197 | Savarkar in his book, The Indian War of Independence, 1857 . |
| Savarkar | 235 | 206 | Savarkar:“War of independence” Eric Stokes :“Elitist in character” Lawrence and Seeley :“Mere sepoy mutiny” T.R. |
| Savarkar | 346 | 320 | Among these, it was found that Savarkar (with his two brothers,) was the brain, leader, and moving spirit of the conspiracy. |
| Dhingra | 347 | 321 | Madanlal Dhingra from this circle assassinated the India office bureaucrat Curzon-Wyllie in 1909. |
| Dhingra | 348 | 322 | Madanlal Dhingra God has not conferred upon the foreigners the grant inscribed on a copper plate of the kingdom of Hindustan... |
| Dhingra | 353 | 327 | 1909:Madan Lal Dhingra murdered Curzon-Wyllie; Madame Bhikaji Cama operated from Paris and Geneva and brought out journal Bande Mataram. |
| Kakori | 415 | 390 | Kakori proved to be a setback. |
| Kakori | 422 | 397 | 397 Kakori robbery:1925 Reorganised:1928 Saunders’ murder:1928 Bomb in Central Legislative Assembly:1929 Bid to blow up viceroy’s train:1929 Azad killed in police encounter:1931 Bhagat Singh, Rajguru, Sukhdev hanged:1931 |
| Kakori | 777 | 756 | (vi) Kakori train robbery (1925). |
| Hindustan Republican | 413 | 388 | Here, too, two strands developed: ● Hindustan Republican Association (H.R.A.):in Punjab-UP-Bihar ● Yugantar, Anushilan groups and later Chittagong Revolt Group under Surya Sen:in Bengal Revolutionary Activity During the  |
| Hindustan Republican | 414 | 389 | In Punjab-United Provinces-Bihar The revolutionary activity in this region was dominated by the Hindustan Republican Association/Army or HRA (later renamed Hindustan Socialist Republican Association or HSRA). |
| HSRA | 414 | 389 | In Punjab-United Provinces-Bihar The revolutionary activity in this region was dominated by the Hindustan Republican Association/Army or HRA (later renamed Hindustan Socialist Republican Association or HSRA). |
| HSRA | 415 | 390 | The HSRA decided to work under a collective leadership and adopted socialism as its official goal. |
| HSRA | 416 | 391 | 391 Bomb in the Central Legislative Assembly (April 1929) The HSRA leadership now decided to let the people know about its changed objectives and the need for a revolution by the masses. |
| Naujawan | 386 | 361 | For Bhagat Singh’s Bharat Naujawan Sabha, the massacre was to act as a symbol that would help overcome the apathy that came in the wake of the end of the non-cooperation movement. |
| Naujawan | 420 | 395 | That is why Bhagat Singh helped establish the Punjab Naujawan Bharat Sabha (1926) as an open wing of revolutionaries to carry out political work among the youth, peasants and workers, and it was to open branches in villa |
| Naujawan | 421 | 396 | Bhagat was fully and consciously secular:two of the six rules drafted by Bhagat for the Punjab Naujawan Bharat Sabha were that its members would have nothing to do with communal bodies and that they would propagate a gen |
| Bhagat Singh | 346 | 320 | Among those active here were Lala Lajpat Rai who brought out Punjabee (with its motto of self-help at any cost) and Ajit Singh (Bhagat Singh’s uncle) who organised the extremist Anjuman-i-Mohisban-i-Watan in Lahore with  |
| Bhagat Singh | 386 | 361 | Bhagat Singh was just 11 at the time of the Jallianwala Bagh massacre. |
| Bhagat Singh | 414 | 389 | Nearly all major leaders of revolutionary policies had been enthusiastic participants in the Non-Cooperation Movement and included Jogesh Chandra Chatterjee, Surya Sen, Bhagat Singh, Sukhdev, Chandrasekhar Azad, Shiv Ver |
| Chittagong | 127 | 97 | Important features of the treaty were as follows: (i) Mir Kasim agreed to cede to the Company the districts of Burdwan, Midnapur and Chittagong. |
| Chittagong | 130 | 100 | 100 A Brief History of Modern India After the battle, Mir Jafar, who was made Nawab in 1763 when relations between Mir Kasim and the Company became strained, agreed to hand over the districts of Midnapore, Burdwan and Ch |
| Chittagong | 413 | 388 | Here, too, two strands developed: ● Hindustan Republican Association (H.R.A.):in Punjab-UP-Bihar ● Yugantar, Anushilan groups and later Chittagong Revolt Group under Surya Sen:in Bengal Revolutionary Activity During the  |
| Surya Sen | 413 | 388 | Here, too, two strands developed: ● Hindustan Republican Association (H.R.A.):in Punjab-UP-Bihar ● Yugantar, Anushilan groups and later Chittagong Revolt Group under Surya Sen:in Bengal Revolutionary Activity During the  |
| Surya Sen | 417 | 392 | Among the new ‘Revolt Groups’, the most active and famous was the Chittagong group under Surya Sen. |
| Surya Sen | 418 | 393 | Surya Sen had Muslims such as Satar, Mir Ahmed, Fakir Ahmed Mian and Tunu Mian in his group. |
| Azad | 225 | 196 | According to Maulana Azad, “Two facts stand out clearly in the midst of the tangled story of the Rising of 1857. |
| Azad | 324 | 298 | Stand of Muslims Some of the Muslims participated: Barrister Abdul Rasul, Liaqat Hussain, Guznavi, Maulana Azad (who joined one of the revolutionary terrorist groups); but most of the upper and middle class Muslims staye |
| Azad | 350 | 324 | Apart from the Bengal revolutionaries and the Punjab Ghadrites, radical pan-Islamists:Ali brothers, Maulana Azad, Hasrat Mohani:were interned for years. |
| Bhavra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Alfred Park | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Defence of India Act | 350 | 324 | The British met the wartime threat with a formidable battery of repressive measures:the most intensive since 1857:and above all by the Defence of India Act passed in March 1915 primarily to smash the Ghadr movement. |
| Defence of India Act | 353 | 327 | Defence of India Act, 1915 passed primarily to deal with the Ghadrites. t.me/Ebooks_Encyclopedia27. t.me/Magazines4all |
| Defence of India Act | 382 | 357 | The object of the government was to replace the repressive provisions of the wartime Defence of India Act (1915) by a permanent law. |

#### Spectrum_Modern_India_2020_Edition.pdf

| Term | PDF page | Printed page (as seen) | Shortest sentence containing term |
|---|---:|---|---|
| Ghadar | 40 | 9 | Indian nationalists and revolutionaries living abroad published newspapers and journals: Indian Sociologist (London, Shyamji Krishnavarma), Bande Matram (Paris, Madam Cama), Talwar (Berlin, Virendranath Chattopadhyay), a |
| Komagata Maru | 320 | 289 | Their plans were encouraged by two events in 1914:the Komagata Maru incident and the outbreak of the First World War. |
| Komagata Maru | 324 | 293 | Attempt to bring about an armed revolt in India on February 21, 1915 amidst favourable conditions created by the outbreak of First World War and the Komagata Maru incident (September 1914). |
| Anushilan | 314 | 283 | The first revolutionary groups were organised in 1902 in Midnapore (under Jnanendranath Basu) and in Calcutta (the Anushilan Samiti founded by Promotha Mitter, and including Jatindranath Banerjee, Barindra Kumar Ghosh an |
| Anushilan | 315 | 284 | 284 ✫✫✫✫✫ A Brief History of Modern India In April 1906, an inner circle within Anushilan (Barindra Kumar Ghosh, Bhupendranath Dutta) started the weekly Yugantar and conducted a few abortive ‘actions’. |
| Anushilan | 316 | 285 | In 1908, Barrah dacoity was organised by Dacca Anushilan under Pulin Das to raise funds for revolutionary activities. |
| Jugantar | 316 | 285 | The western Anushilan Samiti found a good leader in Jatindranath Mukherjee or Bagha Jatin and emerged as the Jugantar (or Yugantar). |
| Abhinav Bharat | 317 | 286 | Jackson, the Collector of Nasik, who was also a well-known indologist, was killed by Anant Lakshman Kanhere, a member of Abhinav Bharat. |
| Abhinav Bharat | 323 | 292 | 1904:Mitra Mela merged with Abhinav Bharat. |
| Savarkar | 211 | 180 | Savarkar in his book, The Indian War of Independence, 1857 . |
| Savarkar | 218 | 187 | Savarkar:“War of independence” Eric Stokes :“Elitist in character” Lawrence and Seeley :“Mere sepoy mutiny” T.R. |
| Savarkar | 317 | 286 | Savarkar and his brother organised Mitra Mela , a secret society, in 1899 which merged with Abhinav Bharat (after Mazzinni’s ‘Young Italy’) in 1904. |
| Dhingra | 319 | 288 | Madanlal Dhingra from this circle assassinated the India office bureaucrat Curzon-Wyllie in 1909. |
| Dhingra | 324 | 293 | First Phase of Revolutionary Activities (1907-1917) ✫✫✫✫✫ 293 1909:Madan Lal Dhingra murdered Curzon-Wyllie; Madame Bhikaji Cama operated from Paris and Geneva and brought out journal Bande Mataram . |
| Kakori | 380 | 349 | The men held up the 8-Down train at Kakori, an |
| Kakori | 381 | 350 | Kakori proved to be a setback. |
| Kakori | 387 | 356 | Revolutionary terrorism with a tilt towards socialism ●●●●● Activities of HRA/HSRA Established:1924 Kakori robbery:1925 Reorganised:1928 Saunders’ murder:1928 Bomb in Central Legislative Assembly:1929 Bid to blow up vice |
| Hindustan Republican | 379 | 348 | Here, too, two strands developed: ● Hindustan Republican Association (H.R.A.):in Punjab-UP-Bihar ● Yugantar, Anushilan groups and later Chittagong Revolt Group under Surya Sen:in Bengal Revolutionary Activity During the  |
| Hindustan Republican | 380 | 349 | In Punjab-United Provinces-Bihar The revolutionary activity in this region was dominated by the Hindustan Republican Association/Army or HRA (later renamed Hindustan Socialist Republican Association or HSRA). |
| HSRA | 380 | 349 | In Punjab-United Provinces-Bihar The revolutionary activity in this region was dominated by the Hindustan Republican Association/Army or HRA (later renamed Hindustan Socialist Republican Association or HSRA). |
| HSRA | 381 | 350 | The HSRA decided to work under a collective leadership and adopted socialism as its official goal. |
| HSRA | 387 | 356 | Revolutionary terrorism with a tilt towards socialism ●●●●● Activities of HRA/HSRA Established:1924 Kakori robbery:1925 Reorganised:1928 Saunders’ murder:1928 Bomb in Central Legislative Assembly:1929 Bid to blow up vice |
| Naujawan | 354 | 323 | For Bhagat Singh’s Bharat Naujawan Sabha, the massacre was to act as a symbol that would help overcome the apathy that came in the wake of the end of the non-cooperation movement. |
| Naujawan | 385 | 354 | That is why Bhagat Singh helped establish the Punjab Naujawan Bharat Sabha (1926) as an open wing of revolutionaries to carry out political work among the youth, peasants and workers, and it was to open branches in villa |
| Naujawan | 386 | 355 | Bhagat was fully and consciously secular:two of the six rules drafted by Bhagat for the Punjab Naujawan Bharat Sabha were that its members would have nothing to do with communal bodies and that they would propagate a gen |
| Bhagat Singh | 318 | 287 | Among those active here were Lala Lajpat Rai who brought out Punjabee (with its motto of self-help at any cost) and Ajit Singh (Bhagat Singh’s uncle) who organised the extremist Anjuman-i-Mohisban-i-Watan in Lahore with  |
| Bhagat Singh | 354 | 323 | Bhagat Singh was just 11 at the time of the Jallianwala Bagh massacre. |
| Bhagat Singh | 380 | 349 | Nearly all major leaders of revolutionary policies had been enthusiastic participants in the Non-Cooperation Movement and included Jogesh Chandra Chatterjee, Surya Sen, Bhagat Singh, Sukhdev, Chandrasekhar Azad, Shiv Ver |
| Chittagong | 121 | 90 | Important features of the treaty were as follows: (i) Mir Kasim agreed to cede to the Company the districts of Burdwan, Midnapur and Chittagong. |
| Chittagong | 123 | 92 | 92 ✫✫✫✫✫ A Brief History of Modern India Midnapore, Burdwan and Chittagong to the English for the maintenance of their army. |
| Chittagong | 379 | 348 | Here, too, two strands developed: ● Hindustan Republican Association (H.R.A.):in Punjab-UP-Bihar ● Yugantar, Anushilan groups and later Chittagong Revolt Group under Surya Sen:in Bengal Revolutionary Activity During the  |
| Surya Sen | 379 | 348 | Here, too, two strands developed: ● Hindustan Republican Association (H.R.A.):in Punjab-UP-Bihar ● Yugantar, Anushilan groups and later Chittagong Revolt Group under Surya Sen:in Bengal Revolutionary Activity During the  |
| Surya Sen | 383 | 352 | Among the new ‘Revolt Groups’, the most active and famous was the Chittagong group under Surya Sen. |
| Surya Sen | 384 | 353 | Surya Sen had Muslims such as Satar, Mir Ahmed, Fakir Ahmed Mian and Tunu Mian in his group. |
| Azad | 210 | 179 | According to Maulana Azad, “Two facts stand out clearly in the midst of the tangled story of the Rising of 1857. |
| Azad | 299 | 268 | Stand of Muslims Some of the Muslims participated: Barrister Abdul Rasul, Liaqat Hussain, Guznavi, Maulana Azad (who joined one of the revolutionary terrorist groups); but most of the upper and middle class Muslims staye |
| Azad | 321 | 290 | Apart from the Bengal revolutionaries and the Punjab Ghadrites, radical pan-Islamists:Ali brothers, Maulana Azad, Hasrat Mohani:were interned for years. |
| Bhavra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Alfred Park | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Defence of India Act | 321 | 290 | The British met the wartime threat with a formidable battery of repressive measures:the most intensive since 1857:and above all by the Defence of India Act passed in March 1915 primarily to smash the Ghadr movement. |
| Defence of India Act | 324 | 293 | Defence of India Act, 1915 passed primarily to deal with the Ghadrites. |
| Defence of India Act | 352 | 321 | Emergence of Gandhi ✫✫✫✫✫ 321 provisions of the wartime Defence of India Act (1915) by a permanent law. |

#### Ishita_Banerjee_Dube_History_of_Modern_India.pdf

| Term | PDF page | Printed page (as seen) | Shortest sentence containing term |
|---|---:|---|---|
| Ghadar | 289 | 273 | The young revolutionaries in Bengal and the Ghadars in North America, on the other hand, tried to exploit the situation of war by forming alliances with the enemies of the British, the Germans in particular. |
| Ghadar | 297 | 281 | In Punjab, where there was a significant mobilization of the middle and lower middle-class urban groups and artisans, on account of pronounced anti-British sentiment produced by forced recruitment in the army, war exacti |
| Komagata Maru | 270 | 254 | An India Office official was murdered in London in 1909, and members of the Punjabi Ghadr Party, on board the ship under siege Komagata Maru, clashed with the army near Calcutta in 1914 (Bandyopadhyay 2004: 261). |
| Komagata Maru | 289 | 273 | Such efforts were thwarted by police infiltration and lack of mass support; the Ghadars’ more spectacular attempt to return to India and launch a struggle for liberation, ended in a clash between British Indian police an |
| Anushilan | 247 | 231 | The Dacca Anushilan Samiti, on the other hand, focused on secret physical and moral training of cadres through idioms steeped in Hinduism and paid little attention to mass contact. |
| Anushilan | 260 | 244 | In late 1906, members of the Anushilan Samiti made an abortive attempt to kill the unpopular Lieutenant Governor of East Bengal. |
| Anushilan | 335 | 319 | Member of the undivided Anushilan Samiti (Chapter 6), Roy had played an important role in the so-called Indo-German conspiracy for the import of German arms in 1914- 15. |
| Jugantar | 260 | 244 | Their newspapers:Jugantar (End of the Era), published from April 1906 by members of the inner circle of the Anushilan Samiti, and the evening daily Sandhya, of Brahmobandhav Upadhyay, as well as the Bande Mataram:began t |
| Abhinav Bharat | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Savarkar | 141 | 125 | A little after the time Savarkar called it the war of Indian independence, Jawaharlal Nehru displayed qualms about the ‘feudal character’ of the Revolt, highlighting once again the disparity in visions. |
| Savarkar | 148 | 132 | 2008. ‘History as Revenge and Retaliation: Rereading Savarkar’s The War of Independence of 1857’. |
| Savarkar | 324 | 308 | In his book Hindutva, written in Andaman Jail in 1917, Savarkar expounded the idea of a Hindu rashtra, state/nation (Pandey 1992: 234; Savarkar 1949). |
| Dhingra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Kakori | 340 | 324 | It was founded by Chandra Sekhar Azad, a well-known revolutionary from UP and a member of the Hindustan Republican Army who had successfully evaded imprisonment and conviction in the Kakori Conspiracy Case in 1925, and t |
| Hindustan Republican | 340 | 324 | They met in the Ferozshah Kotla ground in Delhi in December 1928, and decided to reorganize the Hindustan Republican Army as the HSRA. |
| HSRA | 340 | 324 | The Hindustan Socialist Republican Army (HSRA), on the other hand, showed a strong commitment to socialist and Communist ideas. |
| HSRA | 341 | 325 | The colonial state clamped down heavily on HSRA and arrested or killed most of its members. |
| HSRA | 345 | 329 | He even passed a resolution condemning HSRA’s attack on Irwin’s train near Delhi. |
| Naujawan | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Bhagat Singh | 340 | 324 | In this, the ‘bride of freedom’ visits the tomb of Bhagat Singh and laments its deplorable condition, |
| Bhagat Singh | 341 | 325 | Bhagat Singh may have displaced Gandhi only temporarily, but the ideals he stood for indicated alternative routes to and visions of independence that these men strove for. |
| Bhagat Singh | 354 | 338 | But Irwin did not accept any of Gandhi’s important demands including the withdrawal of special ordinances, reparations for those whose lands had been confiscated and the revocation of the death sentence for Bhagat Singh, |
| Chittagong | 63 | 47 | Mir Kasim was forced to cede three rich districts:Burdwan, Midnapore and Chittagong:to the Company in return for the reward. |
| Chittagong | 66 | 50 | Company servants, as zamindars, first of the 24 Parganas and later of Burdwan, Midnapore and Chittagong, tried both direct administration and farming out of revenue without much success. |
| Chittagong | 238 | 222 | In 1892, some officials in the foreign department had suggested that the entire Chittagong division (Chittagong, Chittagong Hill T racts, Noakhali and Tipperah) should be transferred to Assam along with Lushai Hills. |
| Surya Sen | 340 | 324 | One such group, the Chittagong Indian Republican Army, founded by Surya Sen, ‘Masterda’, planned concerted actions with different factions to ‘create havoc for the British government in the 1930s’ (Roy 1970 cited in Band |
| Azad | 8 | not visible | A History of Modern indiA viii The Call to ‘Quit India’ Netaji and Azad Hind Fauj Negotiation and Confrontation: The Rough Road to Freedom Final Moves: Elections and Cabinet Mission Partitioned Freedom 11. |
| Azad | 213 | 197 | 1912 Abul Kalam Azad’s nationalist Al Hilal (Urdu) established in Calcutta, gains 26,000 circulation before 1915 closure. |
| Azad | 301 | 285 | With the release of the Ali brothers and Abul Kalam Azad in December 1919, the movement entered its second and more radical phase. |
| Bhavra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Alfred Park | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Defence of India Act | 419 | 403 | Bose was arrested under the ‘Defence of India Act’ in July 1940 before he could launch the campaign. |

#### Spectrum_Short_Notes.pdf

| Term | PDF page | Printed page (as seen) | Shortest sentence containing term |
|---|---:|---|---|
| Ghadar | 38 | 2 | WWW.IASABHIYAN.COM 2 RAJESH NAYAK CONTENTS  Moderates Vs Extremists  National Movement 1905-1918  Swadeshi and Boycott Movement  Anti-Partition Campaign Under Moderates (1903-1905)  Announcement (July 1905)  Congre |
| Ghadar | 44 | 8 | WWW.IASABHIYAN.COM 8 RAJESH NAYAK • Berlin • Veerendranath Chattopadhay started Madan’s Talvar Response • Moderates supported the War as matter of Duty • Extremists too supported hoping the British would repay India’s lo |
| Komagata Maru | 38 | 2 | WWW.IASABHIYAN.COM 2 RAJESH NAYAK CONTENTS  Moderates Vs Extremists  National Movement 1905-1918  Swadeshi and Boycott Movement  Anti-Partition Campaign Under Moderates (1903-1905)  Announcement (July 1905)  Congre |
| Komagata Maru | 44 | 8 | Founded by Lala Hardyal and Sohan Singh Bakhna • Consisted of Ex-Soldiers and Peasants from Punjab who had migrated to USA and Canada in Search for better Employment Opportunities Main Agenda: • Publish Revolutionary Mat |
| Komagata Maru | 48 | 12 | Komagata Maru Incident  The importance of this event lies in the fact that it created an explosive situation in the Punjab.  Komagata Maru was the name of a ship which was carrying 370 passengers, mainly Sikh and Punja |
| Anushilan | 22 | 15 | WWW.IASABHIYAN.COM 15 RAJESH NAYAK  1923-1st May Day was celebrated in Madras Hindustan Republican Association  Hindustan Socialist Republic an Association (HSRA) was a revolutionary organisation, also known as Hindust |
| Anushilan | 43 | 7 | WWW.IASABHIYAN.COM 7 RAJESH NAYAK • Midnapore Society - Sarla Ghosal (Edited Bharati magazine) • Anushilan Samithi - Promotha Mitter • Yugantar - Barindra Kumar Ghosh and Bhupendranath Dutta • Made an attempt to assassin |
| Jugantar | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Abhinav Bharat | 43 | 7 | Rand and one Lt.Ayerst • Savarkar Brothers organized a Secret Society Mitra Mela which merged with Abhinav Bharat ( inspired by Mazzini's Young Italy) • Punjab • Lala Lajpat Rai ( Punjabee) • Ajit Singh (Anjuman-i-Mohisb |
| Savarkar | 43 | 7 | Rand and one Lt.Ayerst • Savarkar Brothers organized a Secret Society Mitra Mela which merged with Abhinav Bharat ( inspired by Mazzini's Young Italy) • Punjab • Lala Lajpat Rai ( Punjabee) • Ajit Singh (Anjuman-i-Mohisb |
| Savarkar | 66 | 5 | WWW.IASABHIYAN.COM 5 RAJESH NAYAK ◦ Educated Indians ◦ No Central Leadership ◦ Soldiers were poorly Equipped ◦ Exceptional Leadership of British Officers Hindu-Muslim Unity Factor  Bahadur Shah Zafar Proclaimed as Emper |
| Dhingra | 43 | 7 | Rand and one Lt.Ayerst • Savarkar Brothers organized a Secret Society Mitra Mela which merged with Abhinav Bharat ( inspired by Mazzini's Young Italy) • Punjab • Lala Lajpat Rai ( Punjabee) • Ajit Singh (Anjuman-i-Mohisb |
| Kakori | 22 | 15 | WWW.IASABHIYAN.COM 15 RAJESH NAYAK  1923-1st May Day was celebrated in Madras Hindustan Republican Association  Hindustan Socialist Republic an Association (HSRA) was a revolutionary organisation, also known as Hindust |
| Hindustan Republican | 9 | 2 | WWW.IASABHIYAN.COM 2 RAJESH NAYAK NATIONAL MOVEMENT 1919-1939 CONTENTS  POLICY OF CARROT AND STICK  MONTAGU-CHELMSFORD REFORM AND GOVERNMENT OF INDIA ACT, 1919  THE ROWLATT ACT  PHASE OF PASSIVE RESISTANCE OR SATYAGR |
| Hindustan Republican | 22 | 15 | WWW.IASABHIYAN.COM 15 RAJESH NAYAK  1923-1st May Day was celebrated in Madras Hindustan Republican Association  Hindustan Socialist Republic an Association (HSRA) was a revolutionary organisation, also known as Hindust |
| HSRA | 22 | 15 | WWW.IASABHIYAN.COM 15 RAJESH NAYAK  1923-1st May Day was celebrated in Madras Hindustan Republican Association  Hindustan Socialist Republic an Association (HSRA) was a revolutionary organisation, also known as Hindust |
| Naujawan | 5 | 5 | Punjab  Punjab Naujawan Bharat Sabha, the Kirti Kisan Party, the Congress and the Akalis.  A new direction to the movement was given by the Punjab Kisan Committee in 1937. |
| Naujawan | 23 | 16 | GROWTH OF COMMUNALISM Characteristic Features of Indian Communalism Communalism is basically an ideology which evolved through three broad stages in India:  Bhagat Singh helped establish the Punjab Naujawan Bharat Sabha |
| Bhagat Singh | 22 | 15 | WWW.IASABHIYAN.COM 15 RAJESH NAYAK  1923-1st May Day was celebrated in Madras Hindustan Republican Association  Hindustan Socialist Republic an Association (HSRA) was a revolutionary organisation, also known as Hindust |
| Bhagat Singh | 23 | 16 | GROWTH OF COMMUNALISM Characteristic Features of Indian Communalism Communalism is basically an ideology which evolved through three broad stages in India:  Bhagat Singh helped establish the Punjab Naujawan Bharat Sabha |
| Chittagong | 9 | 2 | WWW.IASABHIYAN.COM 2 RAJESH NAYAK NATIONAL MOVEMENT 1919-1939 CONTENTS  POLICY OF CARROT AND STICK  MONTAGU-CHELMSFORD REFORM AND GOVERNMENT OF INDIA ACT, 1919  THE ROWLATT ACT  PHASE OF PASSIVE RESISTANCE OR SATYAGR |
| Chittagong | 22 | 15 | WWW.IASABHIYAN.COM 15 RAJESH NAYAK  1923-1st May Day was celebrated in Madras Hindustan Republican Association  Hindustan Socialist Republic an Association (HSRA) was a revolutionary organisation, also known as Hindust |
| Chittagong | 23 | 16 | WWW.IASABHIYAN.COM 16 RAJESH NAYAK Chittagong group  Among the new "Revolt Groups", the most active and famous was the Chittagong group under Surya Sen.  Chittagong Armoury Raid (April 1930) Surya Sen had participated  |
| Surya Sen | 22 | 15 | WWW.IASABHIYAN.COM 15 RAJESH NAYAK  1923-1st May Day was celebrated in Madras Hindustan Republican Association  Hindustan Socialist Republic an Association (HSRA) was a revolutionary organisation, also known as Hindust |
| Surya Sen | 23 | 16 | WWW.IASABHIYAN.COM 16 RAJESH NAYAK Chittagong group  Among the new "Revolt Groups", the most active and famous was the Chittagong group under Surya Sen.  Chittagong Armoury Raid (April 1930) Surya Sen had participated  |
| Azad | 4 | 4 | Mappila Revolt  Muslim tenants inhabiting the surging where most of the landlords were Hindus.  Particularly encouraged by the demand or the local Congress body for a government legislation regulating tenant- landlord  |
| Azad | 20 | 13 | Annie Besant Calcutta 1918 Hassan Imam (special session) - 1918 Pandit Madan Mohan Malviya Delhi 1919 Motilal Nehru Amritsar 1920 Lala Lajpat Rai (suspended) C.Vijayraghavachariar (annual) Calcutta Nagpur 1921 C.R Das (i |
| Azad | 21 | 14 | M Sen Gupta(session was banned) Calcutta 1934 Dr Rajendra Prasad(continued again for 1935) Bombay 1936 Jawaharlal Nehru Lucknow 1937 Jawaharlal Nehru Faizpur 1938 S.C Bose Haripur 1939 S.C Bose(re-elected for 1939) Tripu |
| Bhavra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Alfred Park | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Defence of India Act | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |

#### Spectrum_Revision_Notes_Ch1_to_Ch38.pdf

| Term | PDF page | Printed page (as seen) | Shortest sentence containing term |
|---|---:|---|---|
| Ghadar | 3 | 3 | Varma. o The Tribune and Akhbar-i-Am in Punjab, o Indu Prakash, Dnyan Prakash, Kal and Gujarati in Bombay, o Som Prakash Banganivasi and Sadharani in Bengal o Indian nationalists and revolutionaries living abroad publish |
| Komagata Maru | 67 | 67 | Finally in 1913, the Ghadr was established. • Their plans were encouraged by two events in 1914 :the Komagata Maru incident and the outbreak of the First World War. • Komagata Maru Incident and the Ghadr Komagata Maru wa |
| Anushilan | 66 | 66 | In 1908, Barrah dacoity was organised by Dacca Anushilan under Pulin Das to raise funds for revolutionary activities. x. |
| Anushilan | 83 | 83 | Revolutionary Activity with a Turn towards Socialism-This line was adopted by those dissatisfied with the nationalist strategy of the political struggle with its emphasis on nonviolence.Two strands developed: a) Hindusta |
| Anushilan | 84 | 84 | Sengupta (Anushilan group joined forces with him) and the other led by Subhash Bose (Yugantar group backed him). |
| Jugantar | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Abhinav Bharat | 67 | 67 | Savarkar and his brother organised Mitra Mela, a secret society, in 1899 which merged with Abhinav Bharat (after Mazzinni’s ‘Young Italy’) in 1904. |
| Savarkar | 42 | 42 | Savarkar in his book, The Indian War of Independence, 1857. |
| Savarkar | 67 | 67 | Savarkar and his brother organised Mitra Mela, a secret society, in 1899 which merged with Abhinav Bharat (after Mazzinni’s ‘Young Italy’) in 1904. |
| Savarkar | 110 | 110 | Hindu leaders led by Vir Savarkar condemned the CR Plan. |
| Dhingra | 67 | 67 | Madanlal Dhingra from this circle assassinated the India office bureaucrat Curzon-Wyllie in 1909. |
| Kakori | 84 | 84 | The HRA was founded in October 1924 in Kanpur b) Kakori Robbery (August 1925) -The most important action of the HRA was the Kakori robbery. men held up the 8-Down train at Kakori, an obscure village near Lucknow, and loo |
| Hindustan Republican | 83 | 83 | Revolutionary Activity with a Turn towards Socialism-This line was adopted by those dissatisfied with the nationalist strategy of the political struggle with its emphasis on nonviolence.Two strands developed: a) Hindusta |
| Hindustan Republican | 84 | 84 | In Punjab-United Provinces-Bihar a) revolutionary activity in this region was dominated by the Hindustan Republican Association/Army or HRA (later renamed Hindustan Socialist Republican Association or HSRA). |
| HSRA | 84 | 84 | In Punjab-United Provinces-Bihar a) revolutionary activity in this region was dominated by the Hindustan Republican Association/Army or HRA (later renamed Hindustan Socialist Republican Association or HSRA). |
| Naujawan | 85 | 85 | In other words, revolution could only be “by the masses, for the masses”. c) That is why Bhagat Singh helped establish the Punjab Naujawan Bharat Sabha (1926) as an open wing of revolutionaries to carry out political wor |
| Bhagat Singh | 67 | 67 | Lala Lajpat Rai who brought out Punjabee (with its motto of self-help at any cost) and Ajit Singh (Bhagat Singh’s uncle) who organised the extremist Anjuman-i-Mohisban-i-Watan in Lahore with its journal, Bharat Mata. ✓ R |
| Bhagat Singh | 84 | 84 | Bhagat Singh, Sukhdev and Rajguru were hanged on March 23, 1931. |
| Bhagat Singh | 85 | 85 | Its objective was to be national liberation b) Bhagat Singh said in the court, “Revolution does not necessarily involve sanguin ary strife, nor is there a place in it for personal vendetta. |
| Chittagong | 18 | 18 | Mir Kasim agreed to cede to the Company the districts of Burdwan, Midnapur and Chittagong. ii. |
| Chittagong | 83 | 83 | Revolutionary Activity with a Turn towards Socialism-This line was adopted by those dissatisfied with the nationalist strategy of the political struggle with its emphasis on nonviolence.Two strands developed: a) Hindusta |
| Chittagong | 84 | 84 | The raid was conducted in April 1930 and involved 65 activists under the banner of Indian Republican Army :Chittagong Branch . |
| Surya Sen | 83 | 83 | Revolutionary Activity with a Turn towards Socialism-This line was adopted by those dissatisfied with the nationalist strategy of the political struggle with its emphasis on nonviolence.Two strands developed: a) Hindusta |
| Surya Sen | 84 | 84 | Surya Sen was arrested in February 1933 and hanged in January 1934 c) Aspects of the New Phase of Revolutionary Movement in Bengal -Some noteworthy aspects were as follows. ✓ There was a large -scale participation of you |
| Surya Sen | 85 | 85 | Surya Sen had Muslims such as Satar, Mir Ahmed, Fakir Ahmed Mian and Tunu Mian in his group. ✓ There were some drawbacks too: ❖ The movement retained some conservative elements. ❖ It failed to evolve broader socio-econom |
| Azad | 41 | 41 | According to Maulana Azad, “Two facts stand out clearly in the midst of the tangled story of the Rising of 1857. |
| Azad | 71 | 71 | Maulana Azad’s Al Hilal and Mohammad Ali’s Comrade faced suppression while the leaders such as Ali brothers, Maulana Azad and Hasrat Mohani faced internment. |
| Azad | 84 | 84 | Azad died in a police encounter in a park in Allahabad in February 1931. |
| Bhavra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Alfred Park | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Defence of India Act | 67 | 67 | The authorities took immediate action, aided by the Defence of India Rules, 1915. • British met the wartime threat with a formidable battery of repressive measures: the most intensive since 1857:and above all by the Defe |
| Defence of India Act | 75 | 75 | The object of the government was to replace the repressive provisions of the wartime Defence of India Act (1915) by a permanent law. |

#### Udaan_Modern_History_2021.pdf

| Term | PDF page | Printed page (as seen) | Shortest sentence containing term |
|---|---:|---|---|
| Ghadar | 19 | 15 | The Sabha owed its origin to the Kirti Kisan movement started by Bhai santokh Singh and Ghadar leader. |
| Ghadar | 87 | 83 | Verma • Paridasak (Weekly) Bipin Chandra Pal • Yugantar 1906, Bengal Barindra Kumar Ghosh and Bhupendranath Dutta • Sandhya 1906, Bengal Brhamanabandab Upadhay • Indian Sociologist London Shyamji Krishna Verma • Bande Ma |
| Komagata Maru | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Anushilan | 41 | 37 | Dacca Anushilan under Pulin Das Barrah dacoity to raise funds for revolutionary activities. |
| Anushilan | 42 | 38 | Basant Kumar biswas, Amir Chand and Avadh Behari Staged a bomb attack on Viceroy Hardinge in a procession through Chandni Chowk, Delhi, all were convicted but Rashbehari Bose, known as the person behind the plan, escaped |
| Anushilan | 58 | 54 | Anushilan Samitis • It operated from local gyms and body building institutions of Bengal • It made several attempts to assassinate British officials and even the viceroy in 1912. |
| Jugantar | 42 | 38 | Basant Kumar biswas, Amir Chand and Avadh Behari Staged a bomb attack on Viceroy Hardinge in a procession through Chandni Chowk, Delhi, all were convicted but Rashbehari Bose, known as the person behind the plan, escaped |
| Abhinav Bharat | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Savarkar | 23 | 19 | Savarkar argues that it was the “first war of Indian independence.” • Tara Chand described it as “War of Nation’s Independence” • R.C. |
| Savarkar | 41 | 37 | 1899 Savarkar and his brother, Maharashtra Organised Mitra Mela, a secret society which merged with Abhinav Bharat (after Mazzini's ‘ Young Italy’ ) in1904.Soon Nasik, Poona and Bombay emerged as centre of bomb manufactu |
| Savarkar | 42 | 38 | Shyamji Krishnavarma • Started India House (a home rule league society) in 1905 in London, a scholarship scheme for Indian students and jour nal ‘ The Indian Sociologist’. • Revolutionaries such as Savarkar and Hardayal  |
| Dhingra | 42 | 38 | Madanlal Dhingra • Assassinated India office bureaucrat Curzon- Wylie in 1909 Madame Bhikaji Cama • A Parsi lady, operated from Paris, brought out ‘Bande Mataram’ (operated by Ajit Singh) Virendranath Chattopadhyaya • Op |
| Kakori | 59 | 55 | CHANGES INTRODUCED BY THE CONGRESS MINISTRIES STUDENT NOTES: PROVINCE CHANGES United Provinces • Release of Prisoners involved in Kakori and other conspiracies. • U. |
| Kakori | 103 | 99 | “UDAAN” - Quick and Comprehensive Revision Series MODERN HISTORY video.onlyias.in /mains.onlyias.in info@onlyias.com /+91-7007931912 Lord Reading 1921-1926 • Chauri Chaura incident (February 5, 1922) and the subseque nt  |
| Hindustan Republican | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| HSRA | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Naujawan | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Bhagat Singh | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Chittagong | 58 | 54 | Chittagong Revolt group • Under Master Suryasen in Bengal, it raided and looted an armoury. • He was trying to supply arms and ammo to the revolutionaries. • They destroyed telephone and telegram lines and blew rail trac |
| Chittagong | 95 | 91 | Sengupta in Chittagong and Subhash Bose in Calcutta played a major role in uniting the Hindus and Muslims. |
| Chittagong | 97 | 93 | Surya Sen • Surya sen’s chittagong revolt group carried out a raid on two armouries and declared the establishment of a provisional government. • He issued a manifesto in the name of Indian republican army and called on  |
| Surya Sen | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Azad | 34 | 30 | 1940 Ramgarh Abul Kalam Azad • Decision to launch Civil Disobedience Movement 1946 Meerut J B Kriplani • Last session before independence ERA OF MODERATES (1885-1905) AND APPROACH • Moderates were staunch believers in li |
| Azad | 45 | 41 | Reasons of Muslim League pact with Congress • Britain’s refusal to help Turkey during World War I. • Annulment of Bengal’s partition in 1911. • Rise of younger members in the League - Maulana Azad (his work ‘Al Hilal’),  |
| Azad | 48 | 44 | Turkey was dismembered and the Khalifa removed from power. • Khilafat Committee was formed in 1919 under the leadership of Shaukat Ali and Muhammad Ali, Maulana Azad, Ajmal Khan and Hasrat Mohani. |
| Bhavra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Alfred Park | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Defence of India Act | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |

#### 1.MODERNHISTORYSlides (1).pdf

| Term | PDF page | Printed page (as seen) | Shortest sentence containing term |
|---|---:|---|---|
| Ghadar | 164 | 28 | The Nationalists and the First World War(1914-1919) Home Rule League •Lokamanya Tilak •Pune •28 April 1916 •Newspaper: Maratha , Kesari •स्वराज मेरा जन्मसिद्ध अधिकार है, और मैं इिे लेकर रह ूँगा ! •Annie Besant •Adiyar •1 |
| Ghadar | 165 | not visible | The Nationalists and the First World War(1914-1919) This period also witnessed the growth of the revolutionary movement •Establishment of Ghadar Party in 1913 inUSA and Canada •Members : Punjabi Sikh peasants and ex-sold |
| Komagata Maru | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Anushilan | 160 | not visible | •Growth of Revolutionary Nationalism No positive lead to people resulted in revolutionary terrorism 1897, Chaekar brothers assassinated two unpopular officials in Poona 1904, Abhinav Bharat , secret society by VD Sava |
| Jugantar | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Abhinav Bharat | 160 | not visible | •Growth of Revolutionary Nationalism No positive lead to people resulted in revolutionary terrorism 1897, Chaekar brothers assassinated two unpopular officials in Poona 1904, Abhinav Bharat , secret society by VD Sava |
| Savarkar | 160 | not visible | •Growth of Revolutionary Nationalism No positive lead to people resulted in revolutionary terrorism 1897, Chaekar brothers assassinated two unpopular officials in Poona 1904, Abhinav Bharat , secret society by VD Sava |
| Dhingra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Kakori | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Hindustan Republican | 187 | not visible | Revolutionary Activities: In Punjab ,United Provinces and Bihar •Hindustan Republican Association/Army, 1924 in Kanpur •Founders : Ramprasad Bismil , Jogesh Chandra Chatterjee, Sachin Sanyal •Aim : To organise Armed revo |
| HSRA | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Naujawan | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Bhagat Singh | 187 | not visible | Revolutionary Activities: In Punjab ,United Provinces and Bihar •Hindustan Republican Association/Army, 1924 in Kanpur •Founders : Ramprasad Bismil , Jogesh Chandra Chatterjee, Sachin Sanyal •Aim : To organise Armed revo |
| Bhagat Singh | 188 | 23 | Bomb in Central Legislative Assembly, April 1929 •Decided to let people know about its changed objectives Actions against Revolutionaries •Their defence organised by congress leader •Jatin Das, achieved martyrdom due to  |
| Chittagong | 189 | not visible | Revolutionary Activities: Bengal •Chittagong Armoury Raid, April 1930 •Surya Sen, a teacher and secretary of Chittagong District Congress committee •Planed to seize 2 armouries and supply arms to revolutionaries  raid c |
| Surya Sen | 189 | not visible | Revolutionary Activities: Bengal •Chittagong Armoury Raid, April 1930 •Surya Sen, a teacher and secretary of Chittagong District Congress committee •Planed to seize 2 armouries and supply arms to revolutionaries  raid c |
| Azad | 156 | not visible | Home-centred women of the urban middle class joined processions and picketing Participation of Muslims like Mulana Abdul Kalam Azad, Liaquat Hussain etc. |
| Azad | 187 | not visible | Revolutionary Activities: In Punjab ,United Provinces and Bihar •Hindustan Republican Association/Army, 1924 in Kanpur •Founders : Ramprasad Bismil , Jogesh Chandra Chatterjee, Sachin Sanyal •Aim : To organise Armed revo |
| Azad | 188 | 23 | Bomb in Central Legislative Assembly, April 1929 •Decided to let people know about its changed objectives Actions against Revolutionaries •Their defence organised by congress leader •Jatin Das, achieved martyrdom due to  |
| Bhavra | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Alfred Park | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |
| Defence of India Act | NOT_FOUND | NOT_FOUND | (file-specific finding; see B-Note on misses) |

## B-Table 4 control-term pass

| Control term | Result |
|---|---|
| Ghadr (primary spelling in Spectrum) | SpectrumAhir: PDF p 347, 348, 349, 350, 353, 354, 355, 803 [8 pages]; Spectrum2020: PDF p 318, 319, 320, 321, 324, 325, 326, 877 [8 pages]; Dube: PDF p 262, 270 [2 pages]; RevNotes: PDF p 67, 69 [2 pages]; Udaan: PDF p 42, 43, 87 [3 pages] |
| Yugantar (variant of Jugantar) | SpectrumAhir: PDF p 343, 344, 345, 352, 413, 417, 758, 803 [8 pages]; Spectrum2020: PDF p 315, 316, 317, 323, 379, 382, 836, 877 [8 pages]; Dube: PDF p 336, 340 [2 pages]; ShortNotes: PDF p 22, 43 [2 pages]; RevNotes: PDF p 66, 83, 84 [3 pages]; Udaan: PDF p 41, 42, 58, 87, 94 [5 pages]; Slides: PDF p 160 [1 pages] |
| Nine Knights (Allahabad 1926 reorganisation) | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Feroz / Firuz Shah Kotla | SpectrumAhir: PDF p 157, 350, 415 [3 pages]; Spectrum2020: PDF p 148, 321, 381, 696 [4 pages]; Dube: PDF p 135, 340 [2 pages]; ShortNotes: PDF p 22 [1 pages]; RevNotes: PDF p 24, 67, 84 [3 pages]; Slides: PDF p 106, 145 [2 pages] |
| 27 February 1931 (Azad death date) | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Chandra Shekhar Azad full name | SpectrumAhir: PDF p 415 [1 pages]; Spectrum2020: PDF p 381 [1 pages]; Slides: PDF p 187 [1 pages] |
| Alfred Park | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Nott-Bower | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Azad Park (renamed ground) | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Khandwa | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Punjab Mail | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Orchha / Satar / Tikamgarh | SpectrumAhir: PDF p 146, 164, 175, 204, 265, 412, 418, 528, 529, 540 (+more) [14 pages]; Spectrum2020: PDF p 138, 156, 165, 189, 191, 245, 246, 379, 384, 481 (+more) [15 pages]; Dube: PDF p 31, 32, 33, 34, 133, 415, 450 [7 pages]; ShortNotes: PDF p 2, 76 [2 pages]; RevNotes: PDF p 22, 27, 37, 83, 85, 108 [6 pages]; Udaan: PDF p 15, 17, 63, 64, 99, 101 [6 pages]; Slides: PDF p 40 [1 pages] |
| Harishankar (Azad alias) | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Alirajpur or Jhabua | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Bhavra | NOT_FOUND in all seven searchable files (file-specific finding: absence from these seven text layers, not absence from the literature) |
| Provisional Government of India (1915 Kabul mission) | SpectrumAhir: PDF p 526 [1 pages]; Spectrum2020: PDF p 479 [1 pages]; RevNotes: PDF p 108 [1 pages] |
| Chapekar | SpectrumAhir: PDF p 346, 352, 653, 776 [4 pages]; Spectrum2020: PDF p 317, 323, 592, 851 [4 pages]; Dube: PDF p 257, 258 [2 pages]; ShortNotes: PDF p 43 [1 pages]; RevNotes: PDF p 66 [1 pages]; Udaan: PDF p 41, 74, 102 [3 pages] |
| Alipore (bomb case) | SpectrumAhir: PDF p 343, 352, 793 [3 pages]; Spectrum2020: PDF p 315, 323, 867 [3 pages]; ShortNotes: PDF p 43 [1 pages]; RevNotes: PDF p 66 [1 pages]; Udaan: PDF p 41 [1 pages] |
| Barrah dacoity | SpectrumAhir: PDF p 344, 759 [2 pages]; Spectrum2020: PDF p 316, 837 [2 pages]; ShortNotes: PDF p 43 [1 pages]; RevNotes: PDF p 66 [1 pages]; Udaan: PDF p 41, 94 [2 pages] |
| Muzaffarpur (Khudiram Bose case) | SpectrumAhir: PDF p 332, 343, 352, 793 [4 pages]; Spectrum2020: PDF p 306, 315, 323, 867 [4 pages]; Dube: PDF p 260 [1 pages]; RevNotes: PDF p 64 [1 pages]; Udaan: PDF p 41 [1 pages] |
| Bagha Jatin | SpectrumAhir: PDF p 344, 345, 347 [3 pages]; Spectrum2020: PDF p 316, 317, 318 [3 pages]; RevNotes: PDF p 66 [1 pages]; Udaan: PDF p 42 [1 pages] |

## B-Notes: headline results for the drafting and blueprint lanes

1. The two terms that H21's MP identity depends on, "Bhavra" and "Alfred Park", are NOT_FOUND in every searchable file, and the four handout PDFs that would most likely have carried MP-specific colour are image-only. Therefore no claim in the H21 MP section can currently be sourced from this repository's own text layers; the section must be built on the external canonical sources named in Part A, or it must carry explicit confidence labels. This is the single most important sentence in this dossier.
2. The corpus does, however, strongly source the national spine the charter asks H21 to teach: the 1902 to 1908 Bengali organisation (Anushilan, Yugantar/Jugantar, Bagha Jatin), the Maharashtra strand (Chapekar, Mitra Mela to Abhinav Bharat, Nasik), London and Paris (Indian Sociologist, Dhingra, Madame Cama), Ghadar and 1915 (Ghadr pages in both Spectrum editions clustered at the First Phase section; Ahir PDF 347 to 355), the Defence of India Act explicitly tied to smashing the Ghadr movement (2020 PDF 321, printed 290), Kakori and the four hangings (Ahir printed 390; 2020 printed 350), the Kotla 1928 HSRA programme (same two pages), the Naujawan Bharat Sabha as the open mass wing (2020 printed 354 to 355), and Chittagong under Surya Sen (2020 printed 348 and 352 to 353; Dube printed 324, which also gives the pitched battle at Jalalabad Hill on 22 April and the Writers' Building reprisal narrative).
3. The intra-corpus conflicts the ledger must handle: (a) Saunders shooting detail (Spectrum's sentence includes Azad among the three who "shot dead Saunders" versus the cover-fire standard); (b) HRA founding month and place (Short Notes "October 1924 in Kanpur" versus other ledger rows elsewhere citing 1924 generally); (c) two separate Spectrum editions with different printed pagination for identical sentences, already calibrated in section 0.
4. Image-only files, no page-level citation possible until OCR: `8.ModernHistory-1905-1918supM.pdf`, `9.ModernHistory-1918-27supM.pdf`, `10.ModernHistory-1927-35supM.pdf`, `12.NewspapersandJournals.pdf` (true scans, zero text pages), and `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (scan; the only extractable text is a repeated Telegram watermark line, so it behaves as image-only). Two further files cannot support page-level citation as they stand: `NCERT_Class_12_History_Part3_Modern.pdf` (the embedded text layer is defective: running heads decode but the body is unmapped custom-font glyph substitution; keyword search on it is meaningless, and it is in any case the Themes volume covering colonial cities and constitution-making, not the revolutionary narrative) and `Vision_2021_Modern_History.pdf` (encrypted with an owner password; pypdf reports "File has not been decrypted"; needs the password or a re-upload before anyone can claim a page from it).
5. Reproducibility: the scan inputs are identified by SHA-256 in B-Table 1; the extraction command form is given in section 0. Any auditor can re-derive B-Tables 1 to 4 exactly. Scratch artifacts stayed outside the repository.

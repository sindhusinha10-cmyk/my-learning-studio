# 02. Resource and OCR gap analysis

## 1. Branch shelf identity

The three branches share almost the same `polity/resource/` tree.
Planner has 47 files in that folder.
Fee has 46 files.
Auditor has 46 files.
Planner alone adds `SHELF.md`.
Planner also has a newer resource `README.md` blob.
All PDF blobs match across the branches.
The corpus difference is separate.
Planner alone has `polity/corpus/ocr-basu.txt`.
The 27 Laxmikanth corpus texts otherwise match.
The exemption file also matches.

| Branch | Resource files | Corpus files | Distinctive resource position |
|---|---:|---:|---|
| Planner `arena/edcf8c4f-mp` | 47 | 29 | Has `SHELF.md`, newer resource README and completed Basu 248 OCR. |
| Fee `arena/fee670f7-mp` | 46 | 28 | Has production tools and BY HAND tools. It lacks planner OCR and font assets. |
| Auditor `arena/861081c9-mp` | 46 | 28 | Has audit packets. It should not become a second production shelf. |

A planner asset must not be cited as present on fee.
Transfer needs a fixed commit and a named file list.
That rule matters for Basu OCR and Kalam fonts.

## 2. Measured shelf size

The audit opened all 40 PDF paths.
Those paths resolve to 30 unique byte level volumes.
Ten paths are exact byte duplicates.
The unique volumes contain 10,382 PDF pages.
Their embedded text layers extract 3,592,415 words by a simple split.
The unique PDF bytes total about 752 MiB.
All paths together total about 880 MiB.
Exact duplicates account for about 128 MiB.
The shelf also has two DOCX note files.
It has one Laxmikanth index and two Mains 365 extracts.

Topic coverage was scored with chapter terms.
A score only proves that topic words occur.
It does not prove depth, accuracy or authority.
The matrix in File 03 records the score and the audit use.
No coaching score can convert a finder into an authority.

## 3. The critical identity failure

### RS-01, P0. The Pandey file is not Pandey

The file is `JN Pandey - constitution (JN Pandey) (Z-Library).pdf`.
Its cover page names the Constitution of India in Hindi.
Its title page dates the text to 9 November 2015.
Its publisher is the Legislative Department, Rajbhasha Wing.
Its preface records amendments through the 100th Amendment.
Its body prints the constitutional text in Hindi.
It contains inserted free book advertisement pages.
It is not a J. N. Pandey commentary.

Planner `SHELF.md` calls the file Pandey.
That statement must be corrected.
Any research block citing Pandey from this file is unsafe.
The correction needs a repository wide citation search.
The search must cover research, prompts, work and audit files.
A block that used the Hindi constitutional text may survive.
Its source must then be renamed to the 2015 Hindi Constitution.
A block that needs Pandey doctrine needs a real Pandey source.

### Safe use of the 550 page file

The file remains useful for Hindi constitutional terminology.
Its text layer uses a legacy encoding.
Latin extraction produces mojibake.
The page image is readable.
A Unicode official Hindi text should replace extraction use.
The 2015 date makes it stale for later amendments.
It predates the 2019 Jammu and Kashmir changes.
It predates the 106th Amendment of 2023.
It must never decide a current provision alone.

## 4. Canonical authority audit

The standing source rule names a narrow authority set.
It includes CAD and the Constitution.
It includes Ambedkar and Granville Austin.
It includes Basu, Pandey and Laxmikanth.
It includes official UPSC and MPPSC archives.
Other resources may find a topic or a date.
They may not become the authority for a served sentence.

| Required authority | Shelf position | Audit verdict |
|---|---|---|
| Constitution, English, current | No clearly identified current official English PDF sits on the shelf. | Acquire and version the Legislative Department text. |
| Constitution, Hindi, current | The misnamed 550 page file is the 2015 Hindi text. | Use only for dated terminology. Acquire a current Unicode text. |
| Constituent Assembly Debates | No CAD volume set is present as a shelf authority. | Acquire official volumes or a stable official digital corpus. |
| Granville Austin | No Austin volume is present on the shelf. | Acquire the two principal works or remove unsupported Austin claims. |
| Ambedkar writings | No BAWS or speech volume is present on the shelf. | Acquire the relevant official volumes. |
| Basu | Two image only copies are present. The fuller copy is the 20th edition reprint of 2011. | Useful for older doctrine only. It cannot settle later law. |
| J. N. Pandey | The named file is not Pandey. | Authority absent until a lawful copy is acquired. |
| Laxmikanth | Three scans represent the 8th edition with 2026 copyright. | Spine present. Choose one canonical scan and page mapping. |
| Official UPSC archive | Research records use questions, but no complete local archive is proved. | R-36 remains open. |
| Official MPPSC archive | A register exists, but the full paper and key archive remains incomplete. | R-36 remains open. |
| Supreme Court judgments | A coaching judgments compilation is present. Official judgment PDFs are not a shelf corpus. | Use the compilation only as a case finder. Open every relied judgment. |
| Gazette and India Code | No versioned local statute corpus is proved. | Build a statute manifest with Act number, assent and commencement. |

The shelf is wide, but its authority spine is narrow.
That distinction explains the conditional verdict.
Topic discovery is strong.
Primary source completeness is not yet strong.

## 5. Duplication and intellectual duplication

### 5.1 Exact byte duplicates

Ten PDF paths are byte duplicates.
One handwritten volume appears under a second name.
The `vision/` subfolder contains eight duplicate paths.
One top level Vision Part 1 alias repeats the same bytes again.
Part 1 therefore has three duplicate aliases.
Part 3 has two duplicate aliases.
No audit finding requires immediate deletion.
Deletion belongs to a separate publisher approved shelf round.
The manifest should first name one canonical path per hash.
All citations should use the canonical path and hash.

### 5.2 Same work, different scan

Three Laxmikanth files represent the same 8th edition.
Their page counts are 1,186, 1,198 and 1,646.
Different scans create different page offsets.
A citation by PDF page is therefore unstable.
Citations should use printed chapter and printed page.
The corpus should declare which scan it follows.
Other scans may remain as backup evidence.
They should not be counted as three authorities.

### 5.3 Same author, different edition

The 513 page Basu file is the 20th edition reprint of 2011.
The 248 page Basu OCR references amendments through 2006 in places.
Its front matter identity remains weaker than the 513 copy.
Both are old for modern doctrine.
Both remain useful for authorial reasoning before their dates.
Neither can settle the law after 2011.
A newer lawful Basu edition would be a better acquisition.
Full OCR of an old edition should not outrank that acquisition.

## 6. Text layer and OCR position

Five unique volumes have under 100 extracted characters per page.
They are effectively image only.
The two Basu copies form two of those volumes.
The 98 page Vision volume forms the third.
Two Hindi handwritten note sets form the last two.

| Volume | Pages | Extraction position | Required action |
|---|---:|---|---|
| Basu, 248 page copy | 248 | Planner OCR has 248 page markers and 686,575 characters. | Transfer by fixed commit if fee needs it. Use as a finder only. |
| Basu, 513 page copy | 513 | Audit OCR has pages 1 to 20 and 36,503 characters. | Full OCR is optional. A newer edition has higher value. |
| Vision polity and governance, 2021 | 98 | Audit OCR has 98 page markers and 277,248 characters. | Transfer the OCR text to the planner corpus route. Use as a current affairs finder. |
| Complete handwritten notes | 96 | Hindi handwriting gives no reliable English OCR. | Refuse as authority. Manual transcription only if a unique need appears. |
| Raj Holkar notes | 64 | Hindi handwriting gives no reliable English OCR. | Refuse as authority. Do not call it Laxmikanth. |

### 6.1 What OCR proved

The Vision 98 volume is not a static textbook.
It is a stitched 2021 current affairs compilation.
Its topics include judicial overreach and FCRA.
It includes big tech, internet shutdowns and IT Rules.
It includes sedition, tribunals and the GNCTD Act.
It includes caste census, cooperatives and river disputes.
It includes citizen charters and social accountability.
Those topics expose several book gaps.
The OCR text is searchable, but spaces often collapse.
It can find a page and a topic.
It cannot support a verbatim quotation.

### 6.2 What OCR did not prove

OCR does not make a coaching volume canonical.
OCR does not correct a stale legal position.
OCR does not recover handwriting in another script reliably.
OCR does not identify a book when the file name lies.
The Pandey failure came from trusting a name and a text count.
Every authority needs a title page check.
Every current claim needs an opened primary source.

### 6.3 OCR decision for Basu 513

Do not block the book on all 513 pages.
The contents OCR already proves its chapter coverage.
Planner Basu 248 OCR supplies searchable doctrine.
The 513 copy remains valuable for page image checking.
Full OCR becomes worthwhile under two conditions.
First, no newer Basu edition is acquired.
Second, the research plan names chapters that need page finding.
A staged OCR can then run chapter ranges.
The output must stay a finder, never a quotation source.

## 7. Resource families and their proper use

### 7.1 Spine and doctrine

Laxmikanth 8th edition is the topic spine.
It now has 95 chapters in its own arrangement.
It includes new North Eastern Council and Article 21 material.
It remains a secondary textbook, not a primary source.
Basu supplies older doctrinal reasoning.
S. G. Subramanian supplies a 2019 Prelims and Mains exposition.
It can corroborate structure, but its date limits current use.
No served page should hide its dependence on one textbook.

### 7.2 Static coaching compilations

Vision 2021 parts are broad and text searchable.
They add comparative constitutions and ministries as topic leads.
They are stale for law after 2021.
Sampoorn, Disha, Udaan and Mindmap help revision design.
They show compression and table patterns.
They do not settle contested facts.
Ufaber and short notes have lower editorial value.
They should be last resort finders.

### 7.3 Mains resources

CivilsDaily Smash Mains 2026 is typed thematic material.
It lists questions and organises value addition.
It does not provide handwritten facsimile models.
It does not prove that a listed question is verbatim.
Mains 365 extracts cover only pages 6 to 33 of their source.
They omit later sections and the PYQ bank.
Their answer canvas pattern is useful for skeletons.
No model prose should be copied from either source.

### 7.4 Current affairs finders

PMF Prelims Magnum 2026 is the freshest topic map.
It covers January to December 2025 in 105 pages.
Its 323 contents entries expose many placement gaps.
Vision PT365 2022 helps the 2021 to 2022 window.
The OCR Vision 98 volume helps the 2021 issue window.
Mains 365 helps June 2024 to May 2025 themes.
All four are finders.
Every retained item needs a Gazette, court, commission or official report.
A current affairs paragraph should never cite a coaching brand on the page.

### 7.5 Question and judgment finders

Ghatna Chakra 2026 is a large solved question compilation.
It can expose question phrasing and topic frequency.
Its keys are not official keys.
It cannot authorise a PYQ label.
The judgments compilation can expose a case name.
It cannot settle bench strength, ratio or dissent.
Official papers and judgments remain mandatory.

### 7.6 Hindi and handwritten resources

The Hindi notes extraction has glyph order corruption.
It is unsafe for automated quotation.
The 2015 Hindi Constitution is more valuable.
Its extraction is also unsafe because of legacy encoding.
A current official Unicode Hindi text is the correct repair.
Handwritten note PDFs have no authority value.
They also fail the publisher model answer test.

## 8. Shelf gaps that affect chapter content

### RS-02, P1. No official question archive

R-36 remains the blocking research item for a full PYQ programme.
UPSC questions need year, paper, marks and exact wording.
MPPSC questions need the same fields.
Official keys are required for objective items.
Coaching compilations may discover a candidate row.
They cannot close the row.

### RS-03, P1. No versioned statute manifest

The book now depends on many post 2020 statutes.
It needs one manifest per statute.
Required fields are short title and Act number.
They include assent, commencement and current challenge status.
They include the Gazette or India Code locator.
They include the chapter and station home.
A rule or notification needs its own row when commencement differs.

### RS-04, P1. No versioned judgment manifest

A current case needs more than a name and year.
Required fields are bench strength and decision date.
They include majority, concurrence and dissent.
They include what was overruled, followed or referred.
They include the present status after review or reference.
They include the official PDF locator.

### RS-05, P1. Madhya Pradesh primary shelf remains thin

The book has a Madhya Pradesh station in almost every chapter.
The general shelf has very little Madhya Pradesh primary material.
MPPSC official papers remain incomplete.
State Gazette notifications are not organised as a corpus.
State commission reports are not versioned.
The research plan should build a separate Madhya Pradesh manifest.

### RS-06, P2. Provenance and copyright hygiene

Many paths carry downloader or channel names.
One file contains inserted advertising pages.
The shelf should record lawful acquisition status.
A downloader copy may be used only under the publisher policy.
No text, table or diagram should be copied from a finder.
Before commercial release, replace doubtful copies with lawful copies.
Keep hash and edition records after replacement.

### RS-07, P2. Repository weight

The resource tree is about 881 MiB on each branch.
Exact duplicates contribute about 128 MiB.
Three scans of one Laxmikanth edition add more weight.
A manifest can reduce future duplication.
The publisher should decide Git LFS or external storage.
No deletion should occur during a content round.

## 9. Required shelf manifest

Create one planner owned manifest before the next research wave.
Its proposed path is `polity/resource/MANIFEST.csv`.
The implementor should consume it by fixed commit.
The auditor should validate it, not maintain a competing copy.

Required columns:

1. `resource_id`
2. `canonical_path`
3. `sha256`
4. `actual_title`
5. `actual_author`
6. `edition_and_year`
7. `title_page_checked`
8. `authority_class`
9. `language`
10. `pages`
11. `text_status`
12. `ocr_path`
13. `duplicate_paths`
14. `lawful_copy_status`
15. `allowed_use`
16. `stale_after`
17. `replacement_needed`

The first correction must rename the Pandey row.
Its actual title is the Hindi Constitution as at 9 November 2015.
Its allowed use is Hindi terminology and dated text checking.
Its replacement need is a current Unicode Hindi Constitution.
A separate acquisition row should record real Pandey as absent.

## 10. Resource verdict by chapter use

The shelf can support every static chapter as a finder.
It cannot alone prove every current chapter.
Chapters 15, 18 and 25 need the freshest official sources.
Chapters 20 to 26 need commission and dashboard data.
Chapter 28 needs official papers more than another textbook.
No additional general polity compilation is a priority.
Primary sources and manifests are the priority.

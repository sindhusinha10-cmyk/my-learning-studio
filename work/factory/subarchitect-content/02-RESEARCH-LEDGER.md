# Research Ledger: History and Polity

Status: `PROPOSED` working ledger
Owner of this file: Sub-Architect for Content and Research
Date: 2026-11-18 (IST)
Basis: files read in this workspace at local HEAD `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d`
Reviewer: `NONE` for every row in this file. No row here is `SOURCE_VERIFIED`.

Three columns govern this ledger: what is known, what is missing, what must not be claimed. A row that does not fit one of those three is not in this ledger.

## 1. What is known

### 1.1 Governance and catalog facts observed in this session

| ID | Known fact | Evidence |
|---|---|---|
| RL-01 | History has no authorised chapter list. `INV-HIS-VOL` is `PLANNED` and `NOT_STARTED`. | `book/CHAPTER-INVENTORY-01.tsv` |
| RL-02 | Polity has 28 display rows plus an appendix row, all `IN_ADDITIONAL_DRAFT` state `IN_DRAFT` except the appendix, which is `AUDITED`. | `book/CHAPTER-INVENTORY-01.tsv` |
| RL-03 | The 1858 charter `G1-1858` is `DESIGN_CONTRACT_NOT_ACCEPTED` and its artifact status at step is `BOUNDED_DRAFT_R2_UNDER_REPAIR`. | `work/topics/history-1858/charter.yaml` |
| RL-04 | The frozen r4 pair is the highest reviewed artifact state, at `TEACHING_AND_TECHNICAL_CLOSED`, not released. | `work/factory/PILOT-GATE-REVIEW-2026-11-18.md` |
| RL-05 | Four History sources are registered with matching local hashes. Authority ceiling is `TEXTBOOK`. All four carry rights `UNRESOLVED`. | `work/topics/history-1858/evidence/source-register.yaml` |
| RL-06 | The Polity vector store is quarantined. Every row is `NO_CLAIM` and every page is `UNVERIFIED_PLACEHOLDER`. | `work/factory/KNOWLEDGE-BASE-AUDIT-2026-11-18.md` |

### 1.2 Source identity facts measured in this session

Measured with Python `hashlib` and `pypdf` 6.18.0 in this checkout.

| Source | Bytes | SHA-256 prefix | Physical pages | Text-layer class observed | Registered |
|---|---:|---|---:|---|---|
| GROVER | 15,055,185 | `5c2388ca32fc240e` | 616 | `IMAGE_BACKED` | yes |
| SPECTRUM | 4,827,155 | `0ad305209e31b8e4` | 805 | `READABLE` | yes |
| DUBE | 13,603,749 | `e63a3cb434cf7701` | 481 | `READABLE` | yes |
| NCERT | 7,657,050 | `f78b7fa338b8f94c` | 178 | `CORRUPT_MAPPING` in body, readable running heads | yes |
| `14.TheRevoltof1857.pdf` | 240,947 | `45200dfb63cd55d9` | 7 | `READABLE` | no |

All four registered hashes match the register. The page counts match the register exactly (616, 805, 481, 178).

The fifth file is `NOT_REGISTERED`. It is a seven-page summary, not a book. It is excluded from every pack in this directory.

### 1.3 Page observations made in this session

Method for every row below is `TEXT_LAYER_RUNNING_HEAD` with status `UNCONFIRMED_VISUAL`. These are discovery observations for planning. They are not page citations, and no learner copy may use them until a human records `OPENED_VISUAL` at the same pair.

| Source | Physical PDF page | Printed label observed | Page head observed |
|---|---:|---|---|
| SPECTRUM | 54 | none in text layer | unit divider `Advent of Europeans and Consolidation of British Power in India`, `UNIT II` |
| SPECTRUM | 55 | 25 | chapter head `3 Advent of the Europeans in India` |
| SPECTRUM | 84 | 54 | French recall, Dupleix |
| SPECTRUM | 91 | 61 | `Summary` for the Europeans chapter |
| SPECTRUM | 97 | 67 | `India on the Eve of British Conquest` |
| SPECTRUM | 99 | 69 | Treaty of Allahabad, farman discussion |
| SPECTRUM | 124 | 94 | Bengal revenue arrangement discussion |
| SPECTRUM | 127 | 97 | `The Battle of Plassey` significance |
| SPECTRUM | 128 | 98 | post battle settlement terms list |
| SPECTRUM | 131 | 101 | Clive arrangement with Shah Alam II |
| SPECTRUM | 158 | 128 | Sikh war settlement |
| SPECTRUM | 161 | 131 | subsidiary system description |
| SPECTRUM | 164 | 134 | `Doctrine of Lapse` |
| SPECTRUM | 165 | 135 | `Annexation of Awadh` |
| SPECTRUM | 212 | 183 | chapter head `7 The Revolt of 1857`, `Simmering Discontent` |
| SPECTRUM | 213 | 184 | `Major revolts` listing |
| SPECTRUM | 215 | 186 | political causes, annexation grievance |
| SPECTRUM | 220 | 191 | Delhi court composition |
| SPECTRUM | 222 | 193 | Nana Saheb, Kanpur |
| SPECTRUM | 224 | 195 | spread and non-spread of the revolt |
| SPECTRUM | 226 | 197 | `Nature of the Revolt` |
| SPECTRUM | 228 | 199 | peasantry and foreign domination |
| SPECTRUM | 230 | 201 | Queen's proclamation content |
| SPECTRUM | 232 | 203 | post revolt British attitude |
| SPECTRUM | 233 | 204 | remodelling of Indian government |
| SPECTRUM | 234 | 205 | `Summary` |
| DUBE | 26 | 10 | eighteenth century chapter body |
| DUBE | 43 | 27 | `The Colourful World of the Eighteenth Century` |
| DUBE | 140 | 124 | revolt reception, Kaye 1864 reference |
| DUBE | 141 | 125 | `An Inaugural Century`, rebel composition |
| DUBE | 148 | 132 | bibliography page |
| DUBE | 152 | 136 | `Creating Anew`, denial of the King's claim |
| DUBE | 153 | 137 | Council of India composition account |
| DUBE | 154 | 138 | limits of the Council's function |
| DUBE | 155 | 139 | Sayyid Ahmad reference |
| DUBE | 156 | 140 | durbar and ritual incorporation |
| DUBE | 157 | 141 | martial race classifications |
| NCERT | 30 | 284 | running head readable, body corrupt |
| NCERT | 36 | 290 | running head readable, body corrupt |
| NCERT | 39 | 293 | `Two rebels of 1857`, Shah Mal, partly readable |
| NCERT | 47 | 301 | running head readable, body corrupt |
| NCERT | 52 | 306 | running head readable, body corrupt |
| NCERT | 53 | 307 | `5. Images of the Revolt`, body corrupt |
| NCERT | 61 | 315 | further reading list readable |
| NCERT | 63 | 317 | running head readable, body corrupt |

GROVER returned no usable body text on any page. Its extraction total was 45,582 characters across 616 pages, which is roughly 74 characters per page and consistent with an overlay rather than a book body. Every GROVER page is therefore `OPENED_VISUAL` only.

### 1.4 What the 1858 pilot has already established

Known and reviewed at `TEXTBOOK` authority only:

1. The settlement transferred government from the Company to the Crown as secondary textbooks describe it.
2. A Secretary of State and a London Council of India existed, with composition qualified.
3. The Governor-General continued, with the Viceroy designation as Crown representation.
4. The Act and the Proclamation are distinct instruments with reported dates.
5. Reported Proclamation assurances exist and can be classified as assurance or mechanism.
6. Administrative continuity ran alongside the change in sovereign authority.

### 1.5 Polity Display 01 surfaces

| ID | Known fact | Evidence |
|---|---|---|
| RL-20 | Five candidate surfaces exist in `polity/book/src/`. All five are tracked in git at local HEAD. | `git ls-files polity/book/src` |
| RL-21 | None of the five carries a `<title>` element, a `<style>` block, an `@media print` rule, or an element with class `visual-twin`. | direct measurement |
| RL-22 | Two of the five carry SVG: `01b-company-rule.html` has 6, `01c-crown-and-transfer.html` has 2. The other three have none. | direct measurement |
| RL-23 | The three-file family numbers sections continuously from 1.1 to 1.42 with no collision. | heading extraction, see the identity memo |
| RL-24 | The two-file family collides: section 1.10, 1.11, and 1.12 each carry different content in its two files, and section 1.27 is absent. | heading extraction, see the identity memo |
| RL-25 | No file contains an em dash or an en dash. All five contain non-ASCII typographic apostrophes, Devanagari text, and check-mark glyphs. | direct measurement |

## 2. What is missing

### 2.1 Blocking for History

| ID | Missing | Blocks | Cannot be closed by |
|---|---|---|---|
| RM-01 | Official `Government of India Act 1858` text with provenance and observed locators. | Clause level teaching, A1, release | A textbook paraphrase, a filename search, model memory |
| RM-02 | Provenance bearing Proclamation of 1 November 1858 reproduction. | Proclamation text, A1, release | The local painting file `image repo/p06-1858-proclamation.jpg` |
| RM-03 | Section 41 financial concurrence wording. | Council financial claims, visual edge | A general advisory description of the Council |
| RM-04 | Council appointment, tenure, and vacancy rules. | Council composition as settled fact | The single secondary account already held |
| RM-05 | Rights decision for Grover, Spectrum, Dube, and NCERT. | Exact quotation, raw export, release | Local possession |
| RM-06 | Rights decision for the 1857 shelf and the wider modern shelf. | H16 and H17 quotation | Local possession |
| RM-07 | Owner ratification of any History chapter list. | H16 and H17 authorisation | The 28 module architecture document |
| RM-08 | An opened page set for H17 claims. | H17 evidence pack | This planning pack |
| RM-09 | An opened page set for H16 claims. | H16 evidence pack | This planning pack |
| RM-10 | Screen reader run and owner waiver decision at the frozen revision. | A4 completion | DOM inspection |
| RM-11 | Non-author administration of T1 to T8 and F1 to F8 dispositions. | A2 | An authored key |
| RM-12 | Registration decision for `14.TheRevoltof1857.pdf`. | Any use of that file | Its local presence |

### 2.2 Blocking for Polity

| ID | Missing | Blocks | Cannot be closed by |
|---|---|---|---|
| RM-20 | Official statute provenance for the 1773 to 1935 Acts named in Display 01. | Clause level Polity teaching | The draft HTML |
| RM-21 | Canonical file family decision for Display 01. | Any Display 01 authoring | This memo, which recommends only |
| RM-22 | Correction of the contaminated `INV-POL` audit text about 862 stories and Attestation 53 and 54. | Display 01 status reporting | Repeating the inventory text |
| RM-23 | Authorised Polity chapter count: 29, 39, or 42. | Display numbering | The Blueprint, which is unapproved |
| RM-24 | A rebuilt Polity source layer. | Any knowledge base reuse | Querying the quarantined store |
| RM-25 | Official Article 136 source with provenance. | Article 136 authoring | The remote file marked VERIFIED without a URL |
| RM-26 | CAD locators for Display 02 and Display 03 quotations. | Quotation in either display | Memory of the debates |

## 3. What must not be claimed

### 3.1 History

1. That the Company was legally dissolved in 1858.
2. That 1858 brought self government, representative control by Indians, or enforceable individual rights.
3. That the imperial title dates from 1858.
4. That the Councils Act 1861 is 1858 content.
5. Any exact Proclamation text, or a complete list of its exceptions.
6. Any Section 41 label, rule, or visual edge.
7. That the Act and the Proclamation are one instrument.
8. That the Proclamation created the new offices.
9. Any casualty figure, last word, uniform detail, or exact march for 1857.
10. Any single cause explanation of 1857.
11. Any motive attributed to a named actor beyond what an opened page states.
12. Any generated or painted image presented as documentary evidence.
13. That the label "First War of Independence" is settled, or that it is rejected, without an opened page.
14. That a textbook hash authenticates a publisher or an edition beyond the observed file.
15. That History has an approved chapter list.

### 3.2 Polity

1. Any section quote, section number, or statutory wording from a Display 01 draft.
2. Any "first" or "highest" superlative from memory.
3. Any fixed Council figure not tied to an opened page.
4. Any date copied from a draft without an opened source.
5. Any page number, case holding, amendment number, or date taken from the quarantined vector store.
6. Any claim that the Polity knowledge base is ready, audited, or reusable.
7. Any claim that a Display 01 file family is canonical before the owner decides.
8. Any CAD quotation without a recorded locator.

### 3.3 About this workstream's own output

1. That any deliverable here is approved, verified, or release ready.
2. That a `PROPOSED_WINDOW` is a citation.
3. That a `TEXT_LAYER_RUNNING_HEAD` observation is a page verification.
4. That a `PROPOSED` title is authorised.
5. That an `UNSENT` packet was dispatched.

## 4. Ledger arithmetic

| Count | Value |
|---|---:|
| Known rows recorded | 26 |
| Missing rows recorded, History | 12 |
| Missing rows recorded, Polity | 7 |
| Must not claim items, History | 15 |
| Must not claim items, Polity | 8 |
| Rows independently reviewed | 0 |
| Rows `SOURCE_VERIFIED` newly created by this directory | 0 |

The zero in the last two rows is the point of this ledger. Everything above is either observed locally or quoted from an existing record, and none of it has been independently reviewed.

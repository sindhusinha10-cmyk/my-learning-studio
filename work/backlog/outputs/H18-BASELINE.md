# H18 baseline: existing work, scope and gate evidence

Prepared by AVD-CLOUD-02 for story R2-034-H18-BASELINE, under Chief dispatch of 2026-11-19T21:32:55Z, message 34b45e69.

This is a baseline investigation. It does not author, repair or accept H18, and nothing here should be read as readiness.

## 1. Frozen artifacts

| Role | Path | Bytes | sha256 |
| :--- | :--- | :--- | :--- |
| Canonical manuscript | history/book/src/18-socio-religious-reform-movements.html | 27959 | 75fa4d83a42e34adb03e497074434faa25ec0723e999c1147ce8b2c7c095d258 |
| Published duplicate | history/book/18-socio-religious-reform-movements.html | 27959 | 75fa4d83a42e34adb03e497074434faa25ec0723e999c1147ce8b2c7c095d258 |
| Staging revision | none exists | 0 | NOT_APPLICABLE |
| Served route | none found | 0 | NOT_APPLICABLE |

The two paths are byte identical, so the repository holds one manuscript and one copy of it, not a draft and a release. No staging file exists, which means H18 has never been taken through the staged revision discipline that H17 uses. I found no web route serving this chapter: the only history references in the web application are two scripts that read the H17 file by name.

## 2. Structure as found

- 2555 words of running text across 62 paragraphs, delivered as 6 stations and one exam section.
- 6 top level headings, 1 subheading, 0 tables, 1 figure containing 1 inline SVG, 0 image references.
- The six stations are Bengal Renaissance and Ram Mohan Roy, Dayananda Saraswati and the Arya Samaj, Ramakrishna and Vivekananda, Jyotirao Phule, the Aligarh Movement, and social reform legislation with a women's emancipation matrix.
- About 425 words per station, for topics that each carry a substantial factual and interpretive load.

## 3. Findings that block a clean start

### 3.1 The chapter is generated from a banned template, and the generator is in the repository

The manuscript contains 24 template blocks: 6 trigger, 6 mechanism, 6 outcome, 6 trap. These are exactly the presentation modules the repository rules prohibit in accepted learner content.

The cause is visible and fixable. tools/build_modern_history_h18.py emits them: its style block defines phase-trigger, phase-mech, phase-outcome and phase-trap at lines 16 to 21, and its body template at lines 159 to 168 writes one of each into every station.

The consequence is worth stating plainly. The visible chapter is the output of a fixed content pattern, not a sequence of explanations chosen for this subject. Reformatting the CSS would hide this without changing it, which is why the finding is recorded against the generator as well as against the file.

### 3.2 Zero sources are cited anywhere in the chapter

The file contains no citation element, no bibliography, no gazetteer reference and no source name. Not one of its factual claims can be traced to a document through the chapter itself.

That is not the same as saying the facts are wrong. The standard anchor dates, such as the Brahmo Samaj founding and the 1875 Arya Samaj, the 1829 sati prohibition, the 1856 widow remarriage legislation and the 1891 age of consent provision, are consistent with mainstream accounts. They still have no repository support recorded against them, and the finer claims would need inspection before anyone repeats them as verified.

### 3.3 No evidence infrastructure exists for H18

- No specification file: history/speckit holds SPEC-HIS-H16, SPEC-HIS-H17 and SPEC-HIS-H20, and nothing for H18.
- No claim ledger, no teaching blueprint and no question bank specific to H18.
- No image brief in the pool: work/backlog/image-pool carries H17 and H20 briefs only.
- No gate receipt of any kind. work/reports/PIPELINE-COMPLETION-STATUS-ALL-TOPICS.md line 125 records H18 as all phases UNVERIFIED, with no recorded evidence, reviewer or verdict.

So the eight work families reconcile to one populated entry, the chapter file itself. Source evidence, visual planning, compliance review, operations and acceptance families hold nothing for H18.

### 3.4 Two different topics claim the H18 number

work/clones/deepai-clone-01/phase-plans/H18-CLAIM-EVIDENCE-DRAFT.md is a claim-evidence draft for Colonial Economic Exploitation and Drain of Wealth. That draft states in its own registry note that the file 18-socio-religious-reform-movements.html uses the H18 number for a different topic. It covers Permanent Settlement, Ryotwari, Mahalwari, deindustrialisation, drain theory and famines, none of which appears in the chapter that carries the number.

The owner has to settle this before any H18 work begins, because the two candidates need different sources, different visuals and different exam framing. I have not chosen between them. The Chief dispatch names the socio-religious manuscript as the H18 target, so I proceeded on that basis while recording the collision.

### 3.5 Encoding

Eight non-ASCII characters remain, all middle dots used as separators in the running header. The rule for newly authored or modified material is ASCII only, so any future edit of this file removes them as part of that edit rather than as a separate cosmetic sweep.

## 4. Syllabus and scope mapping, with its limit

The six stations map reasonably onto a socio-religious reform treatment: Bengal, Punjab and western India, Islamic reform, and legislation with a gender dimension. That is a coverage shape, not a verified syllabus map.

NOT_RUN: I did not extract history/resource/modern/2.ModernHistory-syllabus (1).pdf, so I have not checked these stations against the actual syllabus wording, subtopics, weightings or prerequisite order. Whoever owns H18 authoring must do that extraction before the blueprint is fixed, and must record the page numbers used.

## 5. Proposed atomic breakdown, for approval rather than execution

Each proposed story is written to be independently reviewable, together with the evidence it needs before prose can begin.

| Proposed story | Subject | Evidence needed first | Representation needed | Acceptance gate |
| :--- | :--- | :--- | :--- | :--- |
| H18-A1 | Reform as a response to colonial rule and to internal critique: the frame, and why the century produced organised reform | An academic overview plus the syllabus wording for the topic | None required | Non-author source review of the frame |
| H18-A2 | Bengal: Ram Mohan Roy, Brahmo Sabha and Brahmo Samaj, and the sati campaign | Primary texts where quoted, a dated secondary account, and the 1829 regulation itself | Timeline of Roy's publications and the regulation | Source and teaching review |
| H18-A3 | Punjab and north India: Dayananda Saraswati and the Arya Samaj, including the Shuddhi and education work | A dated secondary account plus Arya Samaj statements where quoted | Comparison of Brahmo and Arya positions | Source and teaching review |
| H18-A4 | Ramakrishna, Vivekananda and the Ramakrishna Mission: experience, organisation, and the spread of Vedanta | Mission publications plus a dated academic treatment | None required | Source and teaching review |
| H18-A5 | Western India: Jotirao Phule, Satyashodhak Samaj and the anti-caste argument, with its gender dimension | Phule's own texts in translation, with the translator identified | Map of the caste and gender argument | Source review with attention to translation limits |
| H18-A6 | Islamic reform: Sir Sayyid Ahmad Khan, the Aligarh movement and its educational programme | Aligarh primary material plus a dated account of the college's founding | Institutional timeline | Source and teaching review |
| H18-A7 | Legislation and its limits: sati 1829, widow remarriage 1856, age of consent 1891, and the gap between law and practice | The statutes themselves as primary authority, plus dated implementation evidence | Table of act, year, object and limit | Source and legal review |
| H18-A8 | Revision companion and exam section for H18, built from accepted stories only | The accepted stories | None | Author recusal on acceptance |

Ordering matters. A7 depends on A2 for the sati controversy and on A5 for the gender argument, and A8 depends on all the others. Nothing in this table authorises prose, and no station count above is a quota the final chapter must hit.

## 6. What this baseline does not establish

- Not that the chapter is inaccurate. It establishes that the chapter is unsourced, templated and unreviewed.
- Not that the existing text is worthless. Several stations contain usable framing that a future author can keep once the claims are supported.
- Not readiness, not acceptance, not a gate receipt.

NOT_RUN: syllabus extraction, source inspection against the cited works, rendering and print checks, and any learner testing.

## 7. Decisions only the owner can make

1. Which topic owns H18: socio-religious reform, or colonial economic exploitation. One number cannot cover both.
2. Whether the generated chapter is repaired station by station or replaced. Repair preserves usable framing; replacement is faster if the template is the real problem, which finding 3.1 suggests it is.
3. Who authors H18. I am H17's author and my lane is H17. I have delivered this baseline as dispatched and am not claiming H18 authorship.

## 8. Reproducing these findings

    python -c "import re,hashlib;b=open('history/book/src/18-socio-religious-reform-movements.html','rb').read();t=b.decode('utf-8');print(hashlib.sha256(b).hexdigest());print(len(re.findall(r'phase phase-',t)));print(sum(1 for c in t if ord(c)>127))"

Expected: the sha256 in section 1, 24 template blocks, and 8 non-ASCII characters.

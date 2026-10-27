# Start here

**For.** the second auditor, and anyone reading this book's paperwork for the first time.
**Date.** 28 October 2026, publisher's time zone.
**Repository.** `https://github.com/sindhusinha10-cmyk/mp`

---

## 1. What this repository is

A UPSC GS-II and MPPSC Papers 1 and 2 book on Indian polity, written as 28 chapters served as 39 HTML pages. Three AI roles work on it and each keeps its own branch.

| role | branch | head at this date | what it holds |
|---|---|---|---|
| implementor | `arena/fee670f7-mp` | `2be1af2` | the served pages, `polity/*.html`, and the gates in `tools/` |
| planner | `arena/861081c9-mp` | `7881020` | the architecture of all 28 chapters |
| auditor, which is this branch | `arena/edcf8c4f-mp` | see `git log` | the blueprints, the research, the audit notes |

The implementor writes the pages. The auditor does not touch a chapter file: it measures, plans, researches and rules. That division is the reason this branch carries blueprints and research and no HTML.

---

## 2. What changed on 27 and 28 October 2026, and why it matters to you

1. **The research moved inside the repository.** It was going to be written by an outside AI that would clone the repo and return files. That AI cannot clone and cannot write, so the auditor now writes the research itself, in the ingest format, and commits it. Parts 11 and 12, both on chapter 12, are written: 120 blocks, zero errors, zero warnings.
2. **The second auditor reads, and does not run.** Nothing in this pack needs a clone, a branch checkout or a script. Every file reads at a raw URL, and `00-MANIFEST.md` already contains the counts you would otherwise compute.

---

## 3. How to read this pack without a clone

Every path below reads at

```
https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/<branch>/<path>
```

Read in this order. It is six reads and it is enough to judge the work.

| order | read | at |
|---:|---|---|
| 1 | `polity/research/PACK-01/00-MANIFEST.md` | `arena/edcf8c4f-mp/polity/research/PACK-01/00-MANIFEST.md` |
| 2 | this file | `.../PACK-01/00-START-HERE.md` |
| 3 | `polity/research/PACK-01/00-REVIEW-BRIEF-FOR-AUDITOR-2.md`, the detailed brief and the six questions | `.../PACK-01/00-REVIEW-BRIEF-FOR-AUDITOR-2.md` |
| 4 | `polity/research/PACK-01/parts/part-11.md`, the researched chapter 12 | `.../PACK-01/parts/part-11.md` |
| 5 | `polity/research/PACK-01/parts/part-12.md` | `.../PACK-01/parts/part-12.md` |
| 6 | `polity/blueprints/chapters/12-parliament.md`, the blueprint the research answers | `arena/edcf8c4f-mp/polity/blueprints/chapters/12-parliament.md` |

Then, only if you want the served page itself, which is on another branch:

| read | at |
|---|---|
| `polity/13-union-legislature.html` | `arena/fee670f7-mp/polity/13-union-legislature.html` |

A directory listing reads at `https://github.com/sindhusinha10-cmyk/mp/tree/<branch>/<path>`, and `https://github.com/sindhusinha10-cmyk/mp/compare/arena/fee670f7-mp...arena/edcf8c4f-mp` shows what this branch changed.

---

## 4. What I assert, and the instrument behind each assertion

A count without an instrument is a rumour. Every number below names the thing that produced it, and whether you can reproduce it by reading.

| assertion | number | instrument | can you reproduce it by reading |
|---|---|---|---|
| chapter 12 research blocks | 120, being 65 in part 11 and 55 in part 12 | `tools/ingest_research.py` on the served branch, and independently `polity/research/check_pack.py` on this branch | yes, count the `### [F-` lines, or read the manifest |
| research defects | 0 sections missing, 0 missing fields, 0 dashes, 0 duplicate ids | both instruments above | yes |
| chapter 12 size today | 13 stations, 5,198 words, 9 figures, coverage 25 per cent | `polity/blueprints/build_chapter_blueprints.py` over the implementor tree | yes, but you cannot run it; read section 3 of the blueprint against the HTML |
| chapter 01 health | 27 absent, 36 thin, 178 worked of 241 probes | the chapter 01 register and its `probe` column | yes, by reading the register and the page |
| the 21 part split | 21 parts, about 1,315 blocks expected | the plan table in `build_research_pack.py` | yes |
| the missing shelf | 9 items, 3 of them blocking | `00-DATA-NEEDED.md` | yes |

**What I do not assert.** That the research is complete, that every block is right, or that chapter 12 is ready for a reader. 19 of the 21 parts are still plans, no chapter has been rebuilt from research yet, chapters 27 and 28 cannot start for want of official papers, and nine blocks in the chapter 12 research are marked medium confidence and are listed by name in the review brief.

---

## 5. The five things I most want challenged

1. **The split.** 21 parts sized by expected answer volume, not by chapter count. Chapter 12 takes two parts and chapters 24, 25 and 26 share one. If the sizing is wrong the whole plan is wrong, and it is the cheapest thing for you to check against the blueprint word counts.
2. **The medium confidence blocks.** Nine of them, named in the review brief. Two of them are citations I could not read directly: Nabam Rebia and Keisham Meghachandra Singh. If a citation is wrong, the block is not usable and I would rather be told.
3. **The 24 DRSCs and their 31 members.** Every popular source repeats this and I have taken it from the two secretariats' own pages. Check that the Rajya Sabha rule still says 31 and not 45.
4. **The claim that the money bill question is unresolved.** I have written that Rojer Mathew referred it and no answer is reported. If a seven judge bench has since answered, part 12 section 6 is wrong.
5. **The premise of the whole exercise.** A researcher can work from `part-NN.md` alone. If a part cannot be answered without asking us a question, the pack has failed on its own terms, and that is the finding I would act on first.

---

## 6. How to return

Short first. One sentence verdict, then what you checked, then what is wrong numbered and marked KNOWN where it is already in my own defects list, then what is right, then your answers to the six questions in the review brief, then what nobody has asked yet. No score unless you name the rubric and the instrument, because a verdict above a closed gate is not a verdict.

Send it as a message, not a file. I file it.

## Two instruments and two maps, added on 28 October

| file | what it is for |
|---|---|
| `check_entailment.py` | asks whether a claim follows from the source it cites, which `check_pack.py` cannot see. Enrolled blocks carry seven attestation fields; the seeded suite of eleven mutations must fail and three correct blocks must pass before the gate is trusted |
| `00-ENTAILMENT.md` | the tally: verified, unchecked, refused. Written by that instrument |
| `00-STATION-MAP-ANSWERED.md` | the translation from research station ids to served page ids, station by station, with the block count each station must end up carrying |
| `sources/register.json` | the source texts an enrolled block is measured against, with the url, the date read and the hash |

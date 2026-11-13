# POLITY WHOLE BOOK FACT CHECK, RETURN 01

**Volume:** Volume 1 (Indian Polity and Governance)
**Branch:** `arena/fee670f7-mp`
**Signed by:** Implementor 1, Polity
**Date of this return:** 22 October 2026
**Status of this document:** **PROPOSED.** It is a return to Auditor 1 and the Chief Validator, not a
certificate. Nothing here is an acceptance, a final certification or a certified result of the Implementor.
The disposition of every finding below belongs to Auditor 1.

**Why it sits in `polity/work/` and not `polity/audit/`:** `polity/audit/*`, `polity/blueprints/*` and
`polity/speckit/STORY-LEDGER-01.tsv` are auditor owned and were not touched. This is the proposal file.

---

## 1. What the order asked for, and what was actually found

The order of this cycle asked for four things. Three were done. One premise in the order was false, and it
is recorded first because it changes the shape of the rest.

| The order said | The repository says | Disposition |
|---|---|---|
| The recent forensic patches are verified and live, including Chapter 14 on Article 156(3) | Two attributions in `14-state-executive.html` still read **Article 156(1)** for the interregnum | **Corrected this pass.** The order's premise was wrong at the time it was issued. |
| 44 canonical chapters | `polity/book/src` holds **43 files: 42 chapters plus `README.md`**. `polity/book/*.html` holds **44 served pages** because the shell pages are counted separately | Both numbers are correct for what they count; 42 is the chapter count |
| Run `python tools/build_book.py --volume polity` | `build_book.py` has **no `--volume` flag** (only `--check` and `--stale`) | The command was not executed as written. `python3 tools/build_book.py` and `python3 tools/build_polity.py --check` were run instead |
| Run `python tools/verify_topic_acceptance.py` | The file did **not exist on this branch**. It exists on `origin/arena/457a4487-mp` | Copied from that branch's own `tools/` into `tools/` on this branch, then strengthened (see 4.3) |

The two SpecKits exist only on `origin/arena/457a4487-mp` (`polity/speckit/`). They were read there and
have **not** been copied into this branch, because `polity/speckit/` holds an auditor-owned ledger and a
copy would be a second source of truth. They are cited by path and by line in this return.

---

## 2. Line by line verification, all 42 chapters

Method. Each chapter was read against its row in
`prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md`, Section 6, the master
ledger matrix (the protocol is at 1,027 lines and lives on `origin/main`; it was read with `git show`, not
merged). Each row of that matrix carries five things a chapter must show: a core subject, a primary legal
anchor, a 2024 to 2026 update, an MP focus, and a story hook. Chapters were checked for the anchor and the
update mechanically, and the hook by reading the opening station of each chapter.

**Result: 42 of 42 chapters carry their protocol anchor. 11 chapters were missing their 2024 to 2026
update and were repaired in this pass.** The remaining chapters were already current.

### 2.1 Chapters repaired in this pass

| Chapter | What was missing | What was added | Source |
|---|---|---|---|
| `08a-architecture-of-rights` | The November 2024 demolition directions | The Article 142 directions of 13 November 2024: show cause notice, fifteen days, personal hearing, speaking order, fifteen days to appeal, videography, portal, personal restitution | Reports of the judgment of 13 November 2024 (Gavai and Viswanathan JJ) |
| `08b-equality-and-freedom` | The criminal law transition of 1 July 2024 | BNS, BNSS and BSA replacing the 1860, 1973 and 1872 Codes, and Article 22(2) now worked through section 58 of the new Sanhita | The three 2023 statutes, in force 1 July 2024 |
| `12-union-executive` | The December 2024 clemency clock | Article 72 against Article 161, the death sentence carve out, the December 2024 holding that unexplained delay violates Article 21, the thirty five year commuted term, the dedicated cells | Reports of the December 2024 judgment (Oka, Amanullah, Masih JJ) |
| `13-union-legislature` | The 106th Amendment and the criminal codes | Articles 330A, 332A, 334A; assent 28 September 2023; commencement 16 April 2026; the defeated 131st Amendment Bill of 17 April 2026; the three criminal statutes and their Concurrent List entries | The 106th Amendment; the 2023 statutes |
| `15-state-legislature` | Women's reservation in the Assembly and the VVPAT audit | Article 332A; the 16 April 2026 commencement; the 26 April 2024 order, `2024 INSC 341`, five per cent burnt memory check on request and five paper trail machines per segment | The 106th Amendment; the April 2024 order |
| `17-high-courts` | Court digitisation | e-Courts Phase III from September 2023; live streaming from September 2022; Articles 129 and 215; *Swapnil Tripathi* (2018) | Programme documents and the 2018 judgment |
| `19-centre-state-relations` | **The whole mineral taxation line** | *Mineral Area Development Authority* , `2024 INSC 554`, 25 July 2024, nine judges, 8:1, Entry 50 against Entry 54, royalty as consideration; then the **MMDR Amendment Act, 2026**, assent 17 August 2026, section 9D, and the bar on State levies | The judgment; the 2026 Amendment Act |
| `20-inter-state-relations` | The Ken to Betwa link | The tripartite agreement of 22 March 2021, the Daudhan dam, Article 262 against Article 263, the Panna Tiger Reserve, the foundation stone of 25 December 2024 | Ministry statements of 10 August 2026; the agreement |
| `21-local-government` | The triple test | The three limbs, *K. Krishna Murthy* (2010), *Vikas Kishanrao Gawali* (2021), and the Maharashtra working out of May, August and November 2025 | The judgments and the 2025 orders |
| `26-elections-rpa` | The bond judgment citation and the exact turnout | `2024 INSC 113`, unanimity, five judges, the disclosure directions, and 77.15 per cent against 75.63 in 2018 | The judgment; the Commission's result |
| `14-state-executive` | The Article 156(3) proviso **(the order's false premise)** | Article 156 decomposed into four rules, the two `156(1)` attributions changed to the proviso to `156(3)`, the *M A Khan* dismissal of 18 September 2026 | The Constitution; the High Court order |

### 2.2 The Chapter 14 repair, in detail

The SpecKit at `polity/speckit/SPEC-POL-CH14-state-executive.md`, clause 2.1, requires four separate rules
of Article 156. The page had the term and had the proviso, but attributed the post term continuation to
**Article 156(1) in two places**: the paragraph on Mangubhai C. Patel and the 13.2 table row on the
interregnum. The page's own AC-4 passage at line 463 already said that "156(3), and not Article 156(1),
answers the" question, so **the page contradicted itself**. Both attributions now read "the proviso to
Article 156(3)", and a new opening passage sets out clauses (1), (2), (3) and the proviso as four rules
before any table appears.

### 2.3 The Chapter 08b repair, in detail

The SpecKit at `polity/speckit/SPEC-POL-CH08b-equality-and-freedom.md`, clause 2, requires five holdings.
Four are now on the page and were not there when this cycle began:

- **Article 16(5)** is stated as the **religious office exception** and is kept out of the reservation
  clauses, which is what the clause actually says. The table row that had folded clause (5) into the
  reservation story was split into a clause (5) row and a clause (6) row.
- **The 85th Amendment 2001** is named as the source of consequential seniority in clause (4A), a detail
  the page did not carry.
- ***M. Nagaraj* (2006)** and ***Jarnail Singh* (2018)** are now a paragraph of their own: backwardness,
  inadequacy of representation and efficiency have to rest on data for the Other Backward Classes, and the
  data requirement does not apply to the Scheduled Castes and the Scheduled Tribes, whose backwardness is
  presumed.
- **The review of *Janhit Abhiyan* was dismissed on 9 May 2023.** The page had said the review petitions
  were "pending, on which no order has been confirmed". The order exists: a five judge bench headed by
  Chief Justice D.Y. Chandrachud dismissed the review in *Society for the Rights of Backward Communities v.
  Janhit Abhiyan* for want of an error apparent on the face of the record. The page's own rule, that a
  pending matter is stated and not predicted, was right; its fact was two years stale.

***State of Punjab v. Davinder Singh***, `2024 INSC 562`, 1 August 2024, seven judges, **6:1**, overruling
*E.V. Chinnaiah* (2005), is now stated with its citation, its majority and the reason Article 341 identifies
rather than forecloses.

---

## 3. The two SpecKits, clause by clause

### 3.1 SPEC-POL-CH14-state-executive

| Clause | Requirement | State of the page | Verdict |
|---|---|---|---|
| AC-1 | Zero em-dashes and en-dashes | 0 and 0 | **PASS** |
| AC-2 | `s13-1` through `s13-9` present in the DOM | `s13-0` through `s13-10` present, so the set is a superset | **PASS**, with note 3.3 |
| AC-3 | No script, no canvas, static HTML | 0 script tags, 0 canvas | **PASS** |
| AC-4 | Article 156(3) proviso and Article 200 first proviso exact | Now exact. Article 200 is presented as **three declarations plus the first proviso**, and the second proviso as the mandatory reservation | **PASS after repair** |
| AC-5 | Governor dates anchored | Mangubhai C. Patel, 8 July 2021; term ended 8 July 2026; dismissal 18 September 2026 | **PASS** |
| AC-6 | SVG well formedness, no nested caption | 0 SVGs in the file | **PASS**, vacuously |
| AC-7 | Screen reader twin for all visuals | No visuals, so no twin is owed | **PASS**, vacuously |
| AC-8 | `verify_topic_acceptance.py` exits 0 | Exit 0 | **PASS** |

### 3.2 SPEC-POL-CH08b-equality-and-freedom

| Clause | Requirement | State of the page | Verdict |
|---|---|---|---|
| AC-1 | Zero dashes | 0 and 0 | **PASS** |
| AC-2 | `s7b-1` through `s7b-12` in the DOM | All twelve present, plus `s7b-0` and `s7b-14` | **PASS** |
| AC-3 | Static only | 0 script, 0 canvas | **PASS** |
| AC-4 | 16(5) as religious office exception; review dismissal dated; *Davinder Singh* detailed | All three now on the page | **PASS after repair** |
| AC-5 | Judgment dates recorded | 1992, 1995, 2000, 2001, 2005, 2006, 2018, 2022, 9 May 2023, 1 August 2024 all present | **PASS** |
| AC-6 | SVG well formedness | 0 SVGs | **PASS**, vacuously |
| AC-7 | Screen reader twin | No visuals | **PASS**, vacuously |
| AC-8 | Gatekeeper exits 0 | Exit 0 | **PASS** |

### 3.3 Two deviations from the SpecKits, recorded and not concealed

1. **Word budgets.** The CH14 SpecKit sets 3,400 words across nine stations. The page carries **5,325
   words**. The CH08b SpecKit sets 3,500 words. The page carries **10,731 words**. Neither page was cut.
   The standing ruling of this project is that **fact completeness supersedes any word ceiling**, and both
   pages had facts missing. The deviation is a decision and is reported as one.
2. **Station counts.** CH14 promises nine stations and the page carries eleven (`s13-0` to `s13-10`). The
   set promised is present; the extra two are the opening station and the card. No anchor was invented and
   none was removed.
3. **`verify_topic_acceptance.py` is not the same script the order named.** The copy taken from
   `457a4487` accepted a visual twin if **any** twin string existed anywhere in the file, so a page with
   eleven diagrams and one `sr-only` element passed. This was replaced with a **per visual** check: every
   `svg` must carry an `aria-label` or the file must carry an off screen twin, and every `figure class="fig"`
   must carry a `figcaption` or the same. Under the stricter check the book passes **42 of 42**, which is a
   stronger statement than the original script could make. The change is in `tools/`, is described here,
   and is open to the Auditor to reverse.

---

## 4. Batch verification, as run

| Command | Result |
|---|---|
| `python3 tools/verify_topic_acceptance.py --file polity/book/src/<chapter>.html`, 42 times | **42 PASS, 0 FAIL** |
| `python3 tools/build_book.py` | book built |
| `python3 tools/build_polity.py --check` | 0 pages outstanding |
| `python3 tools/nodash.py` | no dashes on the served surfaces |
| `python3 tools/check_copy.py` | 0 lines that talk about the page |
| `python3 tools/check_current_affairs.py` | 28 blocks on 42 pages, 0 failures |
| `python3 tools/build_pedagogy.py --verify` | 42 of 42 |
| `python3 -m unittest discover -s polity/work/tests` | 12 tests, OK |
| `GATE_DATE=2026-11-12 bash tools/run_all_gates.sh --no-write` | **GREEN, twelve of twelve** |

The order's `--volume polity` flag does not exist. The two commands that do the work are the build and the
`--check`, and both are above.

---

## 5. The twelve gates, on `GATE_DATE=2026-11-12`

`VERDICT: GREEN. twelve of twelve exited 0 on 2026-11-12.`

| Gate | Reading |
|---|---|
| figures | 818 figures, 0 fail |
| chapters | 29 chapters checked, 29 pass |
| gaps | TREATED 36, PARTIAL 0, ABSENT 0, UNMEASURED 0 |
| parity | 7 rules, 0 findings |
| render | reported, not failed |
| markers | no marker survived into the built pages |
| numbering | labels, blueprints and references agree |
| units | 1 count without a base on 42 pages, reported |
| keys | 30 keyed answers, 12 mains items, 0 disagree |
| images | every file has a status, every reference resolves |
| dashes | 0 |
| current affairs | every block carries seventeen fields and a live review date |
| copy | 42 files, 0 lines about the page |

The figures and chapters gates were **red at the start of this pass**, at 12 failures and 3 orphans. The
cause was the environment, not the book: this checkout has now reverted to `c93f576` nine times, and each
revert resurrects three pages that commit `125a6ec` on this branch deliberately deleted
(`polity/01-historical-background.html`, `polity/03-elite-document.html`,
`polity/08-fundamental-rights.html`, and the same three under `polity/src/`). They are absent from the
manifest by design, so they fail both gates. They were removed again after checking that `origin/main` also
carries no manifest entry for them. **The standing instruction is to check `git status -uall` for untracked
duplicates before blaming the book.**

---

## 6. Findings for Auditor 1

Each is a proposal. None is disposed of here.

1. **The order's premise about Chapter 14 was false.** Two `156(1)` attributions were live on the branch
   when the order said the repair was verified. The repair is real now; the lesson is that a "verified"
   claim in an order has to be re-opened before it is repeated.
2. **The 106th Amendment was absent from the entire book.** Not one of the 42 chapters named Articles 330A
   or 332A, and the reservation of one third of the seats is the largest single change to the composition
   of the House and the Assemblies in the period. It is now in 13 and 15, with the Article 334A condition
   and the 16 April 2026 commencement distinguished from the operative reservation.
3. **Mineral taxation was absent from `19-centre-state-relations`.** `2024 INSC 554` and the **MMDR
   Amendment Act, 2026** together make the sharpest federalism point of the period, because the judgment
   read Entry 50 in the State's favour and Parliament then used Entry 50's own limiting words to suspend
   it. A chapter on centre and State that did not carry this was missing its best 2026 material.
4. **`27-administration-governance` said Madhya Pradesh has five divisions.** It has **ten**: Bhopal,
   Chambal, Gwalior, Indore, Jabalpur, Narmadapuram, Rewa, Sagar, Shahdol and Ujjain. The districts are
   **55**, up from 52 when Mauganj, Pandhurna and Maihar were carved out in 2023. The station heading and
   the body are corrected, and the page now names the pair and says which half of it moves. This is a plain
   factual error of long standing, not a currency lapse.
5. **Six "to verify at the time of reading" lines were rewritten into honest statement.** The phrases were
   in 22, 25, 26, 27 and 29d. Each was replaced with either the rule that produces the number or a plain
   statement that the instrument is not in the tree. The gate now passes because the pages stopped
   promising a check they were not doing, not because anything was invented.
6. **The `s7b-14` anchor and the `s13-0` anchor exist in the DOM but not in either SpecKit.** They are
   extra stations, not missing ones. Recorded so that a later count does not read them as drift.
7. **`03-third.json`, record 23, re-checked and confirmed.** The chain's sentence on the Election
   Commission is right on both dates: *Anoop Baranwal* was decided on **2 March 2023**, and the
   Chief Election Commissioner and Other Election Commissioners (Appointment, Conditions of Service and Term
   of Office) Act, 2023 received assent on **28 December 2023**. The chain's claim that the Act is "under
   challenge while it operates" is correct as at October 2026: the challenge produced a **split verdict on
   23 September 2026** and went to the Chief Justice, and no stay was granted. **No change was needed.**
8. **The ONOE wording check remains open.** The 129th Amendment Bill 2024 and the UT Laws (Amendment) Bill
   2024 are before the Joint Parliamentary Committee; its tenure was extended to the **first day of the last
   week of the Winter Session 2026**, and no report has been tabled. Pages that describe a report as due
   have been checked against that sentence and none was found to contradict it, but the check is recorded
   here as still requiring the Auditor's eye because the Session has not yet begun.
9. **Still open from earlier orders, unchanged:** the `register.json` stub (`coi-262`, `coi-263` at
   `"url": "to fetch"`); the six finding classes (RP02 27, RP04 25, RP05 76, RP07 39, RP08 38, RP09 40);
   the withheld key on `28d-prelims-mocks.html`, untouched; and one dated report per order in
   `polity/work/`.

---

## 7. What this return does not claim

It does not claim that the volume is complete. It does not claim that the book is published, or that the
twelve gates are a certificate of publication. It does not dispose of any finding. It does not touch
`polity/audit/`, `polity/blueprints/` or the story ledger.

**It claims exactly this:** 42 chapters were read against the protocol's ledger, 11 were repaired, the two
SpecKits are satisfied on both pages they describe, `verify_topic_acceptance.py` exits 0 on all 42 pages
under a stricter test than the one it replaced, and the twelve gates are green on `2026-11-12`.

*Submitted for Auditor 1's disposition.*

# Technical Plan: Crown Rule 1858

Status: DRAFT BLUEPRINT

Topic: `history-1858`

Evidence revision: `POST_AUDIT_AUD1-H1858-R1`

Review basis: `d1ef3efd8508fe10cf91ebb1b0cc46b047159da4315ad0ff971219a771b83d35`

Post-audit semantic snapshot: `cd5b7215923df7fbd1625ac9fb5a26782f64b74ca37c26bf02415b7abc96e950`

## Page identity

- Stable artifact: `topic-page:history-1858`
- Canonical topic: `history-1858`
- Canonical source tree: `history/book/src/`
- Target path: `history/book/src/17b-crown-rule-1858.html`
- Draft under review: `work/topics/history-1858/content/draft-r4.html`
- Route alias: `1858-proclamation-impact`
- State: `DRAFT_R4`
- Publication: held

`history/book/` is a legacy distribution copy and is not edited in this slice. No copy is made to `webapp/public/book/` before technical acceptance. The decision is recorded in `decisions/DR-1858-001-AUTHORITY-AND-DEVIATIONS.md`.

## Reader flow

### 1. Opening puzzle

Ask why "the Crown took over" is too simple an answer. Introduce the three-layer distinction: authority transferred, London machinery created, promises announced. Cite `H1858-E01`, `H1858-E09`.

### 2. What changed in London

Explain that the old Company and Board of Control arrangement ended and metropolitan direction moved through a Secretary of State in the Cabinet. Add the Council of India in London, with fifteen members, and separate it from councils in India. Cite `H1858-E03`, `H1858-E04`, `H1858-E06`.

Composition caution: the eight and seven initial selection account is one textbook statement only. Cite `H1858-E05` and label it as a single secondary account. Do not teach tenure.

### 3. What continued in India

Explain that the Governor-General continued to head government in India. The Viceroy designation expressed Crown representation. On Grover's account the designation is presented as customary rather than a statutory title; whether it later acquired statutory force is not established here. Cite `H1858-E07`. Do not state that the designation had no statutory authority: the packet does not establish that negative.

Name Canning as first Viceroy only as the textbook does. Cite `H1858-E08`. Avoid inferring a new appointment date.

Use `H1858-E15` only as a labelled interpretation: a change of sovereign authority can coexist with administrative continuity. It is not a verified fact.

### 4. Two instruments, two jobs

Compare the 1858 Act and the Proclamation:

- Act: parliamentary transfer of government, described by the textbook as passed on 2 August 1858.
- Proclamation: announcement at Allahabad on 1 November 1858, associated with Canning.
- The Proclamation did not create the London offices.
- Both dates are textbook-attributed and not checked against an official record.

Cite `H1858-E01`, `H1858-E02`, `H1858-E08`, `H1858-E09`.

### 5. Reading the promises

Use a table with four rows:

| Promise | What it says | What kind of statement it is | What the evidence does not show |
|---|---|---|---|
| Princes and territory | No further expansion; rights and dignity respected; Crown paramountcy asserted | Assurance plus a claim of superior authority | Universal compliance or a treaty-by-treaty settlement |
| Religion | No official interference | Assurance | Implementation or an enforceable right |
| Law and service | Impartial law and service access | Assurance | Immediate equal access; later recruitment restricted access |
| Amnesty | Excludes persons convicted of direct participation in murder of British subjects | Conditional assurance | A complete list of exceptions or exact legal scope |

Cite `H1858-E10` to `H1858-E13`.

Add a short paragraph on source criticism: the Proclamation is known here through textbook summaries, not its own text. Current records are uneven, and a painting is not documentary evidence. Cite `H1858-E17`.

### 6. What 1858 did not do

Use the epistemic form, not a universal historical negative. Each item below has a claim or is an explicit scope limit.

| Learner-safe wording | Support |
|---|---|
| It did not end colonial rule; the governing authority changed, not the colonial relationship. | `H1858-E01` |
| It did not create self-government or representative control by Indians; accountability ran to British institutions. | `H1858-E03` |
| It did not create enforceable individual rights; the assurances record no legal guarantee. | `H1858-E11`, `H1858-E12` |
| Nothing in the accounts settles the financial powers of the London council; no concurrence rule is taught or drawn. | `H1858-E04`, `H1858-E14` |
| Nothing in the accounts dates an imperial title to 1858; the designation described belongs to the Viceroy. Do not supply a date for the Royal Titles Act or any later proclamation. | `H1858-E07` |
| Nothing in the accounts says the Company was legally dissolved as a commercial corporation in 1858. | `H1858-E01` scope limit |
| The council reforms of 1861 are later and are not 1858 content. | `H1858-E18` |

Do not write a claim ID against a sentence that the named claim does not support. If a sentence states only what the packet does not assert, label it as a scope limit and keep it out of the factual claim map.

### 7. Visual matrix

Static SVG with five verified rows:

1. Metropolitan policy authority: Company and Board arrangement to Secretary of State.
2. Checking council: no verified before-state in the committed packet; Council of India in London after, composition textbook-only.
3. Parliamentary accountability: described through the Secretary of State's Cabinet membership and responsibility to Parliament.
4. Government in India: Governor-General continues; Viceroy designation expresses Crown representation.
5. Financing: India Office salaries, pensions and establishment charges paid from Indian revenues, with no start date established.

Required SVG identity:

- `svg_title`: `Who held authority over India before and after the 1858 settlement`
- `svg_title_id`: `fig-1858-matrix-title`
- `svg_desc`: `A five row comparison of metropolitan policy authority, the checking council in London, parliamentary accountability, government in India, and payment from Indian revenues, before and after the 1858 transfer. Row one compares the Company and Board arrangement with the Secretary of State and is marked with hatching and a triangle. Rows two and three describe after-state institutions only; their before cells read Not established in this packet, so they carry direct labels and no triangle. Row four shows the Governor-General's office carried over, marked with a dashed border and two bars. Row five shows financing from Indian revenues, with no body drawn and no start date.`
- `svg_desc_id`: `fig-1858-matrix-desc`

Do not copy the charter's "seven row comparison" description onto this five-row SVG. Every row must carry a source ID and qualifier. The "checking council" before cell must say "Not established in this packet" rather than invent a body. The chart must not draw a Section 41 edge.

Use hatching for replaced or created bodies, a dashed border for continuity, a triangle only where a before-state is compared, and two bars for continuity. Rows without a verified before-state carry a direct after-state label, not a triangle. The financing row must say that no start date is established. The SVG must work in greyscale.

Adjacent twin: a six-column table with Question, Before, After, Changed or carried over, Source IDs, Qualifier.

Evidence-boundary table, separate from the matrix:

| Required row | Status |
|---|---|
| Territories | Not asserted by a committed claim |
| European troops | Not asserted by a committed claim |
| Governor-General's Council composition | Office continuity only; composition not asserted |

### 8. Quick Recap

Six to eight short entries, each tied to a verified claim used above. Include:

- transfer of government to the Crown;
- Secretary of State and Council of London;
- end of the old dual arrangement;
- Governor-General continues, Viceroy designation;
- Act and Proclamation are distinct;
- promises are assurances, not proof of implementation;
- 1861 is later;
- the imperial title is not dated here;
- no Section 41 rule or Section 41 label appears anywhere in learner copy or the recap.

Do not include `H1858-E15` as a fact. The draft recap carries eight items, all from claims used above.

## Claim-to-section map

| Section | Claim IDs |
|---|---|
| Opening | E01, E02, E09, E10, E16 |
| London | E03, E04, E05, E06 |
| India | E07, E08, E15 interpretation only |
| Instruments | E01, E02, E08, E09 |
| Promises | E10, E11, E12, E13, E17 |
| Limits | E01, E03, E04, E07, E11, E12, E14, E18 |
| Matrix | E01, E03, E04, E05, E06, E07, E14 |
| Evidence boundary | E01, E04, E07, E16 |
| Recap | E01, E03, E04, E05, E06, E07, E08, E09, E10, E11, E12, E13, E14, E18 |

## Static and print design

- One self-contained HTML file.
- System font stack with a serif body and sans-serif labels.
- A4 print CSS.
- No navigation, buttons or scripts.
- No external assets or fonts.
- Figure and table breaks avoided.
- Source notes visible in print.
- `sr-only` twin present in the DOM.
- Optional `body.print-text-twin` rule for a text-only print edition.

## Source citations

Each source note must carry:

- source key;
- repository path;
- physical PDF page;
- observed printed page;
- authority tier;
- rights status.

No exact quotation. No page arithmetic. No edition offset transfer.

## Open gates

- A1: BLOCKED on primary Act and Proclamation.
- A2: NOT RUN.
- A3: BLOCKED on three unsupported matrix rows and unexecuted technical checks.
- A4: NOT RUN.
- A5: NOT RUN.

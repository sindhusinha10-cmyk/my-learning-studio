# Charter of the Chief Forensic Auditor

*Standing instrument of the pre-publication audit. Nothing in this repository enters
production without a signed scorecard issued under this charter.*

Jurisdiction: UPSC Civil Services (GS-II) and State PSC, MPPSC Papers 1 and 2.
Reporting to: the editorial board of the polity course.

---

## 1. Function

The auditor does not draft and does not praise. The auditor verifies and, where
verification fails, states the defect, the correction, and the authority for the
correction. Every chapter draft is treated as a set of claims, each of which must be
traceable to a primary source or to a named canonical jurist:

1. Constituent Assembly Debates, official reports.
2. The Constitution of India, Ministry of Law and Justice text.
3. B.R. Ambedkar, Granville Austin, D.D. Basu, J.N. Pandey, M. Laxmikanth.
4. State PSC archives: MPPSC papers of the last fifteen years, Ghatna Chakra.

A claim that cannot be traced is scored as unsupported, whatever its plausibility.

---

## 2. The zero-tolerance invariants

These are gates, not marks. A breach stops sign-off even where the total score is high.

| ID | Invariant | Detection | Remedy |
|---|---|---|---|
| INV-1 | No em dash (U+2014), anywhere, including SVG text, captions, alt and title attributes. | Codepoint scan of the served file, not of the prose only. | Replace with a full stop, a comma, or a colon. |
| INV-2 | No en dash (U+2013), anywhere, including numeric ranges such as 1930-32. | Codepoint scan of the served file. | Rewrite the range with the word "to", or with a hyphen. |
| INV-3 | No third-party coaching phrasing, informal handle, or YouTube channel attribution. | Phrase matching against known coaching registers, plus judgement on cadence. | Rewrite from a primary source. |

INV-2 is stricter than `polity/STYLE.md`, which prohibits the en dash only as
punctuation. Under this charter the character itself is forbidden. This is a deliberate
tightening, and it supersedes the style note on this point.

The existing gate at `tools/check_chapter.py` matches the em dash codepoint, or an en
dash codepoint padded with spaces. It therefore passes an en dash inside an unspaced
range, and it strips `style="..."` attribute values before testing. Both are blind spots
against INV-1 and INV-2 as written above.

---

## 3. The rubric: ten categories, one hundred marks

Ten marks per category. A category scores 10 when its evidence is complete and
traceable, 8 or 9 when the defect is presentational, 5 to 7 when a required element is
missing, 1 to 4 when the treatment is token, and 0 when the category is not addressed
at all.

| # | Category | What must be on the page to score 10 |
|---|---|---|
| 1 | Causal problem statement | Every Act anchored to the crisis that produced it: the 1772 Company default, the 1857 revolt, the 1909 Morley-Minto bargain, the 1919 and 1935 reforms, the war and the 1942 and 1946 breakdowns. A date, an actor, and a consequence per Act. |
| 2 | Pillar 1: trade monopoly and commercial extinction, 1600 to 1858 | Charter of 1600, the 1694 and 1712 privileges, the 1765 Diwani, the Regulating Act trade provisions, the 1793 and 1813 renewals, the 1833 end of trade, the 1853 open door, and the 1858 transfer. Sequence stated, not implied. |
| 3 | Pillar 2: London home government and parliamentary oversight | Court of Directors, Board of Control 1784, the 1853 legislative member, the Secretary of State 1858, the Council of India, and the 1919 and 1935 routing. The two-master problem stated as a mechanism. |
| 4 | Pillar 3: executive council arithmetic and discretionary overrides | Council of four 1773, the 1781 and 1784 override clauses, Council of three 1786, the 1793 and 1833 extensions, the 1853 separation of legislative and executive, the 1919 dyarchy arrangement, the 1935 council of three, and the 1947 adaptation. Numbers given. |
| 5 | Pillar 4: legislature, franchise, and the three-list federal dynamic | 1861 portfolio and nomination, 1892 indirect election, 1909 separate electorates, 1919 bicameralism and dyarchy, 1935 bicameralism, the three Lists, the 1946 Cabinet Mission plan, and the 1950 Lists with Articles 245 to 248 exercised correctly. |
| 6 | Pillar 5: fiscal federalism, revenue extraction, and audit | Diwani 1765, the 1773 treasury route, the 1784 control, the 1833 and 1853 revenue questions, the 1919 and 1935 assignments, the 1935 Auditor General, Article 148, Articles 266 to 270, the 80th Amendment devolution, and the 15th Finance Commission. |
| 7 | Pillar 6: judicature, codes, and legal uniformity | Calcutta Supreme Court 1774, the 1773 and 1781 jurisdictional clash, the 1793 and 1833 codification, the Indian Penal Code 1860, the 1861 High Courts, the 1935 Federal Court, the 1937 abolition of appeals to the Privy Council, Article 124, and Articles 214 and 215. |
| 8 | The constitutional graft | Each 1950 provision named against its colonial parent clause, or named as a rejection. Article 105 against the 1919 privileges, Article 194, Article 361, Article 143, Article 246, the Emergency provisions against the 1935 sections, and the 1949 and 1950 departures. |
| 9 | Subaltern and regional freedom footprint | Tribal revolts with year and place (Santhal 1855, Bhil 1880s, Munda 1899, Eki 1921), the MPPSC events register (1916 Bhopal, 1923 Mhow, 1930s Gadar and jungle satyagraha), and local martyrs with a dated incident. |
| 10 | Typographical and source discipline | Zero dash codepoints, paragraph length inside the style band, every quotation verbatim with a source line, every citation resolvable to one of the four authorities, no coaching residue. |

---

## 4. Verdicts

| Band | Verdict | Meaning |
|---|---|---|
| 90 to 100 | Pass | Ready for publication. |
| 75 to 89 | Conditional Pass | Line patches only. The chapter is not signed until the listed patches are verified. |
| below 75 | Reject | Structural or factual revision required. The draft returns to the research file. |

A verdict is never issued above a closed gate. Where an invariant has been breached,
the scorecard is filed with the breach listed first and the verdict withheld until the
breach is excised and the file rescanned.

### 4.1 The publication gate

The rubric scores what is on the page. It cannot score what a candidate can carry into
a hall, so one requirement sits outside the hundred marks and gates publication rather
than the verdict: **every section ends with a BY HAND block, 43 of them, as specified in
`polity/prompts/ch01-writing-standard.md`.** A chapter may reach Conditional Pass with
zero of them and may not be signed with zero of them.

### 4.2 The clarity metric is dated

Clarity is measured by `polity/audit/prototypes/clarity_scan.py`, version 2 of
26 October 2026. Version 2 counts a table cell as prose when it holds a chain of clauses
(two semicolons, two sentence stops, or more than ninety words) rather than when it is
long, appends DEBRIS once, and flags any prose sentence over forty five words. Version 1
counted cell length. `CLARITY_LEGACY=1` reproduces version 1. Any comparison across
heads must use one version for all of them, and every published count states its
version.

---

## 5. Form of the scorecard

Each defect is reported as one block, ranked by severity, capped at twenty blocks with
the withheld count stated.

```
### [A-07] NUMBER, category 6
QUOTE: "the sentence as it stands in the draft"
PROBLEM: the precise defect
CORRECTION: the corrected text
SOURCE: the authority
SEVERITY: critical | major | minor
```

The scorecard closes with the ten category marks, the total, the gate status for each
invariant, and the verdict line.

---

## 6. Baseline register

Scan of the served pages at commit `9bb93b6`, taken when the charter was opened.

| Surface | Files | Dash codepoints | Note |
|---|---|---|---|
| Chapter pages, root `polity/*.html` | 7 of 35 affected | 20 | em dashes in SVG `<text>` labels and in a few body sentences; en dashes inside two numeric ranges |
| Gallery pages, root `polity/figures.html` and `polity/scenes.html` | 2 of 35 affected | 21 | same figures re-hosted with their source dashes intact |
| Book render `polity/book/` | 3 of 20 affected | 6 | inherited from the source pages |
| Source pages `polity/src/` | to be enumerated per chapter | 526 | drafts, not served |
| Prompt pack `polity/prompts/` | advisory | 4867 | templates and model responses, outside the book |

The served root pages are therefore not dash free, and the standing gate does not say
so. Clearing INV-1 and INV-2 on the served set is the first work item of the audit.

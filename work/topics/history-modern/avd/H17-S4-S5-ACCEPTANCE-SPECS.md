# H17 S4 and S5 executable acceptance specifications

Role: design sub-agent, bounded spec author. Read only against the chapter.
Branch: arena/deepai-master-factory (checked, not switched).
Output of this task: this file only. No other file was created or edited.

**Status: DESIGN ONLY. NOT EXECUTED. No scenario in this file has been run against the chapter. Nothing here is a pass verdict, a review, an acceptance or a release decision.**

**Zero dash certification of this file:** 0 occurrences of U+2014, 0 occurrences of U+2013, pure ASCII. Checked by command C0 in section 2.3. The banned token names that appear in this file are checker targets quoted as literal strings; the check they define applies to the chapter file, not to this specification file.

---

## 1. Scope

### 1.1 Stations under test

| Station | Section id | Station label element | Station heading | Test boundary |
| --- | --- | --- | --- | --- |
| H17-S4, Madhya Pradesh epicenters of resistance | `h17-s4` | `Station H17-S4, Madhya Pradesh Epicenters of Resistance` | `h2` beginning `4. ` | The `section` element carrying `id="h17-s4"`, from its open tag to its closing tag, and nothing after it |
| H17-S5, the climax, counter-offensive and fall of rebel strongholds | `h17-s5` | `Station H17-S5, The Climax, Counter-Offensive, and Fall of Rebel Strongholds` | `h2` beginning `5. ` | The `section` element carrying `id="h17-s5"`, from its open tag to its closing tag, and nothing after it |

Every scenario states which station it covers. A scenario labelled S4 is assessed on the S4 boundary only. A scenario labelled S5 is assessed on the S5 boundary only. Scenarios labelled NEG are file-wide unless the scenario says otherwise.

### 1.2 Input under test

| Field | Value |
| --- | --- |
| Path, repository relative | `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html` |
| Bytes at pin | 126338 |
| Lines at pin | 1151 |
| SHA-256 at pin | `d5033a63c1ed1a2b930ba3aa26264c12ccfa733d22566532f60c095d731ff63a` |
| Canonical target named by the blueprint | `history/book/src/17-great-revolt-1857.html` (not inspected by this suite) |

The pin value above is the hash observed when the factual clauses in this file were written. The file was observed to change twice during authoring of this file: `3cba25f9...` (the revision the technical audit was written against), then `5f3551ad...` (124146 bytes), then the pin above (126338 bytes). The working tree also showed unresolved merge state on `history/book/src/17-great-revolt-1857.html` at the time of writing.

Consequences, binding on every execution:

1. Re-take the SHA-256 immediately before running any scenario.
2. If the hash differs from the pin, every factual clause in this file must be re-read against the new bytes before it is used. The scenarios stay valid as tests; the recorded expected values may not.
3. Report the hash actually tested in every result line. A result without a hash is not a result.
4. The technical audit at `work/reports/H17-S4-S5-TECH-AUDIT-20261119.md` is bound to `3cba25f9...`. Its FAIL and PASS items describe a revision that is not the current input, so they may not be cited as current evidence for any scenario. It is used here only as a method precedent for check 9 of that audit (estimated text overrun) and check 6 (text twin distribution).

### 1.3 What these specs test, and what they do not

These specs test the chapter against its own approved baselines and plan: the H17 blueprint, the production protocol, the repository operating rules, and the directive under which this suite was commissioned. They do not test whether the chapter is historically true in the abstract, and they do not test whether the sources are right. A scenario can only require that a value in the chapter equals the value in an approved baseline, or that a value with no baseline support is flagged instead of asserted. If a baseline value is itself wrong, these specs will faithfully protect the wrong value.

### 1.4 Baseline register

| Code | Baseline | Path | SHA-256 | Role in this suite |
| --- | --- | --- | --- | --- |
| `C-1` | GSD verify invariants | `work/DEEPAI-BDD-SPECKIT-GSD-COMMAND-SUITE.md` section 1 | `e3414d28be6eff74841f9a5aae9c7c8c3e50d131f2fa59c14234464e798f4751` | Dash, citation and build invariants |
| `C-2` | BDD acceptance patterns | same file, section 2 | same | Static HTML, text twin, no colour-only meaning |
| `C-3` | SpecKit station and Central India mandate | same file, section 3 | same | MP coverage and station architecture, read only as far as it does not impose the banned quartet (AGENTS.md 3.1 governs) |
| `B-S3` | Blueprint master evidence ledger and recorded disagreements | `work/topics/history-modern/blueprints/H17-DETAILED-TEACHING-BLUEPRINT.md` section 3 | `b56f424ab0e020028d74ea19c25ab5d1d4fb885d2880e449c3a454fe541b090a` | Expected date, name and sequence values for this suite |
| `B-S4` | Blueprint ordered explanation blocks, Block 4 | same file, section 4 | same | S4 content journey and transition |
| `B-S5` | Blueprint ordered explanation blocks, Block 5 | same file, section 4 | same | S5 content journey and transition |
| `B-V` | Blueprint visual blueprint, Visual 3 and Visual 4 | same file, section 5 | same | Cluster representation and timeline representation |
| `B-T` | Blueprint measurable transfer tests 1 to 3 | same file, section 7 | same | Transfer and pass/fail rubrics |
| `B-SY` | Blueprint syllabus anchor, MPPSC 2024 GS1 Unit 4 and Unit 5 | same file, section 2 | same | Why S4 and S5 carry the MP examination load |
| `A-2` | Repository rules on dash and technical checks | `AGENTS.md` section 2 | `c74158cfe689a0326a80f703630ef0eac61f73a9a872f7a159ba1f90507a1e0f` | Dash scope and the limits of technical evidence |
| `A-3.1` | Reader surface rules | same file, section 3.1 | same | Ban on the phase template, causal reasoning, no invented scenes |
| `A-3.2` | Visual and representation rules | same file, section 3.2 | same | Text equivalent, provenance, print and accessibility limits |
| `A-5` | Fail-closed integration rule | same file, section 5 | same | BLOCKED instead of PASS when evidence is missing |
| `FMT` | BDD and SpecKit suite format | `work/topics/history-modern/h17/H17-BDD-SPECS.md` | `55327280f5cf24a4aabfb66e4415674a0f2c9a78ded3a64a560c9cd714319476` | Format precedent only. Its claim IDs and station titles belong to a different H17 chapter and are not used here |
| `OWN` | The commissioning directive for this suite | this task brief | not a file | The nine mandated negative scenarios and the two-station scope |

### 1.5 Recorded baseline conflicts

These conflicts exist before any scenario runs. They are recorded so that a failure is not attributed to the chapter when the cause is the baseline.

| ID | Conflict | Effect on this suite |
| --- | --- | --- |
| `BC-1` | `B-S5` Block 5 item 3 says the rebels lacked access to the "locked state treasury". The station at the pin says the treasury at Lashkar was taken and used to pay the sepoys. The directive `OWN` requires the second version. | NEG-3 and S5-F3 are written to the station and to `OWN`. Until the blueprint clause is amended by the Architect, NEG-3 reports `BLOCKED_BASELINE_CONFLICT` rather than PASS, because the baseline contradicts itself |
| `BC-2` | `B-S3` gives Raja Shankar Shah as 74 years old. The station gives 70 years in two places (figure description and accessible twin). | S4-F3 is a real FAIL at the pin unless the Architect rules that 70 is the supported value and amends `B-S3`. The suite may not choose for the Architect |
| `BC-3` | `FMT` and `work/topics/history-modern/h17/H17-STATION-MAP.md` describe a different H17 chapter: their S4 is "Paramountcy and paper annexation" and their S5 is "The district state". Their claim seed IDs (`H17-S4-C01` to `H17-S5-C16`) do not describe the revolt chapter under test. | No scenario in this file may cite `FMT` or station map claim IDs as sourcing for a revolt claim. Sourcing must come from `B-S3` or from a claim ledger for this chapter, which does not exist in the repository at the pin |
| `BC-4` | `B-S3` writes the final stand place as Deohargarh. The station writes Devhargad ten times and Deohargarh twice. | S4-F6 is a real FAIL at the pin unless one spelling is adopted and the variant is declared once |

### 1.6 Verdict vocabulary

| Verdict | Meaning |
| --- | --- |
| `PASS` | The scenario ran, on a recorded hash, and every clause held. Only PASS closes a scenario |
| `FAIL` | The scenario ran and at least one clause did not hold. A FAIL must name the clause, the line or element, and the observed value |
| `BLOCKED` | A required piece of evidence does not exist, so the scenario cannot be closed. A BLOCKED scenario is not a PASS and may not be counted as one. Each BLOCKED result carries a code: `BLOCKED_LEDGER`, `BLOCKED_BASELINE_CONFLICT`, `BLOCKED_HASH_DRIFT`, `BLOCKED_TOOL` |
| `NOT_RUN` | The scenario was not executed. Every unexecuted scenario is reported under this verdict, never omitted from the report |

Partial credit does not exist. A scenario with five clauses and four passes is a FAIL.

---

## 2. Evidence and closing rules

### 2.1 Evidence classes

| Class | Definition | Who may close it |
| --- | --- | --- |
| `FILE` | A static property of the pinned bytes, read directly | Any executor, by reading the file |
| `CMD` | A command whose output decides the clause | Any executor, by running the command and recording stdout |
| `HUMAN` | A judgement that a command cannot make, made by a named reviewer against a written rubric in the scenario | A reviewer who is not the author of the station |
| `LEDGER` | A claim row with a verified locator in a claim ledger for this chapter | Claim auditor. At the pin there is no such ledger, so every LEDGER clause resolves to `BLOCKED_LEDGER` |

### 2.2 Standing rules for every CMD scenario

- Run from the repository root.
- Set `F` to the pinned file before running anything: `F=work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`
- Record `sha256sum "$F"` in the result line.
- Record the exact command text in the result line. A result without the command is not a result.

### 2.3 The shared commands

C0, dash and non-ASCII scan of this specification file:

```
python -c "
import sys
s=open('work/topics/history-modern/avd/H17-S4-S5-ACCEPTANCE-SPECS.md',encoding='utf-8').read()
print('U+2014',s.count('\u2014'),'U+2013',s.count('\u2013'),'nonascii',sorted({c for c in s if ord(c)>127}))"
```

C1, splice the two stations and print sizes and word counts:

```
python -c "
import re
s=open('$F',encoding='utf-8').read()
i4=s.index('id=\"h17-s4\"'); i5=s.index('id=\"h17-s5\"'); i6=s.index('id=\"h17-s6\"')
for n,seg in (('S4',s[i4:i5]),('S5',s[i5:i6])):
    print(n,len(seg),len(re.sub('<[^>]+>',' ',seg).split()))"
```

C2, dash and non-ASCII scan of the chapter, whole file:

```
python -c "
s=open('$F',encoding='utf-8').read()
print('U+2014',s.count('\u2014'),'U+2013',s.count('\u2013'),'nonascii',sorted({c for c in s if ord(c)>127}))"
```

C3, banned template token scan, whole file. The five tokens are counted anywhere. The bare word phase is counted only inside a class attribute, because the word also occurs legitimately in prose such as "the last phase of the war":

```
python -c "
import re
s=open('$F',encoding='utf-8').read()
for t in ('phase-trigger','phase-mech','phase-mechanism','phase-outcome','phase-trap'):
    print(t,s.count(t))
print('phase_in_class',len(re.findall(r'class=\"[^\"]*phase',s)))"
```

C4, structure of one station (ids, headings, static surface, paragraphs):

```
python -c "
import re
s=open('$F',encoding='utf-8').read()
i=s.index('id=\"h17-s4\"'); j=s.index('id=\"h17-s5\"'); k=s.index('id=\"h17-s6\"')
seg=s[i:j]
print('ids',re.findall(r'<section[^>]*id=\"([^\"]+)\"',s))
print('headings',[(m.group(1),re.sub('<[^>]+>','',m.group(2))[:60]) for m in re.finditer(r'<(h2|h3|h4)[^>]*>(.*?)</\1>',seg,re.S)])
print('script',seg.count('<script'),'canvas',seg.count('<canvas'),'inline-on',len(re.findall(r'\son[a-z]+=',seg)))
print('external',re.findall(r'(?:src|href|action|data)=\"(?:[a-z]+:|//)',seg))
print('p',seg.count('<p '),'lead',seg.count('concept-lead'))"
```

C5, figure inventory, ids, twins and drawable geometry, whole file:

```
python -c "
import re
s=open('$F',encoding='utf-8').read()
for m in re.finditer(r'<figure[^>]*>(.*?)</figure>',s,re.S):
    body=m.group(1)
    fid=re.search(r'<figure[^>]*id=\"([^\"]+)\"',s[m.start():m.start()+200])
    svg=re.search(r'<svg.*?</svg>',body,re.S)
    inner=svg.group(0) if svg else ''
    shapes=len(re.findall(r'<(rect|circle|line|path|polygon|polyline|ellipse|image|use)\b',inner))
    texts=len(re.findall(r'<text\b',inner))
    twin=('svg-fallback' in body) or ('accessible-twin' in body)
    print(fid.group(1) if fid else 'NO_ID','shapes',shapes,'texts',texts,'twin',twin)"
```

C6, table inventory, captions, shape and following note, whole file:

```
python -c "
import re
s=open('$F',encoding='utf-8').read()
for m in re.finditer(r'<table[^>]*>.*?</table>',s,re.S):
    t=m.group(0)
    cls=re.search(r'<table[^>]*class=\"([^\"]*)\"',t)
    body=re.search(r'<tbody>(.*?)</tbody>',t,re.S)
    th=len(re.findall(r'<th\b',t)); td=len(re.findall(r'<td\b',t))
    brow=len(re.findall(r'<tr\b',body.group(1))) if body else 0
    firstrow=len(re.findall(r'<t[dh]\b',body.group(1).split('</tr>')[0])) if body else 0
    after=s[m.end():m.end()+400]
    print('class',cls.group(1) if cls else 'NONE','caption',bool(re.search(r'<caption',t)),'thead_th',th,'body_rows',brow,'first_row_cells',firstrow,'td',td,'colspan',t.count('colspan'),'note_after','table-note' in after)"
```

C7, id resolution and duplicate ids, whole file:

```
python -c "
import re,collections
s=open('$F',encoding='utf-8').read()
ids=re.findall(r'\sid=\"([^\"]+)\"',s)
d=[k for k,v in collections.Counter(ids).items() if v>1]
print('ids',len(ids),'distinct',len(set(ids)),'duplicates',d)
for m in re.finditer(r'aria-labelledby=\"([^\"]+)\"',s):
    print([t for t in m.group(1).split() if t not in set(ids)])"
```

C8, SVG text versus text twin parity for one figure id. Parity is compared by date, by number and by proper noun, not by whole line, because an SVG breaks a sentence across several text elements while a twin reflows it, and a twin is allowed to reword. The proper-noun list is a screening list for the human clause: each flagged word is inspected, and a flagged word that is a place name, a leader name or a number is a parity defect, while figure chrome such as a column header is not:

```
python -c "
import re,sys
fid=sys.argv[1]
s=open('$F',encoding='utf-8').read()
body=re.search(r'<figure[^>]*id=\"'+fid+r'\".*?</figure>',s,re.S).group(0)
svg=re.search(r'<svg.*?</svg>',body,re.S).group(0)
twin=re.search(r'(?:svg-fallback|accessible-twin).*',body,re.S).group(0)
svgt=re.sub('<[^>]+>',' ',' '.join(re.findall(r'<text[^>]*>(.*?)</text>',svg,re.S)))
twt=re.sub('<[^>]+>',' ',twin)
norm=lambda x: re.sub(r'[^a-z0-9 ]',' ',re.sub(r'\s+',' ',x.lower()))
a,b=norm(svgt),norm(twt)
low=twt.lower()
names=sorted({w for w in re.findall(r'\b[A-Z][A-Za-z]{2,}\b',svgt) if w.lower() not in low})
nums=sorted({n for n in re.findall(r'\d+',svgt) if n not in re.findall(r'\d+',twt)})
mon='january february march april may june july august september october november december'.split()
d1=re.findall(r'\d{1,2} (?:'+'|'.join(mon)+r') \d{4}',a)
d2=re.findall(r'\d{1,2} (?:'+'|'.join(mon)+r') \d{4}',b)
print('svg_dates',len(d1),'twin_dates',len(d2))
print('dates_missing_in_twin',[d for d in d1 if d not in d2])
print('digits_missing_in_twin',nums)
print('proper_noun_screening',names)" fig-h17-s4-clusters
```

C9, dash and citation scan of station prose only, after stripping tags:

```
python -c "
import re
s=open('$F',encoding='utf-8').read()
i=s.index('id=\"h17-s4\"'); j=s.index('id=\"h17-s5\"'); k=s.index('id=\"h17-s6\"')
txt=re.sub('<[^>]+>',' ',s[i:k])
for pat in ('PDF page','PDF p','Spectrum','Krishna Reddy','the source states','it is important to note','needless to say','it is worth remembering'):
    print(pat,txt.count(pat))"
```

C10, date and quantity inventory of one station:

```
python -c "
import re,sys
n=sys.argv[1]
s=open('$F',encoding='utf-8').read()
i=s.index('id=\"h17-s4\"'); j=s.index('id=\"h17-s5\"'); k=s.index('id=\"h17-s6\"')
seg={'S4':s[i:j],'S5':s[j:k]}[n]
txt=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',seg))
mon='January|February|March|April|May|June|July|August|September|October|November|December'
full=re.findall(r'\b\d{1,2}\s+(?:'+mon+r')\s+\d{4}\b',txt)
my=re.findall(r'\b(?:'+mon+r')\s+\d{4}\b',txt)
yrs=re.findall(r'\b1[6-9]\d{2}\b',txt)
qty=re.findall(r'\b(?:\d[\d,]*|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|hundred|thousand|lakh)\b[\w-]*\s*(?:thousand|lakh|miles?|days?|years?|old|fighters|sepoys|troops|men|rupees|guns)?',txt)
print('full_dates',len(full),'month_year',len(my),'years',len(yrs),'quantities',len(qty))
print('distinct_years',sorted(set(yrs)))" S4
```

---

## 3. Structural scenarios

```gherkin
@structural @s4 @p0
Feature: S4 structural contract
  The station must exist once, open as a station, carry its own heading, and
  keep the static reading surface that the chapter promises.

  Background:
    Given the pinned chapter file is open read only
    And the S4 boundary is the section element with id h17-s4

  Scenario: S4-S1 The S4 station exists once and is labelled and numbered
    When the executor splices the S4 section
    Then the section carries class "station"
    And the section contains a p.station-id whose text begins "Station H17-S4 |"
    And the section contains exactly one h2 and its text begins "4. "
    And the string id="h17-s4" occurs exactly once in the whole file
    And the S4 section ends before the string id="h17-s5"

  Scenario: S4-S2 The S4 heading architecture is continuous
    When the executor lists every h2, h3 and h4 inside S4 in document order
    Then there is exactly one h2 and it is the first heading
    And no heading level is skipped at any point
    And every h3 is followed by at least one paragraph, list or figure before the next heading
    And no heading is empty or a bare label with fewer than three words

  Scenario: S4-S3 The S4 reading surface is static
    When the executor inspects the section source
    Then there are 0 script elements and 0 canvas elements
    And there are 0 inline event handler attributes of any name
    And there are 0 iframe, object, embed, link, form and input elements
    And there are 0 javascript: references and 0 protocol URLs in src, href, action or data attributes
    And every teaching statement remains available with JavaScript disabled

  Scenario: S4-S4 The S4 comparison table is complete
    When the executor inspects the tables inside S4
    Then S4 contains exactly one table with class "spine-table"
    And that table has a caption element whose text names "Table H17-S4"
    And the caption precedes the thead
    And the thead has 5 header cells
    And the tbody has 5 rows and every row has 5 cells
    And no row uses colspan or rowspan
    And a paragraph with class "table-note" follows the closing table tag

  Scenario: S4-S5 The S4 argument is framed at both ends
    When the student reads S4 from its opening to its close
    Then the section contains exactly one p.concept-lead before the first h3
    And the concept-lead states a regional claim that the rest of the station must support
    And the last h3 in S4 is a synthesis subsection rather than a new case
    And the first paragraph of that synthesis names the absence of a common command as the regional conclusion
```

Evidence that closes each S4 structural scenario:

| Scenario | Closing evidence |
| --- | --- |
| S4-S1 | CMD C4 plus C7. The audit's check 5 result is not evidence here, because it was bound to an older hash |
| S4-S2 | CMD C4 heading list, then a FILE inspection of each h3's following element. The "three words" clause is a FILE count |
| S4-S3 | CMD C4 static counters, whole section |
| S4-S4 | CMD C6 restricted to S4, plus a FILE check that the caption text contains the literal string `Table H17-S4` |
| S4-S5 | CMD C4 for the lead count, then HUMAN: the reviewer confirms the closing h3 is a synthesis and quotes the sentence that names the missing command |

```gherkin
@structural @s5 @p0
Feature: S5 structural contract
  The climax station must exist once, hold the same static surface, carry the
  comparative balance sheet, and hand the reader onward without narrating the
  next station.

  Background:
    Given the pinned chapter file is open read only
    And the S5 boundary is the section element with id h17-s5

  Scenario: S5-S1 The S5 station exists once and is labelled and numbered
    When the executor splices the S5 section
    Then the section carries class "station"
    And the section contains a p.station-id whose text begins "Station H17-S5 |"
    And the section contains exactly one h2 and its text begins "5. "
    And the string id="h17-s5" occurs exactly once in the whole file
    And the S5 section ends before the string id="h17-s6"

  Scenario: S5-S2 The S5 heading architecture is continuous
    When the executor lists every h2, h3 and h4 inside S5 in document order
    Then there is exactly one h2 and it is the first heading
    And no heading level is skipped at any point
    And every h3 is followed by at least one paragraph, list, table or figure before the next heading
    And no heading is empty or a bare label with fewer than three words

  Scenario: S5-S3 The S5 reading surface is static
    When the executor inspects the section source
    Then there are 0 script elements and 0 canvas elements
    And there are 0 inline event handler attributes of any name
    And there are 0 iframe, object, embed, link, form and input elements
    And there are 0 javascript: references and 0 protocol URLs in src, href, action or data attributes

  Scenario: S5-S4 The S5 balance-sheet table is complete
    When the executor inspects the tables inside S5
    Then S5 contains exactly one table with class "spine-table"
    And that table has a caption element whose text names "Table H17-S5"
    And the thead has 4 header cells
    And the tbody has 6 rows and every row has 4 cells
    And no row uses colspan or rowspan
    And a paragraph with class "table-note" follows the closing table tag

  Scenario: S5-S5 The S5 close hands over instead of narrating S6
    When the student reads the final paragraph of S5
    Then that paragraph states that Company rule ended and the Crown took over
    And it names the next station as the place where the reconstruction is explained
    And it contains no statute name, no date after 1859, and no defined office title such as Secretary of State, Council of India or Viceroy
```

Evidence that closes each S5 structural scenario:

| Scenario | Closing evidence |
| --- | --- |
| S5-S1 | CMD C4 with the S5 boundary, plus C7 for the single occurrence |
| S5-S2 | CMD C4 heading list, then FILE inspection of the element after each h3 |
| S5-S3 | CMD C4 static counters |
| S5-S4 | CMD C6 restricted to S5, plus FILE check for the literal `Table H17-S5` |
| S5-S5 | FILE read of the last paragraph, plus CMD C9 and a FILE scan showing 0 statute names in that paragraph. HUMAN confirms the hand-over clause |

---

## 4. Factual constraint scenarios

These scenarios do not test historical truth. They test whether the chapter's stated values equal the values in an approved baseline, whether the same value is used on every surface inside the station, and whether a value with no baseline or ledger support is flagged rather than asserted.

```gherkin
@factual @s4 @p0
Feature: S4 factual constraints

  Background:
    Given the pinned chapter file is open read only
    And the baseline register in section 1.4 is open
    And a value is BASELINE if it equals B-S3, SOURCED if it has a verified ledger row, ESTIMATE if the prose hedges it as an estimate, and TRADITION if the prose labels it as later tradition

  Scenario: S4-F1 Madhya Pradesh is presented as a present-day convenience, not a unit of 1857
    When the student reads the opening subsection of S4
    Then the chapter states that the state of Madhya Pradesh did not exist in 1857
    And it names the three kinds of political space: directly administered districts, treaty-bound princely states, and political agencies
    And it does not present Madhya Pradesh as a single administrative unit of 1857
    And it does not invent a provincial capital, a governor or a boundary for Madhya Pradesh in 1857

  Scenario: S4-F2 The Garha-Mandla chronology is one chronology on every surface
    When the executor extracts the arrest, execution and mutiny values
    Then the prose gives the arrest at Purwa as 14 September 1857
    And the prose gives the execution at Jabalpur as 18 September 1857
    And the prose gives the 52nd Native Infantry mutiny as the same night
    And the Table H17-S4 row for Garha-Mandla carries the same three values
    And the figure text twin for the Shankar Shah figure carries the same three values
    And all three values equal B-S3

  Scenario: S4-F3 The age of Raja Shankar Shah equals the baseline value or is removed
    When the executor extracts every age value attached to Shankar Shah in S4
    Then the number of distinct age values is 1
    And that value equals the B-S3 value of 74 years
    Or the age is removed from every surface
    And no surface gives a different age from another surface

  Scenario: S4-F4 The Ramgarh succession chain and the Court of Wards are stated
    When the student reads the Ramgarh subsection
    Then the chapter states that Raja Lakshman Singh of Ramgarh was succeeded by his son Raja Vikramaditya Singh
    And it states that Vikramaditya Singh had become incapable of managing the state
    And it states that he died leaving the minor sons Aman Singh and Sher Singh
    And it names the Court of Wards and explains in the same passage that the Court took over the property of a ruler judged incapable of managing it
    And it states that the Court installed its own manager, a British tehsildar
    And it states that Avantibai was Vikramaditya's widow
    And no sentence makes Avantibai the widow of Lakshman Singh, the daughter of Vikramaditya, or the ruler by direct inheritance

  Scenario: S4-F5 The Ramgarh numbers and the manner of death are marked
    When the executor extracts the force size and the death date
    Then the force of four thousand is presented as an estimate, by a hedge such as "usually estimated"
    And the death date is 20 March 1858 and equals B-S3
    And the manner of death either follows one baseline account or states that the accounts differ
    And where the accounts differ, the difference is stated once and not resolved by silence
    And the Kheri action with Lieutenant Waddington is named

  Scenario: S4-F6 The final stand place has one spelling or a declared variant
    When the executor extracts every spelling of the final stand place in S4
    Then exactly one spelling is used in the reading prose, the figure text twin and the SVG text
    And if a second spelling appears in a figure caption, the variant is declared once in the prose
    And the spelling used equals the B-S3 spelling Deohargarh, or the divergence is recorded and adjudicated

  Scenario: S4-F7 The Indore sequence keeps the ruler's ambiguity
    When the student reads the Malwa subsection
    Then the attack on the Residency is dated 1 July 1857
    And Saadat Khan and Bhagirath Silawat are named as Holkar service officers
    And the withdrawal of Colonel H.M. Durand towards Sehore is stated
    And Tukojirao Holkar II is described as ambiguous, neither declaring for the rebels nor saving the Residency
    And no sentence states that the Maharaja declared for the rebels, joined them, or ordered the attack

  Scenario: S4-F8 The Nimar leadership is dated and separated from later resistance
    When the student reads the Nimar subsection
    Then Khajya Nayak and Bhima Nayak are named as the leaders of the 1858 fighting
    And the action at Ambapani is dated 11 April 1858
    And Tantia Bhil is placed in the 1870s and 1880s and is excluded from the 1857 and 1858 narrative
    And no sentence places Tantia Bhil at Ambapani or in any 1857 event

  Scenario: S4-F9 The Rahatgarh and Bundelkhand values equal the baseline
    When the executor extracts the Rahatgarh and Bundelkhand values
    Then the siege of Rahatgarh is dated 24 to 28 January 1858
    And the hanging of Fazil Mohammad Khan over the gateway is dated 29 January 1858
    And the escape of Adil Mohammad Khan into the Panna and Sagar country is stated
    And Raja Bakhtawar Singh of Shahgarh and Raja Mardan Singh of Banpur are both named as Jhansi's allies
    And the name variant Bakhtavali, where used, is attached to Shahgarh and to no other place
    And Charkhari is named as the Bundelkhand state that stayed with the British
    And every value in this scenario equals B-S3 or carries a SOURCED ledger row

  Scenario: S4-F10 The Jhansi annexation date used in S4 is 1854
    When the student reads the sentence that introduces Jhansi in S4
    Then the annexation is dated 1854
    And no sentence in S4 says that Jhansi was annexed in 1853
    And the chapter does not present the 1853 death of Gangadhar Rao as the annexation date without distinguishing death from annexation

  Scenario: S4-F11 The S4 prose carries no citation spam and no source talk
    When the executor scans the S4 reading prose
    Then there are 0 occurrences of "PDF page"
    And there are 0 parenthetical source citations
    And there are 0 occurrences of "Spectrum", "Krishna Reddy" and "the source states"
    And there are 0 occurrences of "it is important to note", "needless to say" and "it is worth remembering"
    And every source locator for an S4 claim lives outside the reading prose
```

Evidence that closes each S4 factual scenario:

| Scenario | Closing evidence |
| --- | --- |
| S4-F1 | HUMAN read of the opening subsection against the three named spaces, plus FILE scan for an invented capital, governor or boundary |
| S4-F2 | CMD C8 on `fig-h17-img-01`, CMD C6 for the table, and a value comparison with B-S3. The truth clause needs a LEDGER row, which does not exist, so the scenario is `BLOCKED_LEDGER` even when the three surfaces agree |
| S4-F3 | CMD C10 on S4 for age tokens, then comparison with B-S3. At the pin this fails, see BC-2 |
| S4-F4 | FILE read of the Ramgarh subsection for the five clauses, plus HUMAN confirmation that no clause is reassigned. The sourcing clause is `BLOCKED_LEDGER` |
| S4-F5 | CMD C10 on S4, FILE read for the hedge, and B-S3 comparison for 20 March 1858 |
| S4-F6 | CMD C10 on S4 for place-name tokens, plus a FILE scan of the caption. At the pin this fails, see BC-4 |
| S4-F7 | FILE read of the Malwa subsection, plus B-S3 comparison for 1 July 1857 and for the ambiguous stance |
| S4-F8 | FILE read of the Nimar subsection, plus CMD C10 for the date and a FILE scan of every Tantia Bhil occurrence. Overlaps NEG-1 by design |
| S4-F9 | CMD C10 on S4 and B-S3 comparison for the three dates and the three names, plus a FILE scan for the place attached to Bakhtavali |
| S4-F10 | FILE read of the Jhansi sentence in S4, plus CMD C10 year tokens showing 0 occurrences of 1853 in S4 |
| S4-F11 | CMD C9 on the S4 to S5 span |

```gherkin
@factual @s5 @p0
Feature: S5 factual constraints

  Background:
    Given the pinned chapter file is open read only
    And the baseline register in section 1.4 is open

  Scenario: S5-F1 The Jhansi collapse and breakout are one sequence
    When the student reads the opening subsection of S5
    Then the Betwa action is dated 1 April 1858 and described as the defeat of the relieving force
    And the breach at Jhansi is dated 3 April 1858
    And the night breakout towards Kalpi is stated and includes the adopted son Damodar Rao
    And the same dates are used in the timeline figure and in its text twin
    And no sentence says that the Rani was captured, surrendered, or died at Jhansi

  Scenario: S5-F2 The Kalpi coalition is defined before it is used
    When the student reads the subsection on Kalpi
    Then the survivors of Jhansi, Kanpur and Bundelkhand are named as the components of the force
    And the force is described as trained soldiers without a state
    And the defeat at Kunch and Kalpi is placed in May 1858
    And the three options open to the coalition are stated: disperse, march south, or seize a state
    And no sentence presents the coalition as a government or as a national army

  Scenario: S5-F3 The Gwalior treasury at Lashkar is seized and pays the troops
    When the student reads the subsection on 1 June 1858
    Then the city and fortress are dated 1 June 1858
    And the defection of the Gwalior contingent at Morar is stated
    And the treasury at Lashkar is described as taken by the rebels
    And the treasury money is described as distributed to rebel sepoys as pay and arrears, with bonuses for those who had fought at Jhansi and Kalpi
    And the station states that the payment is what restored the coalition as an army
    And no sentence describes the treasury as locked, sealed, withheld, emptied by the British, removed, or otherwise unavailable to the rebels

  Scenario: S5-F4 The flight of Scindia explains a political loss, not a financial one
    When the student reads the paragraphs on Scindia and Dinkar Rao
    Then their departure to the British at Agra is stated
    And the consequence drawn is the loss of legitimacy, recognition and administrative machinery
    And the consequence drawn is not the loss of the treasury or of the pay the sepoys had already received
    And no sentence says that the flight deprived the rebels of the treasury, the money, or their pay
    And the station does not present the flight as the moment the rebels ran out of money

  Scenario: S5-F5 The timeline title span matches the dates it describes
    When the executor extracts the timeline figure title and its date range
    Then the number of months implied by the title equals the number of months between the first and last marker dates, plus or minus one month for inclusive counting
    And the title and the figure description state the same span
    And the prose claim about the length of Tatya Tope's campaign uses the same span in its own terms
    And no surface states a span that contradicts another surface in the same station

  Scenario: S5-F6 The June 1858 counter-offensive dates and the Rose line are handled correctly
    When the executor extracts the June 1858 values
    Then Morar is cleared on 16 June 1858
    And the action at Kotah-ki-Serai is dated 17 June 1858
    And the death of Rani Lakshmibai is dated 18 June 1858
    And Gwalior is retaken on 20 June 1858
    And the duration from seizure to recovery is stated as twenty days and is consistent with an inclusive count from 1 June to 20 June
    And the Rose assessment is attributed as a despatch credit, without quotation marks around a wording the despatch may not carry
    And the sentence "the only man among them" is treated as a later retelling, not as a line from the despatch

  Scenario: S5-F7 The Tatya Tope end sequence equals the baseline
    When the executor extracts the capture and execution values
    Then the capture in the Paron forest is dated 7 April 1859
    And Man Singh of Narwar is named as the betrayer and his motive is given as the recovery of a confiscated estate
    And the court martial at Shivpuri is dated 15 and 16 April 1859
    And the hanging at Shivpuri is dated 18 April 1859
    And every value in this scenario equals B-S3

  Scenario: S5-F8 The end of Nana Saheb is left unverified
    When the student reads the paragraph on Nana Saheb
    Then the station states that his end is obscure
    And it states that reports of his going to Nepal cannot be verified in the same detail
    And no sentence states his death place, death date or burial as an established fact
    And no sentence invents his presence at Gwalior, or a coronation at Gwalior at which he was physically present

  Scenario: S5-F9 The historiographical positions are attributed and not invented
    When the student reads the historiography subsection
    Then the colonial reading is attributed to named writers, including Sir John Kaye
    And the nationalist reading is attributed to V.D. Savarkar with the year 1909
    And the agrarian reading is attributed to named writers, including S.B. Chaudhuri and Eric Stokes
    And the middle position is attributed to S.N. Sen with the title of his work
    And the denial of national war is attributed to R.C. Majumdar with the title of his work
    And no quotation marks are used around a wording that has no ledger locator
    And no position is presented as the unanimous view of historians
```

Evidence that closes each S5 factual scenario:

| Scenario | Closing evidence |
| --- | --- |
| S5-F1 | CMD C8 on `fig-h17-s5-timeline`, CMD C10 on S5, and a FILE read for Damodar Rao. The truth clause is `BLOCKED_LEDGER` because B-S3 does not carry the Betwa or the breach date |
| S5-F2 | FILE read of the Kalpi subsection. Truth clause `BLOCKED_LEDGER` |
| S5-F3 | CMD keyword scan on S5 for "locked", "seal", "withh", "empt", "Lashkar" and "treasury", plus a FILE read. Closes as `BLOCKED_BASELINE_CONFLICT` until BC-1 is adjudicated. Overlaps NEG-3 |
| S5-F4 | The same keyword scan as S5-F3, restricted to the paragraphs that name Scindia and Agra, plus a HUMAN read of the inference drawn |
| S5-F5 | CMD C10 on S5 for the title and marker tokens, plus a FILE arithmetic check. At the pin this fails on the figure title |
| S5-F6 | CMD C10 on S5, a FILE arithmetic check for twenty days, and a FILE quote-mark scan around the Rose sentence. B-S3 comparison for 16 June and 17 to 18 June |
| S5-F7 | CMD C10 on S5 and B-S3 comparison for all four values |
| S5-F8 | FILE read of the Nana Saheb paragraph, plus a CMD scan for "Nepal" and for any death date attached to him |
| S5-F9 | FILE read of the historiography subsection, CMD scan for quotation marks in that subsection, and B-S3 disagreement 5 comparison |

---

## 5. Teaching and transfer scenarios

These scenarios are HUMAN checks with written rubrics. A command cannot make them. A reviewer who wrote the station may not close them, and a model that authored the station may not role-play the reviewer.

```gherkin
@teaching @s4 @p0
Feature: S4 teaching and transfer

  Background:
    Given a reviewer who did not write S4
    And the student has no teacher beside the chapter

  Scenario: S4-T1 The regional difficulty is explained by structure, not by ferocity
    When the reviewer reads the S4 concept-lead and the first two subsections
    Then the explanation of why Central India was the hardest theatre rests on the number of separate political projects, the absence of a single rebel government, the terrain, and the composition of local society
    And no sentence attributes the duration or difficulty of the war to the personal ferocity of named individuals
    And the reviewer can state the mechanism back in one sentence without using the word "brave"

  Scenario: S4-T2 Every S4 subsection carries a cause and a consequence
    When the reviewer takes each h3 subsection of S4 in turn
    Then that subsection names the grievance, names the instrument or decision that produced it, and states what changed as a result
    And no subsection is a bare sequence of events with no mechanism
    And no subsection is a moral judgement with no institutional consequence
    And the reviewer records one sentence per subsection as the mechanism sentence

  Scenario: S4-T3 The blueprint transfer test for the four MP leaders is answered from S4
    Given the student has read S4 once, with the chapter closed
    When the student is given four names, Rani Avantibai, Saadat Khan, Shankar Shah and Fazil Mohammad Khan
    Then the student maps Avantibai to Ramgarh or Mandla, Kheri, and the final stand in March 1858
    And the student maps Saadat Khan to Indore, the Residency assault of July 1857, and the flight of the Resident
    And the student maps Shankar Shah to Garha-Mandla or Jabalpur, the verses and the cannon execution of 18 September 1857
    And the student maps Fazil Mohammad Khan to Rahatgarh, the siege of January 1858, and the hanging at the fort gate
    And the student does not confuse Avantibai with Lakshmibai
    And the student does not place any of the four in a different district from the one S4 gives

  Scenario: S4-T4 The station supports the agrarian reading without overclaiming a national war
    When the reviewer reads the S4 closing synthesis
    Then the station supplies at least four distinct grievance types from the region: resumed estates, Court of Wards administration, forest and revenue claims, and uncertain state pay
    And the station states that the aims were restorative rather than constructive
    And the station does not claim a common programme, a common command or a national plan
    And the station does not reduce the rebellion to the cartridge
    And the reviewer can cite one MP case in which the cartridge played no part

  Scenario: S4-T5 A reader without a teacher meets no unexplained institution
    When the reviewer reads S4 as a first-time learner
    Then every colonial institution named in S4 is either defined in plain words at first use or explained by the sentence that contains it
    And the defined terms include Court of Wards, political agency, tehsildar, jagirdar and contingent
    And no paragraph assumes the reader has read S1 to S3
    And the reviewer records any term that forced a lookup
```

Evidence that closes each S4 teaching scenario:

| Scenario | Closing evidence |
| --- | --- |
| S4-T1 | HUMAN, named independent reviewer, rubric above, with the mechanism sentence quoted in the result |
| S4-T2 | HUMAN, one mechanism sentence recorded per h3. A subsection with no mechanism sentence is a FAIL |
| S4-T3 | HUMAN, fresh reader, closed book, four-row answer sheet scored against the rubric. The blueprint rubric applies: any district mismatch, or the Avantibai and Lakshmibai confusion, is a FAIL |
| S4-T4 | HUMAN, with the four grievance types and the no-common-command clause each quoted or located |
| S4-T5 | HUMAN, with the list of terms that forced a lookup recorded verbatim |

```gherkin
@teaching @s5 @p0
Feature: S5 teaching and transfer

  Background:
    Given a reviewer who did not write S5

  Scenario: S5-T1 Gwalior is presented as a calculation before it is narrated
    When the reviewer reads the subsection titled on Gwalior
    Then the station states the three requirements of the coalition before describing the march: a fortress, a treasury, and an army that could change sides
    And the station states the judgement the rebels made about the Gwalior court
    And the station states that the judgement was right about the army and wrong about the court
    And the seizure is not presented as a desperate gesture or as an accident

  Scenario: S5-T2 The twenty days are used as a measurement, not as a flourish
    When the reviewer reads the paragraph that closes the June 1858 sequence
    Then the duration is used to argue a difference between resources and administration
    And the argument names what the rebels did not obtain: administration, credit and allies
    And the sentence does not treat speed alone as proof of British virtue or rebel cowardice

  Scenario: S5-T3 The blueprint historiography transfer test is answered
    Given the student has read S5 once, with the chapter closed
    When the student is asked to contrast the colonial reading of Kaye with the assessment of S.N. Sen
    Then the answer gives Kaye's reading as a military mutiny produced by religious panic, without popular support and without leadership
    And the answer gives Sen's position as beginning in a fight for religion and ending as a war for independence, while lacking national unity
    And the answer does not claim that historians agree on a single interpretation
    And the answer does not attribute a modern national or socialist programme to the rebels

  Scenario: S5-T4 The failure argument is structural and comparative
    When the reviewer reads the closing argument of S5
    Then the failure is explained through named dimensions such as war aims, command, money, movement and information, allies, and legitimacy
    And no single cause is offered as sufficient
    And no sentence explains the outcome by cowardice, by British virtue, or by divine will
    And the table and the prose argue the same position

  Scenario: S5-T5 The station contains no invented scene, speech or interior
    When the reviewer scans S5 for quoted speech, imagined rooms, imagined gestures and invented thoughts
    Then there are 0 invented quotations attributable to a named person
    And there are 0 imagined scenes inside the fortress, the palace or the Residency
    And there are 0 invented thoughts or feelings attributed to Scindia, Dinkar Rao, Lakshmibai or Tatya Tope
    And every sensory or physical detail offered is a sourced object such as a treasury, a contingent, a despatch or a court martial record
    And the cremation, the betrayal and the refusal to implicate others are stated as reported facts, not as reconstructed dialogue
```

Evidence that closes each S5 teaching scenario:

| Scenario | Closing evidence |
| --- | --- |
| S5-T1 | HUMAN, with the three requirements and the court judgement each quoted |
| S5-T2 | HUMAN, with the argument sentence quoted, plus CMD arithmetic from S5-F6 for the twenty days |
| S5-T3 | HUMAN, fresh reader, closed book, scored against the blueprint rubrics for transfer test 3 |
| S5-T4 | HUMAN, with the six table dimensions matched to the prose argument |
| S5-T5 | HUMAN scan, plus CMD scan of S5 for quotation marks and for first-person or thought verbs |

---

## 6. Representation and accessibility scenarios

```gherkin
@representation @s4 @p0
Feature: S4 representations

  Background:
    Given the pinned chapter file is open read only
    And the S4 figures are the Shankar Shah figure, the Avantibai figure, the Indore Residency figure and the cluster diagram

  Scenario: S4-R1 Every S4 figure has an id and an adjacent text twin
    When the executor inspects each figure element inside S4
    Then every figure has a non-empty id attribute
    And every figure id is unique in the whole file
    And every figure contains either a div with class "svg-fallback" or a div with class "accessible-twin" carrying table or list content
    And the text twin sits inside the same figure element as the SVG

  Scenario: S4-R2 The cluster diagram twin carries the same content as the diagram
    When the executor compares the SVG text items of the cluster diagram with its twin
    Then every place name written in the SVG appears in the twin
    And every date written in the SVG appears in the twin
    And every leader name written in the SVG appears in the twin
    And the twin does not introduce a date, place or leader that the SVG does not carry
    And the twin states the comparison the diagram draws, not only its parts

  Scenario: S4-R3 No S4 figure is an empty shell presented as a delivered representation
    When the executor counts the drawable primitives in each S4 SVG
    Then every SVG that carries the figure's information contains at least one drawable primitive and at least one text element
    Or the figure carries an explicit marker that it is a placeholder awaiting an asset, and the result records it as not delivered
    And a figure whose SVG holds only a title and a description is not counted as a satisfied representation
    And a figure whose twin carries all the meaning while the graphic is empty is reported as a placeholder, not as an accessible figure

  Scenario: S4-R4 Cluster identity does not rest on colour alone
    When the reviewer covers all colour information
    Then each cluster is identified by a letter and a name in words
    And each cluster's places, dates and leaders are readable as words
    And no distinction that a reader needs rests only on a fill or a stroke value
    And any decorative emphasis without a legend is recorded as decoration, not as information

  Scenario: S4-R5 The S4 twin tables are structured
    When the executor inspects the twin tables inside S4 figures
    Then every twin table has a caption element
    And every twin table has a thead with header cells
    And no cell in a twin table is empty
    And each row can be read as a sentence without the graphic
```

Evidence that closes each S4 representation scenario:

| Scenario | Closing evidence |
| --- | --- |
| S4-R1 | CMD C5 for ids, primitives and twin presence, plus CMD C7 for id uniqueness |
| S4-R2 | CMD C8 on `fig-h17-s4-clusters`, then a FILE read of the twin for the comparison clause |
| S4-R3 | CMD C5 primitives count. At the pin three S4 figures carry 0 primitives, so this fails |
| S4-R4 | CMD inspection of fill and stroke values, plus HUMAN monochrome reading of the listed words |
| S4-R5 | CMD C6 restricted to the twin tables inside S4 |

```gherkin
@representation @s5 @p0
Feature: S5 representations

  Background:
    Given the pinned chapter file is open read only
    And the S5 figures are the Gwalior fort figure, the final-phase timeline and the Tatya Tope figure

  Scenario: S5-R1 Every S5 figure has an id and an adjacent text twin
    When the executor inspects each figure element inside S5
    Then every figure has a non-empty id attribute that is unique in the file
    And every figure contains a text twin inside the same figure element
    And every SVG carries role="img" and an aria-labelledby that resolves to an existing title id and an existing description id

  Scenario: S5-R2 The timeline twin is complete and ordered
    When the executor compares the timeline markers with the twin
    Then the number of marker items in the twin equals the number of date markers in the SVG
    And every marker date in the SVG appears in the twin
    And every twin item carries a date and an event
    And the twin preserves chronological order
    And the twin states that marker spacing is schematic

  Scenario: S5-R3 No S5 figure is an empty shell presented as a delivered representation
    When the executor counts the drawable primitives in each S5 SVG
    Then the timeline SVG contains at least one line and several markers
    And every illustration SVG either contains drawable content or is marked as a placeholder awaiting an asset
    And a figure whose SVG holds only a title and a description is reported as a placeholder, not as a delivered representation

  Scenario: S5-R4 Text in the S5 graphics stays legible at the chapter column width
    When the SVG is laid out at the chapter column width
    Then the effective rendered size of the smallest text is at least 8 px, or the figure is flagged
    And no text element is estimated to overrun its own containing box
    And the figure does not depend on its intrinsic pixel width to be read
    And the measurement method and its limits are recorded, and no rendering claim is made from arithmetic alone
```

Evidence that closes each S5 representation scenario:

| Scenario | Closing evidence |
| --- | --- |
| S5-R1 | CMD C5 plus CMD C7 for aria resolution |
| S5-R2 | CMD C8 on `fig-h17-s5-timeline`, plus a FILE count of ordered list items |
| S5-R3 | CMD C5. At the pin two S5 illustration figures carry 0 primitives, so this fails |
| S5-R4 | Arithmetic estimate from font size, viewBox width and column width, by the method of the technical audit check 9, recorded as an estimate. A real rendering proof belongs to a browser test, which this suite does not run |

---

## 7. Negative scenarios

Each scenario in this group is written so that it FAILS when the named defect returns. A PASS therefore means the defect is absent at the tested hash and no more than that. These are the regression guards for the two stations.

```gherkin
@negative @p0
Feature: Defect return guards

  Background:
    Given the pinned chapter file is open read only
    And the executor records the hash in every result

  Scenario: NEG-1 Tantia Bhil is never placed in 1857 or 1858
    When the executor lists every occurrence of Tantia Bhil, Tantya Bhil and the bare name Tantia in the file
    Then every occurrence sits inside a passage that separates him from the 1857 and 1858 fighting
    And every occurrence dates his career to the 1870s or 1880s, or later
    And no occurrence places him at Ambapani
    And no occurrence places him in any 1857 or 1858 event, list, table, figure or text twin
    And the 11 April 1858 action at Ambapani names Khajya Nayak and Bhima Nayak only

  Scenario: NEG-2 The Avantibai descent, the incapacity and the Court of Wards cannot be dropped
    When the executor and the reviewer check the Ramgarh passage
    Then Raja Vikramaditya Singh is named as the husband of Avantibai
    And he is named as the son of Raja Lakshman Singh
    And his incapacity to manage the state is stated in words
    And the Court of Wards is named and explained
    And the British tehsildar installed as manager is stated
    And the minor sons Aman Singh and Sher Singh are named
    And the scenario FAILS if any one of these six elements is missing, moved to another person, or replaced by a generic sentence about a widow's estate

  Scenario: NEG-3 The Gwalior treasury is seized and spent, and the flight is not made the cause of its loss
    When the executor scans S5 for statements about the treasury and the Scindia flight
    Then the station states that the treasury at Lashkar was taken by the rebels
    And the station states that the money paid the rebel sepoys
    And no sentence states that the treasury was locked, sealed, inaccessible, or kept from the rebels
    And no sentence states that the flight of Scindia and Dinkar Rao deprived the rebels of the treasury, of their money, or of their pay
    And no sentence states that the rebels were unpaid after the seizure
    And the scenario FAILS on any of these returns

  Scenario: NEG-4 Any em dash or en dash fails the file
    When the file is read as UTF-8
    Then the count of U+2014 is exactly 0
    And the count of U+2013 is exactly 0
    And the count of any code point above U+007F is 0
    And the scenario FAILS on any non-zero count, including one character in CSS, in SVG text or in an attribute value

  Scenario: NEG-5 Any banned phase template class fails the file
    When the executor scans the file for the literal strings phase-trigger, phase-mech, phase-mechanism, phase-outcome and phase-trap
    Then every count is exactly 0
    And the count of the word phase inside any class attribute is exactly 0
    And the word phase in ordinary prose is not treated as a defect, because it is a normal English word
    And the scenario FAILS on any non-zero count in either of the two checks above
    And this check does not accept a renamed variant as a pass: see NEG-10

  Scenario: NEG-6 An unsourced number or date is flagged, never silently accepted
    When the executor extracts every full date, month and year, historical year and quantified assertion in S4 and S5
    Then every extracted value is classified as BASELINE against B-S3, SOURCED by a ledger row, ESTIMATE with the hedge present in the prose, TRADITION with the label present in the prose, or REMOVED
    And every value marked ESTIMATE is described in the prose as an estimate
    And every value marked TRADITION is described in the prose as later tradition
    And no value remains unclassified
    And the scenario FAILS if any value is asserted as fact with no baseline value, no ledger row, no hedge and no tradition label
    And where no claim ledger for this chapter exists, the scenario reports BLOCKED_LEDGER for the ledger clause and does not report PASS

  Scenario: NEG-7 The five required MP entries are present and correctly placed
    When the executor scans S4 and S5 for the required MP entries
    Then Raja Bakhtawar Singh of Shahgarh, with the variant Bakhtavali attached to Shahgarh, appears
    And Raja Mardan Singh of Banpur appears
    And Rahatgarh Fort appears as a fortified post held against the Central India Field Force
    And Fazil Mohammad Khan appears, with the hanging over the gateway
    And Adil Mohammad Khan appears, with the escape into the Panna and Sagar country
    And the scenario FAILS if any of the five is absent from both the prose and the tables of the two stations
    And the scenario FAILS if Bakhtavali is attached to Banpur, Amjhera, Rahatgarh or any place other than Shahgarh
    And the scenario FAILS if the two Khan brothers are merged into one person

  Scenario: NEG-8 Every figure has an id and a text twin
    When the executor inspects every figure in the file
    Then every figure has a non-empty id
    And every figure id is unique
    And every figure contains a text twin inside the same figure element
    And the scenario FAILS if any figure lacks an id or lacks a twin
    And a figure with a twin but no drawable content is a NEG-8 PASS and a representation FAIL, because these are different defects

  Scenario: NEG-9 Every table has a caption
    When the executor inspects every table element in the file
    Then every table has a caption element as its first child
    And every caption has non-empty text
    And the scenario FAILS if any table lacks a caption, including the rubric tables in the exam companion and the twin tables inside figures

  Scenario: NEG-10 The banned presentation pattern is not re-created under other names
    When the reviewer reads S4 and S5 as learner content
    Then no station body is organised as a compulsory four-part sequence of trigger, mechanism, outcome and trap
    And no class attribute ends in -trigger, -mechanism, -outcome or -trap
    And no set of four headings in one station repeats that sequence under other words
    And the scenario FAILS if a renamed template reproduces the banned pattern
    And the reviewer records the headings relied on in reaching the verdict
```

Evidence that closes each negative scenario:

| Scenario | Closing evidence |
| --- | --- |
| NEG-1 | CMD keyword scan for Tantia, plus a FILE read of each hit and of every table, figure and twin row that names the Nimar leadership |
| NEG-2 | FILE read of the Ramgarh passage, HUMAN verification of all six elements, and a CMD scan for the six names and for the words Court of Wards and incapable |
| NEG-3 | CMD keyword scan for locked, seal, withh, inaccess, depri, unpaid and treasury, restricted to S5, followed by a FILE read of every hit |
| NEG-4 | CMD C2 |
| NEG-5 | CMD C3 |
| NEG-6 | CMD C10 on S4 and on S5, plus the classification register, plus the ledger existence check. BLOCKED_LEDGER at the pin |
| NEG-7 | CMD scan for the five names and for Shahgarh, Banpur, Rahatgarh and Panna, then a FILE read of each hit |
| NEG-8 | CMD C5 |
| NEG-9 | CMD C6 |
| NEG-10 | HUMAN read of both stations, with the headings and class attributes listed in the result, plus CMD scan of class attribute values |

---

## 8. Traceability

Each row maps one scenario to the baseline or plan goal it protects, to its station, and to the evidence class that closes it.

### 8.1 Structural

| Scenario | Station | Baseline or plan goal protected | Evidence class |
| --- | --- | --- | --- |
| S4-S1 | S4 | `C-3` station architecture, one station per section, correctly labelled | CMD |
| S4-S2 | S4 | `A-3.1` semantic headings and coherent paragraphs, no disconnected fragments | CMD + FILE |
| S4-S3 | S4 | `C-2` static HTML, `A-3.1` teaching without JavaScript | CMD |
| S4-S4 | S4 | `B-S4` comparative treatment of the epicenters, `B-V` Visual 2 lineage | CMD + FILE |
| S4-S5 | S4 | `B-S4` learner question and transition, `A-3.1` explanation before detail | CMD + HUMAN |
| S5-S1 | S5 | `C-3` station architecture | CMD |
| S5-S2 | S5 | `A-3.1` semantic headings | CMD + FILE |
| S5-S3 | S5 | `C-2` static HTML | CMD |
| S5-S4 | S5 | `B-S5` structural causes of failure, `B-SY` MP examination load | CMD |
| S5-S5 | S5 | `B-S5` transition to Block 6, `A-3.1` no duplication of a later station | FILE + HUMAN |

### 8.2 Factual constraint

| Scenario | Station | Baseline or plan goal protected | Evidence class |
| --- | --- | --- | --- |
| S4-F1 | S4 | `B-S4` political geography of Central India, `B-SY` Unit 5 | FILE + HUMAN |
| S4-F2 | S4 | `B-S3` Garha-Mandla row, `B-S4` Mahakoshal content journey | CMD + LEDGER |
| S4-F3 | S4 | `B-S3` Shankar Shah row. Conflict BC-2 | CMD |
| S4-F4 | S4 | `B-S4` Ramgarh content journey, `OWN` mandated descent chain, `A-3.1` definition at first use | FILE + HUMAN + LEDGER |
| S4-F5 | S4 | `B-S3` Ramgarh row, `A-3.2` honest uncertainty | CMD + FILE |
| S4-F6 | S4 | `B-S3` place name, `A-3.1` no unexplained variant. Conflict BC-4 | CMD + FILE |
| S4-F7 | S4 | `B-S3` Malwa and Indore row | FILE + LEDGER |
| S4-F8 | S4 | `B-S4` Nimar content journey, `OWN` Tantia Bhil separation | FILE + CMD |
| S4-F9 | S4 | `B-S3` Rahatgarh row, `B-S4` Bundelkhand content journey, `OWN` five MP entries | CMD + FILE |
| S4-F10 | S4 | `B-S3` disagreement 3 on Jhansi 1853 and 1854 | FILE + CMD |
| S4-F11 | S4 | `C-1` no citation spam, `A-3.1` reader prose separate from source audit | CMD |
| S5-F1 | S5 | `B-S5` Jhansi collapse and breakout | CMD + LEDGER |
| S5-F2 | S5 | `B-S5` Kalpi coalition, `B-SY` Unit 4 | FILE + LEDGER |
| S5-F3 | S5 | `OWN` treasury clause, `B-S5` Gwalior seizure. Conflict BC-1 | CMD + FILE |
| S5-F4 | S5 | `OWN` flight clause, `B-S3` Gwalior climax row | CMD + HUMAN |
| S5-F5 | S5 | `B-V` Visual 4 timeline span, internal arithmetic consistency | CMD + FILE |
| S5-F6 | S5 | `B-S3` Gwalior climax row, `A-3.1` reported remark versus quotation | CMD + FILE |
| S5-F7 | S5 | `B-S3` Shivpuri trial row | CMD |
| S5-F8 | S5 | `B-S5` end of Nana Saheb, `A-3.1` genuine uncertainty preserved | FILE + CMD |
| S5-F9 | S5 | `B-S3` disagreement 5 on the nature of the revolt, `B-T` transfer test 3 | FILE + CMD |

### 8.3 Teaching and transfer

| Scenario | Station | Baseline or plan goal protected | Evidence class |
| --- | --- | --- | --- |
| S4-T1 | S4 | `B-S4` learner question, `A-3.1` causal reasoning where relevant | HUMAN |
| S4-T2 | S4 | `A-3.1` cause and consequence, no bare date lists | HUMAN |
| S4-T3 | S4 | `B-T` transfer test 2 rubrics | HUMAN |
| S4-T4 | S4 | `B-S3` disagreement 5, `B-S4` aims as restorative | HUMAN |
| S4-T5 | S4 | `A-3.1` teach an independent learner, `C-3` station architecture | HUMAN |
| S5-T1 | S5 | `B-S5` Gwalior as calculation | HUMAN |
| S5-T2 | S5 | `B-S5` structural causes of failure | HUMAN + CMD |
| S5-T3 | S5 | `B-T` transfer test 3 rubrics | HUMAN |
| S5-T4 | S5 | `B-S5` structural failure, `A-3.1` no moral judgement without consequence | HUMAN |
| S5-T5 | S5 | `A-3.1` no invented scenes or dialogue, `C-1` no invented evidence | HUMAN + CMD |

### 8.4 Representation and accessibility

| Scenario | Station | Baseline or plan goal protected | Evidence class |
| --- | --- | --- | --- |
| S4-R1 | S4 | `C-2` text twin, `A-3.2` equivalent semantic explanation | CMD |
| S4-R2 | S4 | `B-V` Visual 3 accessibility twin, `A-3.2` twin carries the same relationships | CMD + FILE |
| S4-R3 | S4 | `C-2` the visual is not an empty box, `A-3.2` illustration is not evidence | CMD |
| S4-R4 | S4 | `C-2` no colour-only meaning, `A-3.2` monochrome case recorded | CMD + HUMAN |
| S4-R5 | S4 | `C-2` semantic twin table, `A-3.2` accessible equivalent | CMD |
| S5-R1 | S5 | `C-2` text twin and accessible SVG, `A-3.2` | CMD |
| S5-R2 | S5 | `B-V` Visual 4 timeline twin | CMD + FILE |
| S5-R3 | S5 | `C-2` the visual is not an empty box | CMD |
| S5-R4 | S5 | `A-3.2` legibility and print treatment; method from the technical audit check 9 | HUMAN estimate |

### 8.5 Negative

| Scenario | Station | Baseline or plan goal protected | Evidence class |
| --- | --- | --- | --- |
| NEG-1 | S4 | `OWN` Tantia Bhil exclusion, `B-S4` Nimar leadership | CMD + FILE |
| NEG-2 | S4 | `OWN` Avantibai descent, incapacity and Court of Wards | FILE + HUMAN |
| NEG-3 | S5 | `OWN` Gwalior treasury clause, conflict BC-1 | CMD + FILE |
| NEG-4 | file | `A-2` dash invariant, `C-2` zero dash, `C-1` nodash gate | CMD |
| NEG-5 | file | `A-3.1` ban on phase template modules | CMD |
| NEG-6 | S4 and S5 | `A-5` fail closed on missing evidence, `C-1` claim coverage | CMD + LEDGER |
| NEG-7 | S4 and S5 | `OWN` five MP entries, `C-3` Central India mandate, `B-S4` Bundelkhand and Malwa journeys | CMD + FILE |
| NEG-8 | file | `C-2` every visual has a twin, `A-3.2` | CMD |
| NEG-9 | file | `A-3.2` caption and accessible table structure, `C-2` | CMD |
| NEG-10 | S4 and S5 | `A-3.1` no re-created compulsory pattern under renamed classes, headings or colours | HUMAN + CMD |

---

## 9. What these specs do not test

| Not tested | Why not, and what would be needed |
| --- | --- |
| Historical truth beyond the ledger | A PASS means the chapter agrees with an approved baseline or a verified ledger row. It says nothing about whether the baseline is right. Settling that requires the claim ledger, the primary records and an independent claim auditor |
| Source completeness and omission | The suite checks named values, not whether a consequential fact is missing. An omission audit needs a claim-by-claim comparison against the blueprint coverage, which is a separate reviewer's task |
| Learner outcomes | The transfer scenarios test a fresh reader's answers, not learning gain, retention or examination performance. A real learner sample and a delayed test would be needed |
| Browser rendering | Nothing here opens a browser. Overflow at narrow widths, whether the SVG style block is honoured, and real text metrics are unverified. A Chromium and a Firefox run at named viewport widths, with screenshots, would be needed |
| Print output | Nothing here prints. Page count, greyscale separation, header legibility and clipping at the A4 page box are unverified. A PDF proof with a black-only or greyscale profile would be needed |
| Image authenticity and rights | The suite checks that a figure has an id and a twin, not whether an image is authentic, correctly licensed, correctly captioned or historically apt. Provenance, rights and caption review are separate tasks |
| Assistive-technology behaviour | Static markup facts only. Whether a screen reader announces these figures usefully needs a keyboard walk and an accessibility tree inspection |
| Editorial quality of the prose | Voice, rhythm and explanation quality beyond the written rubrics are not measured. A model-based style score is not acceptance evidence |
| The other stations and the exam companion | S1, S2, S3, S6 and the exam companion are outside this suite. The file-wide NEG scenarios touch them only where the guard is inherently file-wide |

---

## 10. Scenario counts and execution status

| Group | Count | Executed | Result at the pin |
| --- | --- | --- | --- |
| Structural | 10 | 0 | NOT_RUN |
| Factual constraint | 20 | 0 | NOT_RUN |
| Teaching and transfer | 10 | 0 | NOT_RUN |
| Representation and accessibility | 9 | 0 | NOT_RUN |
| Negative | 10 | 0 | NOT_RUN |
| **Total** | **59** | **0** | **NOT_RUN** |

No scenario has been executed. This table records design scope, not results. Any later report must replace it with actual results, each carrying the tested hash and the closing command or reviewer name, and must keep `BLOCKED` and `NOT_RUN` distinct from `PASS`.

### 10.1 Standing notes for the executor

1. Take the hash first. If it differs from the pin in section 1.2, re-read the expected values before using any of them.
2. Run C0 on this file before using it, so that the checker document itself still satisfies the dash and ASCII rule.
3. Do not close a LEDGER clause with a baseline value, a remembered page or a coaching summary.
4. Do not report a group as passed. Report each scenario.
5. A repaired file invalidates every earlier result for that scenario. Re-run the scenario; do not carry the old verdict forward.
6. The baseline conflicts BC-1 to BC-4 are for the Architect. The executor may record them and stop; the executor may not resolve them by choosing a value.


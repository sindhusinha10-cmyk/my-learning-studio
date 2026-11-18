# H16-S2 repair log 2: retest items 6 and 5

Agent: H16-AU-S2-03. Repair lane only. I did not review my own work, did not grade the station and do not declare S2 accepted.
Manuscript edited (the only file touched): work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md
Retest implemented: work/topics/history-modern/audits/H16-RV-S2-RETEST.md, verdict CHANGES_STILL_REQUIRED, section 2 items 6 and 5 and section 3.
Entry check: measured sha256 1346424a260241e0bb6ef113501546ac2484d17215e3c40528299e5598514f04 and 21432 bytes with sha256sum and wc -c before any edit. Both matched the figures supplied with the task, so the repair proceeded.
Tooling: pypdf 6.15.0, PdfReader(...).extract_text(), and python3 run inline through a heredoc. No helper files were written anywhere. No OCR, no network, no model calls, no credential files read. No git state change of any kind.
Scope: four text blocks were replaced in total, three prose sentences and one table row, plus the tally paragraph. Reversing exactly those replacements from this log's Before texts reproduces the original file byte for byte:

- reverse-constructed file sha256: 1346424a260241e0bb6ef113501546ac2484d17215e3c40528299e5598514f04, 21432 bytes, MATCHES the entry hash.

So no other byte of the manuscript changed. Teaching sections, retrieval questions, the "What this station deliberately does not claim" list and every prose passage the reviews accepted are untouched.

Dash check after repair: U+2014 count 0, U+2013 count 0, and 0 non-ASCII characters of any kind in the file.

## Item 6: the tally (counting job)

Retest requirement (section 6, minimum fix): rewrite the tally sentence to the label-true distribution, 37 with the sub-buckets named, not 40; and remove the internal inconsistency in which row 28 (a gloss) was counted as supported while row 47 (also a gloss) was not.

What I did first: parsed the Status column of all 47 numbered rows mechanically, by code, before writing anything. My parse agrees with the retest and with the CTO's separate parse on all six figures:

- 37 "Stated as supported", 3 "Source conflict" (12, 24, 37), 2 "Partial" (18, 34), 2 gloss (28, 47), 3 "Inference" (5, 45, 46), total 47, 4 rows with an empty PDF-page cell (5, 45, 46, 47).
- No difference to report. The 40 in the old paragraph is not reachable from the Status column; it came from bucketing by the PDF-page column, which is what the retest said.

Before (whole paragraph, as it stood):

> Tally, counted mechanically from this table: 47 rows, of which 43 carry a locator and 4 carry none. Of the 43 with a locator, 3 are source-conflict rows (12, 24 and 37) and 40 are supported rows, seven of which carry a qualifier in the Status column (2, 18, 28, 33, 34, 41 and 42). The 4 rows without a locator are inference or gloss (5, 45, 46 and 47). So the tally is 40 supported, 3 conflicts, 4 inference-or-gloss, and 40 + 3 + 4 = 47 rows.

After (whole paragraph, as it now stands in the file):

> Tally, counted mechanically from the Status column of this table, one numbered row at a time, each row classed by the first label written in its Status cell: 47 rows in total. 37 rows are labelled "Stated as supported", 3 "Source conflict" (rows 12, 24 and 37), 2 "Partial" (rows 18 and 34), 2 are gloss rows (row 28, "Gloss in the textbook", and row 47, "Standard usage gloss") and 3 are labelled "Inference" (rows 5, 45 and 46). Those labels account for every row: 37 + 3 + 2 + 2 + 3 = 47. Four of the 37 supported rows add an extra clause after the label (rows 2, 33, 41 and 42). The PDF-page column is counted separately and is not used to sort any row into a bucket: it is empty in 4 rows (5, 45, 46 and 47), so 43 rows carry a locator. Bucketing choice, stated so that it can be checked: the two gloss rows are counted together in one gloss bucket and neither is counted as supported, even though row 28 carries a PDF page and row 47 does not, so no total here turns on whether a row has a locator.

Why this cannot disagree with the table again: every category is named with the wording the Status column itself uses, each category carries its row numbers, and the sum is printed. The gloss choice the retest flagged is now explicit and symmetric: both gloss rows sit in the gloss bucket and neither in supported, i.e. I chose "neither", and the one visible difference between them (row 28 has a page, row 47 does not) is stated as not a classifier.

Locator relied on: none. This is arithmetic over the manuscript's own Status column, derived by the script printed at the end of this log. Result: FIXED.

## Item 5a: Surat 1613 mechanism line

Retest requirement: keep the mechanism line that presents Spectrum "permission" against Krishna Reddy "farman".

Change: none. The paragraph "A farman grants a right" still reads: "The Company collected them: Surat in 1613, which Spectrum records as a permission (PDF page 69) and Krishna Reddy as a farman issued to permit a factory (PDF page 1444);". Verified present verbatim by grep after my edits, one occurrence.

Locator relied on: Spectrum 2020 PDF 69, Krishna Reddy PDF 1444 (as recorded in the retest section 2 item 5, both opened by the retester). Result: FIXED already, no action needed, left untouched.

## Item 5b: "Where candidates go wrong" asserted 1613 as a farman

Retest requirement: the candidates-go-wrong sentence still reads flatly "1613 is a farman permitting a factory", one side of the recorded disagreement stated as fact with no locator. Either attribute it or state the disagreement there too.

Before:

> **1612 as the year the English got Surat, or got territory.** 1612 is a naval win off the coast and 1613 is a farman permitting a factory.

After:

> **1612 as the year the English got Surat, or got territory.** 1612 is a naval win off the coast, and 1613 is the grant of permission to build a factory, which Spectrum records as a permission (PDF page 69) and Krishna Reddy as a farman (PDF page 1444); the word is disputed between those two pages, so neither is asserted here as fact.

The teaching point of the bullet (1612 is not the year Surat was acquired) is unchanged, the bullet's heading is unchanged, and the two locators are the same two already used in the mechanism line, so no new source and no new claim enters the station. I did not use the Tamil Nadu Board page here even though it uses "firman" for 1613 (PDF page 6), because adding a third witness to this sentence would have required a new table row for it, which is outside items 5 and 6.

Locator relied on: Spectrum 2020 PDF 69 and Krishna Reddy PDF 1444, both as quoted in the retest section 2 item 5. Result: FIXED.

## Item 5c: two silently dropped sub-clauses

### 5c-1: Krishna Reddy 1445 on 1698

Retest requirement: the review's item 5 named KR 1445 as part of the 1698 corroboration and it was never added.

What the page says, from my own pypdf read of Krishna Reddy PDF page 1445: "In 1690 a factory was established at Sutanuti by Job Charnock and the zamindari of the three villages of Sutanuti, Kalikata and Govindpur was acquired by the British (1698)."

Before:

> In 1698 came permission to buy the zamindari of Sutanuti, Gobindapur and Kalikata for Rs 1,200 (PDF page 71).

After:

> In 1698 came permission to buy the zamindari of Sutanuti, Gobindapur and Kalikata for Rs 1,200 (PDF page 71); Krishna Reddy records the same acquisition of the zamindari of the three villages in 1698 (PDF page 1445).

I also carried the locator into row 36 of the claim table, which was the row for this claim, so that the prose and the table cannot drift: Source "Spectrum 2020; Krishna Reddy", PDF page "71; 1445", Status "Stated as supported, with the 1698 acquisition also in Krishna Reddy (PDF 1445), which names the three villages Sutanuti, Kalikata and Govindpur". The Status label "Stated as supported" is unchanged, so the row still counts in the same bucket and the 37 is unaffected (re-parse after the edit confirms 37). Row 36's claim text is unchanged; the Rs 1,200 figure remains Spectrum's and is not attributed to Krishna Reddy.

Note on a related sentence that I did not change: the following sentence still reads "Krishna Reddy alone names Aurangzeb as the issuer of the 1691 farman (PDF page 1445)", which is true of the same page, so the page now appears for two different claims and neither statement contradicts the other.

Locator relied on: Krishna Reddy PDF page 1445, opened by me in this session. Result: FIXED.

### 5c-2: Tamil Nadu Board on the purchase of the three villages

Retest requirement: the review's item 5 named what the Tamil Nadu textbook says about the purchase of the three villages, and the retest added that the prose said "The Tamil Nadu textbook dates the zamindari purchase to 1690" although TNB 6 never uses the word zamindari.

What the page says, from my own pypdf read of Tamil Nadu Board Class 12 PDF page 6: "By the year 1690, Job Charnock, the agent of the East India Company purchased three villages namely, Sutanuti, Govindpur and Kalikatta, which, in course of time, grew into the city of Calcutta." The word zamindari does not occur on that page.

Before:

> The Tamil Nadu textbook dates the zamindari purchase to 1690; both Spectrum editions say 1698, and I follow them.

After:

> The Tamil Nadu textbook puts the purchase of the three villages, which it names Sutanuti, Govindpur and Kalikatta, in 1690, and does not use the word zamindari for it (PDF page 6); both Spectrum editions say 1698, and I follow them.

This restores the sub-clause the review asked for and removes the misattribution of the word zamindari, without adding a claim: the page names the three villages and the year, and it does not use the term. Row 37, which carries this claim, already read "Charnock purchased the three villages in 1690" with the Status "Source conflict against claims 32, 33 and 36; not followed", and needed no change.

Locator relied on: Tamil Nadu Board Class 12 PDF page 6, opened by me in this session. Result: FIXED.

## Tally derived, with the code that derives it

Run from the repo root. Change the path only if the file moves. It reads the file, finds every line whose first cell is a number, splits all 47 rows on pipes, and prints the counts and the row numbers behind each count.

```
python - <<'PY'
import hashlib,re,collections
p="work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md"
raw=open(p,'rb').read()
print("sha256",hashlib.sha256(raw).hexdigest(),"bytes",len(raw))
lines=raw.decode('utf-8').split('\n')
rows=[]
for ln in lines:
    m=re.match(r'^\|\s*(\d+)\s*\|',ln.strip())
    if not m: continue
    rows.append((int(m.group(1)),[c.strip() for c in ln.strip().strip('|').split('|')]))
print("numbered rows:",len(rows),"| cell counts:",collections.Counter(len(c) for n,c in rows))
print("contiguous 1..47:",[n for n,_ in rows]==list(range(1,48)))
def label(st):
    s=st.split(';')[0].strip()
    for pre,name in (('Stated as supported','Stated as supported'),('Source conflict','Source conflict'),
                     ('Partial','Partial'),('Gloss','Gloss'),('Standard usage gloss','Gloss'),('Inference','Inference')):
        if s.startswith(pre): return name
    return 'UNCLASSIFIED:'+s
cnt=collections.Counter(); b=collections.defaultdict(list)
for n,c in rows:
    lab=label(c[5]); cnt[lab]+=1; b[lab].append(n)
for k in cnt: print(f"{k!r}: {cnt[k]}  rows {b[k]}")
print("TOTAL",sum(cnt.values()),"| empty PDF-page rows:",[n for n,c in rows if c[3]==''])
print("rows with locator:",sum(1 for n,c in rows if c[3]!=''))
t=raw.decode('utf-8')
print("EM DASH",t.count('\u2014'),"EN DASH",t.count('\u2013'),"non-ascii",sum(1 for ch in t if ord(ch)>127))
PY
```

Note on the classifier: a row is classed by the first label in its Status cell, i.e. the text before the first semicolon, so trailing qualifier clauses cannot move a row between buckets. That is why adding a clause to row 36's Status cell did not change any count.

Raw output, run on the file BEFORE my edits (entry hash 1346424a...):

```
sha256 1346424a260241e0bb6ef113501546ac2484d17215e3c40528299e5598514f04 bytes 21432
numbered rows: 47 | cell counts: Counter({6: 47})
contiguous 1..47: True
'Stated as supported': 37  rows [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 25, 26, 27, 29, 30, 31, 32, 33, 35, 36, 38, 39, 40, 41, 42, 43, 44]
'Inference': 3  rows [5, 45, 46]
'Source conflict': 3  rows [12, 24, 37]
'Partial': 2  rows [18, 34]
'Gloss': 2  rows [28, 47]
TOTAL 47 | empty PDF-page rows: [5, 45, 46, 47]
rows with locator: 43
EM DASH 0 EN DASH 0 non-ascii 0
```

Raw output, same script, run on the file AFTER my edits:

```
sha256 16570a499568385a40b05316dc5d50677705aafcec39a2499a3a609403314f99 bytes 22561
numbered rows: 47 | cell counts: Counter({6: 47})
contiguous 1..47: True
'Stated as supported': 37  rows [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 25, 26, 27, 29, 30, 31, 32, 33, 35, 36, 38, 39, 40, 41, 42, 43, 44]
'Inference': 3  rows [5, 45, 46]
'Source conflict': 3  rows [12, 24, 37]
'Partial': 2  rows [18, 34]
'Gloss': 2  rows [28, 47]
TOTAL 47 | empty PDF-page rows: [5, 45, 46, 47]
rows with locator: 43
EM DASH 0 EN DASH 0 non-ascii 0
```

Comparison with the retest (section 3): my counts are identical to H16-RV-S2's and to the CTO's separate parse on all six figures, 37 / 3 / 2 / 2 / 3, total 47, 4 empty PDF-page cells at rows 5, 45, 46, 47. The old paragraph's "40 supported" was wrong; it is now gone from the file. The seven-row qualifier list (2, 18, 28, 33, 34, 41, 42) is also gone, replaced by "four of the 37 supported rows add an extra clause (rows 2, 33, 41 and 42)", which is what the Status cells of the supported rows actually show; rows 18, 28 and 34 are no longer inside a supported total at all.

## Hashes, measured by me

- Manuscript before: sha256 1346424a260241e0bb6ef113501546ac2484d17215e3c40528299e5598514f04, 21432 bytes.
- Manuscript after: sha256 16570a499568385a40b05316dc5d50677705aafcec39a2499a3a609403314f99, 22561 bytes.
- This log's own path: work/topics/history-modern/h16/S2-REPAIR-LOG-2.md

Items: 6 FIXED, 5a no action required (already fixed, preserved), 5b FIXED, 5c-1 FIXED, 5c-2 FIXED. Nothing declined.

Not claimed here: this log does not review the repair, does not check the syllabus spec, does not check the HTML build, and does not declare S2 accepted. Retesting belongs to a separate reviewer.

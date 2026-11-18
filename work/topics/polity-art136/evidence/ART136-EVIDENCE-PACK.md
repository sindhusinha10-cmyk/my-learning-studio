# Article 136 Evidence Pack (EVIDENCE / VERIFICATION subagent output)

Module: polity-art136 (Special Leave Petition under Article 136)
Prepared by: evidence/verification subagent
Repo root: `C:/Users/AkshatSinha/.deepai-code/scratch/2026-11-18-machine-setup-directive-for-deepai-160b1c05/mppsc avd`
Zero-dash compliant: 0 em-dashes (U+2014), 0 en-dashes (U+2013). Verified by command recorded in the Verification log below.

---

## 1. Sources and fingerprints

| # | Source file | SHA-256 (full) | sha256_short (first 12) | Byte size | Note |
|---|-------------|----------------|-------------------------|-----------|------|
| S1 | `polity/resource/Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | `b399e02193b787c06125c66f81a9498bb3c32d9c3f787351b00b40efa948a510` | `b399e02193b7` | 13,543,676 | 1,198 pages. Opened with python + pypdf. Page-index rule verified: PDF page index N shows printed page N+1 in its header. Checked at index 420 (header 421), index 421 (header 422), index 432 (header 433). |
| S2 | `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` | `15701bd0f5ea1c43a3cbbb903ad628548dce707f6440353fb69c113908349a1d` | `15701bd0f5ea` | (not hashed by size; text file read in full) | Declared CANONICAL OFFICIAL BARE TEXT in its own header. Contains bare text of Art. 136(1) and 136(2) and cites the two case names. |

There is NO law report PDF (SCC, SCR, AIR, etc.) anywhere in this repo. Both case citations from S2 are therefore PENDING_SOURCE with authority ceiling SECONDARY_REFERENCE.

---

## 2. Verified extracted text (Laxmikanth 8e, read directly from the PDF)

### 2.1 PDF index 420 = printed page 421 (header line "421" present in extracted text)

Appellate jurisdiction and the start of the special leave discussion. Verbatim excerpts:

> "(a) Constitutional Matters In the constitutional cases, an appeal can be made to the Supreme Court against the judgement of a high court if the high court certifies that the case involves a substantial question of law that requires the interpretation of the Constitution."

> "(b) Civil Matters In civil cases, an appeal lies to the Supreme Court from any judgement of a high court if the high court certifies (i) that the case involves a substantial question of law of general importance; and (ii) that the question needs to be decided by the Supreme Court."

> "(c) Criminal Matters The Supreme Court hears appeals against the judgement in a criminal proceeding of a high court if the high court (i) has on appeal reversed an order of acquittal of an accused person and sentenced him/her to death; or (ii) has taken before itself any case from any subordinate court and convicted the accused person and sentenced him/her to death; or (iii) certifies that the case is a fit one for appeal to the Supreme Court."

> "(d) Appeal by Special Leave The Supreme Court is authorised to grant in its discretion special leave to appeal from any judgement in any matter passed by any court or tribunal in the country (except military tribunal and court martial)."

> "(i) It is a discretionary power and hence, cannot be claimed as a matter of right."

> "(ii) It can be granted in any judgement whether final or interlocutory."

> "(iv) It can be granted against any court or tribunal and not necessarily against a high court (of course, except a military court)."

### 2.2 PDF index 421 = printed page 422 (header line "422" present in extracted text)

Plenary width and the sparingly-and-with-caution quotation. Verbatim excerpts:

> "Thus, the scope of this provision is very wide and it vests the Supreme Court with a plenary jurisdiction to hear appeals."

> "On the exercise of this power, the Supreme Court itself held that 'being an exceptional and overriding power, it has to be exercised sparingly and with caution and only in special extraordinary situations. Beyond that it is not possible to fetter the exercise of this power by any set formula or rule'."

(Note: the quotation above is as printed in the textbook; line breaks in the PDF were normalised to spaces. No page arithmetic was used: the header "422" appears in the extracted text of index 421.)

### 2.3 PDF index 432 = printed page 433 (header line "433" present in extracted text)

Numbered summary list, item 9. Verbatim excerpt:

> "9. Article 136 authorises the Supreme Court to grant special leave to appeal from any court or tribunal (except military tribunal and court martial)."

Context: items 4 to 8 on the same page cover Articles 132, 133, 134, 134-A and 135, confirming this is the chapter-end summary list of the Supreme Court chapter.

### 2.4 Bare text (S2, read in full as a file; not a PDF, so no index or printed page)

Clause (1), verbatim from S2:
> "(1) Notwithstanding anything in this Chapter, the Supreme Court may, in its discretion, grant special leave to appeal from any judgment, decree, determination, sentence or order in any cause or matter passed or made by any court or tribunal in the territory of India."

Clause (2), verbatim from S2:
> "(2) Nothing in clause (1) shall apply to any judgment, determination, sentence or order passed or made by any court or tribunal constituted by or under any law relating to the Armed Forces."

---

## 3. Case law: PENDING_SOURCE (no reporter volume in this repo)

The two cases below are cited in the bare-text resource S2. The repo contains no law report PDF. Therefore:
- Status: PENDING_SOURCE. Authority ceiling: SECONDARY_REFERENCE.
- What may be stated: case name, year, and the doctrinal proposition AS REPORTED BY S2.
- What must NOT be stated as verified: the reporter citation itself. The strings "(2000) 6 SCC 359" and "1950 SCR 453" have not been checked against any opened law report volume. They are secondary reproductions from S2 only.

1. **Kunhayammed v. State of Kerala** (year as reported: 2000; reporter string as reported: 6 SCC 359, NOT verified). Proposition as reported by S2: the Supreme Court distinguished the leave stage from the appellate stage; dismissal of an SLP in limine without a speaking order does not attract the doctrine of merger; once leave is granted the petition converts into a regular appeal.
2. **Pritam Singh v. The State** (year as reported: 1950; reporter string as reported: SCR 453, NOT verified). Proposition as reported by S2: a Constitution Bench held the discretionary power under Article 136 must be exercised sparingly and only where substantial and grave injustice has been done.

To upgrade either claim to OPENED_VERIFIED, a future run must open an actual reporter volume or an official report and record its path, SHA-256, and page.

---

## 4. Claim register summary

Machine-readable claims live in `ART136-CLAIMS.yaml` beside this file. Counts:
- OPENED_VERIFIED: 10 (5 bare text from S2, 5 textbook from S1 pages actually opened)
- PENDING_SOURCE: 2 (both case citations)
- UNVERIFIED: 0

Every OPENED_VERIFIED page claim records both the PDF index and the printed page taken from the page header in the extracted text. No page number in this pack was produced by arithmetic.

---

## 5. Verification log (repeatable)

All commands run from the repo root `.../mppsc avd`. Python used: 3.14, pypdf installed.

Command 1, fingerprint and page count of the PDF:
```
python -c "
import hashlib, os
p='polity/resource/Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf'
print(os.path.getsize(p))
h=hashlib.sha256()
with open(p,'rb') as f:
    for c in iter(lambda: f.read(1<<20), b''): h.update(c)
print(h.hexdigest())
from pypdf import PdfReader
r=PdfReader(p)
print('pages', len(r.pages))
"
```
Output:
```
13543676
b399e02193b787c06125c66f81a9498bb3c32d9c3f787351b00b40efa948a510
pages 1198
```

Command 2, extract text of index 420, 421 and 432 to a UTF-8 temp file (console cp1252 could not print the rupee glyph found elsewhere on these pages):
```
python -c "
from pypdf import PdfReader
p='polity/resource/Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf'
r=PdfReader(p)
lines=[]
for idx in range(413,440):
    t=r.pages[idx].extract_text() or ''
    lines.append('==== INDEX %d len %d\n%s'%(idx,len(t),t))
open('C:/Users/AKSHAT~1/AppData/Local/Temp/art136_range.txt','w',encoding='utf-8').write('\n'.join(lines))
print('ok')
"
```
Output: `ok`

What came back at the three checked indices (from the temp file, line 296 onward):
- `==== INDEX 420 len 2915` followed by header lines `INDIAN POLIY BY M LAXMIKANTH 8TH EDITION` and `421`, then the text of sections (a) Constitutional Matters, (b) Civil Matters, (c) Criminal Matters, (d) Appeal by Special Leave with aspects (i) to (iv), quoted in section 2.1 above.
- `==== INDEX 421 len 2367` followed by header `422`, then "Thus, the scope of this provision is very wide... plenary jurisdiction...", the quotation "...being an exceptional and overriding power, it has to be exercised sparingly and with caution and only in special extraordinary situations...", then section 4. Advisory Jurisdiction (Article 143).
- `==== INDEX 432 len 2891` followed by header `433`, then the numbered summary list items 4 to 16, item 9 reading "Article 136 authorises the Supreme Court to grant special leave to appeal from any court or tribunal (except military tribunal and court martial)."

Also checked, to confirm the offset is not assumed: index 413 header shows `414` and contains "CHAPTER 26 Supreme Court", consistent with the rule index N shows printed page N+1 in this region of the file.

Command 3, SHA-256 of the bare-text resource:
```
python -c "
import hashlib
p='polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md'
print(hashlib.sha256(open(p,'rb').read()).hexdigest())
"
```
Output: `15701bd0f5ea1c43a3cbbb903ad628548dce707f6440353fb69c113908349a1d`

Command 4, dash self-check (must print EM 0 EN 0):
```
python -c "import sys;d=open('work/topics/polity-art136/evidence/ART136-EVIDENCE-PACK.md',encoding='utf-8').read();print('EM',d.count('\u2014'),'EN',d.count('\u2013'))"
python -c "import sys;d=open('work/topics/polity-art136/evidence/ART136-CLAIMS.yaml',encoding='utf-8').read();print('EM',d.count('\u2014'),'EN',d.count('\u2013'))"
```
Results recorded at delivery time are shown in the closing note of the subagent report; rerun these two lines before publishing.

#!/usr/bin/env python3
"""Reproduce pinned R2-016 structural reconnaissance; not full quality acceptance."""
import subprocess,json,hashlib,re
from html.parser import HTMLParser
from pathlib import Path
ref='32911aa1';rev=subprocess.check_output(['git','rev-parse',ref],text=True).strip()
class Scan(HTMLParser):
 def __init__(self):super().__init__();self.c={};self.h=[];self.in_h=False
 def handle_starttag(self,tag,attrs):
  self.c[tag]=self.c.get(tag,0)+1
  if tag=='h1':self.in_h=True
 def handle_endtag(self,tag):
  if tag=='h1':self.in_h=False
 def handle_data(self,data):
  if self.in_h:self.h.append(data)
files=subprocess.check_output(['git','ls-tree','-r','--name-only',rev,'history/book/src'],text=True).splitlines();rows=[]
for path in files:
 if not re.search(r'/\d\d-.*\.html$',path) or path.endswith('-v2.html'):continue
 b=subprocess.check_output(['git','show',rev+':'+path]);t=b.decode();s=Scan();s.feed(t)
 rows.append({'path':path,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'title':' '.join(s.h),'elements':s.c,'practice_signal':bool(re.search(r'practice|exam.companion|mains|prelims',t,re.I)),'source_signal':bool(re.search(r'gazetteer|bibliograph|source|citation|reference',t,re.I)),'forbidden_dash_count':t.count('\u2013')+t.count('\u2014'),'banned_template_tokens':sum(t.count(x) for x in ['phase-trigger','phase-mech','phase-outcome','phase-trap'])})
assert len(rows)==28
Path('work/reports/R2-CROSS-CHAPTER-SEVEN-PILLAR-SCAN.json').write_text(json.dumps({'revision':rev,'method':'All28primary-named src HTML bytes parsed by built-in HTMLParser; v2alternative H16excluded pending canonical choice','excluded_alternate':'history/book/src/16-advent-europeans-expansion-v2.html','scope':'Structural reconnaissance only; source fidelity, quality, human transfer, browser/AT/print and actual image brief approval NOT_ASSESSED','chapters':rows},indent=2)+'\n')
lines=['# Cross-chapter seven-pillar feature matrix: structural first pass','',f'Input revision: {rev}. All28primary-named source HTML files inspected by deterministic parsing. This is a delivered full-registry STRUCTURAL MATRIX, not a full narrative/factual/visual/accessibility acceptance audit. H16v2is an alternate, excluded rather than counted as29thchapter; Chief must confirm canonical choice.','', 'P1 narrative/historiography: heading inventory only, QUALITY_NOT_ASSESSED. P2 SVG: element count only, explanation/geometry/text equivalence NOT_ASSESSED. P3 images: img tags only, image-pool linkage/rights/source/detail approval NOT_ASSESSED. P4 tables/captions: counts only, association/data validity NOT_ASSESSED. P5 practice: keyword signal only, official scheme/pedagogical adequacy NOT_ASSESSED and no enforced mark/word bands. P6 source: keyword signal only, external ledger/claim fidelity NOT_ASSESSED. P7 dashes/H1/scripts/banned tokens: lexical/parse checks, actual browser/AT/print NOT_RUN.','', '| Chapter | P1 H1 | P2 SVG | P3 img | P4 table/caption | P5 signal | P6 signal | P7 dash / script / template |','| --- | --- | --- | --- | --- | --- | --- | --- |']
for r in rows:
 c=r['elements'];name=Path(r['path']).name;lines.append(f"| {name} | {c.get('h1',0)} | {c.get('svg',0)} | {c.get('img',0)} | {c.get('table',0)}/{c.get('caption',0)} | {'yes' if r['practice_signal'] else 'no'} | {'yes' if r['source_signal'] else 'no'} | {r['forbidden_dash_count']} / {c.get('script',0)} / {r['banned_template_tokens']} |")
lines+=['','## Interpretation and next pass','','Zero SVG/images/tables is not an automatic defect: choose representations by learner question. Positive signals do not prove presence of a valid segregated companion or source ledger. More detail must not add unsupported precision. JSON companion preserves every scanned path/hash/element count. Parser is not HTML5 validation or rendering. No chapter earns acceptance from this matrix.','','Next substantive pass: topic/subtopic/source and teaching-coverage inventory, need-based visual proposal and independent omission reviewer; available/source-unavailable scope recorded per book, exact edition, claim and page. Follow existing feature/story pool and two distinct exact-package approvals for blueprint-derived execution. Keep H17active repair and remaining31regional source rows visible. Do not require every chapter to have every visual type or fixed3/5/11markerwordband.','','Latest H17follow-up at this revision: canonical hash3167994e differs prior4354f213, ratio prose/table/answer now2:5and narrative mentions late1880s. This is visible partial repair, not independently accepted closure; summary still titled Peel1859and compresses recruitment chronology, while source was later commissions/ideological development. Former official2024lead replaced by illustrative practice; hard Word Limit labels remain and require pattern authority or nonbinding illustrative labelling.']
Path('work/reports/R2-CROSS-CHAPTER-SEVEN-PILLAR-MATRIX.md').write_text('\n'.join(lines)+'\n');print('28chapter matrix generated',rev)

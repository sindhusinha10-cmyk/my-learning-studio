#!/usr/bin/env python3
"""Read-only exact ID/grade correspondence check. Not factual/source acceptance."""
import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re

class Appendix(HTMLParser):
    def __init__(self):
        super().__init__(); self.inside=False; self.depth=0; self.cell=None; self.cells=[]; self.rows=[]
    def handle_starttag(self,tag,attrs):
        if tag=='section':
            if self.inside: self.depth+=1
            elif dict(attrs).get('id')=='h17-source-status': self.inside=True; self.depth=1
        if not self.inside:return
        if tag=='tr':self.cells=[]
        if tag=='td':self.cell=[]
    def handle_data(self,text):
        if self.cell is not None:self.cell.append(text)
    def handle_endtag(self,tag):
        if not self.inside:return
        if tag=='td' and self.cell is not None:self.cells.append(' '.join(''.join(self.cell).split()));self.cell=None
        if tag=='tr' and self.cells:self.rows.append(self.cells);self.cells=[]
        if tag=='section':
            self.depth-=1
            if self.depth==0:self.inside=False

def audit(chapter,claim_map):
    expected=[]
    for line in claim_map.splitlines():
        cells=[c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells)>=3 and re.match(r'^S[45]-\d+\b',cells[0]) and cells[2] in ('UNSUPPORTED','CONFLICT'):
            expected.append((re.match(r'^S[45]-\d+',cells[0])[0],cells[2]))
    p=Appendix();p.feed(chapter);actual=[];malformed=[]
    for i,row in enumerate(p.rows):
        ident=re.match(r'^(S[45]-\d+)\b',row[0]) if row else None
        if not ident or len(row)<2:malformed.append(i+1)
        else:actual.append((ident[1],row[1]))
    ec=Counter(x[0] for x in expected);ac=Counter(x[0] for x in actual)
    missing=sorted((ec-ac).elements());extra=sorted((ac-ec).elements())
    wrong=sorted(i for i,g in actual if i in dict(expected) and dict(expected)[i]!=g)
    duplicates=sorted(i for i,n in ac.items() if n>1);map_duplicates=sorted(i for i,n in ec.items() if n>1)
    ok=bool(expected) and not(missing or extra or wrong or duplicates or map_duplicates or malformed)
    return {'verdict':'PASS' if ok else 'FAIL','scope':'Exact open-claim ID/grade linkage only; no source truth or semantic hedge acceptance','expected_rows':len(expected),'actual_rows':len(p.rows),'missing_ids':missing,'extra_ids':extra,'wrong_grade_ids':wrong,'duplicate_appendix_ids':duplicates,'duplicate_map_ids':map_duplicates,'malformed_rows':malformed}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('chapter',type=Path);p.add_argument('claim_map',type=Path);a=p.parse_args();v=audit(a.chapter.read_text(),a.claim_map.read_text());print(json.dumps(v,indent=2));raise SystemExit(0 if v['verdict']=='PASS' else 1)

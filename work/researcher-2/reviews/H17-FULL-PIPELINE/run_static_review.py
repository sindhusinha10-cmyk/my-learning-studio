"""Read-only structural checks; requires beautifulsoup4==4.15.0. No factual acceptance."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from bs4 import BeautifulSoup
p=argparse.ArgumentParser();p.add_argument('html');p.add_argument('--output',required=True);a=p.parse_args()
b=Path(a.html).read_bytes();text=b.decode();s=BeautifulSoup(text,'html.parser')
ids=Counter(t['id'] for t in s.find_all(id=True))
result={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'scope':'Static structure only; not historical/teaching/accessibility or release acceptance',
'dashes':text.count('\u2013')+text.count('\u2014'),'script_elements':len(s.find_all('script')),
'banned_tokens':{t:text.count(t) for t in ['phase-trigger','phase-mech','phase-mechanism','phase-outcome','phase-trap']},
'h1_count':len(s.find_all('h1')),'duplicate_ids':[i for i,n in ids.items() if n>1],
'broken_internal_links':[a['href'] for a in s.find_all('a',href=True) if a['href'].startswith('#') and a['href'][1:] not in ids],
'external_resources':[(t.name,t.get('src') or t.get('href')) for t in s.find_all(['img','script','link','iframe']) if (t.get('src') or t.get('href') or '').startswith(('http:','https:','//'))],
'inline_svg_count':len(s.find_all('svg')),'tables':len(s.find_all('table')),'tables_without_caption':sum(t.find('caption') is None for t in s.find_all('table')),
'figures':[{'id':f.get('id'),'figcaption':f.find('figcaption') is not None,'svg_title':bool(f.find('title')),'svg_desc':bool(f.find('desc'))} for f in s.find_all('figure')],
'NOT_RUN':['Browser rendering','Screen-reader/keyboard trial','Monochrome print proof','Full source verification','Actual learner transfer trial']}
Path(a.output).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

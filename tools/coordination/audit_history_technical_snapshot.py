#!/usr/bin/env python3
"""Pinned read-only technical census of primary HTML, H16 alternate and H17 staging.
No source truth, visual rendering, human, AT, print or chapter acceptance.
"""
import argparse
from collections import Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import unquote,urlsplit
import xml.etree.ElementTree as ET

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.ids=[];self.refs=[];self.scripts=0;self.handlers=[];self.images_missing_alt=0;self.arialabels=[];self.heading=None;self.heading_errors=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='script':self.scripts+=1
        self.handlers.extend(k for k in a if k.lower().startswith('on'))
        if tag=='img' and 'alt' not in a:self.images_missing_alt+=1
        self.arialabels.extend((a.get('aria-labelledby') or '').split())
        if tag in ('a','img','link','script','iframe','source'):
            for attr in ('href','src'):
                if a.get(attr):self.refs.append(a[attr])
        if re.fullmatch('h[1-6]',tag):
            if self.heading:self.heading_errors.append('nested heading '+self.heading+' -> '+tag)
            self.heading=tag
    def handle_endtag(self,tag):
        if re.fullmatch('h[1-6]',tag):
            if self.heading!=tag:self.heading_errors.append('unmatched closing '+tag)
            self.heading=None

def analyze(path,data,paths):
    text=data.decode();p=Page();p.feed(text);ids=Counter(p.ids);badanchors=[];missing=[];external=[]
    for ref in p.refs:
        parsed=urlsplit(ref)
        if parsed.scheme or parsed.netloc:
            if parsed.scheme in ('http','https') or parsed.netloc:external.append(ref)
            continue
        if not parsed.path:
            if parsed.fragment and unquote(parsed.fragment) not in ids:badanchors.append(ref)
        elif not parsed.path.startswith('/'):
            resolved=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(parsed.path)))
            if resolved not in paths:missing.append({'reference':ref,'resolved':resolved})
    xmlerrors=[]
    for i,s in enumerate(re.findall(r'<svg\b[\s\S]*?</svg\s*>',text,re.I),1):
        try:ET.fromstring(s)
        except ET.ParseError as e:xmlerrors.append({'svg':i,'error':str(e)})
    findings={'forbidden_dash_count':text.count('\u2013')+text.count('\u2014'),'script_elements':p.scripts,'inline_event_handler_count':len(p.handlers),'duplicate_ids':[i for i,n in ids.items() if n>1],'broken_same_document_anchors':sorted(set(badanchors)),'missing_relative_reference_candidates':missing,'svg_xml_errors':xmlerrors,'heading_parse_errors':p.heading_errors+(['unclosed '+p.heading] if p.heading else []),'images_missing_alt_attribute':p.images_missing_alt,'unresolved_aria_labelledby':[i for i in p.arialabels if i not in ids],'external_resource_or_link_references':sorted(set(external))}
    hard=['forbidden_dash_count','script_elements','inline_event_handler_count','duplicate_ids','broken_same_document_anchors','svg_xml_errors','heading_parse_errors','unresolved_aria_labelledby']
    flags=[k for k in hard if findings[k]]
    return {'path':path,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'technical_verdict':'FINDINGS' if flags else 'NO_FINDINGS_IN_CHECKED_RULES','failed_rule_groups':flags,'findings':findings,'limits':'Missing relative references require served-route/build resolution, not automatically defects. Alt presence not semantic adequacy. SVG XML not visual accuracy. No factual/source/teaching/browser/AT/print/human/release acceptance.'}
def run(ref):
    def git(*args):return subprocess.check_output(['git',*args])
    rev=git('rev-parse',ref+'^{commit}').decode().strip();paths=set(git('ls-tree','-r','--name-only',rev).decode().splitlines())
    targets=sorted(p for p in paths if re.fullmatch(r'history/book/src/\d\d-.*\.html',p))
    staging='work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html'
    if staging in paths:targets.append(staging)
    rows=[analyze(p,git('show',rev+':'+p),paths) for p in targets]
    return {'revision':rev,'scope':'Mechanical snapshot, not completion audit. All primary-named History manuscripts plus alternate H16/staged H17; do not count alternates as extra chapters.','files_checked':len(rows),'primary_files_checked':sum('/src/' in r['path'] and not r['path'].endswith('-v2.html') for r in rows),'files_with_hard_rule_findings':sum(bool(r['failed_rule_groups']) for r in rows),'NOT_RUN':['Primary/secondary factual verification','Teaching/prerequisite completeness','Actual browser visual rendering','Keyboard/screen reader','Actual monochrome PDF/print','Human learner transfer/release'],'results':rows}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ref',default='origin/arena/deepai-master-factory');p.add_argument('--output',type=Path,required=True);a=p.parse_args();v=run(a.ref);a.output.write_text(json.dumps(v,indent=2)+'\n');print(json.dumps({k:v[k] for k in ('revision','files_checked','primary_files_checked','files_with_hard_rule_findings')}))

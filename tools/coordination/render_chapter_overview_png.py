#!/usr/bin/env python3
"""Render data summary image, NOT a browser screenshot or acceptance proof. Requires Pillow."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
OUT=Path('work/researcher-2/chapter-phase-view')
def render():
    data=json.loads((OUT/'dashboard-data.json').read_text());im=Image.new('RGB',(1640,1730),'#101727');d=ImageDraw.Draw(im)
    def font(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
    def text(x,y,s,n=18,color='#e8edf6',bold=False):d.text((x,y),s,font=font(n,bold),fill=color)
    text(40,28,'HISTORY | CHAPTER AND PHASE EVIDENCE',31,bold=True)
    text(40,78,'28 manuscripts   |   128 H2 topic candidates   |   124 H3 subtopic candidates',23)
    text(40,118,'0 full release packages verified by this scoped view. Not a claim that no work happened.',19,'#ffc46a')
    text(40,151,'Heading counts include exercises/appendices; actual curricular totals await syllabus mapping.',18,'#b6c4d8')
    text(40,190,'H17 scoped retest: 9/9 mechanical PASS; 2 detector gaps reproduced; NOT ACCEPTED.',20,'#7ee8c7',True)
    text(40,226,'Current H17 map: 27 open source rows (17 unsupported, 10 conflict). Reviewer file not found.',18)
    text(40,260,'? = UNVERIFIED phase receipt. No executed/completed phase count can yet be certified.',19,'#ffc46a')
    text(40,304,'CHAPTER / PRIMARY MANUSCRIPT',14,bold=True);text(595,304,'H2 / H3',14,bold=True)
    x0=705;cw=42
    for i,p in enumerate(data['phase_ids']):text(x0+i*cw,304,p,11,bold=True)
    for k,c in enumerate(data['chapters']):
        y=336+k*38
        if k%2==0:d.rectangle((32,y-2,1608,y+33),fill='#19243a')
        title=next((h['text'] for h in c['headings'] if h['level']==1),c['id'])
        if len(title)>54:title=title[:51]+'...'
        text(40,y,c['id']+'  '+title,14);text(600,y,str(c['h2_topic_candidates'])+' / '+str(c['h3_subtopic_candidates']),14)
        for i in range(21):
            x=x0+i*cw;d.rounded_rectangle((x-2,y,x+27,y+27),4,fill='#2b374b');text(x+6,y+1,'?',16,'#c4cee1')
    y=1430;text(40,y,'WHAT THE AUDITOR MUST RETURN',21,bold=True)
    for j,line in enumerate(['Chapter > validated topic > subtopic > phase > actual artifact hash > reviewer > verdict.',
    'Source/teaching/visual review; technical regression; browser; accessibility; actual print; human/release gates.',
    'Track A continuous claims and Gate F release tracked separately. P10-A/B are lane responsibilities.',
    'Mail sent to Auditor3, Chief, Kilo Aniket and coordinator. Actual audit acknowledgment pending.',
    '30 artifacts mechanically checked with no checked-rule findings. Not source/AT/print acceptance.']):text(40,y+43+j*30,line,17,'#b6c4d8')
    text(40,1662,'Pinned factory: '+data['revision'],14,'#94d6ff')
    im.save(OUT/'chapter-phase-overview.png')
if __name__=='__main__':render()

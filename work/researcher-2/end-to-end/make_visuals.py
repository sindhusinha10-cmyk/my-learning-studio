"""Create topic-specific static structural models, not a shared teaching template."""
from pathlib import Path
from html import escape
BASE=Path('work/researcher-2/end-to-end/topics')
def start(title,desc):
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 650" role="img"><title>{escape(title)}</title><desc>{escape(desc)}</desc><style>text{{font-family:system-ui,sans-serif;fill:#15364a;font-size:21px}}.small{{font-size:18px}}</style>'
def box(x,y,w,h,lines):
 s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#edf5f8" stroke="#315a70"/>'
 for i,t in enumerate(lines):s+=f'<text x="{x+15}" y="{y+32+i*29}">{escape(t)}</text>'
 return s
def line(x,y,xx,yy,label=''):
 return f'<path d="M{x},{y} L{xx},{yy}" stroke="#315a70" stroke-width="3"/><text class="small" x="{min(x,xx)+15}" y="{(y+yy)/2-10}">{escape(label)}</text>'
def save(slug,s): (BASE/slug/'custom.svg').write_text(s+'</svg>')
s=start('Constitutional wording is not the same as underlying commitment','Compare the proposal, the arguments and later enacted wording without equating a rejected label with a rejected value.')
s+=box(30,20,940,90,['1946 Objectives Resolution','Proposed republic, popular authority and substantive aspirations'])
s+=box(30,150,450,160,['1948: Shah, draft Article 1','Explicit description can clarify','secular, federal, socialist','character.'])
s+=box(520,150,450,160,['1948: Ambedkar responds','Future democratic policy choice','and existing Directive Principles','are both relevant.'])
s+=box(30,350,940,100,['Original descriptive phrase','Sovereign Democratic Republic'])
s+=box(30,490,940,110,['Later amended descriptive phrase','Sovereign Socialist Secular Democratic Republic'])
s+=line(480,230,520,230);s+=line(500,450,500,490)
s+='<text class="small" x="40" y="635">Separate stages, not a claim that the 1948 proposal enacted the later Preamble.</text>'
save('polity',s)
s=start('Gwalior: distinguish actor and political position','Ruler and soldiers can take different positions. Administrative promises must be distinguished from implementation.')
s+=box(30,20,450,145,['Selected Central Indian narrative','Laxmibai and Tatya connected','with the Gwalior episode.','Not a reconstructed march map.'])
s+=box(520,20,450,145,['Modern boundaries differ','Jhansi is not present-day MP.','1857 is not the modern','state acting as one government.'])
s+=box(30,215,450,110,['Gwalior ruler: Sindhia','British-aligned in the account'])
s+=box(520,215,450,110,['Some soldiers','Support for rebels described'])
s+='<text x="60" y="375">A territory is not a single actor or a single political choice.</text>'
s+=box(30,410,450,160,['1858 Crown transfer','Change in imperial government','Proclaimed commitments','are stated policy.'])
s+=box(520,410,450,160,['Implementation inquiry','Examine rules and outcomes.','A promise alone does not','prove equal access.'])
s+=line(480,490,520,490)
save('history',s)
s=start('Two kinds of price pressure and conditional monetary transmission','Separate a spending/funding channel from supply constraints; monetary policy cannot directly manufacture output.')
s+=box(30,20,450,120,['Demand pressure','Spending grows relative to','available output.'])
s+=box(520,20,450,120,['Supply or cost pressure','Crop failure or input costs','can restrict output/raise prices.'])
s+=box(30,205,450,120,['Policy and funding conditions','Can influence lending terms','and expectations.'])
s+=box(30,390,450,130,['Borrowers and contracts','Spending can change; reset','terms and risk affect timing.'])
s+=box(520,390,450,130,['Price pressure over time','Demand, supply and expectations','must be considered together.'])
s+=line(260,325,260,390);s+=line(480,455,520,455)
s+=line(745,140,745,390,'supply remains relevant')
s+='<text x="35" y="590">1000 → 1080: +8%; 1080 → 1123.20: +4%.</text><text x="35" y="625">Slower inflation: prices still rise. No guaranteed instant pass-through.</text>'
save('economy',s)
s=start('Relief section and drainage relationships answer different questions','Narmada flows west; Son joins Ganga. A north-south section shows relative relief, not westward direction.')
s+=box(30,20,940,85,['Drainage relationships, not mapped courses','Narmada → Arabian Sea (west); Son → Ganga system'])
s+=box(30,145,940,85,['Regional landform: Malwa plateau','Plateau membership does not imply identical local slope or drainage.'])
s+='<text x="40" y="295">Conceptual north-south section, not to scale:</text><path d="M40,380 L170,340 L310,350 L440,460 L560,460 L720,320 L880,350 L960,380" fill="none" stroke="#315a70" stroke-width="5"/>'
s+='<text x="40" y="330">North</text><text x="820" y="300">South</text><text x="70" y="410">Northern upland</text><text x="380" y="505">Narmada valley</text><text x="720" y="410">Satpura</text>'
s+=box(30,545,940,85,['Westward flow runs along the valley, not across this section.','Narmada-Son does not mean one river or a shared outlet.'])
save('geography',s)
s=start('Active and passive: preserve institutional meaning','Grammatical focus changes; permission, actor, eligibility and timing must not be changed.')
s+=box(30,20,940,115,['Active: The authority may approve eligible claims','after verification.','Actor: authority; modal: may; condition: after verification'])
s+=box(30,220,940,115,['Passive: Eligible claims may be approved by the authority','after verification.','New subject: claims; actor and permission unchanged'])
s+=line(500,135,500,220,'change grammatical focus')
s+=box(30,420,450,145,['Preserve','may, eligibility, verification','and the identified actor'])
s+=box(520,420,450,145,['Reject as non-equivalent','Claims will be approved','immediately.'])
s+='<text x="40" y="620">A fluent sentence can still invent a promise or remove a condition.</text>'
save('language',s)
print('Built five distinct relationship visuals.')

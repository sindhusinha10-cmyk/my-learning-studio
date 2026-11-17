"""Materialize selected producer-checked evidence, never independent acceptance.
Statements are authored paraphrases of the actually opened locators, not raw PDFs.
"""
from pathlib import Path
import os
import hashlib,json,sqlite3,subprocess
import pymupdf
R=Path(os.environ.get('R2_KB_ROOT',str(Path(__file__).resolve().parents[1])));O=R/'prepared'/os.environ.get('R2_PILOT_VERSION','pilot-v1');O.mkdir(parents=True,exist_ok=True)
SPECS={
 'polity':('.cache/coi-en-jul2024.pdf',[32],'Constitution of India reproduction internally dated as on 1 May 2024','Third-party mirror; official-byte authentication and subsequent changes not checked.'),
 'history':('history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf',[206,207,213,214],'Spectrum: A Brief History of Modern India, 2020 edition as named by local file','Secondary narrative; primary corroboration and evaluative wording require independent review.'),
 'economy':('economy/resource/Indian Economy for Civil Services, Universities and Other Examinations by Ramesh Singh (z-lib.org).pdf',[181,189,357],'Ramesh Singh: Indian Economy, local reproduction','Dated discussion; not certification of current RBI framework, rates, basket or law.'),
 'geography':('.cache/showcase/ncert-india-environment.pdf',[18,28,29,30],'NCERT: India, Physical Environment, mirrored reproduction','GitHub mirror; relevant pages visually inspected because extracted text is corrupt. Not an official-host download.'),
 'language':('language/english/resource/sp bakshi english.pdf',[25,26,29],'Objective General English, local file labelled S P Bakshi','Edition/title-page authentication pending; altered scan contains extraneous overlay material excluded from evidence. Textbook simplifications are not universal linguistic laws.')}
# Each tuple is topic, selected pages, authored statement, material qualification.
UNITS=[
 ('polity',[32],'The reproduced amended Preamble retains Democratic Republic alongside Sovereign, Socialist and Secular.','Edition-specific wording; not a complete judicial interpretation.'),
 ('polity',[32],'The footnote attributes substitution of the earlier Sovereign Democratic Republic phrase to section 2 of the Forty-second Amendment Act, 1976, effective 3 January 1977.','Enactment year and commencement date differ; the phrase did not lose Democratic.'),
 ('polity',[32],'The same Preamble page presents justice, liberty, equality and fraternity, with dignity and national unity and integrity.','The Preamble is not by itself an exhaustive list of operative remedies.'),
 ('history',[206],'The account connects Jhansi annexation with refusal to recognize the adopted son as successor after Gangadhar Rao died.','Secondary-source account; do not infer every later participant shared one motive.'),
 ('history',[206,207],'The narrative distinguishes soldiers welcoming Laxmibai and Tantia Tope at Gwalior from Sindhia siding with the British; it records British recapture in June 1858.','Do not assign one allegiance to all inhabitants or reconstruct an exact march route.'),
 ('history',[213,214],'The account distinguishes the 1858 legislative transfer to Crown administration from the later proclamation of commitments, including religious and legal protections.','Proclaimed commitments do not establish implementation or Indian independence.'),
 ('economy',[181],'Inflation is treated as change in a general price level measured through a price index, not simply the price change of a single item.','The textbook contains broad simplifications; an actual index can rise despite some component prices falling.'),
 ('economy',[189],'The discussion distinguishes WPI without services from CPI coverage of household consumption goods and services.','Specific current baskets, weights and base years are not certified by this dated description.'),
 ('economy',[357],'This edition describes the Standing Deposit Facility Scheme as proposed, illustrating that its operating-framework discussion is historical rather than proof of the current corridor.','Do not conclude that SDF is still merely proposed today; obtain dated RBI authority.'),
 ('geography',[18],'The Peninsular Plateau discussion includes Malwa among smaller plateaus and describes complex relief rather than a uniformly flat surface.','No site-specific slope, district boundary or soil-depth inference follows.'),
 ('geography',[28],'The Son is described as a south-bank tributary joining the Ganga, originating in the Amarkantak plateau.','This does not make it a Yamuna tributary or connect it hydrologically to Narmada.'),
 ('geography',[29,30],'The Narmada is described as west-flowing in a rift-valley setting between Satpura to the south and Vindhyan range to the north.','A north-south section shows relative relief, not the along-valley westward course; not a detailed structural map.'),
 ('language',[25],'The source contrasts transitive action with intransitive examples and uses that distinction to explain ordinary active-passive transformation.','The source calls the initial passive element an object; distinguish its original active role from its new grammatical subject role.'),
 ('language',[26],'The passive construction illustrated combines a form of be with the lexical verb past participle, with different auxiliary forms across tense/modal contexts.','A form change must preserve the actual tense and modal; this is not a complete account of every English passive construction.'),
 ('language',[29],'The source notes that an unspecified or understood actor can be omitted in a by-phrase.','This permits actor omission where appropriate; it never authorizes inventing the identity of an unknown official.')]

def dump(name,obj): (O/name).write_text(json.dumps(obj,indent=2,ensure_ascii=True)+'\n')
def main():
 sources=[];pages=[];evidence=[];coverage=[];claims=[];scope={};lookup={}
 for topic,(path,nums,title,limit) in SPECS.items():
  p=Path(path);sha=hashlib.sha256(p.read_bytes()).hexdigest();sid='SRC-'+sha;lookup[topic]=sid
  with pymupdf.open(p) as doc:total=len(doc)
  sources.append({'source_id':sid,'sha256':sha,'path':path,'aliases':[path],'title':title,'pages':total,'authority_status':'PRODUCER_IDENTIFIED_NOT_INDEPENDENTLY_AUTHENTICATED','rights_status':'NO_RAW_TEXT_EXTERNAL_EXPORT','limitation':limit,'portability':'Excluded local cache; reacquisition required' if path.startswith('.cache') else 'Tracked source candidate; verify hash locally'})
  scope[sid]=nums
  for n in nums:pages.append({'page_id':sid+':PDF:'+str(n),'source_id':sid,'pdf_page':n,'printed_label':({('history',206):'175',('history',207):'176',('history',213):'182',('history',214):'183',('geography',18):'16',('geography',28):'26',('geography',29):'27',('geography',30):'28',('language',26):'18',('language',29):'21'}.get((topic,n))),'disposition':'PARTIAL','modalities':['prose','footnotes'] if topic=='polity' else ['prose','other_elements_not_exhaustively_reviewed'],'evidence_ids':[],'issue':'Only selected pilot units captured. No claim to exhaustive page extraction; printed labels not transcribed here.'})
 for i,(topic,nums,text,qualifier) in enumerate(UNITS,1):
  eid=f'R2-PILOT-E{i:03}';cid=f'R2-PILOT-C{i:03}';sid=lookup[topic];pids=[sid+':PDF:'+str(n) for n in nums]
  e={'evidence_id':eid,'topic':topic,'source_id':sid,'page_ids':pids,'kind':'relationship','statement':text,'support_locator':'PDF '+','.join(map(str,nums)),'status':'source_checked','check_role':'Producer self-check only; independent review pending','qualifiers':[qualifier],'export_permission':'metadata_only','quote_policy':'No raw source passage exported; authored paraphrase is separate from source reproduction'}
  evidence.append(e);claims.append({'claim_id':cid,'topic':topic,'text':text,'evidence_ids':[eid],'status':'supported','review_status':'PRODUCER_ONLY_NOT_ACCEPTED'})
  coverage.append({'evidence_id':eid,'disposition':'included','destination':cid,'reason':'Selected pilot authored claim; does not account for uncaptured page content'})
  for p in pages:
   if p['page_id'] in pids:p['evidence_ids'].append(eid)
 data={'scope':scope,'sources':sources,'pages':pages,'evidence':evidence,'coverage':coverage,'claims':claims};dump('slice.json',data)
 for name in ['sources','pages','evidence','coverage','claims']:(O/(name+'.jsonl')).write_text(''.join(json.dumps(x,ensure_ascii=True)+'\n' for x in data[name]))
 # Index only the authored, bounded evidence; production full-text discovery stays separate.
 dbpath=Path(os.environ.get('R2_KB_CACHE','.cache/r2-knowledge'))/'pilot.sqlite';dbpath.parent.mkdir(parents=True,exist_ok=True);db=sqlite3.connect(dbpath)
 db.execute('DROP TABLE IF EXISTS evidence');db.execute('DROP TABLE IF EXISTS evidence_fts')
 db.execute('CREATE TABLE evidence(evidence_id TEXT PRIMARY KEY, topic TEXT, source_id TEXT, statement TEXT, qualifier TEXT)')
 db.execute('CREATE VIRTUAL TABLE evidence_fts USING fts5(evidence_id UNINDEXED, statement, qualifier)')
 for e in evidence:
  q=' '.join(e['qualifiers']);db.execute('INSERT INTO evidence VALUES(?,?,?,?,?)',(e['evidence_id'],e['topic'],e['source_id'],e['statement'],q));db.execute('INSERT INTO evidence_fts VALUES(?,?,?)',(e['evidence_id'],e['statement'],q))
 db.commit();db.close()
 for topic in SPECS:
  folder=O/topic;folder.mkdir(exist_ok=True);es=[e for e in evidence if e['topic']==topic];src=next(s for s in sources if s['source_id']==lookup[topic])
  text='# '+topic.title()+': producer evidence packet\n\nStatus: NOT ACCEPTED; independent review pending. Selected evidence only, not a complete chapter.\n\n'
  text+='Source: '+src['title']+'\n\nSource SHA256: `'+src['sha256']+'`\n\n'+src['limitation']+'\n\nRaw source text is not supplied. Statements below are authored paraphrases; the external recipient cannot independently verify the withheld passages from this packet alone.\n\n'
  for e in es:text+='## '+e['evidence_id']+'\n\n'+e['statement']+'\n\nLocator: '+e['support_locator']+'.\n\nLimit: '+' '.join(e['qualifiers'])+'\n\n'
  text+='## Required downstream action\n\nAuditor 1: open the exact pages and review both fidelity and omitted elements. Auditor 2: refine conceptual boundaries and source-linked consolidation. Auditor 3: independently evaluate references/retrieval/export limits. No agent acknowledgment has been observed.\n'
  (folder/'EXTERNAL-AI-CONTEXT.md').write_text(text)
  dump(topic+'-topic-manifest.json',{'topic':topic,'evidence_ids':[e['evidence_id'] for e in es],'source_ids':[lookup[topic]],'page_scope':SPECS[topic][1],'state':'PRODUCER_DRAFT_PARTIAL_PAGES','independent_review':'PENDING'})
 dump('BATCH-MANIFEST.json',{'producer':'Researcher 2 preparation, not Implementor1 or auditor execution','input_ref':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'batch_version':O.name,'scope':'Five-source, selected-page pilot only','evidence_units':len(evidence),'page_rows':len(pages),'all_pages_partial':True,'vectors':'NOT_BUILT','files':[{'path':str(p.relative_to(O)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(O.rglob('*')) if p.is_file() and p.name!='BATCH-MANIFEST.json']})
 print('Produced',len(evidence),'selected evidence units;',len(pages),'partial page records; five context packets. Independent review pending.')
if __name__=='__main__':main()

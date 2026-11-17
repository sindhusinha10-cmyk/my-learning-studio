"""Producer-defined calibration and holdout probes, not independent benchmark."""
import json
from pathlib import Path
import os
from search_local import search
R=Path(os.environ.get('R2_KB_ROOT',str(Path(__file__).resolve().parents[1])))
TESTS=[
 ('Democratic AND Republic','polity',['R2-PILOT-E001','R2-PILOT-E002'],'calibration'),
 ('adopted AND Jhansi','history',['R2-PILOT-E004'],'calibration'),
 ('Gwalior','history',['R2-PILOT-E005'],'calibration'),
 ('WPI AND CPI','economy',['R2-PILOT-E008'],'calibration'),
 ('Standing AND Deposit','economy',['R2-PILOT-E009'],'calibration'),
 ('Son AND Ganga','geography',['R2-PILOT-E011'],'calibration'),
 ('rift','geography',['R2-PILOT-E012'],'calibration'),
 ('transitive','language',['R2-PILOT-E013'],'calibration'),
 ('participle','language',['R2-PILOT-E014'],'calibration'),
 ('unknown AND official','language',['R2-PILOT-E015'],'calibration'),
 ('Tatya','history',['R2-PILOT-E005'],'alias_probe'),
 ('"Tantia Bhil"','history',[],'negative_entity'),
 ('quasar','economy',[],'negative_no_evidence'),
 ('Gwalior','language',[],'negative_filter'),
 ('who inherited the throne after the king died','history',['R2-PILOT-E004'],'paraphrase_holdout_not_tuned'),
]
def main():
 results=[]
 for q,topic,want,kind in TESTS:
  response=search(q,topic);got=[r['evidence_id'] for r in response['hits']];ok=all(x in got for x in want) if want else not got
  results.append({'query':q,'topic':topic,'expected':want,'observed':got,'kind':kind,'result':'PASS' if ok else 'MISS','expanded_query':response['expanded_query']})
 # Exercise real candidate discovery but retain locators only, never source text.
 discovery=[]
 for q,topic in [('Narmada','economy'),('Preamble','polity'),('passive','language')]:
  try: discovery.append(search(q,topic,True,3))
  except FileNotFoundError as e: discovery.append({'query':q,'topic':topic,'status':'NOT_RUN_INDEX_ABSENT','reason':str(e)})
 (R/'evidence').mkdir(parents=True,exist_ok=True)
 (R/'evidence'/os.environ.get('R2_RETRIEVAL_RESULT_FILE','RETRIEVAL-RESULTS.json')).write_text(json.dumps({'test_designer':'Researcher2 producer; independent evaluation pending','k':5,'queries':results,'passes':sum(x['result']=='PASS' for x in results),'misses':sum(x['result']=='MISS' for x in results),'discovery_probes':discovery,'vectors':'NOT_BUILT','interpretation':'A passing calibration query demonstrates selected lexical retrieval, not source completeness. Holdout failure remains visible.'},indent=2)+'\n')
 print('Queries',len(results),'passes',sum(x['result']=='PASS' for x in results),'misses',sum(x['result']=='MISS' for x in results))
 return 1 if any(x['result']=='MISS' for x in results) else 0
if __name__=='__main__':raise SystemExit(main())

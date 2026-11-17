"""Generate deterministic readiness tasks, not real agent progress events."""
from pathlib import Path
import os
import csv,collections,hashlib,json
R=Path(os.environ.get('R2_KB_ROOT',str(Path(__file__).resolve().parents[1])));P=R/'prepared';H=P/'handoffs';H.mkdir(exist_ok=True)
def main():
 results=[json.loads(l) for l in (P/'SOURCE-SCAN-RESULTS.jsonl').read_text().splitlines()]
 by=collections.defaultdict(list)
 with (P/'PAGE-READINESS.csv').open() as f:
  for row in csv.DictReader(f):by[row['source_id']].append(row)
 tasks=[];targets=[]
 for i,s in enumerate(results,1):
  rows=by[s['source_id']];flagged=[int(r['pdf_page']) for r in rows if r['scan_status']!='TEXT_PRESENT_UNREVIEWED'];n=s.get('pages_declared',0)
  task={'task_id':f'R2-SOURCE-PREP-{i:03}','source_id':s['source_id'],'aliases':s['aliases'],'page_scope':[1,n] if n else None,'scope_semantics':'Inclusive PDF range, not a claim of content coverage','scan_status':s['scan_status'],'flagged_pages':flagged,'producer':'Implementor1 after actual acknowledgment','reviewers':['Auditor1 source/fidelity','Auditor2 conceptual coverage when evidence exists','Auditor3 technical integrity'],'state':'PREPARED_NOT_ACKNOWLEDGED','input_hash':hashlib.sha256(json.dumps(s,sort_keys=True).encode()).hexdigest()}
  tasks.append(task)
  sample=sorted(set(([1,n] if n else [])+flagged[:2]))
  targets.append({'source_id':s['source_id'],'path':s['path'],'suggested_inspection_pages':sample,'selection_reason':'Boundary pages plus first flagged pages, if present; targeted readiness triage, not a representative sample or completed audit','unresolved':'Authority, edition, rights and actual page fidelity still require inspection'})
 (H/'IMPLEMENTOR1-SOURCE-QUEUE.jsonl').write_text(''.join(json.dumps(t,ensure_ascii=True)+'\n' for t in tasks))
 (H/'AUDITOR1-INITIAL-TARGETS.jsonl').write_text(''.join(json.dumps(t,ensure_ascii=True)+'\n' for t in targets))
 docs={
 'IMPLEMENTOR1-READY-NOW.md':'''# Implementor 1: preparation already available

Use IMPLEMENTOR1-SOURCE-QUEUE.jsonl for 106 deduplicated candidate objects, preserving all resource/reference aliases. Ninety-nine PDFs were text-scanned; five formats were not handled and two encrypted PDFs were not bypassed. Every source remains unaccepted.

A local candidate discovery FTS5 index exists in this session at .cache/r2-knowledge/discovery.sqlite. It is excluded and NOT portable between sessions. Rebuild with tools/prepare_library.py using the pinned tracked sources; do not ask for the whole index to be committed or uploaded. Its hits are leads, not source-checked facts.

The pilot-v1 directory contains fifteen authored evidence records and fifteen PARTIAL page dispositions across five subjects, plus source/claim/coverage manifests. Reuse after verifying hashes and inspecting the actual pages. Extend in YOUR namespace; do not overwrite this producer snapshot or mark it as your own original extraction.

Execute the role prompt. Prioritize triage, real page/element extraction and missing qualifiers rather than redoing this inventory from scratch. Reconcile any source changes before reuse.
''',
 'AUDITOR1-READY-NOW.md':'''# Auditor 1: independent work can start now

AUDITOR1-INITIAL-TARGETS.jsonl suggests actual source boundaries and flagged pages. These are inspection targets, NOT observed findings or representative coverage. Design and record your own wider sample where needed.

Review the fifteen pilot units against originals. Every page remains PARTIAL; independently identify omitted units from the pages rather than checking only supplied claims. Geography PDF29 continues on PDF30, both now linked to the Narmada claim. Source page boundaries matter.

Review source identity and rights. The English reproduction contains extraneous overlays and pedagogical simplifications. Those overlays were not cited or exported. The two primary/NCERT mirrored sources are excluded cached inputs with pinned acquisition provenance, not official-host authentication.

Read your role prompt and publish actual opened-page findings in your own namespace. No source acceptance is inherited from Researcher2.
''',
 'AUDITOR2-READY-NOW.md':'''# Auditor 2: evidence to examine, not just a plan

Read pilot-v1/slice.json, the five topic manifests and the five EXTERNAL-AI-CONTEXT.md packets. They include fifteen authored statements, limits and source locators. Raw support text is intentionally withheld from the external packets; independent recipients cannot verify quotations not supplied.

Build your topic consolidation and learner questions in your own namespace. Distinguish source evidence from the producer's interpretation, retain disagreements and record each missing coverage item. The pilot does not include the CAD debate, all regional leaders, current RBI rules or a complete official style guide.

All fifteen extracted units map forward to claims, but the pages are PARTIAL. That arithmetic must never become a claim that the source chapters are complete. Review what was never extracted.

Your own consolidation still needs independent source/technical review. Proceed with bounded questions and alternatives while sources are being checked.
''',
 'AUDITOR3-READY-NOW.md':'''# Auditor 3: actual index and fixtures to test

The starter validator passed its original twelve synthetic tests and the selected real pilot's structural test. Independently inspect its limits; it does not establish factual entailment, rights or retrieval quality.

Run build_pilot.py to reconstruct the fifteen-unit local FTS5 index when the original source files are available. The two excluded mirror PDFs may need verified reacquisition first. No whole source text needs to be exported.

The producer retrieval suite has fifteen cases: fourteen passes and one paraphrase miss. It includes a narrow explicit Tatya-to-Tantia spelling alias, which is lexical expansion, not semantic retrieval or general entity disambiguation. Tantia Bhil remains a separate entity. Retain the failed paraphrase query and create independent tests; do not report this calibration as an independent benchmark.

The full candidate discovery index separately covers text from 29,109 scanned pages, with unresolved extraction quality. Never call it a validated knowledge corpus. Vectors have not been built. Review packet completeness/rights and stale-index behavior in your own namespace.
'''}
 for name,text in docs.items():(H/name).write_text(text)
 print('Prepared',len(tasks),'source work packets and four role handoffs; no acknowledgment or execution inferred.')
if __name__=='__main__':main()

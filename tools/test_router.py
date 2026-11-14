import urllib.request
import json

for op in ['search', 'reasoning', 'math', 'code', 'verification']:
    url = f'http://127.0.0.1:8095/api/free-models/recommend?operation={op}'
    try:
        r = urllib.request.urlopen(url)
        d = json.loads(r.read())
        prim = d['recommended_primary']
        print(f"Operation: {op.upper():12} -> {prim['id']} [{prim['provider']}] ({prim['context_length']} ctx)")
        print(f"   Category: {d['task_category']}")
        print(f"   Rationale: {d['selection_rationale']}")
        fb = [f['id'] for f in d['fallback_chain']]
        print(f"   Fallbacks: {fb}")
        print("---")
    except Exception as e:
        print(f"Error for {op}:", e)

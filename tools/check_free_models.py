import urllib.request
import json

url = 'https://openrouter.ai/api/v1/models'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        models = data.get('data', [])
        print(f"Total models on OpenRouter: {len(models)}")
        free_models = []
        for m in models:
            pricing = m.get('pricing', {})
            prompt_cost = float(pricing.get('prompt', 1))
            comp_cost = float(pricing.get('completion', 1))
            mid = m.get('id', '')
            if (prompt_cost == 0 and comp_cost == 0) or mid.endswith(':free'):
                free_models.append({
                    'id': mid,
                    'name': m.get('name', mid),
                    'context_length': m.get('context_length', 0)
                })
        print(f"Total 100% FREE models on OpenRouter: {len(free_models)}")
        print("\nTop Free Models available right now:")
        for fm in sorted(free_models, key=lambda x: x['context_length'], reverse=True)[:15]:
            print(f"- {fm['id']} | Context: {fm['context_length']} tokens")
except Exception as e:
    print("Error querying OpenRouter:", e)

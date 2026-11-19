import json, re

with open(r'C:\Users\AkshatSinha\.config\kilo\kilo.jsonc', 'r', encoding='utf-8') as f:
    text = f.read()

# Strip comments if any or parse json
try:
    d = json.loads(text)
    providers = list(d.get('provider', {}).keys())
    print("Configured providers in Kilo:", providers)
    for p in providers:
        models = list(d['provider'][p].get('models', {}).keys())
        free_models = [m for m in models if 'free' in m.lower()]
        print(f"  {p}: total={len(models)}, free={len(free_models)} -> {free_models[:3]}")
except Exception as e:
    print("JSON Parse error:", e)

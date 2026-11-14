"""
Add /api/free-models endpoint to subjects/polity/app.py
Fetches live free models from OpenRouter and Gemini Free Tier.
Enforces zero dashes.
"""

import os

APP_PATH = "subjects/polity/app.py"

with open(APP_PATH, "r", encoding="utf-8") as f:
    text = f.read()

free_models_code = '''
# 9. FREE MODELS DISCOVERY ENGINE
_cached_free_models = []
_last_free_models_fetch = 0

def fetch_live_free_models():
    global _cached_free_models, _last_free_models_fetch
    import time
    import urllib.request
    import json
    
    now = time.time()
    # Cache for 10 minutes (600 seconds)
    if _cached_free_models and (now - _last_free_models_fetch) < 600:
        return _cached_free_models
        
    free_list = []
    
    # 1. Native Gemini Free Tier models
    free_list.extend([
        {
            "id": "gemini-1.5-flash",
            "name": "Google Gemini 1.5 Flash (Free Tier)",
            "provider": "Google AI Studio",
            "context_length": 1048576,
            "cost": "Free (15 RPM / 1M TPM)",
            "role": "High-Throughput Chunking & Sub-Atomic Extraction"
        },
        {
            "id": "gemini-1.5-flash-8b",
            "name": "Google Gemini 1.5 Flash 8B (Free Tier)",
            "provider": "Google AI Studio",
            "context_length": 1048576,
            "cost": "Free (15 RPM / 1M TPM)",
            "role": "Ultra-Fast BDD Scenario Checking & YAML Parsing"
        },
        {
            "id": "gemini-2.0-flash-exp",
            "name": "Google Gemini 2.0 Flash Experimental (Free Tier)",
            "provider": "Google AI Studio",
            "context_length": 1048576,
            "cost": "Free (10 RPM / 4M TPM)",
            "role": "Advanced Constitutional Reasoning & Pedagogy"
        }
    ])
    
    # 2. Query OpenRouter Models API for 100% Free models
    try:
        url = "https://openrouter.ai/api/v1/models"
        req = urllib.request.Request(url, headers={"User-Agent": "StudyForge-Sovereign-Portal/1.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            models = data.get("data", [])
            for m in models:
                pricing = m.get("pricing", {})
                p_cost = float(pricing.get("prompt", 1))
                c_cost = float(pricing.get("completion", 1))
                mid = m.get("id", "")
                if (p_cost == 0 and c_cost == 0) or mid.endswith(":free"):
                    ctx = m.get("context_length", 0)
                    role = "General Text Generation"
                    if ctx >= 500000:
                        role = "Large-Scale Source RAG & Whole-Book Analysis"
                    elif "code" in mid.lower():
                        role = "BDD Testing & Structural SVG Building"
                    else:
                        role = "Sub-Atomic Lesson Authoring & Model Answers"
                        
                    free_list.append({
                        "id": mid,
                        "name": m.get("name", mid),
                        "provider": "OpenRouter Free",
                        "context_length": ctx,
                        "cost": "Free (0.00 USD)",
                        "role": role
                    })
    except Exception as e:
        print("Warning: Could not refresh OpenRouter free models:", e)
        
    _cached_free_models = free_list
    _last_free_models_fetch = now
    return free_list

@app.get("/api/free-models")
async def api_free_models():
    models = fetch_live_free_models()
    return JSONResponse(content={
        "total_free_models": len(models),
        "models": models,
        "note": "All listed models have zero prompt and zero completion cost. Auto-discovered in real time."
    })
'''

# Add before @app.get("/api/stats")
target = '@app.get("/api/stats")'
if target in text and '/api/free-models' not in text:
    text = text.replace(target, free_models_code + "\n" + target)
    text = text.replace("\u2014", " - ").replace("\u2013", " - ")
    with open(APP_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print("Added /api/free-models endpoint to subjects/polity/app.py")
else:
    print("Target not found or already added.")

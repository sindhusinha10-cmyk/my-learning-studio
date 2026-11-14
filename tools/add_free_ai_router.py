"""
Add Intelligent Task-to-Model Free AI Router to subjects/polity/app.py
Maps specific operations (Search/RAG, Reasoning, Maths/Economics, Code/BDD/SVG, Fast Verification)
to the optimal active free AI model with automatic failover chains.
Enforces zero dashes.
"""

APP_PATH = "subjects/polity/app.py"

with open(APP_PATH, "r", encoding="utf-8") as f:
    text = f.read()

router_code = '''
# 10. INTELLIGENT TASK-TO-MODEL FREE AI ROUTER
TASK_SPECIALIZATION_RULES = {
    "search": {
        "title": "Document Search, Large PDF Ingestion & Cross-Book RAG",
        "keywords": ["search", "rag", "ingest", "pdf", "retrieval", "cross-book"],
        "min_context": 500000,
        "preferred_models": [
            "gemini-1.5-flash",
            "nvidia/nemotron-3.5-super-vl:free",
            "baidu/ernie-5.5-flash-preview:free",
            "inclusionai/ling-3.2-flash:free",
            "thinkingmachines/inkling-2-small:free"
        ],
        "rationale": "Requires massive context window (1M+ tokens) to digest full 400-page textbooks without splitting legal clauses."
    },
    "reasoning": {
        "title": "Constitutional Jurisprudence & Deep Analytical Reasoning",
        "keywords": ["reasoning", "law", "polity", "scaffolding", "analysis", "mains", "essay"],
        "min_context": 128000,
        "preferred_models": [
            "gemini-2.0-flash-exp",
            "nvidia/nemotron-3-ultra-550b-a55b:free",
            "google/gemma-4-31b-it:free",
            "nvidia/nemotron-3.5-lightning:free",
            "gemini-1.5-flash"
        ],
        "rationale": "Requires high-parameter reasoning capabilities to synthesize CAD debates, SC Constitution benches, and 4-pillar derivations."
    },
    "math": {
        "title": "Macroeconomic Calculations, Fiscal Deficits & Budget Formulas",
        "keywords": ["math", "economics", "budget", "deficit", "formula", "gdp", "gva", "msp"],
        "min_context": 64000,
        "preferred_models": [
            "gemini-2.0-flash-exp",
            "cohere/north-mini-code:free",
            "gemini-1.5-flash",
            "nvidia/nemotron-3.5-lightning:free"
        ],
        "rationale": "Requires rigorous arithmetic precision for national income deflators, revenue deficit bridges, and 15th FC borrowing quotas."
    },
    "code": {
        "title": "BDD Test Scenarios, SVG Coordinate Geometry & Structural Parsing",
        "keywords": ["code", "bdd", "svg", "diagram", "geometry", "gherkin", "yaml", "json"],
        "min_context": 64000,
        "preferred_models": [
            "cohere/north-mini-code:free",
            "gemini-1.5-flash-8b",
            "gemini-1.5-flash",
            "liquid/lfm-3-1.7b:free"
        ],
        "rationale": "Optimized for valid XML/SVG viewBox generation, Gherkin scenario validation, and strict syntax enforcement."
    },
    "verification": {
        "title": "Ultra-Fast Fact Checks, Word Counts & Zero-Dash Scans",
        "keywords": ["verification", "fast", "check", "regex", "wordcount", "nodash", "audit"],
        "min_context": 32000,
        "preferred_models": [
            "gemini-1.5-flash-8b",
            "liquid/lfm-3-1.7b:free",
            "gemini-1.5-flash",
            "recursive/flint-v1.0:free"
        ],
        "rationale": "Ultra-low latency models optimized for instant high-frequency checks without consuming heavy compute queues."
    }
}

def resolve_best_free_model(operation: str = "reasoning"):
    op = operation.lower().strip()
    rule_key = "reasoning"
    for rk, rdata in TASK_SPECIALIZATION_RULES.items():
        if op == rk or any(kw in op for kw in rdata["keywords"]):
            rule_key = rk
            break
            
    rule = TASK_SPECIALIZATION_RULES[rule_key]
    available_free = fetch_live_free_models()
    avail_map = {m["id"]: m for m in available_free}
    
    primary_model = None
    fallback_chain = []
    
    # Match preferred models that are currently online and free
    for p_id in rule["preferred_models"]:
        if p_id in avail_map:
            if not primary_model:
                primary_model = avail_map[p_id]
            else:
                fallback_chain.append(avail_map[p_id])
                
    # If no preferred model found, pick the highest context free model available
    if not primary_model and available_free:
        primary_model = available_free[0]
        fallback_chain = available_free[1:4]
        
    return {
        "operation": op,
        "task_category": rule["title"],
        "recommended_primary": primary_model,
        "fallback_chain": fallback_chain[:3],
        "selection_rationale": rule["rationale"],
        "connection_spec": {
            "endpoint": "https://openrouter.ai/api/v1/chat/completions" if primary_model and "OpenRouter" in primary_model.get("provider", "") else "https://generativelanguage.googleapis.com/v1beta/models",
            "auth_header": "Authorization: Bearer <KEY>",
            "temperature_recommendation": 0.1 if rule_key in ["math", "verification", "code"] else 0.4
        }
    }

@app.get("/api/free-models/recommend")
async def api_free_models_recommend(operation: str = Query("reasoning")):
    result = resolve_best_free_model(operation)
    return JSONResponse(content=result)

@app.get("/api/free-models/matrix")
async def api_free_models_matrix():
    matrix = {}
    for op_key in TASK_SPECIALIZATION_RULES.keys():
        matrix[op_key] = resolve_best_free_model(op_key)
    return JSONResponse(content={
        "status": "active",
        "description": "Dynamic task-to-model routing matrix for 100% free AI models.",
        "operations": matrix
    })
'''

# Insert router_code right after @app.get("/api/free-models")
target = '@app.get("/api/free-models")'
if target in text and '/api/free-models/recommend' not in text:
    # Find the end of api_free_models function
    end_of_func = text.find('return JSONResponse(', text.find(target))
    end_of_func = text.find('\n\n', end_of_func)
    
    text = text[:end_of_func] + "\n\n" + router_code.strip() + "\n\n" + text[end_of_func:]
    text = text.replace("\u2014", " - ").replace("\u2013", " - ")
    with open(APP_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print("Added Intelligent Free AI Router endpoints to subjects/polity/app.py")
else:
    print("Target not found or already added.")

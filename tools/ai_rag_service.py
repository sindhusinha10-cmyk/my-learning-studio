"""
AI RAG Service for StudyForge MPPSC
Supports:
- Multi-model OpenRouter with automatic fallback across free models
- Semantic/keyword text search over extracted textbook sources
- Session state logging to _temp/ai_workspaces/ sorted by last-modified
- Direct JSON HTTP endpoint and CLI mode
"""

import os
import sys
import json
import glob
import time
import urllib.request
import urllib.error

# Workspace directories
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
VAULT_DIR = os.path.join(BASE_DIR, 'subjects', 'polity', '00-source-vault')
TEMP_WORKSPACE_DIR = os.path.join(BASE_DIR, '_temp', 'ai_workspaces')
os.makedirs(TEMP_WORKSPACE_DIR, exist_ok=True)

# Free models hierarchy with automatic fallback (including enabled free models)
FREE_MODELS = [
    'deepseek-v4.1-flash-free',
    'glm-5.3-flash-free',
    'flint-40b-free',
    'beam-free',
    'big-pickle',
    'iceman-free',
    'particle-ai/particle-1:free',
    'google/gemma-4-31b-it:free',
    'liquid/lfm-3-1.7b:free',
    'inclusionai/ling-3.2-flash:free',
    'openrouter/free'
]

def get_openrouter_key():
    key_paths = [
        'F:/Code by Akshat/pat/openrouter saradha.txt',
        'F:\\Code by Akshat\\pat\\openrouter saradha.txt',
        os.path.join(BASE_DIR, '..', 'pat', 'openrouter saradha.txt')
    ]
    for p in key_paths:
        if os.path.exists(p):
            return open(p, 'r', encoding='utf-8').read().strip()
    return os.environ.get('OPENROUTER_API_KEY', '')

def search_textbook_vault(query, max_chars=4000):
    """Search extracted textbook documents for query keywords and return top matching excerpts."""
    query_tokens = [w.lower() for w in query.split() if len(w) > 3]
    if not query_tokens:
        query_tokens = [w.lower() for w in query.split()]

    matching_chunks = []
    txt_files = glob.glob(os.path.join(VAULT_DIR, '*.txt')) + glob.glob(os.path.join(VAULT_DIR, '*.md'))

    for file_path in txt_files:
        try:
            content = open(file_path, 'r', encoding='utf-8', errors='ignore').read()
            # Split into paragraphs
            paras = content.split('\n\n')
            for p in paras:
                p_clean = p.strip()
                if len(p_clean) < 40:
                    continue
                p_lower = p_clean.lower()
                matches = sum(1 for token in query_tokens if token in p_lower)
                if matches > 0:
                    matching_chunks.append((matches, os.path.basename(file_path), p_clean))
        except Exception:
            continue

    matching_chunks.sort(key=lambda x: x[0], reverse=True)
    
    combined = []
    total_len = 0
    for score, source, text in matching_chunks[:10]:
        chunk_str = f"[{source}]: {text}"
        if total_len + len(chunk_str) > max_chars:
            break
        combined.append(chunk_str)
        total_len += len(chunk_str)

    return '\n\n'.join(combined)

def call_openrouter(prompt, system_prompt="", preferred_model=None):
    """Query OpenRouter with automatic fallback across free models."""
    api_key = get_openrouter_key()
    if not api_key:
        return {"error": "OpenRouter API key not found in F:/Code by Akshat/pat/openrouter saradha.txt"}

    models_to_try = [preferred_model] if preferred_model and preferred_model in FREE_MODELS else []
    models_to_try += [m for m in FREE_MODELS if m not in models_to_try]

    last_error = ""
    for model_id in models_to_try:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        payload = {
            "model": model_id,
            "messages": messages,
            "temperature": 0.2
        }

        req = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=json.dumps(payload).encode('utf-8'),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/sindhusinha10-cmyk/mp",
                "X-Title": "StudyForge MPPSC RAG"
            }
        )

        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                res_data = json.loads(resp.read().decode('utf-8'))
                reply = res_data['choices'][0]['message']['content'].strip()
                # Clean em dashes and en dashes
                reply = reply.replace('\u2014', ' - ').replace('\u2013', ' - ')
                
                # Save workspace log
                log_workspace_action(model_id, prompt, reply)
                return {
                    "success": True,
                    "model_used": model_id,
                    "response": reply
                }
        except urllib.error.HTTPError as e:
            err_body = e.read().decode('utf-8', errors='ignore')
            last_error = f"{model_id} HTTP {e.code}: {err_body}"
            continue
        except Exception as e:
            last_error = f"{model_id} Error: {str(e)}"
            continue

    return {"error": f"All free models failed. Last error: {last_error}"}

def log_workspace_action(model_id, prompt, response):
    """Save action locally in _temp/ai_workspaces/ sorted by timestamp."""
    timestamp = int(time.time() * 1000)
    filename = f"workspace_session_{timestamp}.json"
    filepath = os.path.join(TEMP_WORKSPACE_DIR, filename)
    data = {
        "timestamp": timestamp,
        "iso_time": time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime()),
        "model": model_id,
        "prompt": prompt,
        "response": response
    }
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)

def get_latest_workspace_session():
    """Retrieve the most recent session file from _temp/ai_workspaces/ sorted by last-modified."""
    files = glob.glob(os.path.join(TEMP_WORKSPACE_DIR, 'workspace_session_*.json'))
    if not files:
        return None
    files.sort(key=os.path.getmtime, reverse=True)
    try:
        return json.load(open(files[0], 'r', encoding='utf-8'))
    except Exception:
        return None

def query_rag(user_prompt, atom_context=""):
    """Full RAG pipeline: search textbook vault, formulate prompt, query model."""
    context_text = search_textbook_vault(user_prompt + " " + atom_context)
    
    system_instruction = (
        "You are an authoritative MPPSC & UPSC Indian Polity scholar and pedagogical engineer. "
        "Strict Rule: Never use em-dashes or en-dashes; use standard hyphens or colons only. "
        "Use calm, scholarly, evidence-grounded prose. Ground your answers in the provided textbook sources."
    )

    full_prompt = (
        f"USER REQUEST: {user_prompt}\n\n"
        f"ACTIVE ATOM / TOPIC CONTEXT: {atom_context}\n\n"
        f"EXTRACTED TEXTBOOK SOURCE EVIDENCE:\n{context_text}\n\n"
        "Provide a concrete, high-precision answer with verified facts, statutory citations, and specific pedagogical improvements."
    )

    return call_openrouter(full_prompt, system_instruction)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        query = ' '.join(sys.argv[1:])
        print(f"Querying RAG for: {query}")
        result = query_rag(query)
        print(json.dumps(result, indent=2))
    else:
        print("AI RAG Service ready. Usage: python tools/ai_rag_service.py <query>")


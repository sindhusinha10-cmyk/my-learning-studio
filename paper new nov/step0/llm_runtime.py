"""LLM Runtime Glue (paper new nov/step0/llm_runtime.py).

Implements the 4 in-between LLM reliability modules specified in Spec-Kit 003 Doc 09:
1. Context Budget Packer (deterministic priority packing within token/char budget).
2. Broken JSON / Truncated HTML Auto-Healer (fence stripping, trailing-comma repair, HTML tag closure).
3. Prompt, Rubric, Model & Style-Fingerprint Version Stamper.
4. Provider Quota & Cooldown Scheduler (RPM/TPM tracking + 429 cooldown windows).
"""

from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple


# ------------------------------------------------------------------
# 1. Context Budget Packer
# ------------------------------------------------------------------
def pack_context_budget(
    sections: List[Dict[str, Any]],
    max_chars: int = 24000,
) -> Dict[str, Any]:
    """Deterministically pack prioritized context blocks into max_chars.

    Each section dict: {'name': str, 'priority': int (1=highest), 'text': str, 'required': bool}
    """
    ordered = sorted(sections, key=lambda s: (int(s.get('priority', 50)), str(s.get('name', ''))))
    packed: List[Dict[str, Any]] = []
    dropped: List[str] = []
    used = 0
    for sec in ordered:
        name = str(sec.get('name') or 'unnamed')
        text = str(sec.get('text') or '')
        required = bool(sec.get('required', False))
        remaining = max(0, max_chars - used)
        if len(text) <= remaining:
            packed.append({'name': name, 'text': text, 'truncated': False})
            used += len(text)
        elif remaining > 120 and required:
            trimmed = text[: remaining - 24].rstrip() + '\n[...trimmed for budget]'
            packed.append({'name': name, 'text': trimmed, 'truncated': True})
            used += len(trimmed)
        else:
            dropped.append(name)
    return {
        'packed': packed,
        'dropped': dropped,
        'used_chars': used,
        'max_chars': max_chars,
        'combined_text': '\n\n'.join(f"## {p['name']}\n{p['text']}" for p in packed),
    }


# ------------------------------------------------------------------
# 2. Broken JSON & Truncated HTML Auto-Healer
# ------------------------------------------------------------------
def heal_json_output(raw_text: str) -> Tuple[Any, Dict[str, Any]]:
    """Strip markdown code fences, repair trailing commas, and parse JSON safely."""
    text = str(raw_text or '').strip()
    repairs: List[str] = []
    if text.startswith('```'):
        text = re.sub(r'^```(?:json)?\s*', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\s*```$', '', text)
        repairs.append('stripped_markdown_fences')
    # Extract outermost JSON object or array if leading/trailing prose exists
    m_obj = re.search(r'(\{.*\}|\[.*\])', text, flags=re.DOTALL)
    if m_obj and m_obj.group(1) != text:
        text = m_obj.group(1)
        repairs.append('extracted_json_span')
    # Remove trailing commas before } or ]
    cleaned = re.sub(r',\s*([}\]])', r'\1', text)
    if cleaned != text:
        text = cleaned
        repairs.append('removed_trailing_commas')
    parsed = json.loads(text)
    return parsed, {'healed': len(repairs) > 0, 'repairs': repairs}


VOID_HTML_TAGS = frozenset({'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'})


def heal_truncated_html(html_text: str) -> Tuple[str, Dict[str, Any]]:
    """Detect unclosed HTML tags from max-token truncation and close them cleanly."""
    text = str(html_text or '').strip()
    repairs: List[str] = []
    if text.startswith('```'):
        text = re.sub(r'^```(?:html)?\s*', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\s*```$', '', text)
        repairs.append('stripped_markdown_fences')

    stack: List[str] = []
    for m in re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>', text):
        is_close, tag, self_close = m.group(1) == '/', m.group(2).lower(), m.group(3) == '/'
        if self_close or tag in VOID_HTML_TAGS:
            continue
        if not is_close:
            stack.append(tag)
        elif stack and tag in stack:
            while stack:
                top = stack.pop()
                if top == tag:
                    break

    was_truncated = len(stack) > 0
    if was_truncated:
        closing = ''.join(f'</{t}>' for t in reversed(stack))
        text = text + closing
        repairs.append(f'closed_unclosed_tags:{",".join(reversed(stack))}')
    return text, {'truncated_detected': was_truncated, 'healed': len(repairs) > 0, 'repairs': repairs}


# ------------------------------------------------------------------
# 3. Prompt / Rubric / Model Version Stamper
# ------------------------------------------------------------------
def build_provenance_stamp(
    prompt_version: str,
    rubric_version: str,
    model_id: str,
    style_fingerprint_hash: str = '',
) -> Dict[str, str]:
    return {
        'prompt_version': str(prompt_version or 'v1'),
        'rubric_version': str(rubric_version or 'v1'),
        'model_id': str(model_id or 'unknown'),
        'style_fingerprint_hash': str(style_fingerprint_hash or ''),
    }


# ------------------------------------------------------------------
# 4. Provider Quota & Cooldown Scheduler
# ------------------------------------------------------------------
@dataclass
class ProviderState:
    name: str
    rpm_limit: int = 15
    cooldown_until: float = 0.0
    request_timestamps: List[float] = field(default_factory=list)
    consecutive_429s: int = 0


class ProviderCooldownScheduler:
    """Tracks per-provider RPM usage and 429 cooldown windows for free_model_router."""

    def __init__(self, providers: Optional[Dict[str, int]] = None) -> None:
        defaults = providers or {'primary_strong': 15, 'fallback_fast': 30}
        self.providers: Dict[str, ProviderState] = {
            name: ProviderState(name=name, rpm_limit=rpm) for name, rpm in defaults.items()
        }

    def record_429(self, provider_name: str, base_cooldown_sec: int = 30, now: Optional[float] = None) -> Dict[str, Any]:
        ts = now if now is not None else time.time()
        st = self.providers.setdefault(provider_name, ProviderState(name=provider_name))
        st.consecutive_429s += 1
        wait_sec = min(300, base_cooldown_sec * (2 ** (st.consecutive_429s - 1)))
        st.cooldown_until = ts + wait_sec
        return {'provider': provider_name, 'cooldown_seconds': wait_sec, 'consecutive_429s': st.consecutive_429s}

    def record_success(self, provider_name: str, now: Optional[float] = None) -> None:
        ts = now if now is not None else time.time()
        st = self.providers.setdefault(provider_name, ProviderState(name=provider_name))
        st.consecutive_429s = 0
        st.request_timestamps = [t for t in st.request_timestamps if ts - t < 60.0]
        st.request_timestamps.append(ts)

    def pick_available(self, preferred_order: List[str], now: Optional[float] = None) -> Optional[str]:
        ts = now if now is not None else time.time()
        for name in preferred_order:
            st = self.providers.get(name)
            if not st:
                continue
            if ts < st.cooldown_until:
                continue
            recent = [t for t in st.request_timestamps if ts - t < 60.0]
            st.request_timestamps = recent
            if len(recent) < st.rpm_limit:
                return name
        return None

    def health_snapshot(self, now: Optional[float] = None) -> Dict[str, Any]:
        ts = now if now is not None else time.time()
        out = {}
        for name, st in self.providers.items():
            recent = [t for t in st.request_timestamps if ts - t < 60.0]
            out[name] = {
                'rpm_used': len(recent),
                'rpm_limit': st.rpm_limit,
                'in_cooldown': ts < st.cooldown_until,
                'cooldown_remaining_sec': max(0, int(st.cooldown_until - ts)),
                'consecutive_429s': st.consecutive_429s,
            }
        return out

"""
step4/image_prompts.py: Step 4 Image Prompt Manager state and operations.

Manages batches of illustration prompts (20 prompts per batch, max 100 per
step) persisted to runtime/step4/image_prompts.json. Each prompt carries a
status (new, copied, done, rejected), optional generated image path with
provenance, and a locked_next flag: marking a prompt done unlocks the next
prompt in its batch.

Also builds the Dynamic Arena / Flow Prompt: one comprehensive replacement
prompt covering only rejected or missing images, with camera angle,
Indian-style anime rendering for persons, clearest information layout, and
paired inline SVG plus sr-only context requirements.

Deterministic, stdlib-only. Zero U+2013 and U+2014 characters in all strings.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
STEP4_DIR = PROJECT / "runtime" / "step4"
IMAGES_DIR = STEP4_DIR / "images"
PROMPTS_PATH = STEP4_DIR / "image_prompts.json"

BATCH_SIZE = 20
MAX_PROMPTS_PER_STEP = 100
DEFAULT_STYLE = "Painted Anime"
SCHEMA_VERSION = "step4.image_prompts.v1"

_SLUG_RE = re.compile(r"[^A-Za-z0-9._-]+")
_DASH_RE = re.compile("[\u2013\u2014]")


def _now() -> str:
    return datetime.now(tz=timezone.utc).isoformat().replace("+00:00", "Z")


def _safe_subject(subject: str) -> str:
    return _SLUG_RE.sub("_", str(subject or "default")).strip("._") or "default"


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def atomic_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def empty_state(subject: str) -> Dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "subject": _safe_subject(subject),
        "updated_at": _now(),
        "batches": [],
        "arena_prompt": None,
    }


def load_state(subject: str) -> Dict[str, Any]:
    subject = _safe_subject(subject)
    if not PROMPTS_PATH.is_file():
        return empty_state(subject)
    try:
        data = json.loads(PROMPTS_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return empty_state(subject)
    if data.get("subject") != subject:
        return empty_state(subject)
    return data


def save_state(subject: str, state: Dict[str, Any]) -> Dict[str, Any]:
    state["subject"] = _safe_subject(subject)
    state["updated_at"] = _now()
    state["sha256"] = _sha256_text(json.dumps(state, ensure_ascii=False, sort_keys=True))
    atomic_json(PROMPTS_PATH, state)
    return state


def _total_prompts(state: Dict[str, Any]) -> int:
    return sum(len(batch.get("prompts", [])) for batch in state.get("batches", []))


def ensure_batches(subject: str, count: int) -> Dict[str, Any]:
    """Create or trim prompt slots so batches hold up to BATCH_SIZE prompts,
    with a hard cap of MAX_PROMPTS_PER_STEP total prompts."""
    count = max(0, min(int(count), MAX_PROMPTS_PER_STEP))
    state = load_state(subject)
    current = _total_prompts(state)
    if count <= current:
        # Trim from the end, keeping only non-done prompts removable.
        while _total_prompts(state) > count:
            batch = state["batches"][-1]
            prompts = batch.get("prompts", [])
            removable = [p for p in prompts if p.get("status") != "done"]
            if not removable:
                break
            victim = removable[-1]["id"]
            batch["prompts"] = [p for p in prompts if p["id"] != victim]
            if not batch["prompts"]:
                state["batches"].pop()
        return save_state(subject, state)
    batches = state.setdefault("batches", [])
    while _total_prompts(state) + BATCH_SIZE <= count or not batches or len(batches[-1]["prompts"]) < BATCH_SIZE:
        if _total_prompts(state) >= MAX_PROMPTS_PER_STEP:
            break
        if batches and len(batches[-1]["prompts"]) >= BATCH_SIZE:
            batches.append({"batch": len(batches) + 1, "prompts": []})
        if not batches:
            batches.append({"batch": 1, "prompts": []})
        batch = batches[-1]
        existing = len(batch["prompts"])
        for i in range(existing, BATCH_SIZE):
            if _total_prompts(state) >= MAX_PROMPTS_PER_STEP:
                break
            batch["prompts"].append(_new_prompt(batch["batch"], i, existing))
        if len(batch["prompts"]) >= BATCH_SIZE:
            continue
        if _total_prompts(state) >= MAX_PROMPTS_PER_STEP:
            break
    return save_state(subject, state)


def _new_prompt(batch_no: int, index: int, seed: int) -> Dict[str, Any]:
    prompt_id = "img-%02d-%02d-%s" % (batch_no, index + 1, _sha256_text("%s-%s-%s" % (batch_no, index, seed))[:8])
    return {
        "id": prompt_id,
        "batch": batch_no,
        "index": index,
        "text": "",
        "topic": "",
        "style": DEFAULT_STYLE,
        "status": "new",
        "copied": False,
        "image_path": None,
        "generated_via": None,
        "provenance": None,
        "locked_next": False,
        "updated_at": _now(),
    }


def _find_prompt(state: Dict[str, Any], prompt_id: str) -> Optional[Dict[str, Any]]:
    for batch in state.get("batches", []):
        for prompt in batch.get("prompts", []):
            if prompt.get("id") == prompt_id:
                return prompt
    return None


def _unlock_next(state: Dict[str, Any], prompt: Dict[str, Any]) -> None:
    batch = next((b for b in state.get("batches", []) if b.get("batch") == prompt.get("batch")), None)
    if not batch:
        return
    prompts = sorted(batch.get("prompts", []), key=lambda p: p.get("index", 0))
    for p in prompts:
        if p.get("index", 0) > prompt.get("index", 0):
            p["locked_next"] = False
            return


def mark_copied(subject: str, prompt_id: str) -> Dict[str, Any]:
    state = load_state(subject)
    prompt = _find_prompt(state, prompt_id)
    if prompt is None:
        raise KeyError("prompt not found: %s" % prompt_id)
    prompt["copied"] = True
    prompt["status"] = "copied" if prompt.get("status") == "new" else prompt.get("status")
    prompt["updated_at"] = _now()
    return save_state(subject, state)


def mark_done(subject: str, prompt_id: str, image_path: Optional[str] = None, via: Optional[str] = None) -> Dict[str, Any]:
    state = load_state(subject)
    prompt = _find_prompt(state, prompt_id)
    if prompt is None:
        raise KeyError("prompt not found: %s" % prompt_id)
    prompt["status"] = "done"
    if image_path:
        prompt["image_path"] = image_path
    if via:
        prompt["generated_via"] = via
    prompt["updated_at"] = _now()
    _unlock_next(state, prompt)
    return save_state(subject, state)


def mark_rejected(subject: str, prompt_id: str) -> Dict[str, Any]:
    state = load_state(subject)
    prompt = _find_prompt(state, prompt_id)
    if prompt is None:
        raise KeyError("prompt not found: %s" % prompt_id)
    prompt["status"] = "rejected"
    prompt["updated_at"] = _now()
    return save_state(subject, state)


def set_prompt_text(subject: str, prompt_id: str, text: str, topic: str = "") -> Dict[str, Any]:
    text = str(text or "")
    if _DASH_RE.search(text):
        raise ValueError("prompt text must not contain en-dash or em-dash characters")
    state = load_state(subject)
    prompt = _find_prompt(state, prompt_id)
    if prompt is None:
        raise KeyError("prompt not found: %s" % prompt_id)
    prompt["text"] = text
    if topic:
        prompt["topic"] = str(topic)
    prompt["updated_at"] = _now()
    return save_state(subject, state)


def _image_out_path(subject: str, prompt_id: str) -> Path:
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    return IMAGES_DIR / ("%s-%s.png" % (_safe_subject(subject), prompt_id))


def generate_image(subject: str, prompt_id: str, via: str = "perchance") -> Dict[str, Any]:
    """Run the raster generation for one prompt. via: perchance or cloudflare.

    Perchance lane drives tools/perchance_image.mjs (Playwright + Edge).
    Cloudflare lane requires the unlocked vault key; never prints credentials.
    """
    state = load_state(subject)
    prompt = _find_prompt(state, prompt_id)
    if prompt is None:
        raise KeyError("prompt not found: %s" % prompt_id)
    text = str(prompt.get("text") or "").strip()
    if not text:
        raise ValueError("prompt text is empty; set the prompt text first")
    via = str(via or "perchance").lower()
    if via not in ("perchance", "cloudflare"):
        raise ValueError("via must be perchance or cloudflare")

    if via == "perchance":
        script = PROJECT.parent / "tools" / "perchance_image.mjs"
        if not script.is_file():
            raise FileNotFoundError("perchance tool missing: %s" % script)
        out_path = _image_out_path(subject, prompt_id)
        cmd = [
            "node", str(script),
            "--prompt", text,
            "--out", str(out_path),
            "--style", str(prompt.get("style") or DEFAULT_STYLE),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if proc.returncode != 0:
            raise RuntimeError("perchance generation failed (exit %s): %s" % (proc.returncode, (proc.stderr or proc.stdout or "").strip()[:300]))
        provenance_path = Path(str(out_path) + ".provenance.json")
        provenance = None
        if provenance_path.is_file():
            try:
                provenance = json.loads(provenance_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                provenance = None
        prompt["image_path"] = str(out_path.relative_to(PROJECT)).replace("\\", "/")
        prompt["generated_via"] = "perchance"
        prompt["provenance"] = provenance
        prompt["status"] = "done"
        prompt["updated_at"] = _now()
        _unlock_next(state, prompt)
        return save_state(subject, state)

    # Cloudflare Workers AI lane: key stays server-side in the vault.
    # The Workers AI image call is not wired yet; fail closed with a clear
    # status instead of pretending. The perchance lane above is the live route.
    raise RuntimeError("CLOUDFLARE_ROUTE_NOT_WIRED: Cloudflare Workers AI image call is not wired yet; use the perchance lane")


ARENA_KEYWORDS = (
    "camera angle",
    "Indian-style anime",
    "clearest information layout",
    "inline SVG",
    "sr-only",
)


def dynamic_arena_prompt(subject: str) -> Dict[str, Any]:
    """Regenerate ONE comprehensive prompt covering only rejected or missing
    (not done) images."""
    state = load_state(subject)
    targets: List[Dict[str, Any]] = []
    for batch in state.get("batches", []):
        for prompt in batch.get("prompts", []):
            if prompt.get("status") in ("rejected", "new", "copied") and not prompt.get("image_path"):
                targets.append(prompt)
    lines = [
        "Regenerate illustration prompts for the following rejected or missing images only.",
        "For every image below produce ONE comprehensive generation prompt with these rules:",
        "1. State the camera angle explicitly (for example: wide establishing shot, eye level, three-quarter view).",
        "2. Render all persons in Indian-style anime (Painted Anime art style, Indian features and dress where the topic involves Indian people).",
        "3. Use the clearest information layout: subject first, one focal action, readable signage only where it carries information, no clutter.",
        "4. Pair every raster image with an inline SVG diagram plus an sr-only text twin for the assembled book; label each as an illustration, never as primary evidence.",
        "",
        "Images needing regeneration:",
    ]
    for prompt in targets:
        label = prompt.get("topic") or prompt.get("id")
        existing = (prompt.get("text") or "").strip()
        lines.append("- [%s] %s%s" % (prompt.get("status"), label, (": " + existing) if existing else ""))
    if not targets:
        lines.append("- none: every prompt already has a done image or no prompts exist yet.")
    text = "\n".join(lines)
    if _DASH_RE.search(text):
        raise ValueError("arena prompt must not contain en-dash or em-dash characters")
    state["arena_prompt"] = {
        "text": text,
        "targets": [p.get("id") for p in targets],
        "generated_at": _now(),
    }
    return save_state(subject, state)

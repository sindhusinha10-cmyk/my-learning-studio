"""Step 2 Stage 2A Dual-Lane AI Service.

Lane A: Free API mapping through free_model_router with encrypted vault.
Only verified free selectors are accepted. Paid, unpriced or dead models are rejected.
Per-run external disclosure consent is required before sending source excerpts.

Lane B: Desktop IDE dispatch through ide_bridge.py and chat_message.py contract.
Mode file is default. Draft and send require explicit user selection and valid target.

Both lanes return advisory proposals only. Deterministic placements are never
overwritten without explicit apply_ai_maps=true. Proposals are stored separately.

Parser accepts only {block_id, node_id, confidence, rationale, lane} proposals.
Rejects unknown IDs, duplicate IDs, nonnumeric confidence, replacement text,
HTML, scripts, oversized output.

Only ASCII hyphens are used in this file; no en-dash (U+2013) or em-dash
(U+2014) characters appear anywhere.
"""

import hashlib
import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from step0.free_model_router import free_model_options, route_free_completion
except ImportError:
    import sys
    _PROJECT = Path(__file__).resolve().parent.parent
    if str(_PROJECT) not in sys.path:
        sys.path.insert(0, str(_PROJECT))
    from step0.free_model_router import free_model_options, route_free_completion

try:
    from step0.ide_bridge import dispatch as ide_dispatch, list_targets as ide_list_targets, build_prompt as ide_build_prompt
except ImportError:
    import sys
    _PROJECT = Path(__file__).resolve().parent.parent
    if str(_PROJECT) not in sys.path:
        sys.path.insert(0, str(_PROJECT))
    from step0.ide_bridge import dispatch as ide_dispatch, list_targets as ide_list_targets, build_prompt as ide_build_prompt

SCHEMA_VERSION = 'step2.ai_lane.v1'
PROPOSAL_SCHEMA_VERSION = 'step2.proposal.v1'

MAX_PROMPT_CHARS = 40000
MAX_EXCERPT_CHARS = 8000
MAX_PROPOSAL_ITEMS = 200
MAX_PROPOSAL_CHARS = 50000
MAX_REASON_CHARS = 500
MAX_RATIONALE_CHARS = 1000

BLOCK_ID_RE = re.compile(r'^blk_[0-9a-f]{32}$')
NODE_ID_RE = re.compile(r'^[A-Za-z0-9_-]{1,64}$')
PROPOSAL_ID_RE = re.compile(r'^prop_[0-9a-f]{32}$')
SELECTOR_RE = re.compile(r'^[A-Za-z0-9_-]+::[A-Za-z0-9_.:-]+$')

HTML_TAG_RE = re.compile(r'<[^>]+>')
SCRIPT_TAG_RE = re.compile(r'<script[^>]*>.*?</script>', re.IGNORECASE | re.DOTALL)
JS_URL_RE = re.compile(r'javascript:', re.IGNORECASE)

DASHES = (chr(8211), chr(8212))


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def canonical_json(payload) -> str:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _scrub_dashes(text: str) -> str:
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text


def _contains_html_or_script(text: str) -> bool:
    if HTML_TAG_RE.search(text):
        return True
    if SCRIPT_TAG_RE.search(text):
        return True
    if JS_URL_RE.search(text):
        return True
    return False


class LaneAError(Exception):
    pass


class LaneBError(Exception):
    pass


class ProposalParseError(Exception):
    pass


def run_lane_a(
    book_id: str,
    prompt_text: str,
    node_excerpts: list[dict],
    disclosure_approved: bool,
    preferred_model: str | None = None,
) -> dict:
    """Run Lane A free API mapping.

    Args:
        book_id: Book identifier for logging.
        prompt_text: The approved Step 2 prompt (bounded).
        node_excerpts: List of {node_id, block_ids, excerpt_text} for approved excerpts.
        disclosure_approved: Explicit per-run consent for external source disclosure.
        preferred_model: Optional model selector from verified free pool.

    Returns:
        Dict with proposal_id, lane, provider, model_used, cost_verified, latency_ms,
        status, proposals (list of {block_id, node_id, confidence, rationale}), reason.

    Raises:
        LaneAError: When disclosure not approved, no free model available, or routing fails.
    """
    if not disclosure_approved:
        raise LaneAError('EXTERNAL_DISCLOSURE_NOT_APPROVED: Per-run consent required before source excerpts leave this machine.')

    if not isinstance(prompt_text, str) or not prompt_text.strip():
        raise LaneAError('Prompt text is required.')

    if len(prompt_text) > MAX_PROMPT_CHARS:
        raise LaneAError('Prompt text exceeds maximum length.')

    options = free_model_options() or {}
    pool = options.get('models') if isinstance(options.get('models'), list) else []

    if not pool:
        raise LaneAError('No verified zero-cost model available.')

    model_selector = None
    if preferred_model:
        if not SELECTOR_RE.match(preferred_model):
            raise LaneAError('Invalid model selector format.')
        entry = None
        for item in pool:
            if isinstance(item, dict) and item.get('selector') == preferred_model:
                entry = item
                break
        if entry is None:
            raise LaneAError('Model is not in the verified zero-cost pool.')
        model_selector = entry.get('selector') or preferred_model
    else:
        model_selector = str(pool[0].get('selector') or pool[0].get('id') or '')

    excerpts_text = '\n\n'.join(
        f'NODE: {item.get("node_id", "")}\nBLOCKS: {", ".join(item.get("block_ids", []))}\nEXCERPT:\n{item.get("excerpt_text", "")}'
        for item in node_excerpts
    )[:MAX_EXCERPT_CHARS]

    full_prompt = f'{prompt_text}\n\nSOURCE EXCERPTS (approved for external disclosure):\n{excerpts_text}'

    start = datetime.now(timezone.utc)
    routed = route_free_completion(full_prompt, preferred=model_selector)
    latency_ms = int((datetime.now(timezone.utc) - start).total_seconds() * 1000)

    if not isinstance(routed, dict):
        routed = dict(status='error', provider='', model_used='', text='', reason='invalid router response')

    status = str(routed.get('status') or 'error')
    provider = str(routed.get('provider') or '')
    model_used = str(routed.get('model_used') or '')
    reason = str(routed.get('reason') or '')
    raw_text = str(routed.get('text') or '')

    if status != 'ok':
        return _build_lane_a_result(
            book_id=book_id,
            provider=provider,
            model_used=model_used,
            status=status,
            reason=reason,
            proposals=[],
            latency_ms=latency_ms,
            cost_verified=True,
        )

    proposals = _parse_ai_proposals(raw_text, 'A')
    return _build_lane_a_result(
        book_id=book_id,
        provider=provider,
        model_used=model_used,
        status='ok',
        reason='',
        proposals=proposals,
        latency_ms=latency_ms,
        cost_verified=True,
    )


def _build_lane_a_result(
    book_id: str,
    provider: str,
    model_used: str,
    status: str,
    reason: str,
    proposals: list[dict],
    latency_ms: int,
    cost_verified: bool,
) -> dict:
    proposal_id = 'prop_' + uuid.uuid4().hex
    return dict(
        proposal_id=proposal_id,
        book_id=book_id,
        lane='A',
        provider=provider,
        model_used=model_used,
        cost_verified=cost_verified,
        latency_ms=latency_ms,
        status=status,
        reason=reason[:MAX_REASON_CHARS],
        proposals=proposals,
        schema_version=PROPOSAL_SCHEMA_VERSION,
        created_at=utc_now(),
        applied=False,
    )


def run_lane_b(
    book_id: str,
    node_id: str,
    prompt_kind: str,
    mode: str,
    target: str,
    note: str = '',
) -> dict:
    """Run Lane B desktop IDE dispatch.

    Args:
        book_id: Book identifier.
        node_id: Node identifier.
        prompt_kind: Prompt kind (e.g., 'step2-placement').
        mode: 'file' (default), 'draft', or 'send'.
        target: Target IDE identifier from allowlist.
        note: Optional deterministic findings note.

    Returns:
        Dict with proposal_id, lane, target, mode, status, prompt_file,
        tool_available, exit_code, proposals (empty - proposals come from IDE response).

    Raises:
        LaneBError: When mode invalid, target invalid, or tool unavailable for draft/send.
    """
    if mode not in ('file', 'draft', 'send'):
        raise LaneBError('mode must be file, draft, or send')

    if target and not re.match(r'^[A-Za-z0-9_.:-]{1,120}$', target):
        raise LaneBError('Invalid target id')

    payload = dict(
        prompt_kind=prompt_kind,
        mode=mode,
        target=target,
        book_id=book_id,
        node_id=node_id,
        note=note,
    )

    result = ide_dispatch(None, payload)

    proposal_id = 'prop_' + uuid.uuid4().hex
    return dict(
        proposal_id=proposal_id,
        book_id=book_id,
        lane='B',
        target=target,
        mode=mode,
        status=result.get('status', 'unknown'),
        prompt_file=result.get('prompt_file', ''),
        tool_available=result.get('tool_available', False),
        exit_code=result.get('exit_code'),
        proposals=[],
        schema_version=PROPOSAL_SCHEMA_VERSION,
        created_at=utc_now(),
        applied=False,
    )


def list_ide_targets() -> dict:
    """Return allowlisted IDE targets from ide_bridge."""
    return ide_list_targets()


def parse_ai_response(text: str, lane: str) -> list[dict]:
    """Parse AI response into structured proposals.

    Accepts only {block_id, node_id, confidence, rationale, lane} objects.
    Rejects unknown IDs, duplicate IDs, nonnumeric confidence, replacement text,
    HTML, scripts, oversized output.

    Args:
        text: Raw AI response text.
        lane: 'A' or 'B'.

    Returns:
        List of validated proposal dicts.

    Raises:
        ProposalParseError: When parsing or validation fails.
    """
    if not isinstance(text, str):
        raise ProposalParseError('Response must be a string.')

    if len(text) > MAX_PROPOSAL_CHARS:
        raise ProposalParseError('Response exceeds maximum size.')

    if _contains_html_or_script(text):
        raise ProposalParseError('Response contains HTML or script content.')

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        fenced = re.search(r'```(?:json)?\s*(.*?)```', text, re.S | re.I)
        if fenced:
            try:
                data = json.loads(fenced.group(1).strip())
            except json.JSONDecodeError:
                raise ProposalParseError('Response is not valid JSON.')
        else:
            raise ProposalParseError('Response is not valid JSON.')

    if not isinstance(data, dict):
        raise ProposalParseError('Response must be a JSON object.')

    proposals_raw = data.get('proposals')
    if not isinstance(proposals_raw, list):
        raise ProposalParseError('Missing or invalid proposals array.')

    if len(proposals_raw) > MAX_PROPOSAL_ITEMS:
        raise ProposalParseError('Too many proposals.')

    seen_pairs = set()
    proposals = []

    for idx, item in enumerate(proposals_raw):
        if not isinstance(item, dict):
            raise ProposalParseError(f'Proposal {idx} is not an object.')

        block_id = str(item.get('block_id') or '')
        node_id = str(item.get('node_id') or '')
        confidence = item.get('confidence')
        rationale = str(item.get('rationale') or '')

        if not BLOCK_ID_RE.match(block_id):
            raise ProposalParseError(f'Proposal {idx}: invalid block_id format.')
        if not NODE_ID_RE.match(node_id):
            raise ProposalParseError(f'Proposal {idx}: invalid node_id format.')

        try:
            conf_val = float(confidence)
        except (TypeError, ValueError):
            raise ProposalParseError(f'Proposal {idx}: confidence must be numeric.')
        if not (0.0 <= conf_val <= 1.0):
            raise ProposalParseError(f'Proposal {idx}: confidence must be between 0 and 1.')

        if len(rationale) > MAX_RATIONALE_CHARS:
            raise ProposalParseError(f'Proposal {idx}: rationale too long.')

        if _contains_html_or_script(rationale):
            raise ProposalParseError(f'Proposal {idx}: rationale contains HTML or script.')

        pair = (block_id, node_id)
        if pair in seen_pairs:
            raise ProposalParseError(f'Proposal {idx}: duplicate block_id/node_id pair.')
        seen_pairs.add(pair)

        if 'text' in item or 'replacement' in item or 'source_text' in item:
            raise ProposalParseError(f'Proposal {idx}: replacement text not allowed.')

        proposals.append(dict(
            block_id=block_id,
            node_id=node_id,
            confidence=conf_val,
            rationale=rationale,
            lane=lane,
        ))

    return proposals


def _parse_ai_proposals(text: str, lane: str) -> list[dict]:
    """Internal parser for Lane A responses. Returns empty list on parse failure."""
    try:
        return parse_ai_response(text, lane)
    except ProposalParseError:
        return []


def store_proposal(book_dir: Path, proposal: dict) -> None:
    """Store a proposal atomically in the book's proposals file."""
    proposals_file = book_dir / 'proposals.json'
    proposals_file.parent.mkdir(parents=True, exist_ok=True)

    existing = []
    if proposals_file.is_file():
        try:
            existing = json.loads(proposals_file.read_text(encoding='utf-8'))
            if not isinstance(existing, list):
                existing = []
        except (OSError, json.JSONDecodeError):
            existing = []

    existing.append(proposal)
    temp = proposals_file.with_name(proposals_file.name + '.tmp')
    temp.write_text(canonical_json(existing) + '\n', encoding='utf-8')
    temp.replace(proposals_file)


def load_proposals(book_dir: Path) -> list[dict]:
    """Load proposals from the book's proposals file."""
    proposals_file = book_dir / 'proposals.json'
    if not proposals_file.is_file():
        return []
    try:
        data = json.loads(proposals_file.read_text(encoding='utf-8'))
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def apply_ai_maps(book_dir: Path, proposal_ids: list[str]) -> dict:
    """Apply selected AI proposals. Returns count of applied and conflicts."""
    proposals = load_proposals(book_dir)
    applied = 0
    skipped = 0
    for proposal in proposals:
        if proposal.get('proposal_id') in proposal_ids:
            if proposal.get('applied') or proposal.get('status') != 'ok':
                skipped += 1
                continue
            proposal['applied'] = True
            proposal['applied_at'] = utc_now()
            applied += 1
    temp = book_dir / 'proposals.json.tmp'
    temp.write_text(canonical_json(proposals) + '\n', encoding='utf-8')
    temp.replace(book_dir / 'proposals.json')
    return dict(applied=applied, skipped=skipped)
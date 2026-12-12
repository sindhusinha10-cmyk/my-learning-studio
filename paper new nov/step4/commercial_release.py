"""
step4/commercial_release.py: Phase 3 Commercial Media Gates, 5B-Preflight Validator,
P15 Single-Block Errata Patcher, and Read-Only Animation Story Seed Exporter.

Enforced gates:
- CRIT-COMM-LIC: Commercial media license gate (hard-rejects CC-BY-NC, unknown
  license, and third-party watermarked stock/publisher logos; never crops copyrighted logos).
- CRIT-MEDIA-DISC: Hard-fails AI_GENERATED_IMAGINATION missing mandatory disclosure.
- CRIT-IMG-QUAL: >= 800px digital / >= 300 DPI print resolution check.
- 5B-Preflight: Embedded fonts, print DPI, 0 stale/legacy phase-* chapters,
  0 unapproved chapters, SHA-256 manifest, manual owner_signed=False until Owner signs.
- P15 Errata Patcher: Surgical v1.0 -> v1.1 update targeting chapter_id + block_id,
  respecting human_locked=True and emitting a structured changelog.
- export_story_seed(): Produces read-only story_seed.json for the separate
  Cartoon/Video Studio Webapp.

Zero-Dash Rule: 0 U+2013 (en-dash) and 0 U+2014 (em-dash). Plain ASCII "-" only.
"""

from __future__ import annotations

import copy
import datetime
import hashlib
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple


ALLOWED_COMMERCIAL_LICENSES = {
    "PUBLIC DOMAIN",
    "PUBLIC_DOMAIN",
    "PD",
    "CC0",
    "CC0-1.0",
    "CC-BY",
    "CC-BY-3.0",
    "CC-BY-4.0",
    "CC-BY-SA",
    "CC-BY-SA-3.0",
    "CC-BY-SA-4.0",
    "ORIGINAL_DATA_SVG",
    "DATA_SVG",
    "OWNED_COMMERCIAL",
}

FORBIDDEN_WATERMARK_PROVIDERS: Tuple[str, ...] = (
    "shutterstock",
    "getty",
    "gettyimages",
    "alamy",
    "istock",
    "istockphoto",
    "adobestock",
    "adobe stock",
    "dreamstime",
    "123rf",
    "depositphotos",
    "reuters",
    "associated press",
    "ap photo",
    "pti photo",
    "afp",
    "corbis",
    "vecteezy pro",
)

LEGACY_PHASE_MARKERS: Tuple[str, ...] = (
    "phase-trigger",
    "phase-mech",
    "phase-mechanism",
    "phase-outcome",
    "phase-trap",
)

STALE_CHAPTER_STATUSES = {
    "STALE",
    "NEEDS_CLEAN_REGEN",
    "PENDING_RE_SIGNOFF",
    "LEGACY",
    "INTERRUPTED",
}

MIN_DIGITAL_PX = 800
MIN_PRINT_DPI = 300

ALLOWED_AUDIO_MODES = frozenset({"sfx_only_text_popups", "voice_plus_sfx"})
DEFAULT_AUDIO_MODE = "sfx_only_text_popups"

_VERSION_RE = re.compile(r"^v?(\d+)\.(\d+)(?:\.(\d+))?$", re.IGNORECASE)
_DATA_STEP_RE = re.compile(r'data-step\s*=\s*["\'](\d+)["\']', re.IGNORECASE)


def _utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()


def _has_bad_dashes(text: str) -> bool:
    return ("\u2013" in text) or ("\u2014" in text)


def _clean_dashes(text: str) -> str:
    return str(text).replace("\u2013", "-").replace("\u2014", "-")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_canonical_json(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode("utf-8")
    return _sha256_bytes(payload)


def _normalize_license(raw: Any) -> str:
    s = str(raw or "").strip().upper()
    s = re.sub(r"\s+", " ", s)
    return s


def _detect_third_party_watermark(asset: Dict[str, Any]) -> Optional[str]:
    if asset.get("has_third_party_watermark") or asset.get("watermark_detected"):
        provider = str(asset.get("watermark_provider") or asset.get("source") or "third-party stock/publisher")
        return provider
    if asset.get("crop_to_hide_logo"):
        return "crop_to_hide_logo_prohibited"

    haystack = " ".join(
        str(asset.get(k) or "")
        for k in ("source", "url", "href", "credit", "attribution", "filename", "watermark_provider")
    ).lower()
    for provider in FORBIDDEN_WATERMARK_PROVIDERS:
        if provider in haystack:
            return provider
    return None


# ---------------------------------------------------------------------------
# CRIT-COMM-LIC, CRIT-MEDIA-DISC, CRIT-IMG-QUAL
# ---------------------------------------------------------------------------

def validate_commercial_media_license(asset: Dict[str, Any]) -> Dict[str, Any]:
    """
    CRIT-COMM-LIC commercial media license gate.
    Hard-rejects:
    - CC-BY-NC (and any Non-Commercial license)
    - Unknown or missing license
    - Third-party watermarked stock/publisher logos (never crops copyrighted logos)
    Allows ONLY: Public Domain, CC0, CC-BY, compliant CC-BY-SA, original DATA_SVG,
    and disclosed AI_GENERATED_IMAGINATION.
    """
    asset_id = str(asset.get("asset_id") or asset.get("id") or "unknown_asset")
    source_type = str(asset.get("source_type") or "").strip().upper()
    lic = _normalize_license(asset.get("license"))
    reasons: List[str] = []

    watermark_hit = _detect_third_party_watermark(asset)
    if watermark_hit:
        reasons.append(
            f"CRIT-COMM-LIC: Hard-rejected third-party watermark/stock/publisher logo ({watermark_hit}). "
            "Never crop copyrighted logos; replace with clean open-licensed archival image, DATA_SVG, or disclosed AI illustration."
        )

    if source_type == "DATA_SVG":
        pass
    elif source_type == "AI_GENERATED_IMAGINATION":
        if lic and ("NC" in lic.split("-") or "NON-COMMERCIAL" in lic or "NONCOMMERCIAL" in lic):
            reasons.append(f"CRIT-COMM-LIC: Non-commercial license '{lic}' is forbidden for commercial release.")
    else:
        if not lic or lic in ("UNKNOWN", "NONE", "N/A", "UNSPECIFIED"):
            reasons.append("CRIT-COMM-LIC: Unknown or missing media license is hard-rejected.")
        elif (
            "CC-BY-NC" in lic
            or "NON-COMMERCIAL" in lic
            or "NONCOMMERCIAL" in lic
            or re.search(r"\bNC\b", lic)
        ):
            reasons.append(f"CRIT-COMM-LIC: Non-commercial license '{lic}' (CC-BY-NC) is hard-rejected.")
        elif lic not in ALLOWED_COMMERCIAL_LICENSES:
            reasons.append(
                f"CRIT-COMM-LIC: License '{lic}' is not in commercial allowlist "
                "(Public Domain, CC0, CC-BY, compliant CC-BY-SA, DATA_SVG, disclosed AI_GENERATED_IMAGINATION)."
            )
        elif "CC-BY-SA" in lic and not str(asset.get("attribution") or asset.get("credit") or "").strip():
            reasons.append("CRIT-COMM-LIC: CC-BY-SA asset requires explicit attribution/share-alike metadata.")

    return {
        "gate": "CRIT-COMM-LIC",
        "asset_id": asset_id,
        "passed": len(reasons) == 0,
        "reasons": reasons,
    }


def validate_media_disclosure(asset: Dict[str, Any]) -> Dict[str, Any]:
    """
    CRIT-MEDIA-DISC gate:
    Hard-fails AI_GENERATED_IMAGINATION assets missing mandatory disclosure text.
    """
    asset_id = str(asset.get("asset_id") or asset.get("id") or "unknown_asset")
    source_type = str(asset.get("source_type") or "").strip().upper()
    disclosure = str(asset.get("disclosure_text") or "").strip()
    reasons: List[str] = []

    if source_type == "AI_GENERATED_IMAGINATION":
        if not disclosure:
            reasons.append(
                "CRIT-MEDIA-DISC: AI_GENERATED_IMAGINATION asset is missing mandatory disclosure_text."
            )
        elif _has_bad_dashes(disclosure):
            reasons.append(
                "CRIT-MEDIA-DISC: disclosure_text contains forbidden U+2013/U+2014 dash."
            )

    return {
        "gate": "CRIT-MEDIA-DISC",
        "asset_id": asset_id,
        "passed": len(reasons) == 0,
        "reasons": reasons,
    }


def validate_image_quality(asset: Dict[str, Any], edition: str = "both") -> Dict[str, Any]:
    """
    CRIT-IMG-QUAL gate:
    - Digital edition: >= 800px width (or longest edge).
    - Print edition: >= 300 DPI.
    - Vector DATA_SVG passes resolution checks automatically.
    - Rejects watermarked or logo-cropped assets.
    """
    asset_id = str(asset.get("asset_id") or asset.get("id") or "unknown_asset")
    source_type = str(asset.get("source_type") or "").strip().upper()
    reasons: List[str] = []

    if asset.get("crop_to_hide_logo") or asset.get("has_third_party_watermark") or asset.get("watermark_detected"):
        reasons.append("CRIT-IMG-QUAL: Watermarked or logo-cropped image is hard-rejected.")

    if source_type != "DATA_SVG":
        width_px = asset.get("width_px")
        height_px = asset.get("height_px")
        dpi = asset.get("dpi")
        longest_edge = max(int(width_px or 0), int(height_px or 0))

        if edition in ("digital", "both"):
            if width_px is None or longest_edge < MIN_DIGITAL_PX:
                reasons.append(
                    f"CRIT-IMG-QUAL: Digital resolution {longest_edge}px is below minimum {MIN_DIGITAL_PX}px."
                )
        if edition in ("print", "both"):
            if dpi is None or float(dpi) < MIN_PRINT_DPI:
                reasons.append(
                    f"CRIT-IMG-QUAL: Print DPI {dpi} is below minimum {MIN_PRINT_DPI} DPI."
                )

    return {
        "gate": "CRIT-IMG-QUAL",
        "asset_id": asset_id,
        "passed": len(reasons) == 0,
        "reasons": reasons,
    }


def evaluate_media_gates(asset: Dict[str, Any], edition: str = "both") -> Dict[str, Any]:
    """Run CRIT-COMM-LIC, CRIT-MEDIA-DISC, and CRIT-IMG-QUAL together on a single asset."""
    lic_res = validate_commercial_media_license(asset)
    disc_res = validate_media_disclosure(asset)
    qual_res = validate_image_quality(asset, edition=edition)
    all_reasons = lic_res["reasons"] + disc_res["reasons"] + qual_res["reasons"]
    return {
        "asset_id": lic_res["asset_id"],
        "passed": lic_res["passed"] and disc_res["passed"] and qual_res["passed"],
        "gates": {
            "CRIT-COMM-LIC": lic_res,
            "CRIT-MEDIA-DISC": disc_res,
            "CRIT-IMG-QUAL": qual_res,
        },
        "reasons": all_reasons,
    }


# ---------------------------------------------------------------------------
# 5B-Preflight Commercial PDF/Release Validator
# ---------------------------------------------------------------------------

def _chapter_has_legacy_phase_markers(chapter: Dict[str, Any]) -> List[str]:
    hits: List[str] = []
    status = str(chapter.get("status") or "").strip().upper()
    if status in STALE_CHAPTER_STATUSES:
        hits.append(f"status={status}")

    text_blobs: List[str] = [str(chapter.get("html") or ""), str(chapter.get("content") or "")]
    for blk in chapter.get("blocks") or []:
        text_blobs.append(str(blk.get("html") or ""))
        text_blobs.append(str(blk.get("content") or ""))
    joined = "\n".join(text_blobs).lower()
    for marker in LEGACY_PHASE_MARKERS:
        if marker in joined:
            hits.append(marker)
    return hits


def compute_sha256_manifest(artifacts: Sequence[Dict[str, Any]]) -> Dict[str, str]:
    """
    Compute deterministic SHA-256 manifest for release artifacts.
    Each artifact dict may provide:
    - name (str)
    - path (str or Path) -> hashes file bytes from disk
    - content_bytes (bytes) or content (str) -> hashes in-memory payload
    - sha256 (str) -> optional expected hash for verification
    """
    manifest: Dict[str, str] = {}
    for item in artifacts:
        name = str(item.get("name") or item.get("path") or "unnamed_artifact")
        if item.get("path") and Path(item["path"]).is_file():
            digest = _sha256_bytes(Path(item["path"]).read_bytes())
        elif isinstance(item.get("content_bytes"), (bytes, bytearray)):
            digest = _sha256_bytes(bytes(item["content_bytes"]))
        elif item.get("content") is not None:
            digest = _sha256_bytes(str(item["content"]).encode("utf-8"))
        elif item.get("sha256"):
            digest = str(item["sha256"])
        else:
            digest = _sha256_canonical_json(item)
        manifest[name] = digest
    return manifest


def run_5b_preflight(release_spec: Dict[str, Any]) -> Dict[str, Any]:
    """
    5B-Preflight Commercial PDF/Release Validator.
    Verifies:
    - embedded_fonts_ok (100% embedded fonts flag)
    - print_dpi_ok (>= 300 DPI for all print rasters)
    - 0 stale or legacy phase-* chapters
    - 0 unapproved chapters
    - media gates (CRIT-COMM-LIC, CRIT-MEDIA-DISC, CRIT-IMG-QUAL)
    - SHA-256 manifest integrity
    - owner_signed is ALWAYS False until manual Owner Sign-Off (Step 5C)
    """
    failures: List[str] = []

    pdf_meta = release_spec.get("pdf_metadata") or {}
    fonts_embedded = bool(pdf_meta.get("fonts_embedded", False))
    if not fonts_embedded:
        failures.append("5B-Preflight: Embedded fonts check failed (fonts_embedded must be True / 100%).")

    min_raster_dpi = pdf_meta.get("min_print_raster_dpi")
    if min_raster_dpi is None:
        # Infer from media assets if provided, otherwise fail print DPI check
        media_assets = list(release_spec.get("media_assets") or [])
        raster_dpis = [
            float(a["dpi"])
            for a in media_assets
            if str(a.get("source_type") or "").upper() != "DATA_SVG" and a.get("dpi") is not None
        ]
        min_raster_dpi = min(raster_dpis) if raster_dpis else 0
    print_dpi_ok = float(min_raster_dpi) >= MIN_PRINT_DPI
    if not print_dpi_ok:
        failures.append(
            f"5B-Preflight: Print DPI check failed (min_print_raster_dpi={min_raster_dpi} < {MIN_PRINT_DPI})."
        )

    chapters = list(release_spec.get("chapters") or [])
    legacy_or_stale_chapters: List[Dict[str, Any]] = []
    unapproved_chapters: List[str] = []

    for ch in chapters:
        ch_id = str(ch.get("chapter_id") or ch.get("id") or "unknown_chapter")
        hits = _chapter_has_legacy_phase_markers(ch)
        if hits:
            legacy_or_stale_chapters.append({"chapter_id": ch_id, "reasons": hits})
        approval_state = str(ch.get("approval_state") or "").strip().upper()
        if approval_state != "APPROVED":
            unapproved_chapters.append(ch_id)

    if legacy_or_stale_chapters:
        failures.append(
            f"5B-Preflight: Found {len(legacy_or_stale_chapters)} stale or legacy phase-* chapter(s)."
        )
    if unapproved_chapters:
        failures.append(
            f"5B-Preflight: Found {len(unapproved_chapters)} unapproved chapter(s): {', '.join(unapproved_chapters)}."
        )

    media_assets = list(release_spec.get("media_assets") or [])
    media_failures: List[Dict[str, Any]] = []
    for asset in media_assets:
        res = evaluate_media_gates(asset, edition="both")
        if not res["passed"]:
            media_failures.append(res)
            failures.extend(res["reasons"])

    artifacts = list(release_spec.get("artifacts") or [])
    manifest = compute_sha256_manifest(artifacts)
    expected_manifest = release_spec.get("expected_sha256_manifest") or {}
    manifest_mismatches: List[str] = []
    for name, exp_hash in expected_manifest.items():
        actual = manifest.get(name)
        if actual != exp_hash:
            manifest_mismatches.append(f"{name}: expected {exp_hash}, got {actual}")
    if manifest_mismatches:
        failures.append("5B-Preflight: SHA-256 manifest mismatch detected.")

    passed = len(failures) == 0
    return {
        "gate": "5B-Preflight",
        "book_id": str(release_spec.get("book_id") or ""),
        "edition_version": str(release_spec.get("edition_version") or "v1.0"),
        "passed": passed,
        "checks": {
            "embedded_fonts_ok": fonts_embedded,
            "print_dpi_ok": print_dpi_ok,
            "min_print_raster_dpi": min_raster_dpi,
            "legacy_or_stale_chapter_count": len(legacy_or_stale_chapters),
            "unapproved_chapter_count": len(unapproved_chapters),
            "media_failure_count": len(media_failures),
            "sha256_manifest_ok": len(manifest_mismatches) == 0,
        },
        "legacy_or_stale_chapters": legacy_or_stale_chapters,
        "unapproved_chapters": unapproved_chapters,
        "media_failures": media_failures,
        "sha256_manifest": manifest,
        "manifest_sha256": _sha256_canonical_json(manifest),
        "manifest_mismatches": manifest_mismatches,
        "failures": failures,
        "owner_signed": False,
        "owner_signoff_required": True,
        "ready_for_5c_owner_signoff": passed,
    }


def record_manual_owner_signoff(
    preflight_report: Dict[str, Any],
    owner_name: str,
    signature_note: str = "",
) -> Dict[str, Any]:
    """
    Step 5C Manual Owner Sign-Off.
    Only transitions owner_signed from False -> True after 5B-Preflight passes
    and an explicit owner_name is provided.
    """
    if not preflight_report.get("passed"):
        raise ValueError("Cannot sign off release: 5B-Preflight has not passed.")
    clean_owner = _clean_dashes(str(owner_name or "")).strip()
    if not clean_owner:
        raise ValueError("Manual Owner Sign-Off requires a non-empty owner_name.")

    signed = copy.deepcopy(preflight_report)
    signed["owner_signed"] = True
    signed["owner_signoff_record"] = {
        "owner_name": clean_owner,
        "signature_note": _clean_dashes(str(signature_note or "")).strip(),
        "signed_at_utc": _utc_now_iso(),
        "manifest_sha256": preflight_report.get("manifest_sha256"),
    }
    return signed


# ---------------------------------------------------------------------------
# P15 Single-Block Errata Patcher (v1.0 -> v1.1)
# ---------------------------------------------------------------------------

def _bump_minor_version(version: str) -> str:
    m = _VERSION_RE.match(str(version or "v1.0").strip())
    if not m:
        return "v1.1"
    major = int(m.group(1))
    minor = int(m.group(2)) + 1
    return f"v{major}.{minor}"


def apply_errata_patch(
    book_state: Dict[str, Any],
    chapter_id: str,
    block_id: str,
    new_content: str,
    reason: str,
    author: str = "owner",
    force_unlock: bool = False,
) -> Dict[str, Any]:
    """
    P15 Single-Block Errata Patcher (v1.0 -> v1.1):
    - Surgically patches a single chapter_id + block_id without rebuilding the whole book.
    - Respects human_locked: true on either the chapter or target block (raises PermissionError
      unless force_unlock=True is explicitly supplied by the Owner).
    - Rejects U+2013/U+2014 dashes and legacy phase-* markers in patched content.
    - Increments edition_version and emits a structured changelog entry.
    """
    if _has_bad_dashes(new_content) or _has_bad_dashes(reason):
        raise ValueError("P15 Errata Patcher rejects U+2013/U+2014 dashes. Use plain ASCII '-' only.")

    lowered = new_content.lower()
    for marker in LEGACY_PHASE_MARKERS:
        if marker in lowered:
            raise ValueError(f"P15 Errata Patcher rejects legacy template marker '{marker}'.")

    updated_state = copy.deepcopy(book_state)
    chapters = updated_state.get("chapters") or []
    target_chapter: Optional[Dict[str, Any]] = None
    for ch in chapters:
        if str(ch.get("chapter_id") or ch.get("id")) == str(chapter_id):
            target_chapter = ch
            break
    if target_chapter is None:
        raise KeyError(f"Chapter '{chapter_id}' not found in book_state.")

    if target_chapter.get("human_locked") is True and not force_unlock:
        raise PermissionError(
            f"P15 Errata Patch blocked: chapter '{chapter_id}' has human_locked=True."
        )

    blocks = target_chapter.get("blocks") or []
    target_block: Optional[Dict[str, Any]] = None
    for blk in blocks:
        if str(blk.get("block_id") or blk.get("id")) == str(block_id):
            target_block = blk
            break
    if target_block is None:
        raise KeyError(f"Block '{block_id}' not found in chapter '{chapter_id}'.")

    if target_block.get("human_locked") is True and not force_unlock:
        raise PermissionError(
            f"P15 Errata Patch blocked: block '{chapter_id}/{block_id}' has human_locked=True."
        )

    old_content = str(target_block.get("content") or target_block.get("html") or "")
    old_version = str(updated_state.get("edition_version") or "v1.0")
    new_version = _bump_minor_version(old_version)

    if "content" in target_block or "html" not in target_block:
        target_block["content"] = new_content
    else:
        target_block["html"] = new_content

    updated_state["edition_version"] = new_version
    # Any post-release patch resets owner_signed to False pending re-verification
    updated_state["owner_signed"] = False

    changelog_entry = {
        "patch_id": f"errata-{new_version}-{chapter_id}-{block_id}",
        "from_version": old_version,
        "to_version": new_version,
        "chapter_id": str(chapter_id),
        "block_id": str(block_id),
        "reason": _clean_dashes(str(reason)).strip(),
        "author": _clean_dashes(str(author)).strip(),
        "old_sha256": _sha256_bytes(old_content.encode("utf-8")),
        "new_sha256": _sha256_bytes(new_content.encode("utf-8")),
        "human_locked_respected": True,
        "timestamp_utc": _utc_now_iso(),
    }
    changelog = list(updated_state.get("changelog") or [])
    changelog.append(changelog_entry)
    updated_state["changelog"] = changelog

    return {
        "book_state": updated_state,
        "changelog_entry": changelog_entry,
    }


# ---------------------------------------------------------------------------
# Animation Story Seed Exporter (Read-Only story_seed.json)
# ---------------------------------------------------------------------------

def _resolve_audio_mode(book_state: Dict[str, Any], audio_mode: Optional[str]) -> str:
    """Validate audio_mode: explicit argument wins, then book_state, then the default.

    Exactly two modes are allowed:
    - sfx_only_text_popups: text popup cues only (no narration voice track).
    - voice_plus_sfx: narration text plus sfx cues.
    """
    raw = audio_mode
    if raw is None:
        raw = book_state.get("audio_mode")
    if raw is None or str(raw).strip() == "":
        return DEFAULT_AUDIO_MODE
    mode = str(raw).strip()
    if mode not in ALLOWED_AUDIO_MODES:
        raise ValueError(
            f"Invalid audio_mode '{mode}'. Allowed values are exactly "
            f"{sorted(ALLOWED_AUDIO_MODES)} (default '{DEFAULT_AUDIO_MODE}')."
        )
    return mode


def _audio_cue_payload(audio_mode: str, approved_beats: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Fields implied by the audio mode, derived from approved beats only."""
    if audio_mode == "voice_plus_sfx":
        narration_segments = [
            {
                "beat_id": beat["beat_id"],
                "chapter_id": beat["chapter_id"],
                "narration": beat["narration"],
            }
            for beat in approved_beats
            if beat.get("narration")
        ]
        sfx_cues = [
            {
                "beat_id": beat["beat_id"],
                "chapter_id": beat["chapter_id"],
                "visual_cue": beat["visual_cue"],
                "sfx_hint": beat["visual_cue"],
            }
            for beat in approved_beats
        ]
        return {
            "audio_mode_fields": ["narration_segments", "sfx_cues"],
            "narration_segments": narration_segments,
            "sfx_cues": sfx_cues,
        }
    # sfx_only_text_popups: text popup cues only, no narration voice track.
    text_popup_cues = [
        {
            "beat_id": beat["beat_id"],
            "chapter_id": beat["chapter_id"],
            "text": beat["narration"],
            "visual_cue": beat["visual_cue"],
        }
        for beat in approved_beats
    ]
    return {
        "audio_mode_fields": ["text_popup_cues"],
        "text_popup_cues": text_popup_cues,
    }


def export_story_seed(
    book_state: Dict[str, Any],
    output_path: Optional[Path | str] = None,
    audio_mode: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Export read-only story_seed.json for the future separate Cartoon/Video Studio Webapp.
    Includes ONLY approved chapters' documentary beats, verified claims, timelines,
    and data-step SVG specs.

    audio_mode: 'sfx_only_text_popups' (default) or 'voice_plus_sfx'. When omitted the
    book_state 'audio_mode' field is used if present, else the default. Any other value
    raises ValueError.
    """
    resolved_audio_mode = _resolve_audio_mode(book_state, audio_mode)
    book_id = str(book_state.get("book_id") or "")
    subject = str(book_state.get("subject") or "")
    edition_version = str(book_state.get("edition_version") or "v1.0")

    approved_beats: List[Dict[str, Any]] = []
    verified_claims: List[Dict[str, Any]] = []
    timelines: List[Dict[str, Any]] = []
    data_step_svg_specs: List[Dict[str, Any]] = []

    for ch in book_state.get("chapters") or []:
        if str(ch.get("approval_state") or "").strip().upper() != "APPROVED":
            continue
        ch_id = str(ch.get("chapter_id") or ch.get("id") or "")
        ch_title = _clean_dashes(str(ch.get("title") or ch_id))

        for beat in ch.get("documentary_beats") or []:
            approved_beats.append(
                {
                    "chapter_id": ch_id,
                    "chapter_title": ch_title,
                    "beat_id": str(beat.get("beat_id") or beat.get("id") or ""),
                    "narration": _clean_dashes(str(beat.get("narration") or beat.get("text") or "")),
                    "visual_cue": _clean_dashes(str(beat.get("visual_cue") or "")),
                    "animation_ready": bool(beat.get("animation_ready", True)),
                }
            )

        for claim in ch.get("verified_claims") or []:
            if claim.get("verified", True):
                verified_claims.append(
                    {
                        "chapter_id": ch_id,
                        "claim_id": str(claim.get("claim_id") or claim.get("id") or ""),
                        "statement": _clean_dashes(str(claim.get("statement") or claim.get("text") or "")),
                        "source": _clean_dashes(str(claim.get("source") or "")),
                        "date_anchor": _clean_dashes(str(claim.get("date_anchor") or "")),
                    }
                )

        for tl in ch.get("timelines") or []:
            events = []
            for ev in tl.get("events") or []:
                events.append(
                    {
                        "date": _clean_dashes(str(ev.get("date") or ev.get("year") or "")),
                        "label": _clean_dashes(str(ev.get("label") or ev.get("title") or "")),
                        "detail": _clean_dashes(str(ev.get("detail") or "")),
                    }
                )
            timelines.append(
                {
                    "chapter_id": ch_id,
                    "timeline_id": str(tl.get("timeline_id") or tl.get("id") or f"{ch_id}_timeline"),
                    "title": _clean_dashes(str(tl.get("title") or ch_title)),
                    "events": events,
                }
            )

        for svg_item in ch.get("svg_specs") or []:
            svg_markup = str(svg_item.get("svg") or "")
            step_nums = sorted({int(m) for m in _DATA_STEP_RE.findall(svg_markup)})
            step_count = int(svg_item.get("step_count") or len(step_nums))
            data_step_svg_specs.append(
                {
                    "chapter_id": ch_id,
                    "spec_id": str(svg_item.get("spec_id") or svg_item.get("id") or ""),
                    "diagram_type": str(svg_item.get("diagram_type") or ""),
                    "title": _clean_dashes(str(svg_item.get("title") or "")),
                    "step_count": step_count,
                    "data_steps": step_nums if step_nums else list(range(1, step_count + 1)),
                    "spec": copy.deepcopy(svg_item.get("spec") or {}),
                }
            )

    core_payload = {
        "schema_version": "story_seed.v1",
        "read_only": True,
        "audio_mode": resolved_audio_mode,
        "target_consumer": "cartoon_video_studio_webapp",
        "book_id": book_id,
        "subject": subject,
        "edition_version": edition_version,
        "approved_documentary_beats": approved_beats,
        "verified_claims": verified_claims,
        "timelines": timelines,
        "data_step_svg_specs": data_step_svg_specs,
    }
    # Mode-implied fields: sfx_only_text_popups -> text popup cues only;
    # voice_plus_sfx -> narration segments plus sfx cues.
    core_payload.update(_audio_cue_payload(resolved_audio_mode, approved_beats))
    seed = dict(core_payload)
    seed["sha256"] = _sha256_canonical_json(core_payload)

    if output_path is not None:
        dest = Path(output_path)
        dest.parent.mkdir(parents=True, exist_ok=True)
        serialized = json.dumps(seed, indent=2, ensure_ascii=True)
        dest.write_text(serialized + "\n", encoding="utf-8")

    return seed

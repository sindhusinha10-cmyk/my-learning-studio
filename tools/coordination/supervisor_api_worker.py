#!/usr/bin/env python3
"""Trusted local API worker adapter invoked by worker_supervisor.py.

Reads the supervisor packet JSON from stdin, invokes tools/free_model_router.py
with strict free-only, data-class, and bounded-token controls, and writes
output.json + metadata.json into the attempt output_directory.
"""

import json
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools"))

import free_model_router as fmr  # noqa: E402


def run_packet(packet: dict, router: fmr.FreeModelRouter | None = None) -> dict:
    story = packet.get("story", {})
    story_id = story.get("id", "UNKNOWN")
    out_dir = pathlib.Path(packet.get("output_directory", "."))
    out_dir.mkdir(parents=True, exist_ok=True)

    role = story.get("router_role", "research")
    data_class = story.get("data_class", "internal")
    max_tokens = min(int(story.get("max_tokens", 512)), 2048)
    prompt = story.get("prompt") or (
        f"Summarize the bounded task for story {story_id}: {story.get('title', '')}. "
        "Reply in concise JSON with keys: summary, citations."
    )
    expect_json = bool(story.get("expect_json", False))
    required_keys = story.get("required_keys")

    r = router or fmr.FreeModelRouter(max_retries=1)
    res = r.call_role(
        role=role,
        prompt=prompt,
        max_tokens=max_tokens,
        data_class=data_class,
        job_id=f"sup-{story_id}-{packet.get('story_sha256', '')[:12]}",
        expect_json=expect_json,
        required_keys=required_keys,
    )

    out_payload = {
        "story_id": story_id,
        "input_revision": packet.get("input_revision"),
        "story_sha256": packet.get("story_sha256"),
        "provider": res.get("provider"),
        "model": res.get("model"),
        "cost_usd": res.get("cost_usd", 0.0),
        "content": res.get("content", ""),
        "parsed_json": res.get("parsed_json"),
        "independent_acceptance": "PENDING",
    }
    (out_dir / "output.json").write_text(
        json.dumps(out_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return out_payload


def main() -> int:
    packet = json.load(sys.stdin)
    res = run_packet(packet)
    print(json.dumps({"status": "OK", "story_id": res["story_id"], "provider": res["provider"], "model": res["model"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())

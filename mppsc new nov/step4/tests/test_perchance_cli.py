"""CLI contract tests for tools/perchance_image.mjs (offline lane only).

Scope honesty: the tool was NOT smoke-tested against perchance.org on
2026-12-06 because the Owner declined the network action, so every live-page
scenario is marked NOT_RUN in the story document. What IS executed here: the
argument parser contract (usage text, exit code 1 on missing required args)
and the static contract of the tool source (provenance sidecar next to the
image, documented exit codes 0/1/2, no dash characters). No network call is
made by any test in this file, including the exit-code-1 tests, which fail
before playwright or the browser is touched.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
TOOL = ROOT / "tools" / "perchance_image.mjs"


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_missing_args_exit_1_with_usage():
    proc = subprocess.run(
        ["node", str(TOOL)],
        capture_output=True, text=True, timeout=60, cwd=str(ROOT),
    )
    assert proc.returncode == 1
    assert "usage:" in proc.stderr


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_prompt_without_out_exit_1():
    proc = subprocess.run(
        ["node", str(TOOL), "--prompt", "some prompt"],
        capture_output=True, text=True, timeout=60, cwd=str(ROOT),
    )
    assert proc.returncode == 1
    assert "usage:" in proc.stderr


def test_tool_source_declares_exit_codes_and_provenance_sidecar():
    src = TOOL.read_text(encoding="utf-8")
    assert "Exit codes: 0 success, 2 timeout / page structure failure, 1 bad usage" in src
    # Provenance sidecar is written next to the saved image.
    assert "'.provenance.json'" in src or ".provenance.json" in src
    # Provenance content contract: not evidence, terms reminder.
    assert "not primary evidence" in src
    # CLI flags documented in the usage header.
    for flag in ("--prompt", "--out", "--style"):
        assert flag in src


def test_tool_source_has_no_dash_violations():
    src = TOOL.read_text(encoding="utf-8")
    assert "\u2013" not in src
    assert "\u2014" not in src
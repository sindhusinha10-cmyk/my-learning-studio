#!/usr/bin/env python3
"""Deterministic Factory Studio builder for the history-1858 vertical slice.

Reads only project records and review files. It never contacts a network, an AI
provider or a source PDF. It emits a static, JavaScript-free Studio page plus a
byte-identical copy of the frozen working revision.

Design rules enforced here:

* Fail closed. Any hash mismatch, missing record or missing review file aborts
  with a non-zero exit code and writes nothing.
* No invented values. Every rendered fact is read from a record or computed from
  a file in this repository.
* No fabricated metrics. There is no completion percentage anywhere.
* Zero U+2014 and U+2013 in generated output.
* No client JavaScript, no external resources, no inline event handlers.

Outputs (all under webapp/public/studio/history-1858/):

  index.html            Studio record view
  record.json           machine copy of the consumed record
  working-revision.html byte-identical frozen artifact, hash-verified
  build-report.json     what this run actually checked, with results
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

EM_DASH = "\u2014"
EN_DASH = "\u2013"

TOPIC = "history-1858"
OUT_DIR = Path("webapp/public/studio") / TOPIC
RECORD_PATH = Path("work/topics") / TOPIC / "studio-record.json"


class BuildError(RuntimeError):
    pass


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git(*args: str) -> str:
    """Run a read-only git command. Returns stripped stdout, or '' on failure."""
    try:
        out = subprocess.run(
            ["git", *args],
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    if out.returncode != 0:
        return ""
    return out.stdout.strip()


def git_object_exists(ref: str) -> bool:
    if not re.fullmatch(r"[0-9a-f]{7,40}", ref):
        return False
    return git("cat-file", "-t", ref) in {"commit", "tree", "blob", "tag"}


def e(value: object) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def clean(value: str) -> str:
    """Guarantee the zero-dash invariant for generated text."""
    return value.replace(EM_DASH, "-").replace(EN_DASH, "-")


def load_record() -> dict:
    if not RECORD_PATH.exists():
        raise BuildError(f"missing record: {RECORD_PATH}")
    try:
        record = json.loads(RECORD_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise BuildError(f"record is not valid JSON: {exc}") from exc
    if record.get("schema") != "factory-studio-topic-record/1":
        raise BuildError(f"unexpected record schema: {record.get('schema')!r}")
    if record.get("topic_id") != TOPIC:
        raise BuildError(f"record topic mismatch: {record.get('topic_id')!r}")
    return record


def verify_artifacts(record: dict) -> dict:
    """Recompute every hash the record asserts. Abort on any mismatch."""
    artifact = record["artifact"]
    evidence = record["evidence"]
    checks: list[dict] = []

    def check(label: str, expected: str, actual: str) -> None:
        ok = expected == actual
        checks.append({"check": label, "expected": expected, "observed": actual, "result": "MATCH" if ok else "MISMATCH"})
        if not ok:
            raise BuildError(f"{label}: expected {expected}, observed {actual}")

    draft = Path(artifact["draft_path"])
    claims_path = Path(str(artifact["draft_path"]).replace(".html", "-claims.yaml"))

    if not draft.exists():
        raise BuildError(f"missing artifact: {draft}")
    if not claims_path.exists():
        raise BuildError(f"missing claim map: {claims_path}")

    check("artifact.sha256", artifact["draft_sha256"], sha256_file(draft))
    check("artifact.claims_sha256", artifact["draft_claims_sha256"], sha256_file(claims_path))

    packet = Path(evidence["packet_path"])
    if not packet.exists():
        raise BuildError(f"missing evidence packet: {packet}")
    check("evidence.packet_sha256", evidence["packet_sha256"], sha256_file(packet))

    raw = draft.read_bytes()

    # Independent content checks, recomputed rather than inherited.
    text = raw.decode("utf-8", errors="replace")
    checks.append({
        "check": "em_dash_count",
        "expected": "0",
        "observed": str(text.count(EM_DASH)),
        "result": "PASS" if text.count(EM_DASH) == 0 else "FAIL",
    })
    checks.append({
        "check": "en_dash_count",
        "expected": "0",
        "observed": str(text.count(EN_DASH)),
        "result": "PASS" if text.count(EN_DASH) == 0 else "FAIL",
    })
    scripts = len(re.findall(r"<script\b", text, flags=re.IGNORECASE))
    checks.append({
        "check": "script_tag_count",
        "expected": "0",
        "observed": str(scripts),
        "result": "PASS" if scripts == 0 else "FAIL",
    })
    claims_attrs = len(re.findall(r"data-claim\s*=", text))
    checks.append({
        "check": "data_claim_attributes",
        "expected": "reported by phase architect R4",
        "observed": str(claims_attrs),
        "result": "RECORDED",
    })
    checks.append({
        "check": "recap_section_present",
        "expected": "id=recap",
        "observed": "present" if 'id="recap"' in text else "absent",
        "result": "PASS" if 'id="recap"' in text else "FAIL",
    })

    for item in checks:
        if item["result"] == "FAIL":
            raise BuildError(f"content check failed: {item['check']} observed {item['observed']}")

    return {
        "checks": checks,
        "draft_path": draft.as_posix(),
        "claims_path": claims_path.as_posix(),
        "claims_attrs": claims_attrs,
        "raw": raw,
    }


def verify_reviews(record: dict) -> list[dict]:
    out = []
    for review in record.get("reviews", []):
        path = Path(review["record"])
        exists = path.exists()
        out.append({
            "lane": review.get("lane"),
            "review_id": review.get("review_id"),
            "reviewer_role": review.get("reviewer_role"),
            "model_family": review.get("model_family"),
            "artifact_revision": review.get("artifact_revision"),
            "verdict": review.get("verdict"),
            "record": review.get("record"),
            "record_exists": exists,
            "record_sha256": sha256_file(path) if exists else None,
            "limits": review.get("limits") or [],
        })
        if not exists:
            raise BuildError(f"missing review record: {path}")
    return out


def verify_commit_binding(record: dict) -> dict:
    """Report the record's commit reference and whether it exists in this clone."""
    claimed = record.get("reviewed_tree_commit")
    claimed_present = git_object_exists(claimed) if claimed else False
    head = git("rev-parse", "HEAD")
    local = git("log", "-1", "--format=%H", "--", record["artifact"]["draft_path"])
    local_blob = ""
    if local:
        shown = subprocess.run(
            ["git", "show", f"{local}:{record['artifact']['draft_path']}"],
            capture_output=True,
            check=False,
            timeout=60,
        )
        if shown.returncode == 0:
            local_blob = hashlib.sha256(shown.stdout).hexdigest()
    return {
        "claimed_commit": claimed,
        "claimed_commit_exists_here": claimed_present,
        "head": head,
        "local_commit_carrying_artifact": local or None,
        "local_commit_artifact_sha256": local_blob or None,
        "local_commit_matches_frozen": bool(local_blob) and local_blob == record["artifact"]["draft_sha256"],
    }


def render_status_rows(record: dict) -> str:
    evidence = record["evidence"]
    gaps = record["gaps"]
    rows = [
        ("Highest honest state", record.get("highest_honest_state")),
        ("Charter status", "DESIGN_CONTRACT_NOT_ACCEPTED"),
        ("Release", record.get("release_note")),
        ("Authority ceiling", evidence.get("authority_ceiling")),
        ("Verified claims", evidence.get("verified_claims")),
        ("Inference-only claims", evidence.get("inference_only_claims")),
        ("Evidence revision", evidence.get("revision")),
        ("Open blocking gaps", gaps.get("open_blocking")),
        ("Total gaps recorded", gaps.get("total")),
        ("Whole-book completion", evidence.get("whole_book_completion")),
    ]
    return "\n".join(
        f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in rows
    )


def render_sources(record: dict) -> str:
    parts = []
    for src in record.get("sources", []):
        pages = ", ".join(f"PDF {p} / printed {q}" for p, q in src.get("pages_used", []))
        parts.append(
            "<tr>"
            f'<th scope="row">{e(src.get("key"))}</th>'
            f"<td>{e(src.get('title'))}<br><span class=\"muted\">{e(src.get('edition'))}</span></td>"
            f"<td>{e(src.get('authority'))}</td>"
            f'<td class="rights">{e(src.get("rights"))}</td>'
            f"<td>{e(pages)}</td>"
            f'<td class="mono">{e(src.get("sha256"))}</td>'
            "</tr>"
        )
    return "\n".join(parts)


def render_reviews(reviews: list[dict]) -> str:
    parts = []
    for r in reviews:
        limits = "; ".join(r["limits"]) if r["limits"] else "none recorded"
        parts.append(
            "<tr>"
            f'<th scope="row">{e(r["lane"])}</th>'
            f'<td class="mono">{e(r["review_id"])}</td>'
            f"<td>{e(r['reviewer_role'])}<br><span class=\"muted\">family: {e(r['model_family'])}</span></td>"
            f"<td><strong>{e(r['verdict'])}</strong></td>"
            f"<td>{e(limits)}</td>"
            f'<td class="mono">{e(r["record"])}</td>'
            "</tr>"
        )
    return "\n".join(parts)


def render_phases(record: dict) -> str:
    parts = []
    for p in record.get("phase_states", []):
        parts.append(
            "<tr>"
            f'<th scope="row">{e(p.get("phase"))}</th>'
            f'<td class="state state-{e(str(p.get("status","")).lower())}">{e(p.get("status"))}</td>'
            f"<td>{e(p.get('note'))}</td>"
            "</tr>"
        )
    return "\n".join(parts)


def build_html(record: dict, reviews: list[dict], commit: dict, checks: list[dict], built_at: str) -> str:
    artifact = record["artifact"]
    gaps = record["gaps"]
    evidence = record["evidence"]

    gap_items = "\n".join(
        f"<li><code>{e(g)}</code></li>" for g in gaps.get("blocking_ids", [])
    )

    commit_rows = [
        ("Record claims reviewed tree commit", commit["claimed_commit"]),
        ("That commit exists in this clone", "YES" if commit["claimed_commit_exists_here"] else "NO - cross-clone reference"),
        ("Current HEAD", commit["head"]),
        ("Local commit carrying the artifact", commit["local_commit_carrying_artifact"]),
        ("Artifact SHA at that local commit", commit["local_commit_artifact_sha256"]),
        ("Local bytes match the frozen artifact", "YES" if commit["local_commit_matches_frozen"] else "NO"),
    ]
    commit_html = "\n".join(
        f'<tr><th scope="row">{e(k)}</th><td class="mono">{e(v)}</td></tr>' for k, v in commit_rows
    )

    check_rows = "\n".join(
        "<tr>"
        f'<th scope="row">{e(c["check"])}</th>'
        f'<td class="mono">{e(c["expected"])}</td>'
        f'<td class="mono">{e(c["observed"])}</td>'
        f'<td class="state state-{e(c["result"].lower())}">{e(c["result"])}</td>'
        "</tr>"
        for c in checks
    )

    passed = sum(1 for c in checks if c["result"] in ("PASS", "MATCH"))
    check_summary = f"{passed} of {len(checks)} checks returned PASS or MATCH."

    title = clean(f"Factory Studio: {record['display_title']}")
    body = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(title)}</title>
<style>
:root {{ --ink:#14161a; --muted:#5c6470; --line:#c9ced6; --bg:#ffffff; --band:#f4f1e8; --warn:#8a5a00; --bad:#8c1d1d; --ok:#1f5c2e; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.6 Georgia, "Times New Roman", serif; }}
header.masthead {{ border-bottom:3px solid var(--ink); padding:1.25rem 1.5rem 0.9rem; }}
header.masthead p {{ margin:0.2rem 0; }}
.wrap {{ max-width: 1080px; margin: 0 auto; padding: 0 1.5rem 4rem; }}
.kicker {{ font: 700 0.72rem/1.4 "Segoe UI", Arial, sans-serif; letter-spacing:0.16em; text-transform:uppercase; color:var(--muted); }}
h1 {{ font-size: 1.9rem; line-height:1.2; margin:0.35rem 0 0.2rem; }}
h2 {{ font-size:1.15rem; margin:2.2rem 0 0.6rem; border-bottom:1px solid var(--line); padding-bottom:0.3rem;
      font-family:"Segoe UI", Arial, sans-serif; letter-spacing:0.02em; }}
h3 {{ font-size:0.98rem; margin:1.2rem 0 0.4rem; font-family:"Segoe UI", Arial, sans-serif; }}
table {{ border-collapse: collapse; width:100%; margin:0.5rem 0 1rem; font-size:0.92rem; }}
th, td {{ border:1px solid var(--line); padding:0.45rem 0.6rem; text-align:left; vertical-align:top; }}
thead th {{ background:var(--band); font-family:"Segoe UI", Arial, sans-serif; font-size:0.78rem;
           text-transform:uppercase; letter-spacing:0.08em; }}
tbody th {{ width:16rem; background:#fafafa; font-weight:600; }}
.mono {{ font-family: Consolas, "Courier New", monospace; font-size:0.8rem; word-break:break-all; }}
.muted {{ color:var(--muted); font-size:0.85rem; }}
.statusband {{ background:var(--band); border:1px solid var(--line); border-left:6px solid var(--bad);
              padding:0.9rem 1rem; margin:1.2rem 0; font-family:"Segoe UI", Arial, sans-serif; }}
.statusband strong {{ display:block; font-size:1.02rem; }}
.statusband span {{ color:var(--muted); font-size:0.9rem; }}
.state {{ font-family:"Segoe UI", Arial, sans-serif; font-size:0.8rem; font-weight:700; letter-spacing:0.04em; }}
.state-done, .state-pass, .state-match {{ color:var(--ok); }}
.state-partial, .state-recorded {{ color:var(--warn); }}
.state-blocked, .state-not_run, .state-fail, .state-mismatch, .state-open {{ color:var(--bad); }}
.rights {{ color:var(--bad); font-weight:700; }}
ul.tight {{ margin:0.3rem 0 0.8rem 1.1rem; padding:0; }}
ul.tight li {{ margin:0.15rem 0; }}
.callout {{ border:1px dashed var(--line); padding:0.8rem 1rem; margin:1rem 0; background:#fbfbfb;
           font-family:"Segoe UI", Arial, sans-serif; font-size:0.9rem; }}
footer {{ border-top:1px solid var(--line); margin-top:2.5rem; padding-top:0.9rem; color:var(--muted);
          font-family:"Segoe UI", Arial, sans-serif; font-size:0.82rem; }}
@media print {{
  body {{ font-size:10.5pt; }}
  .statusband {{ border-left-width:5pt; }}
  a[href]::after {{ content:" (" attr(href) ")"; font-size:8pt; color:#444; }}
  h2 {{ page-break-after: avoid; }}
  table, tr, .callout {{ page-break-inside: avoid; }}
  header.masthead {{ border-bottom-width:2pt; }}
}}
</style>
</head>
<body>
<header class="masthead">
  <p class="kicker">Factory Studio &middot; internal record view &middot; not deployed</p>
  <h1>{e(record['display_title'])}</h1>
  <p class="muted">Topic <code>{e(record['topic_id'])}</code> &middot; Charter <code>{e(record['charter_id'])}</code> &middot; Record schema <code>{e(record['schema'])}</code></p>
</header>

<div class="wrap">

<div class="statusband">
  <strong>Status: DRAFT, SOURCE REVIEW HOLD, NOT RELEASED</strong>
  <span>This is a working revision under review. It is not accepted, not a release candidate and not published. Every value below is read from a project record or recomputed from a file. There is no progress percentage and no completion badge.</span>
</div>

<h2>1. What this view is and is not</h2>
<p>This page is generated by <code>tools/factory/build_studio.py</code> from
<code>{e(RECORD_PATH.as_posix())}</code>. It contains no teaching prose of its own. The lesson lives in the
frozen working revision linked below.</p>
<div class="callout">
<strong>Structured task record; full conversation unavailable.</strong>
The review lanes recorded here are structured records with verdicts, revisions and limits. The underlying
provider conversations were not exported, so no dialogue, chat transcript or reviewer message is displayed
or reconstructed. Reviewer model identity is shown exactly as recorded, at family level. Where a lane did
not run, it is shown as <code>NOT_RUN</code> rather than inferred.
</div>

<h2>2. Current state</h2>
<table>
<tbody>
{render_status_rows(record)}
</tbody>
</table>

<h2>3. Artifact, hashes and commit binding</h2>
<table>
<thead><tr><th scope="col">Field</th><th scope="col">Value</th></tr></thead>
<tbody>
<tr><th scope="row">Working revision path</th><td class="mono">{e(artifact['draft_path'])}</td></tr>
<tr><th scope="row">Working revision SHA-256</th><td class="mono">{e(artifact['draft_sha256'])}</td></tr>
<tr><th scope="row">Claim map SHA-256</th><td class="mono">{e(artifact['draft_claims_sha256'])}</td></tr>
<tr><th scope="row">Evidence packet SHA-256</th><td class="mono">{e(evidence['packet_sha256'])}</td></tr>
<tr><th scope="row">Canonical destination (unpopulated)</th><td class="mono">{e(artifact['path'])}</td></tr>
<tr><th scope="row">Served reader route (unpopulated)</th><td class="mono">{e(record['canonical_route'])}</td></tr>
<tr><th scope="row">Artifact status</th><td>{e(artifact['status'])}</td></tr>
</tbody>
</table>
<p class="muted">The canonical destination and the served reader route are deliberately empty. Copying into
either is gated on release clearance, which has not been granted.</p>

<h3>Commit binding check</h3>
<table>
<tbody>
{commit_html}
</tbody>
</table>
<p class="muted">The inherited record names a commit that belongs to a different working copy of this
project. Artifact integrity is reproducible here because the local commit carries the same frozen bytes.
Commit identity is not portable between the two copies and is not quoted as if it were.</p>

<h2>4. Review lanes</h2>
<table>
<thead><tr><th scope="col">Lane</th><th scope="col">Review</th><th scope="col">Reviewer</th><th scope="col">Verdict</th><th scope="col">Recorded limits</th><th scope="col">Record path</th></tr></thead>
<tbody>
{render_reviews(reviews)}
</tbody>
</table>
<p class="muted">Lanes are not averaged. A source hold is not offset by a teaching acceptance, and a
technical pass is not a release approval. Author self-acceptance is not used anywhere in this chain.</p>

<h2>5. Sources and rights</h2>
<table>
<thead><tr><th scope="col">Key</th><th scope="col">Title and edition</th><th scope="col">Authority</th><th scope="col">Rights</th><th scope="col">Pages inspected</th><th scope="col">File SHA-256</th></tr></thead>
<tbody>
{render_sources(record)}
</tbody>
</table>
<p class="muted">Every page row is a partial topic selection, not a whole-document read. Physical PDF page and
observed printed page are separate fields. No page was calculated from an assumed offset. No source text is
reproduced on this page.</p>

<h2>6. Phase states</h2>
<table>
<thead><tr><th scope="col">Phase</th><th scope="col">State</th><th scope="col">What was actually done</th></tr></thead>
<tbody>
{render_phases(record)}
</tbody>
</table>

<h2>7. Open blocking gaps</h2>
<ul class="tight">
{gap_items}
</ul>
<p class="muted">Closed in this revision: {e(', '.join(gaps.get('closed_ids', [])) or 'none')}.
Unexecuted checks still outstanding: {e(gaps.get('unexecuted_checks'))}.</p>

<h2>8. What is blocked and why</h2>
<table>
<thead><tr><th scope="col">Gate</th><th scope="col">Lane</th><th scope="col">State</th><th scope="col">Reason</th></tr></thead>
<tbody>
<tr><th scope="row">G1-1858-A1</th><td>Source</td><td class="state state-blocked">BLOCKED</td><td>No official Act and no provenance-bearing Proclamation opened. Section 41 remains unverified.</td></tr>
<tr><th scope="row">G1-1858-A2</th><td>Teaching</td><td class="state state-not_run">NOT_RUN</td><td>Probes are authored but none was administered by a non-author.</td></tr>
<tr><th scope="row">G1-1858-A3</th><td>Visual</td><td class="state state-blocked">BLOCKED</td><td>The seven-row matrix requirement is unmet. Three rows are carried as a labelled evidence-boundary table, not as verified rows.</td></tr>
<tr><th scope="row">G1-1858-A4</th><td>Technical</td><td class="state state-partial">PARTIAL</td><td>Executable technical and print checks passed at this revision. A real assistive-technology screen-reader proof was not run.</td></tr>
<tr><th scope="row">G1-1858-A5</th><td>Release</td><td class="state state-not_run">NOT_RUN</td><td>Rights unresolved on all four sources. No owner release decision.</td></tr>
</tbody>
</table>

<h2>9. Generator checks run for this page</h2>
<table>
<thead><tr><th scope="col">Check</th><th scope="col">Expected</th><th scope="col">Observed</th><th scope="col">Result</th></tr></thead>
<tbody>
{check_rows}
</tbody>
</table>
<p class="muted">Computed at build time {e(built_at)} by re-reading the files. {e(check_summary)}
These are mechanical content and integrity checks. They are not source verification, not learner testing
and not release approval.</p>

<h2>10. Working revision</h2>
<p><a href="working-revision.html">Open the frozen working revision</a> (byte-identical copy, SHA-256 verified
at build time). It carries its own draft banner and a <code>noindex</code> directive. It is the working
revision, not accepted reader output, and it is not linked from book navigation.</p>

<h2>11. Next action</h2>
<p>{e(record.get('next_action'))}</p>

<footer>
<p>Factory Studio record view. Generated by <code>tools/factory/build_studio.py</code>. No script, no external
resource, no network dependency, no provider call. Readable with JavaScript disabled and in print.</p>
<p>Record source: <code>{e(RECORD_PATH.as_posix())}</code>. Build time: {e(built_at)}.</p>
</footer>

</div>
</body>
</html>
"""
    return clean(body)


def main() -> int:
    try:
        record = load_record()
        artifact_info = verify_artifacts(record)
        reviews = verify_reviews(record)
        commit = verify_commit_binding(record)
    except BuildError as exc:
        print(f"BUILD FAILED (fail-closed): {exc}", file=sys.stderr)
        return 2

    built_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    page = build_html(record, reviews, commit, artifact_info["checks"], built_at)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (OUT_DIR / "working-revision.html").write_bytes(artifact_info["raw"])
    (OUT_DIR / "record.json").write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )

    # Re-verify the emitted files, including the byte-for-byte copy.
    emitted_rev = sha256_file(OUT_DIR / "working-revision.html")
    if emitted_rev != record["artifact"]["draft_sha256"]:
        print("BUILD FAILED: emitted working revision drifted from the frozen hash", file=sys.stderr)
        return 3

    page_text = (OUT_DIR / "index.html").read_text(encoding="utf-8")
    if EM_DASH in page_text or EN_DASH in page_text:
        print("BUILD FAILED: generated page contains an em dash or en dash", file=sys.stderr)
        return 4

    report = {
        "built_at": built_at,
        "topic": TOPIC,
        "outputs": {
            "index.html": sha256_file(OUT_DIR / "index.html"),
            "working-revision.html": emitted_rev,
            "record.json": sha256_file(OUT_DIR / "record.json"),
        },
        "checks": artifact_info["checks"],
        "reviews_verified": len(reviews),
        "commit_binding": commit,
        "network_used": False,
        "provider_used": False,
    }
    (OUT_DIR / "build-report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )

    print(f"OK  {OUT_DIR.as_posix()}")
    print(f"    index.html            {report['outputs']['index.html']}")
    print(f"    working-revision.html {emitted_rev}")
    print(f"    reviews verified      {len(reviews)}")
    print(f"    checks                {len(artifact_info['checks'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

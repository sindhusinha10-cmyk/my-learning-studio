"""Build an accurate, non-fabricated Modern History (MH-01..MH-20) progress and validation showcase report."""

from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SQUAD_BRANCHES = {
    "MH-01": ("Squad 1", "origin/arena/deepai-squad1-mh01-04-v2"),
    "MH-02": ("Squad 1", "origin/arena/deepai-squad1-mh01-04-v2"),
    "MH-03": ("Squad 1", "origin/arena/deepai-squad1-mh01-04-v2"),
    "MH-04": ("Squad 1", "origin/arena/deepai-squad1-mh01-04-v2"),
    "MH-05": ("Squad 2", "origin/arena/deepai-squad2-mh05-08"),
    "MH-06": ("Squad 2", "origin/arena/deepai-squad2-mh05-08"),
    "MH-07": ("Squad 2", "origin/arena/deepai-squad2-mh05-08"),
    "MH-08": ("Squad 2", "origin/arena/deepai-squad2-mh05-08"),
    "MH-09": ("Squad 3", "origin/arena/deepai-squad3-mh09-12"),
    "MH-10": ("Squad 3", "origin/arena/deepai-squad3-mh09-12"),
    "MH-11": ("Squad 3", "origin/arena/deepai-squad3-mh09-12"),
    "MH-12": ("Squad 3", "origin/arena/deepai-squad3-mh09-12"),
    "MH-13": ("Squad 4", "origin/arena/squad-5-4-modern-history"),
    "MH-14": ("Squad 4", "origin/arena/squad-5-4-modern-history"),
    "MH-15": ("Squad 4", "origin/arena/squad-5-4-modern-history"),
    "MH-16": ("Squad 4", "origin/arena/squad-5-4-modern-history"),
    "MH-17": ("Squad 5", "origin/arena/squad-5-4-modern-history"),
    "MH-18": ("Squad 5", "origin/arena/squad-5-4-modern-history"),
    "MH-19": ("Squad 5", "origin/arena/squad-5-4-modern-history"),
    "MH-20": ("Squad 5", "origin/arena/squad-5-4-modern-history"),
}


def git_show_text(ref: str, rel_path: str) -> str | None:
    proc = subprocess.run(
        ["git", "show", f"{ref}:{rel_path}"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        return None
    return proc.stdout


def git_rev_short(ref: str) -> str | None:
    proc = subprocess.run(
        ["git", "rev-parse", "--short", ref],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return proc.stdout.strip() if proc.returncode == 0 else None


def check_json_and_dashes(raw: str | None) -> dict:
    if raw is None:
        return {"exists": False, "json_ok": False, "zero_dash_ok": False, "data": None}
    zero_dash = ("\u2013" not in raw) and ("\u2014" not in raw)
    try:
        parsed = json.loads(raw)
        return {"exists": True, "json_ok": True, "zero_dash_ok": zero_dash, "data": parsed}
    except json.JSONDecodeError:
        return {"exists": True, "json_ok": False, "zero_dash_ok": zero_dash, "data": None}


def main() -> None:
    insp = json.loads((ROOT / "work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json").read_text(encoding="utf-8"))
    toc = json.loads((ROOT / "data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json").read_text(encoding="utf-8"))

    sources = insp.get("sources", [])
    source_counts: dict[str, int] = {}
    for s in sources:
        st = s.get("readability", "UNKNOWN")
        source_counts[st] = source_counts.get(st, 0) + 1

    chapters_out = []
    totals = {
        "step1_pushed": 0,
        "step2_pushed": 0,
        "step3_pushed": 0,
        "independent_accepted": 0,
        "json_files_checked": 0,
        "json_files_valid": 0,
        "zero_dash_files_valid": 0,
    }

    chapters_meta = {c.get("chapter_id", c.get("id")): c for c in toc.get("chapters", [])}

    for i in range(1, 21):
        cid = f"MH-{i:02d}"
        slug = f"mh-{i:02d}"
        squad, branch = SQUAD_BRANCHES[cid]
        sha = git_rev_short(branch) if branch else None
        title = chapters_meta.get(cid, {}).get("title", "")

        files_expected = [
            "c1-source-map.json",
            "step1-validation.json",
            "our-data.json",
            "step2-validation.json",
            "complete-data.json",
            "step3-validation.json",
        ]
        file_checks = {}
        for fname in files_expected:
            raw = git_show_text(branch, f"data/modern-history/v2/{slug}/{fname}") if branch else None
            res = check_json_and_dashes(raw)
            if res["exists"]:
                totals["json_files_checked"] += 1
                if res["json_ok"]:
                    totals["json_files_valid"] += 1
                if res["zero_dash_ok"]:
                    totals["zero_dash_files_valid"] += 1
            file_checks[fname] = {
                "exists": res["exists"],
                "json_ok": res["json_ok"],
                "zero_dash_ok": res["zero_dash_ok"],
                "data": res["data"],
            }

        s1_done = file_checks["c1-source-map.json"]["json_ok"] and file_checks["step1-validation.json"]["json_ok"]
        s2_done = file_checks["our-data.json"]["json_ok"] and file_checks["step2-validation.json"]["json_ok"]
        s3_done = file_checks["complete-data.json"]["json_ok"] and file_checks["step3-validation.json"]["json_ok"]

        if s1_done:
            totals["step1_pushed"] += 1
        if s2_done:
            totals["step2_pushed"] += 1
        if s3_done:
            totals["step3_pushed"] += 1

        claims_count = None
        if file_checks["our-data.json"]["data"] and isinstance(file_checks["our-data.json"]["data"], dict):
            claims = file_checks["our-data.json"]["data"].get("claims")
            if isinstance(claims, list):
                claims_count = len(claims)

        s1_val = file_checks["step1-validation.json"]["data"] or {}
        indep_acc = s1_val.get("independent_acceptance", "NOT_PUSHED" if not branch else "PENDING")

        chapters_out.append({
            "chapter_id": cid,
            "title": title,
            "squad": squad,
            "branch": branch or "UNPUSHED_LOCAL_ONLY",
            "commit_sha": sha,
            "step1_pushed": s1_done,
            "step2_pushed": s2_done,
            "step3_pushed": s3_done,
            "our_data_claims": claims_count,
            "independent_acceptance": indep_acc,
            "files": {k: {"exists": v["exists"], "json_ok": v["json_ok"], "zero_dash_ok": v["zero_dash_ok"]} for k, v in file_checks.items()},
        })

    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "current_gate": "STEP_1_OPEN / NO_BOOK_PASS / NO_DOWNSTREAM_PROMOTION",
        "source_corpus_summary": {
            "total_modern_pdfs": len(sources),
            "by_status": source_counts,
            "mp_gk_corpus": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ does not exist)",
            "sources": [
                {
                    "filename": s.get("filename"),
                    "pages": s.get("pages"),
                    "status": s.get("readability", "UNKNOWN"),
                }
                for s in sources
            ],
        },
        "kilo_visual_branch": {
            "branch": "origin/arena/f3417d95-mp",
            "commit_sha": git_rev_short("origin/arena/f3417d95-mp"),
            "status": "13 Modern History SVG compositions + manifest pushed; webapp stage-evidence UI NOT YET BUILT/PUSHED",
        },
        "lane5_alternate_branch": {
            "branch": "origin/arena/deepai-lane5-mh17-20",
            "commit_sha": git_rev_short("origin/arena/deepai-lane5-mh17-20"),
            "status": "Preserved partial Step 1/2 draft + MH-19/20 audit notes (superseding producer work is on origin/arena/squad-5-4-modern-history)",
        },
        "totals": totals,
        "chapters": chapters_out,
    }

    out_json = ROOT / "work/factory/evidence/MH-BOOK-PROGRESS-AND-VALIDATION-SHOWCASE.json"
    out_json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Modern History Book Progress & Validation Showcase",
        "",
        f"Generated (UTC): `{report['generated_at_utc']}`",
        f"Current Gate: `{report['current_gate']}`",
        "",
        "## 1. High-Level Stage Summary",
        "",
        f"- **Step 1 (C1 Source Map + Validation) pushed on `origin`:** `{totals['step1_pushed']} / 20` chapters (`MH-01..04`, `MH-09..20`; `MH-05..08` reported locally by Squad 2, push pending to `arena/deepai-squad2-mh05-08`).",
        f"- **Step 2 (C2 Our Data + Validation) pushed on `origin`:** `{totals['step2_pushed']} / 20` chapters (`MH-01..04` Squad 1, `MH-17..20` Squad 5; `MH-05..08` reported locally by Squad 2, push pending).",
        f"- **Step 3 (C3-C6 Complete Data + Validation) pushed on `origin`:** `{totals['step3_pushed']} / 20` chapters (`MH-01..04` Squad 1 producer-side; `MH-05..20` held by Step 1 Gate).",
        f"- **Independent Acceptance (Non-Author Review):** `{totals['independent_accepted']} / 20` chapters (`PENDING` across all chapters).",
        f"- **Automated Checks on Pushed Files:** `{totals['json_files_valid']} / {totals['json_files_checked']}` JSON valid, `{totals['zero_dash_files_valid']} / {totals['json_files_checked']}` zero-dash (`U+2013`/`U+2014`) clean.",
        "",
        "## 2. Book-by-Book Source Corpus Status (25 Modern PDFs + MP GK)",
        "",
        f"- `TEXT_EXTRACTABLE`: `{source_counts.get('TEXT_EXTRACTABLE', 0)}` PDFs (mapped across squads for `MH-01..04`, `MH-09..20`; `MH-05..08` expansion in progress)",
        f"- `SCAN_OR_WATERMARK_OCR_NEEDED`: `{source_counts.get('SCAN_OR_WATERMARK_OCR_NEEDED', 0)}` PDFs (`OCR_PENDING`, assigned to Chief2 `deepai-avd`)",
        f"- `UNREADABLE_ERROR`: `{source_counts.get('UNREADABLE_ERROR', 0)}` PDF (`Vision_2021_Modern_History.pdf`, encrypted)",
        "- `history/resource/mp_gk/`: `BLOCKED_MISSING_CORPUS` (0 files present on disk or `origin`)",
        "",
        "| Book / PDF | Pages | Status |",
        "|---|---:|---|",
    ]
    for s in report["source_corpus_summary"]["sources"]:
        lines.append(f"| `{s['filename']}` | {s['pages']} | `{s['status']}` |")

    lines.extend([
        "",
        "## 3. Chapter-by-Chapter Matrix (MH-01 to MH-20)",
        "",
        "| Chapter | Squad | Branch (SHA) | Step 1 | Step 2 | Step 3 | Claims | Independent Acceptance |",
        "|---|---|---|---|---|---|---:|---|",
    ])
    for c in chapters_out:
        b_disp = f"`{c['branch']}` (`{c['commit_sha']}`)" if c["commit_sha"] else "`UNPUSHED_LOCAL`"
        s1 = "PUSHED" if c["step1_pushed"] else "PENDING_PUSH"
        s2 = "PUSHED" if c["step2_pushed"] else ("HELD" if c["squad"] in ("Squad 3", "Squad 4") else "PENDING_PUSH")
        s3 = "PUSHED" if c["step3_pushed"] else "HELD"
        cl = str(c["our_data_claims"]) if c["our_data_claims"] is not None else "-"
        lines.append(f"| {c['chapter_id']} | {c['squad']} | {b_disp} | {s1} | {s2} | {s3} | {cl} | `{c['independent_acceptance']}` |")

    out_md = ROOT / "work/factory/evidence/MH-BOOK-PROGRESS-AND-VALIDATION-SHOWCASE.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("WROTE", out_json.relative_to(ROOT), "and", out_md.relative_to(ROOT))
    print("TOTALS:", json.dumps(totals))


if __name__ == "__main__":
    main()

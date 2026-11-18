#!/usr/bin/env python3
"""Run the chapter pipeline. Evaluates all phases P0 to P16 from artefacts.

The rule that governs every phase: if its artefact is absent, the status is NOT_RUN.
Nothing here guesses, and nothing returns a percentage.

Usage:
    python tools/run_chapter_pipeline.py
    python tools/run_chapter_pipeline.py --chapter H16 --write
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(".")
CHAPTER = "H16"
HTML = ROOT / "history/book/src/16-advent-europeans-expansion-v2.html"
SPEC = ROOT / "history/speckit/SPEC-HIS-H16-advent-europeans.md"
REGISTER = ROOT / "work/topics/history-modern/MODERN-HISTORY-MAPPING-REGISTER-01.md"
FACTVAL = ROOT / "work/topics/history-modern/FACT-VALIDATION-H16-S1.md"
AUDITS = ROOT / "work/topics/history-modern/audits"
OUT_DIR = ROOT / "work/topics/history-modern/h16"
STD = ROOT / "work/topics/history-modern/TEACHING-STANDARD-02.md"

# phase, name, artefacts that must exist, and how many are needed to be DONE
PHASES = [
    ("P0", "Setup, identity, scope, learner and authority", [SPEC, REGISTER], 2),
    ("P1", "Relevant source ingestion", [ROOT / "history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf"], 1),
    ("P1.5", "Source validation gate", [FACTVAL], 1),
    ("P2", "Syllabus and topic construction", [SPEC], 1),
    ("P2.5", "Identity and syllabus reconciliation gate", [REGISTER], 1),
    ("P3", "Coverage and cognitive gap analysis", [ROOT / "work/topics/history-modern/h16/COVERAGE-GAPS.md"], 1),
    ("P4", "Representation and modality planning", [ROOT / "work/topics/history-modern/h16/VISUAL-PLAN.md"], 1),
    ("P5", "Teaching blueprint creation", [SPEC], 1),
    ("P6", "Content authoring", [HTML], 1),
    ("P7", "Visual production", [AUDITS / "D-audit.md"], 1),
    ("P7.5", "Consolidation gate", [ROOT / "work/topics/history-modern/h16/CONSOLIDATION.md"], 1),
    ("P8", "Depth enhancement", [ROOT / "work/topics/history-modern/h16/DEPTH-REVIEW.md"], 1),
    ("P9", "Artistic and editorial refinement", [ROOT / "work/topics/history-modern/h16/EDITORIAL.md"], 1),
    ("P10-A", "Independent correctness audit", [AUDITS / "R1-SOURCE-FIDELITY-REVIEW.md"], 1),
    ("P10-B", "Betterment summit", [ROOT / "work/topics/history-modern/h16/BETTERMENT.md"], 1),
    ("P10.5", "Regression testing", [ROOT / "work/topics/history-modern/h16/REGRESSION.md"], 1),
    ("P11", "Cross chapter and cross subject consistency", [ROOT / "work/topics/history-modern/h16/CROSS-CHAPTER.md"], 1),
    ("P12", "Accessibility and print", [ROOT / "work/topics/history-modern/h16/PRINT-PROOF.md"], 1),
    ("P13", "Final assembly", [ROOT / "work/topics/history-modern/h16/ASSEMBLY.md"], 1),
    ("P14", "Preview and publication under release authority", [ROOT / "work/topics/history-modern/h16/RELEASE-DECISION.md"], 1),
    ("P15", "User and learner feedback", [AUDITS / "R2-LEARNER-TRANSFER-REVIEW.md"], 1),
    ("P16", "Quality benchmarking and system learning", [ROOT / "work/topics/history-modern/h16/BENCHMARK.md"], 1),
]


def measure(html: pathlib.Path) -> dict:
    t = html.read_text(encoding="utf-8", errors="replace")
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S)
    paras = [re.sub(r"<[^>]+>", " ", p) for p in re.findall(r"<p[^>]*>(.*?)</p>", body, re.S)]
    paras = [" ".join(p.split()) for p in paras if len(p.split()) > 8]
    sents = []
    for p in paras:
        sents += [s for s in re.split(r"(?<=[.!?])\s+", p) if s.strip()]
    w = [len(s.split()) for s in sents] or [1]
    return {
        "words": sum(w),
        "sent_mean": round(sum(w) / len(w), 1),
        "sent_max": max(w),
        "over40": sum(1 for x in w if x > 40),
        "para_max": max([len(p.split()) for p in paras] or [0]),
        "svg": len(re.findall(r"<svg", t)),
        "twins": t.count('class="twin sr-only"'),
        "walk": t.count('class="walk"'),
        "script": len(re.findall(r"<script", t)),
        "em": t.count("\u2014"),
        "en": t.count("\u2013"),
    }


def main() -> int:
    write = "--write" in sys.argv
    if not HTML.exists():
        print(f"BLOCKED: {HTML} missing")
        return 1

    m = measure(HTML)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    states = []
    for pid, name, needed, required in PHASES:
        present = [str(p.relative_to(ROOT)) for p in needed if p.exists()]
        status = "DONE" if len(present) >= required else "NOT_RUN"
        note = f"artefact present: {', '.join(present)}" if present else f"missing: {', '.join(str(p.relative_to(ROOT)) for p in needed)}"

        # measurable overrides, so the table cannot claim more than the file shows
        if pid == "P6" and status == "DONE":
            if m["script"] > 0 or m["em"] or m["en"]:
                status, note = "PARTIAL", "Book Only or dash rule violated in the built file"
            else:
                note = f"{m['words']} words, {m['svg']} svg, {m['script']} script, 0 dash"
        if pid == "P7" and status == "DONE":
            if m["twins"] < m["svg"]:
                status, note = "PARTIAL", f"{m['svg']} svg but only {m['twins']} text twins"
            else:
                note = f"{m['svg']} svg, {m['twins']} text twins, {m['walk']} walkthroughs"
        if pid == "P12":
            status, note = "NOT_RUN", "print CSS present but no PDF proof, no screen reader pass, no greyscale test"
        if pid == "P14":
            status, note = "BLOCKED", "release held: independent reviews still find open contradictions"
        if pid == "P15":
            if status == "DONE":
                status, note = "PARTIAL", "learner proxy ran twice, transfer test FAILED, fixes applied, re-test not run"
        if pid == "P10-A":
            if status == "DONE":
                status, note = "DONE", "R1 checked 90 claims, found 7 contradicted and 18 unsupported, 9 date corrections applied"

        states.append({"phase": pid, "name": name, "status": status, "note": note})

    counts = {}
    for s in states:
        counts[s["status"]] = counts.get(s["status"], 0) + 1

    print(f"{'phase':7s}{'status':12s}{'name':46s}note")
    for s in states:
        print(f"{s['phase']:7s}{s['status']:12s}{s['name'][:44]:46s}{s['note'][:60]}")

    print(f"\n{len(states)} phases: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    done = counts.get("DONE", 0)
    print(f"pipeline completion is not a percentage. {done} of {len(states)} have their artefact and are not blocked.")

    record = {
        "schema": "factory-studio-topic-record/1",
        "topic_id": "history-modern-h16",
        "display_title": "H16 Advent of Europeans and British Expansion, station H16-S1",
        "canonical_route": str(HTML),
        "artifact": m,
        "phase_states": states,
        "highest_honest_state": "DRAFT_WITH_OPEN_REVIEW_FINDINGS; not ACCEPTED, not RELEASE_CANDIDATE, not RELEASED",
        "release_note": "P14 BLOCKED. Independent source review found contradicted dates, now corrected, and unsupported claims still to resolve. Transfer test failed once.",
    }
    if write:
        (OUT_DIR / "studio-record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        print(f"\nwrote {OUT_DIR / 'studio-record.json'}")
    else:
        print("\n(dry run, pass --write to save the record)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

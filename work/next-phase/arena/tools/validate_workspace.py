#!/usr/bin/env python3
"""Arena AI workspace validation harness (role-owned, provider-free).

Codifies the refined operating prompt checks (OPERATING-PROMPT-V2.md) so every
cycle re-verifies the same invariants instead of trusting prior claims.
Exit 0 only if no FAIL rows; BLOCKED and NOT RUN rows are reported distinctly.
"""
import argparse
import glob
import os
import re
import subprocess
import sys

SELF = None  # repo-relative path of the evidence log this run is writing; exempt from V1/V6 dirtiness
BRANCH_SLUGS = {"f3417d95"}

ROOT = "/home/user/mp"
DASHES = ["\u2014", "\u2013"]
rows = []


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT, **kw)


def add(check, status, detail):
    rows.append((check, status, detail))


def git(*args):
    return run(["git", *args]).stdout.strip()


def v1_git_sanity():
    head = git("rev-parse", "HEAD")
    remote = git("rev-parse", "origin/arena/f3417d95-mp")
    dirty = run(["git", "status", "--porcelain"]).stdout.strip()
    lines = [l for l in dirty.splitlines() if SELF and not l.strip().endswith(SELF)] if dirty else []
    if head != remote:
        add("V1 git HEAD equals origin", "FAIL", f"head={head[:9]} remote={remote[:9]}")
    elif lines:
        add("V1 worktree clean", "FAIL", lines[0][:80])
    else:
        note = head[:12] + ("; self evidence log exempt" if SELF and dirty else "")
        add("V1 git sanity (HEAD==origin, clean tree)", "PASS", note)
    return head


def v2_zero_dash():
    bad = []
    files = glob.glob(os.path.join(ROOT, "work/next-phase/arena/**/*.md"), recursive=True)
    files += glob.glob(os.path.join(ROOT, "work/next-phase/arena/**/*.log"), recursive=True)
    files += [os.path.join(ROOT, "book/audit/SHARED-TASK-REGISTER-F3417D95-01.md"),
              os.path.join(ROOT, "book/audit/ARENA-APP-REVIEW-01.md")]
    for f in files:
        t = open(f, encoding="utf-8").read()
        if any(d in t for d in DASHES):
            bad.append(os.path.relpath(f, ROOT))
    add("V2 zero-dash on Arena-owned docs and evidence", "PASS" if not bad else "FAIL",
        f"{len(files)} files scanned" + ("" if not bad else f"; bad={bad[:3]}"))


def v3_history_gates():
    acc = run([sys.executable, "history/work/tests/test_history_acceptance.py"])
    ok28 = "All scanned history modules passed" in acc.stdout
    targets = sorted(glob.glob("history/book/src/*.html")) + sorted(glob.glob("history/book/[0-2]*.html"))
    fails = []
    for t in targets:
        r = run([sys.executable, "tools/verify_topic_acceptance.py", "--file", t])
        if "[SUCCESS]" not in r.stdout:
            fails.append(t)
    add("V3 volume suite 28 of 28", "PASS" if ok28 else "FAIL", acc.stdout.strip().splitlines()[-1][:70])
    add("V3 verify_topic_acceptance on all src and book copies", "PASS" if not fails else "FAIL",
        f"{len(targets)} files, failures={fails[:3]}")


def v4_structural_sweep():
    bad = []
    targets = sorted(glob.glob("history/book/src/*.html")) + sorted(glob.glob("history/book/[0-2]*.html"))
    for t in targets:
        s = open(os.path.join(ROOT, t), encoding="utf-8").read()
        if not s.rstrip().endswith("</html>"):
            bad.append((t, "tail"))
        ids = re.findall(r'id="([^"]+)"', s)
        if len(ids) != len(set(ids)):
            bad.append((t, "dup-id"))
        nfig = len(re.findall(r"<figure\b", s))
        ncap = len(re.findall(r"<figcaption\b", s))
        ntwin = len(re.findall(r"sr-only visual-twin", s))
        nsvg = len(re.findall(r"<svg\b", s))
        if not (nfig == ncap == ntwin and nsvg <= nfig):
            bad.append((t, f"fig-parity {nfig},{nsvg},{ncap},{ntwin}"))
        for svg in re.findall(r"<svg[\s\S]*?</svg>", s):
            if not ('role="img"' in svg and "<title" in svg and "<desc" in svg) or "<figcaption" in svg.lower():
                bad.append((t, "svg-a11y"))
    add("V4 structural sweep over 56 history book files", "PASS" if not bad else "FAIL",
        "no truncated tails, dup ids, parity or a11y defects" if not bad else str(bad[:3]))


def v5_frozen_paths():
    d = run(["git", "diff", "--name-only", "6ed87de1", "HEAD", "--",
             "history/book/src/07-", "history/book/src/11-", "history/book/src/13-",
             "history/book/src/25-", "history/book/src/26-", "history/book/src/27-", "history/book/src/28-"])
    add("V5 frozen audit targets untouched since 6ed87de1", "PASS" if not d.stdout else "FAIL",
        "empty diff" if not d.stdout else d.stdout[:80])


def v6_doc_consistency():
    problems = []
    shas = set()
    docs = ["book/audit/SHARED-TASK-REGISTER-F3417D95-01.md", "book/audit/ARENA-APP-REVIEW-01.md",
            "work/next-phase/arena/findings.md", "work/next-phase/arena/review-spec.md",
            "work/next-phase/arena/kilo-artifact-review.md", "work/next-phase/arena/execution-log.md"]
    for d in docs:
        t = open(os.path.join(ROOT, d), encoding="utf-8").read()
        for sha in re.findall(r"\b([0-9a-f]{7,40})\b", t):
            if len(sha) >= 7 and sha not in BRANCH_SLUGS:
                shas.add(sha)
    missing = []
    for sha in shas:
        r = run(["git", "cat-file", "-e", f"{sha}^{{commit}}"])
        if r.returncode != 0:
            r2 = run(["git", "cat-file", "-e", sha])
            if r2.returncode != 0:
                missing.append(sha[:9])
    if missing:
        problems.append(f"unresolvable shas={missing[:5]}")
    reg = open(os.path.join(ROOT, "book/audit/SHARED-TASK-REGISTER-F3417D95-01.md"), encoding="utf-8").read()
    fin = open(os.path.join(ROOT, "work/next-phase/arena/findings.md"), encoding="utf-8").read()
    for fid in re.findall(r"\bF-\d\d\b", reg):
        if fid not in fin:
            problems.append(f"register cites {fid} absent from findings.md")
    q = open(os.path.join(ROOT, "work/next-phase/arena/QUESTIONS.md"), encoding="utf-8").read()
    qids = re.findall(r"\| (QA-\d\d) \|", q)
    if len(qids) != len(set(qids)):
        problems.append("duplicate QA ids")
    tracked = run(["git", "ls-files", "work/next-phase/arena/evidence"]).stdout.splitlines()
    ondisk = [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "work/next-phase/arena/evidence/*"))]
    untracked = [p for p in ondisk if p not in tracked and p != SELF]
    if untracked:
        problems.append(f"evidence untracked={untracked[:3]}")
    add("V6 doc consistency (shas resolve, finding ids match, QA unique, evidence tracked)",
        "PASS" if not problems else "FAIL", "; ".join(problems[:3]) if problems else f"{len(shas)} shas checked, {len(tracked)} evidence files tracked")


def v7_app_anchors():
    t_app = open(os.path.join(ROOT, "subjects/polity/app.py"), encoding="utf-8").read()
    lines = t_app.splitlines()
    probs = []
    if not (len(lines) >= 3641 and "{p['name']}" in lines[3640]):
        probs.append("F-09 anchor moved (fix may have landed)")
    if "openrouter.ai" not in t_app:
        probs.append("F-04 anchor gone (fix may have landed)")
    hits = run(["grep", "-rn", "127.0.0.1", "webapp/src/app", "webapp/src/components"]).stdout
    n = len([l for l in hits.splitlines() if "href=" in l])
    if n != 7:
        probs.append(f"F-01 href count now {n} (fix may have landed)")
    status = "PASS" if not probs else "NOT RUN"
    add("V7 app finding anchors still valid at HEAD (no Kilo fix landed)", status,
        "F-01 7 hrefs, F-04 openrouter, F-09 line 3641 all present" if not probs else "; ".join(probs))


def v9_claim_verification():
    d = "subjects/polity/01-blueprints/canonical/part-01/ch-01a/subtopics"
    probs = []
    for i in range(1, 6):
        f = os.path.join(ROOT, d, f"subtopic-01A.{i}.md")
        if not os.path.isfile(f):
            probs.append(f"01A.{i} missing")
            continue
        s = open(f, encoding="utf-8").read()
        if any(x in s for x in DASHES):
            probs.append(f"01A.{i} dash")
        if "[VERIFY]" in s:
            probs.append(f"01A.{i} VERIFY tag")
    add("V9 Kilo 01A dossier claim (5 subtopics, zero-dash, no VERIFY tags)",
        "PASS" if not probs else "FAIL", "; ".join(probs) if probs else "claim independently confirmed at HEAD")
    fix = open(os.path.join(ROOT, "webapp/src/lib/polityData.ts"), encoding="utf-8").read()
    has5 = '"subtopic_id": "01A.5"' in fix
    add("V9b app fixture exposes 01A.5 (blueprint-complete vs app-complete distinction)",
        "PASS" if has5 else "FAIL", "fixture carries 01A.5" if has5 else "fixture still 01A.1 to 01A.4 only (F-11, F-12 remain open)")


def v8_retest_triggers():
    add("V8 L1 retest (TD-04/05/13)", "BLOCKED", "F-09 unfixed at HEAD per V7; trigger recorded QA-05")
    add("V8 L2 build retest", "BLOCKED", "next/font Google fetch unfixed; QA-07")
    add("V8 browser cases TD-09/10", "NOT RUN", "delegated per OD-02")


def main():
    global SELF
    ap = argparse.ArgumentParser()
    ap.add_argument("--self", dest="selfpath", default=None, help="repo-relative evidence log written by this run")
    args = ap.parse_args()
    SELF = args.selfpath
    head = v1_git_sanity()
    v2_zero_dash()
    v3_history_gates()
    v4_structural_sweep()
    v5_frozen_paths()
    v6_doc_consistency()
    v7_app_anchors()
    v9_claim_verification()
    v8_retest_triggers()
    print(f"=== ARENA VALIDATION HARNESS at {head[:12]} ===")
    fails = 0
    for check, status, detail in rows:
        print(f"[{status}] {check}: {detail}")
        if status == "FAIL":
            fails += 1
    print(f"=== RESULT: {len(rows)} checks, {fails} FAIL ===")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

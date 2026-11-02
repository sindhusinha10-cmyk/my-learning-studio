#!/usr/bin/env python3
"""One command, one verdict, for the whole book.

Runs every gate in the list below, prints one line each, then one verdict. The
point is that no return and no report may say "done" without this command
exiting 0, so the implementor never has to argue from memory about which gate is
green and the planner never has to run fifteen commands by hand again.

Usage
    python3 tools/check_all.py            # the verdict
    python3 tools/check_all.py --work     # the verdict, plus what is left
    python3 tools/check_all.py --json     # the same as JSON, for a report
    python3 tools/check_all.py --list     # the gates and their expected state

Exit codes
    0  every gate that is not declared open is green
    1  a gate that is not declared open is red
    2  the runner could not run: a listed gate file is missing

A gate is declared open only while the round that closes it is still ahead. The
open list is part of the plan, not part of this tool: when a round is done, the
planner removes its name and the gate becomes a break.
"""

import json
import os
import subprocess
import sys

# (name, script, expected today). "open" means red is allowed and is counted.
GATES = [
    ("markers", "check_markers.py", "green"),
    ("numbering", "check_numbering.py", "green"),
    ("render", "check_render.py", "open"),
    ("units", "check_units.py", "green"),
    ("keys", "check_keys.py", "green"),
    ("plates", "check_plates.py", "open"),
    ("plate context", "check_plate_context.py", "green"),
    ("annot", "check_annot.py", "green"),
    ("images", "check_images.py", "green"),
    ("copy", "check_copy.py", "open"),
    ("fonts", "check_fonts.py", "green"),
    ("self contained", "check_selfcontained.py", "green"),
    ("facsimile", "check_facsimile.py", "green"),
    # Two gates are open by plan and are named as open here rather than left out
    # of the run. Neither instrument has a single block in the tree to check: the
    # placement of the current affairs blocks is R9 and of the link blocks is R10,
    # and both tools now exit 1 on an empty tree instead of passing on nothing.
    # An open gate is printed with its exit like every other, and the verdict says
    # how many are open.
    ("current affairs", "check_current_affairs.py", "open"),
    ("links", "check_links.py", "open"),
    ("by hand", "byhand_check.py", "green"),
    # The seven the report carried and this runner did not run. A summary that
    # omits the gates which fail is a summary of nothing.
    ("figures", "figcheck.py", "open"),
    ("chapters", "check_chapter.py", "open"),
    ("gaps", "coverage_audit.py", "open"),
    ("parity", "check_parity.py", "green"),
    ("station words", "station_words.py", "open"),
    ("register", "register_check.py", "open"),
    ("dashes", "nodash.py", "green"),
]

WORK = "polity/blueprints/WORK-UNITS-01.tsv"


# A checker that has a strict mode is run in it: the lenient mode reports and
# exits 0, and a runner that asks for the report and calls it a pass is the
# defect this runner exists to fix.
FLAGS = {
    "figcheck.py": ["--strict"],
    "check_chapter.py": ["--strict"],
    "coverage_audit.py": ["--gaps", "--strict"],
}


def run(script):
    path = os.path.join("tools", script)
    if not os.path.exists(path):
        return None, "tool absent"
    p = subprocess.run([sys.executable, path] + FLAGS.get(script, []),
                       capture_output=True, text=True)
    tail = (p.stdout or p.stderr or "").strip().splitlines()
    return p.returncode, (tail[-1][:110] if tail else "")


def work():
    if not os.path.exists(WORK):
        return None
    rows = [l.rstrip("\n").split("\t") for l in open(WORK, encoding="utf-8")]
    head, body = rows[0], [r for r in rows[1:] if r and r[0]]
    col = {name: i for i, name in enumerate(head)}
    need = ("book", "unit", "target", "action", "count", "status")
    missing = [c for c in need if c not in col]
    if missing:
        raise SystemExit("LEDGER: the ledger lacks column(s) " + ", ".join(missing))
    books, total = {}, {}
    for r in body:
        b = r[col["book"]]
        st = r[col["status"]]
        total[st] = total.get(st, 0) + 1
        d = books.setdefault(b, {"packets": 0, "counts": {}, "next": None, "next_blocked": None})
        d["packets"] += 1
        d["counts"][st] = d["counts"].get(st, 0) + 1
        pick = {"unit": r[col["unit"]], "target": r[col["target"]],
                "action": r[col["action"]], "gate": r[col["gate"]],
                "needs": r[col["needs"]], "round": r[col["round"]]}
        if st == "ready" and d["next"] is None:
            d["next"] = pick
        if st == "blocked" and d["next_blocked"] is None:
            d["next_blocked"] = pick
    return {"packets": len(body), "counts": total, "books": books,
            "rows": len(body), "denominator": len(body)}


def main():
    if "--list" in sys.argv:
        for name, script, want in GATES:
            print(f"{name:16s} {script:28s} expected {want}")
        return 0

    absent = [s for _, s, _ in GATES if not os.path.exists(os.path.join("tools", s))]

    results = []
    for name, script, want in GATES:
        code, tail = run(script)
        results.append({"gate": name, "script": script, "exit": code,
                        "expected": want, "last": tail})

    w = work()
    red = [r for r in results if r["exit"] not in (0, None) and r["expected"] == "green"]
    openred = [r for r in results if r["exit"] not in (0, None) and r["expected"] == "open"]
    unexpectedly_green = [r for r in results if r["exit"] == 0 and r["expected"] == "open"]

    if "--json" in sys.argv:
        print(json.dumps({"gates": results, "red": len(red), "open_red": len(openred),
                          "absent": absent, "work": w}, indent=1))
        if absent:
            return 2
        return 0 if not red else 1

    print("GATE                 EXIT  EXPECT  LAST LINE")
    for r in results:
        code = "n/a" if r["exit"] is None else str(r["exit"])
        print(f"{r['gate']:20s} {code:>4}  {r['expected']:6s}  {r['last']}")
    print()
    if w:
        parts = ", ".join(f"{k} {v}" for k, v in sorted(w["counts"].items()))
        print(f"WORK: {w['packets']} packet(s), {len(w['books'])} book(s): {parts}")
        print(f"BOOK {w['books'].get('polity', {}).get('packets', 0):>3} packet(s)  polity, the reference book")
        for b, d in sorted(w["books"].items(), key=lambda kv: (-kv[1]["packets"], kv[0])):
            if b == "polity":
                continue
            print(f"BOOK {d['packets']:>3} packet(s)  {b}")
        nxt = w["books"].get("polity", {})
        r = nxt.get("next")
        if r:
            print(f"NEXT: {r['unit']} {r['round']}  {r['target']}  {r['action'][:80]}")
        elif nxt.get("next_blocked"):
            r = nxt["next_blocked"]
            print(f"NEXT: none ready in polity; first blocked is {r['unit']}  {r['target']}  needs {r['needs']}")
    else:
        print(f"WORK: {WORK} not found, so the work half was not read")
    print()

    if absent:
        print("RUNNER: " + str(len(absent)) + " gate file(s) absent from this tree: "
              + ", ".join(absent))
        print("RUNNER: exit 2, because a gate that cannot run is not a gate that passed")
        return 2

    if red:
        print(f"VERDICT: RED. {len(red)} gate(s) that should be green are not: "
              + ", ".join(r["gate"] for r in red))
        return 1
    if openred:
        print("VERDICT: GREEN on every closed gate, with "
              f"{len(openred)} gate(s) open by plan and still red: "
              + ", ".join(r["gate"] for r in openred))
        return 0
    print("VERDICT: GREEN on every gate, and no gate is open")
    if unexpectedly_green:
        print("NOTE: " + ", ".join(r["gate"] for r in unexpectedly_green)
              + " is green ahead of its round, so that round starts from a measured pass")
    if w and w["counts"].get("done", 0) != w["books"].get("polity", {}).get("packets", 0):
        print("NOTE: the gates are green but packets remain, so the book is not at press")
    return 0


if __name__ == "__main__":
    sys.exit(main())

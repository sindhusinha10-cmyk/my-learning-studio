import os
import subprocess
import sys

GATES = [
  ("figures", "figcheck.py", ["--strict"]),
  ("chapters", "check_chapter.py", ["--strict"]),
  ("gaps", "coverage_audit.py", ["--gaps", "--strict"]),
  ("parity", "check_parity.py", []),
  ("render", "check_render.py", []),
  ("markers", "check_markers.py", []),
  ("numbering", "check_numbering.py", []),
  ("units", "check_units.py", []),
  ("keys", "check_keys.py", ["--quiet"]),
  ("images", "check_images.py", []),
  ("plate context", "check_plate_context.py", []),
  ("dashes", "nodash.py", [])
]

OPEN = [
  ("current affairs", "check_current_affairs.py", []),
  ("links", "check_links.py", []),
  ("plates", "check_plates.py", []),
  ("copy", "check_copy.py", []),
  ("annot", "check_annot.py", []),
  ("fonts", "check_fonts.py", []),
  ("self contained", "check_selfcontained.py", []),
  ("facsimile", "check_facsimile.py", []),
  ("station words", "station_words.py", []),
  ("register", "register_check.py", []),
  ("by hand", "byhand_check.py", []),
  ("transcripts", "check_transcripts.py", [])
]

def run_gate(name, script, flags):
    path = os.path.join("tools", script)
    if not os.path.exists(path):
        print(f"{name:16s}  n/a  tool absent: {path}")
        return -1
    cmd = [sys.executable, path] + flags
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out_lines = [l.strip() for l in res.stdout.strip().splitlines() if l.strip()]
    err_lines = [l.strip() for l in res.stderr.strip().splitlines() if l.strip()]
    last = out_lines[-1] if out_lines else (err_lines[-1] if err_lines else "")
    last = last[:96]
    print(f"{name:16s} {res.returncode:4d}  {last}")
    return res.returncode

print("=== THE TWELVE GATES ===")
fails = 0
for name, script, flags in GATES:
    code = run_gate(name, script, flags)
    if code != 0:
        fails += 1

print("\n=== RUN AND REPORTED, NOT COUNTED IN THE TWELVE ===")
for name, script, flags in OPEN:
    run_gate(name, script, flags)

print(f"\nVerdict: {fails} gate failure(s) in the Twelve Gates.")


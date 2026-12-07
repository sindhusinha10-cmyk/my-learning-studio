"""
Mirror per-step gate reports into Legion's canonical subject layout:
  work/subjects/<subject_slug>/reports/stepN/{implementation,testing,validation}.json

Source of truth remains runtime/reports/subjects/<slug>/stepN/*.json (written by
the pipeline and the step services). This script copies them into the tracked
canonical tree so the layout survives machine changes and gitignored runtime
drift. It never edits report content.

Zero U+2013/U+2014 in authored text.
"""
import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SRC = REPO / "mppsc new nov" / "runtime" / "reports" / "subjects"
DST = REPO / "work" / "subjects"
KINDS = ("implementation", "validation", "testing")
SUBJECTS = sys.argv[1:] or ["economy", "polity", "modern-history"]


def main():
    total = 0
    for slug in SUBJECTS:
        src_root = SRC / slug
        if not src_root.is_dir():
            print("%s: no runtime reports" % slug)
            continue
        for step_dir in sorted(src_root.iterdir()):
            if not step_dir.is_dir() or not step_dir.name.startswith("step"):
                continue
            for kind in KINDS:
                f = step_dir / ("%s.json" % kind)
                if not f.is_file():
                    continue
                out_dir = DST / slug / "reports" / step_dir.name
                out_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, out_dir / f.name)
                total += 1
            # Carry the Allure HTML when the report writer produced one.
            for html in step_dir.glob("*.html"):
                out_dir = DST / slug / "reports" / step_dir.name
                out_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(html, out_dir / "allure.html")
                total += 1
    print("mirrored", total, "report files into work/subjects/")


if __name__ == "__main__":
    main()

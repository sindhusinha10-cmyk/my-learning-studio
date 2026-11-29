import os, glob
for p in ["history/book/16-advent-europeans-expansion.html",
          "history/book/src/16-advent-europeans-expansion.html",
          "subjects/history/assets/svg/h1858-institutional-shift.svg",
          "subjects/history/assets/svg/h1858-institutional-shift.twin.html",
          "data/modern-history/c1-maps/EXISTING-BOOK-REUSE-MAP.json",
          "data/modern-history/c1-maps/RAW-TOC-DUMP.json"]:
    print("EXISTS " if os.path.exists(p) else "ABSENT ", p)
print("phase-* sample in legacy:", [os.path.basename(x) for x in glob.glob("history/book/*phase*")][:3])
svgs = sorted(os.path.basename(x) for x in glob.glob("subjects/history/assets/svg/*.svg"))
print("svg count", len(svgs))
print("twin files", [os.path.basename(x) for x in glob.glob("subjects/history/assets/svg/*.twin.html")])

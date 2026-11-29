import os, glob
checks = {
 "C1 map": "data/modern-history/C1-MASTER-TOPIC-MAP.json",
 "c1-maps dir": "data/modern-history/c1-maps",
 "v2 dir": "data/modern-history/v2",
 "polity reader": "polity/index.html",
 "polity book": "polity/book",
 "webapp dup": "webapp/history/book/src",
 "poc data": "webapp/src/data/subjectPocData.ts",
 "static reader": "subjects/history/book",
 "svg dir": "subjects/history/assets/svg",
 "our-data dir": "data/modern-history/our-data",
}
for k,v in checks.items():
    print(k, "|", v, "|", "EXISTS" if os.path.exists(v) else "ABSENT")
if os.path.isdir("data/modern-history/v2"):
    print("v2 subdirs:", sorted(os.listdir("data/modern-history/v2"))[:12])
if os.path.isdir("subjects/history/book"):
    print("static reader files:", len(glob.glob("subjects/history/book/*.html")))

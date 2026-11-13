import os, re

econ_dir = "f:/Code by Akshat/mppsc/economy/book/src"
html_files = sorted([f for f in os.listdir(econ_dir) if f.endswith(".html")])

for f in html_files:
    path = os.path.join(econ_dir, f)
    with open(path) as fh:
        content = fh.read()
    h2_open = content.count("<h2>")
    h2_close = content.count("</h2>")
    if h2_open != h2_close:
        print(f"{f}: h2 open={h2_count}, close={h2_close}, diff={h2_open-h2_close}")

print("Done checking all economy HTML files")
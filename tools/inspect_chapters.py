import glob, re, os

print("=== INSPECTING HISTORY BOOK SRC FILES ===")
for f in sorted(glob.glob('history/book/src/[0-9]*.html')):
    f_clean = f.replace('\\', '/')
    sz = os.path.getsize(f)
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    kicker = re.search(r'<p class=["\']kicker["\']>(.*?)</p>', content)
    h1 = re.search(r'<h1>(.*?)</h1>', content)
    stations = re.findall(r'class=["\']station-id["\']>(.*?)</p>', content)
    k_str = kicker.group(1) if kicker else 'None'
    h_str = h1.group(1) if h1 else 'None'
    print(f"{f_clean:55} | {sz:6}b | {len(stations)} stns | {k_str} | {h_str}")

import re

def inspect_figures(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    figs = re.findall(r'data-slug="([^"]+)"', text)
    plans = re.findall(r'data-plan="([^"]+)"', text)
    print(f"=== {path}: {len(figs)} figures ===")
    for f, p in zip(figs[:8], plans[:8]):
        print(f"  slug: {f} | plan: {p[:60]}")

inspect_figures("polity/book/01a-trading-company.html")
inspect_figures("polity/book/01b-company-rule.html")
